"""Fetch the pinned source files and read them as claims for `pipeline.build`.

inputs/sources.json is the register that `pipeline.build` describes, with one
more part: {"snapshots": {source id: [{"path", "url", "sha256"}]}}. "path" is
relative to the cache folder and "url" names the pinned version. The files of a
source are listed in the order in which its reader takes them.

Downloaded files hold adult rows, so the cache stays out of Git. Nothing here
decides which tags are adult: the claims cover every general and meta tag.

The committed extracts and their reviewed mapping also belong to the inputs
folder. All three must exist, and may be empty:

wikidata.jsonl    {"item", "revision", "names": {language: text},
                  "synonyms": {language: [text]}}
wikipedia.jsonl   {"language", "title", "article_url", "revision", "text"}
mappings.jsonl    {"key"} and optionally "wikidata": item,
                  "wikipedia": {language: title}, "danbooru_tag": tag and
                  "same_tags": [tag]. Only a mapped row becomes a claim.
                  "wikidata" is for style, texture and creator terms only.
                  "danbooru_tag" is for a word whose key is not its tag, such as "hair:mullet": the first of TAG_LISTS that
                  has the tag gives the tag, its aliases and its count, whatever
                  the count is, and no name or description of the tag. A tag that
                  no list has is refused, unless a list was removed. The build
                  refuses a key without an entry and a tag of two entries.
                  If the tag is also in "same_tags" of the row, its names and
                  descriptions join as below, and the tag and its count come from
                  the list with the highest count
                  "same_tags" are other tags for what the entry shows, such as
                  its new name in a newer list. They are no candidates. Each
                  becomes a tag alias of the entry. Its names, synonyms, aliases
                  and descriptions rank after all that the entry has: a name
                  becomes a synonym or fills an empty language, a description
                  only fills an empty language. Its count is not used. Refused
                  are a tag given twice, a tag that no list that counts tags has,
                  unless such a list was removed, and, by the build, a key
                  without an entry and a tag that is a selected key

The optional extract stylebook.jsonl, which `pipeline.stylebook` describes, needs
no mapping: an entry made from one of its rows has the key of that row, which no
tag has. A row that belongs to an entry with another key names nothing here.

The optional extract design-words.jsonl holds the reviewed design words, and the
creators added with them (keys "author:..."), whose names come from many sources.
It needs no mapping either:

design-words.jsonl    {"key", "names": {language: name}, "synonyms": {language:
                  [name]}}, or {"key", "left_out": reason} for a word that gives
                  no claim: no reliable source uses it, or an entry has it.
                  A word with a name can have "descriptions": {language: text},
                  each text with the members of a name. It is only there if the
                  record of the source is about the same thing as the word.
                  A Chinese one must be Traditional and is not converted
    name          {"value", "source": source id} and, if known, "url": the page
                  or item that uses the name. The source "web-page" stands for
                  any page without a source of its own, so there "url" is
                  required. A name of the source "ekotoba" is our own wording
                  for a thing that its sources name only in another language or
                  in other words

The local wiki file holds English text of the Danbooru wiki, which has no reuse
licence. It is private to this machine and never becomes a claim. It covers
tags of every kind, adult ones too; the lookup joins only the rows of tags that
are in the dataset. Sentences that name a term or key of an "exclude" rule, or
its plural with "s", are left out of the file, because a search for that word
would list the entry.
"""

import csv
import fcntl
import hashlib
import io
import json
import os
import re
import sqlite3
import sys
import time
from contextlib import contextmanager
from http.client import HTTPException
from pathlib import Path
from urllib.error import HTTPError
from urllib.parse import urlencode
from urllib.request import Request, urlopen

from ekotoba.dataset import LANGUAGES, normalise
from pipeline.files import read_rows
from pipeline.records import STYLEBOOK_SOURCE
from pipeline.rules import finder, read_rules

COUNT_SOURCE = "tagcomplete"  # says which tags are meta tags; verdicts need it
THRESHOLD = 1000  # uses that a general tag needs in one of the lists that count tags
TAG_LISTS = (COUNT_SOURCE, "tagdb-updater")  # where a mapped tag is looked up, in this order
COUNTING_LISTS = (*TAG_LISTS, "amenorira", "wangjue520")
WIKI_SOURCE = "danbooru-wiki"
PAGE_SOURCE = "web-page"  # a page is known by its address, which each of its values carries
OWN_SOURCE = "ekotoba"
GENERAL, META = "0", "5"  # Danbooru's category numbers

BATCH = 10  # items or titles per request
PAUSE = 5  # seconds after each request
WAITS = (30, 60, 120, 240)  # seconds after each refusal in a row; then give up

# Wikidata keeps names per script; the first one present becomes the name.
LABEL_CODES = {"zh": ("zh-hant", "zh-tw", "zh", "zh-hans", "zh-cn"), "ja": ("ja",), "en": ("en", "mul")}


class SourceError(Exception):
    """A source cannot be fetched, or its file is missing or not the pinned one."""


def download(url):
    """Return the content at `url`."""
    with urlopen(Request(url, headers={"User-Agent": "ekotoba-fetch/1"}), timeout=60) as response:
        return response.read()


@contextmanager
def locked(inputs):
    """Let one command at a time work on the inputs folder; another one says so and waits.

    The lock is on the folder itself, so there is no lock file, and the system
    releases it when the process ends in any way.
    """
    folder = os.open(inputs, os.O_RDONLY)
    try:
        try:
            fcntl.flock(folder, fcntl.LOCK_EX | fcntl.LOCK_NB)
        except BlockingIOError:
            print("另一個維護指令正在執行，等它完成後會自動繼續", file=sys.stderr, flush=True)
            fcntl.flock(folder, fcntl.LOCK_EX)
        yield
    finally:
        os.close(folder)


def fetch(inputs, cache, download=download):
    """Download the pinned files that `cache` lacks or holds in another version.

    A file is replaced only by content with the pinned checksum.
    """
    for source, files in read_register(inputs)["snapshots"].items():
        for file in files:
            path = Path(cache, file["path"])
            if path.exists() and _sha256(path.read_bytes()) == file["sha256"]:
                continue
            try:
                content = download(file["url"])
            except (OSError, HTTPException) as error:
                raise SourceError(f"{source}: cannot download {file['url']}: {error}") from error
            if _sha256(content) != file["sha256"]:
                raise SourceError(f"{source}: {file['url']} does not have the pinned checksum")
            _write(path, content)


def read_claims(inputs, cache):
    """Return the claims of every source with snapshots or an extract, after checking its files.

    A removed source has none, so nothing that is decided from claims can use it.
    Where a file repeats a key, the first row counts. An alias that is a tag
    itself, or that an earlier row has, is left out.

    A general tag that reaches THRESHOLD in any list that counts tags, but not in
    COUNT_SOURCE, has its tag and highest count from the list that gives it, the
    first of equal ones, which also names it in English. The others keep their
    facts: a mapped tag, a meta tag and a term of style-terms.jsonl that
    COUNT_SOURCE has. An alias of such a tag is no tag of its own, unless
    selection.jsonl rejects its owner or holds it for review.
    """
    register = read_register(inputs)
    texts = {
        source: [content.decode("utf-8-sig") for content in _verified(register, source, cache)]
        for source in READERS if source in register["snapshots"]
    }
    claims = [claim for source, of_source in texts.items() for claim in _named(source, READERS[source](*of_source))]
    mappings = _read_input(inputs, "mappings.jsonl")
    claims += _mapped_tags(mappings, {source: texts[source] for source in TAG_LISTS if source in texts})
    claims = _with_highest_counts(claims, texts, mappings, inputs)
    claims = _with_same_tags(claims, texts, mappings)
    for source, read in EXTRACT_READERS.items():
        if source not in register.get("removed", []):
            claims += _named(source, read(mappings, _read_input(inputs, f"{source}.jsonl")))
    words = _read_design_words(read_rows(Path(inputs, "design-words.jsonl"), optional=True))
    claims += [claim for claim in words if claim["source"] not in register.get("removed", [])]
    if STYLEBOOK_SOURCE not in register.get("removed", []):
        claims += _named(STYLEBOOK_SOURCE, _read_stylebook(read_rows(Path(inputs, "stylebook.jsonl"), optional=True)))
    return claims


def write_local_wiki(inputs, cache, path):
    """Write the rows of `read_wiki` to `path`, without the sentences that the "exclude" rules keep out."""
    content = read_rules(inputs)
    excluding = [rule for rule in content["rules"] if rule["result"] == "exclude"]
    terms = [term for rule in excluding for term in rule["terms"] + rule.get("keys", [])]
    is_excluded = finder(content, terms + [f"{term}s" for term in terms])
    rows = [{**row, "value": _without_sentences(row["value"], is_excluded)} for row in read_wiki(inputs, cache)]
    _write_rows(path, [row for row in rows if row["value"]])


def read_wiki(inputs, cache):
    """Return a row with the English text of each page of the pinned Danbooru wiki copy, sorted by tag.

    There are none once that source was removed.
    """
    register = read_register(inputs)
    if WIKI_SOURCE not in register["snapshots"]:
        return []
    _verified(register, WIKI_SOURCE, cache)
    [file] = register["snapshots"][WIKI_SOURCE]
    # "immutable" opens the file, which is in WAL mode, without writing next to it.
    database = sqlite3.connect(Path(cache, file["path"]).resolve().as_uri() + "?immutable=1", uri=True)
    try:
        pages = database.execute("SELECT name, body_raw FROM tags ORDER BY name").fetchall()
    finally:
        database.close()
    facts = {"source": WIKI_SOURCE, "origin": "source", "confirmed_by": None}
    texts = ((tag, _plain_text(body or "")) for tag, body in pages)
    return [{"tag": tag, "value": text, **facts} for tag, text in texts if text]


def fetch_wikidata(items, path, download=download, pause=time.sleep):
    """Replace the Wikidata extract `path` with `items`; return those that do not exist.

    No command calls this or `fetch_wikipedia`. They are the only way to renew the stored extracts.
    API: https://www.wikidata.org/w/api.php?action=help&modules=wbgetentities
    """
    languages = "|".join(code for codes in LABEL_CODES.values() for code in codes)
    parameters = {"action": "wbgetentities", "props": "info|labels|aliases", "languages": languages}
    rows, missing = {}, []
    for batch in _batches(items):
        answer = _ask("www.wikidata.org", {**parameters, "ids": "|".join(batch)}, download, pause)
        for entity in answer["entities"].values():
            if "missing" in entity:
                missing.append(entity["id"])
            else:
                rows[entity["id"]] = _wikidata_row(entity)
    _write_rows(path, [rows[item] for item in sorted(rows)])
    return sorted(missing)


def fetch_wikipedia(titles, path, download=download, pause=time.sleep):
    """Replace the Wikipedia extract `path` with the introductions of the articles.

    `titles` are pairs of language and title. A redirect is followed, and the
    row holds the title of the article itself. Return the pairs without an article.
    API: https://www.mediawiki.org/wiki/API:Query, with these values of "prop":
    https://www.mediawiki.org/wiki/Extension:TextExtracts
    https://www.mediawiki.org/wiki/API:Revisions
    https://www.mediawiki.org/wiki/API:Info
    """
    parameters = {
        "action": "query", "prop": "extracts|revisions|info", "redirects": 1, "exintro": 1, "explaintext": 1,
        "exlimit": "max", "rvprop": "ids", "inprop": "url",
    }
    rows, missing = {}, []
    for language in LANGUAGES:
        for batch in _batches(title for code, title in titles if code == language):
            answer = _ask(f"{language}.wikipedia.org", {**parameters, "titles": "|".join(batch)}, download, pause)
            for page in answer["query"]["pages"]:
                text = page.get("extract", "").strip()
                if not text:
                    missing.append((language, page["title"]))
                    continue
                rows[language, page["title"]] = {
                    "language": language,
                    "title": page["title"],
                    "article_url": page["canonicalurl"],
                    "revision": page["revisions"][0]["revid"],
                    "text": text,
                }
    _write_rows(path, [rows[key] for key in sorted(rows)])
    return sorted(missing)


# Files


def read_register(inputs):
    """Return the register, without the snapshots of removed sources."""
    register = json.loads(Path(inputs, "sources.json").read_text(encoding="utf-8"))
    removed = register.get("removed", [])
    snapshots = {source: files for source, files in register["snapshots"].items() if source not in removed}
    return {**register, "snapshots": snapshots}


def _sha256(content):
    return hashlib.sha256(content).hexdigest()


def _verified(register, source, cache):
    """Return the content of each file of `source`."""
    contents = []
    for file in register["snapshots"][source]:
        path = Path(cache, file["path"])
        if not path.exists():
            raise SourceError(f"{source}: {path} is missing; fetch the sources first")
        contents.append(path.read_bytes())
        if _sha256(contents[-1]) != file["sha256"]:
            raise SourceError(f"{source}: {path} does not have the pinned checksum")
    return contents


def _read_input(inputs, name):
    path = Path(inputs, name)
    if not path.exists():
        raise SourceError(f"{path} is missing")
    return read_rows(path)


def _write_rows(path, rows):
    _write(Path(path), "".join(json.dumps(row, ensure_ascii=False) + "\n" for row in rows).encode("utf-8"))


def _write(path, content):
    """Put `content` at `path` in one step, so a stopped run leaves no half file."""
    path.parent.mkdir(parents=True, exist_ok=True)
    part = path.with_name(path.name + ".part")
    part.write_bytes(content)
    part.replace(path)


# Readers: each takes the texts of its files and yields (key, field, language, value, further facts)


def _named(source, facts):
    return [
        {"key": key, "field": field, "language": language, "value": value, "source": source, **further}
        for key, field, language, value, *rest in facts
        for further in [rest[0] if rest else {}]
        if value is not None and str(value).strip()
    ]


def _rows(*texts):
    """Yield the CSV rows of the texts, the first one of each key only."""
    seen = set()
    for text in texts:
        for row in csv.reader(io.StringIO(text, newline="")):
            key = normalise(row[0])
            if key not in seen:
                seen.add(key)
                yield row


def _table(*texts):
    """Yield the rows of texts with a header row as {column: value}."""
    for text in texts:
        header, _, body = text.partition("\n")
        [columns] = csv.reader([header])
        for row in _rows(body):
            yield dict(zip(columns, row, strict=True))


def _read_tagcomplete(text):
    for tag, field, language, value in _tag_facts(COUNT_SOURCE, _rows(text), set()):
        yield tag, field, language, value
        if field == "danbooru_tag":
            yield tag, "names", "en", tag


def _tag_facts(source, rows, taken):
    """Yield the tag, count and aliases of each row of a tag list, and add its tags and aliases to `taken`."""
    rows = list(rows)
    taken.update(normalise(tag) for tag, *_ in rows)
    for tag, category, count, aliases, *_ in rows:
        if category not in (GENERAL, META):
            continue
        yield tag, "danbooru_tag", None, tag
        yield tag, "usage_count", None, _uses(source, tag, count) if count else None
        for alias in aliases.split(","):
            if normalise(alias) not in taken:
                taken.add(normalise(alias))
                yield tag, "tag_aliases", None, alias


def _uses(source, tag, count):
    try:
        return int(count or 0)
    except ValueError:
        raise SourceError(f"{source} counts {tag!r} as {count!r}, which is no number") from None


def _read_wangjue520(text):
    for row in _table(text):
        if row["分类"] in ("通用", "元标签"):
            yield row["标签"], "names", "zh", row["中文名"]
            for synonym in row["中文同义词"].split("|"):
                yield row["标签"], "synonyms", "zh", synonym
            yield row["标签"], "descriptions", "zh", row["说明"]


def _read_amenorira(*texts):
    for row in _table(*texts):
        yield row["tag"], "names", "zh", row["zh"]
        yield row["tag"], "descriptions", "zh", row["notes"]


def _read_boorutan(text):
    for tag, name in _rows(text):
        yield tag, "names", "ja", name


def _read_tagdb_updater(*texts):
    for tag, _, _, _, name in _rows(*texts):
        yield tag, "names", "ja", name


READERS = {
    "tagcomplete": _read_tagcomplete,
    "wangjue520": _read_wangjue520,
    "amenorira": _read_amenorira,
    "boorutan": _read_boorutan,
    "tagdb-updater": _read_tagdb_updater,
}


def _read_wikidata(mappings, rows):
    items = {row["item"]: row for row in rows}
    for mapping in mappings:
        if "wikidata" not in mapping:
            continue
        row = _mapped(items, mapping, mapping["wikidata"])
        further = {"revision": row["revision"]}
        for language in LANGUAGES:
            yield mapping["key"], "names", language, row["names"].get(language), further
            for synonym in row["synonyms"].get(language, []):
                yield mapping["key"], "synonyms", language, synonym, further


def _read_wikipedia(mappings, rows):
    articles = {(row["language"], row["title"]): row for row in rows}
    for mapping in mappings:
        for article in mapping.get("wikipedia", {}).items():
            row = _mapped(articles, mapping, article)
            for fact in ("article_url", "revision"):
                if not row.get(fact):
                    raise SourceError(f"{row['language']} article {row['title']!r} has no {fact}")
            further = {"article_url": row["article_url"], "revision": row["revision"]}
            yield mapping["key"], "descriptions", row["language"], row["text"], further


def _mapped(rows, mapping, wanted):
    if wanted not in rows:
        raise SourceError(f"{mapping['key']} is mapped to {wanted}, which is not in the extract")
    return rows[wanted]


def _read_stylebook(rows):
    for row in rows:
        yield row["key"], "names", "en", row["name"]


def _read_design_words(rows):
    """Yield whole claims, because each name has its own source."""
    for row in rows:
        names = [("names", language, name) for language, name in row.get("names", {}).items()]
        others = row.get("synonyms", {}).items()
        names += [("synonyms", language, name) for language, listed in others for name in listed]
        if bool(names) == bool(row.get("left_out")):
            raise SourceError(f"{row['key']} needs either a name or the reason why it is left out")
        names += [("descriptions", language, text) for language, text in row.get("descriptions", {}).items()]
        for field, language, name in names:
            source, url = name["source"], name.get("url")
            if source == PAGE_SOURCE and not url:
                raise SourceError(f"{row['key']}: the name {name['value']!r} has no address of its page")
            further = {"article_url": url} if url else {}
            if source == OWN_SOURCE:
                further["origin"] = "ai"
            if (field, language) == ("descriptions", "zh"):
                further["traditional"] = True
            yield from _named(source, [(row["key"], field, language, name["value"], further)])


def _mapped_tags(mappings, lists):
    """Return the claims of the mapped tags, each under the key of its word. `lists` are {source: its texts}."""
    keys = {}
    for row in mappings:
        if "danbooru_tag" in row:
            keys.setdefault(normalise(row["danbooru_tag"]), []).append(row["key"])
    claims, found, taken = [], set(), set()
    for source, texts in lists.items():
        facts = [fact for fact in _tag_facts(source, _rows(*texts), taken) if normalise(fact[0]) in keys.keys() - found]
        found |= {normalise(tag) for tag, *_ in facts}
        # A Danbooru tag has no spaces; the second list writes them for its underscores.
        claims += _named(source, (
            (key, field, language, value.replace(" ", "_") if isinstance(value, str) else value)
            for tag, field, language, value in facts for key in keys[normalise(tag)]
        ))
    if lists.keys() == set(TAG_LISTS):
        for row in mappings:
            if "danbooru_tag" in row and normalise(row["danbooru_tag"]) not in found:
                raise SourceError(f"{row['key']} is mapped to the anime tag {row['danbooru_tag']!r}, which is in no tag list")
    return claims


def _highest_general_counts(texts):
    """Return {normalised general tag: (its highest count, the tag, the list that gives it)}."""
    highest = {}
    for source, tag, category, count in _counted_tags(texts):
        key, uses = normalise(tag), _uses(source, tag, count)
        if category == GENERAL and (key not in highest or uses > highest[key][0]):
            highest[key] = uses, tag.replace(" ", "_"), source
    return highest


def _with_highest_counts(claims, texts, mappings, inputs):
    """Return the claims with the tag, count and English name of each tag that the highest count admits.

    An alias of a tag that is admitted or keeps its facts stays an alias, and so does one that a correction added.
    A tag that selection.jsonl rejects or holds for review has no entry to keep an alias, so it hides none.
    """
    chosen = {normalise(row["key"]) for row in read_rows(Path(inputs, "style-terms.jsonl"), optional=True)}
    kept = {normalise(row[name]) for row in mappings if "danbooru_tag" in row for name in ("key", "danbooru_tag")}
    gained = {
        normalise(row["danbooru_tag"]): row["key"] for row in mappings
        if "danbooru_tag" in row and normalise(row["danbooru_tag"]) in map(normalise, row.get("same_tags", []))
    }
    for source, tag, category, count in _counted_tags({COUNT_SOURCE: texts.get(COUNT_SOURCE, [])}):
        key, uses = normalise(tag), _uses(source, tag, count)
        if key in chosen or category == META or category == GENERAL and uses >= THRESHOLD:
            kept.add(key)
    highest = _highest_general_counts(texts)
    common = {key: facts for key, facts in highest.items() if facts[0] >= THRESHOLD and key not in kept}
    corrections = read_rows(Path(inputs, "corrections.jsonl"), optional=True)
    aliases = {normalise(row["add"]) for row in corrections if row["field"] == "tag_aliases" and "add" in row}
    selection = read_rows(Path(inputs, "selection.jsonl"), optional=True)
    owners = (kept | common.keys()) - {
        normalise(row["key"]) for row in selection if row["status"] in ("rejected", "review")
    }
    aliases |= {
        normalise(claim["value"]) for claim in claims
        if claim["field"] == "tag_aliases" and normalise(claim["key"]) in owners
    }
    admitted = {key: facts for key, facts in common.items() if key not in aliases}
    best = {key: highest[key] for key in gained if key in highest}
    claims = [
        claim for claim in claims
        if claim["field"] not in ("danbooru_tag", "usage_count")
        or normalise(claim["key"]) not in admitted.keys() | {normalise(gained[tag]) for tag in best}
    ]
    for of, (uses, tag, source) in best.items():
        claims += _named(source, [(gained[of], "danbooru_tag", None, tag), (gained[of], "usage_count", None, uses)])
    for uses, tag, source in admitted.values():
        facts = [("danbooru_tag", None, tag), ("usage_count", None, uses), ("names", "en", tag)]
        claims += _named(source, [(tag, *fact) for fact in facts])
    return claims


def _with_same_tags(claims, texts, mappings):
    """Return the claims with those of each tag in "same_tags" under the key of its row, marked as "joined"."""
    owners = {}
    for row in mappings:
        for tag in row.get("same_tags", []):
            if normalise(tag) in owners:
                raise SourceError(f"{row['key']}: the same tag {tag!r} is given twice")
            owners[normalise(tag)] = row["key"], tag
    if not owners:
        return claims
    kept = [claim for claim in claims if normalise(claim["key"]) not in owners]
    joined = [
        claim for claim in claims
        # Every list that has the tag names it in English below, not only the one that did so far.
        if normalise(claim["key"]) in owners
        and claim["field"] not in ("danbooru_tag", "usage_count") and claim["language"] != "en"
    ]
    found = set()
    for source, tag, category, _ in _counted_tags(texts):
        if normalise(tag) in owners and category in (GENERAL, META):
            found.add(normalise(tag))
            tag = tag.replace(" ", "_")
            joined += _named(source, [(tag, "tag_aliases", None, tag), (tag, "names", "en", tag)])
    if texts.keys() >= set(COUNTING_LISTS):
        for form, (key, tag) in owners.items():
            if form not in found:
                raise SourceError(f"{key} has the same tag {tag!r}, which is in no tag list")
    return kept + [{**claim, "key": owners[normalise(claim["key"])][0], "joined": True} for claim in joined]


def _counted_tags(texts):
    """Yield (source, tag, category, count) from each list that counts tags; the first list wins a tie."""
    for source in TAG_LISTS:
        for tag, category, count, *_ in _rows(*texts.get(source, [])):
            yield source, tag, category, count
    for row in _table(*texts.get("amenorira", [])):
        yield "amenorira", row["tag"], row["category"], row["count"]
    for row in _table(*texts.get("wangjue520", [])):
        yield "wangjue520", row["标签"], GENERAL if row["分类"] == "通用" else row["分类"], row["图数"]


EXTRACT_READERS = {"wikidata": _read_wikidata, "wikipedia": _read_wikipedia}


# Danbooru wiki markup

_LINK = r"\[\[[^\]\n]*\]\]"
# A heading starts the examples, related tags and references.
_FIRST_HEADING = re.compile(r"^\s*h[1-6](?:#[\w-]+)?\..*", re.MULTILINE | re.DOTALL | re.IGNORECASE)
_TABLE = re.compile(r"\[table\].*?(?:\[/table\]|\Z)", re.DOTALL | re.IGNORECASE)
_ONLY_LINKS = re.compile(
    rf"^[*\s]*(?:see also|related tags?)?[:\s]*(?:(?:{_LINK}\w*|!\w+ #\d+)(?:[\s,/.;&]|\b(?:and|or)\b)*)+$\n?",
    re.MULTILINE | re.IGNORECASE,
)
_REPLACEMENTS = [
    (re.compile(r"\[\[(?:[^\]|\n]*\|)?([^\]|\n]+)\]\]"), lambda match: match[1].replace("_", " ")),
    (re.compile(r"\[\[([^\]|\n]+)\|\]\]"), lambda match: match[1].replace("_", " ")),
    (re.compile(r"\{\{([^}\n]*)\}\}"), r"\1"),
    (re.compile(r'"([^"\n]+)":(?:\[[^\]\n]*\]|(?:https?://|/|#)\S*[^\s.,;:!?)])'), r"\1"),
    (re.compile(r"!\w+ #\d+"), ""),
    (re.compile(r"\[/?(?:i|b|u|s|tn|br|quote|spoilers?|expand|nodtext|code)(?:=[^\]\n]*)?\]", re.IGNORECASE), ""),
    (re.compile(r"</?[a-z]+>", re.IGNORECASE), ""),
    (re.compile(r"[ \t]+$", re.MULTILINE), ""),
    (re.compile(r"\n{3,}"), "\n\n"),
]


def _plain_text(body):
    """Return the explanation at the start of a wiki page, without markup or lists of tags."""
    text = _FIRST_HEADING.sub("", body.replace("\r\n", "\n"))
    text = _ONLY_LINKS.sub("", _TABLE.sub("", text))
    for pattern, replacement in _REPLACEMENTS:
        text = pattern.sub(replacement, text)
    return text.strip()


# A sentence with the space after it. A small letter after the point, as in "e.g. this", continues it.
_SENTENCE = re.compile(r""".+?(?:[.!?]["')\]]*\s+(?=[^a-z\s])|$)""")


def _without_sentences(text, is_excluded):
    lines = [
        "".join(sentence for sentence in _SENTENCE.findall(line) if not is_excluded(sentence)).rstrip()
        for line in text.split("\n")
    ]
    return re.sub(r"\n{3,}", "\n\n", "\n".join(lines)).strip()


# Wikidata and Wikipedia


def _batches(names):
    names = sorted(set(names))
    return [names[start : start + BATCH] for start in range(0, len(names), BATCH)]


def _ask(host, parameters, download, pause):
    """Return the answer of the API at `host`, waiting longer each time it refuses.

    One request at a time, as https://www.mediawiki.org/wiki/API:Etiquette asks.
    """
    url = f"https://{host}/w/api.php?" + urlencode({**parameters, "format": "json", "formatversion": 2})
    for wait in WAITS:
        try:
            answer = json.loads(download(url))
        except HTTPError as error:
            if error.code != 429:
                raise SourceError(f"{host}: {error}") from error
            asked = error.headers.get("Retry-After", "")
            pause(max(wait, int(asked) if asked.isdigit() else 0))
            continue
        except (OSError, HTTPException) as error:
            raise SourceError(f"{host}: {error}") from error
        if "error" in answer:
            raise SourceError(f"{host}: {answer['error'].get('info')}")
        pause(PAUSE)
        return answer
    raise SourceError(f"{host}: still refuses requests; try again later")


def _wikidata_row(entity):
    names, synonyms = {}, {}
    for language, codes in LABEL_CODES.items():
        found = [entity["labels"][code]["value"] for code in codes if code in entity["labels"]]
        found += [alias["value"] for code in codes for alias in entity["aliases"].get(code, [])]
        if found:
            names[language], *others = dict.fromkeys(found)
            if others:
                synonyms[language] = others
    return {"item": entity["id"], "revision": entity["lastrevid"], "names": names, "synonyms": synonyms}
