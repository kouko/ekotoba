"""Build the dataset folder from claims and stored decisions.

The result depends only on the arguments: the build uses no network, clock or
environment, and the order of claims, rows and lists never changes the output.
`ekotoba.dataset` defines the output format.

A claim is one fact read from a source, a dict of
    key           the anime tag, or an authored key for a term without one
    field         "names", "synonyms" or "descriptions", each with a language;
                  "danbooru_tag", "tag_aliases" or "usage_count"
    language      "zh", "ja" or "en", and for names and synonyms any of NAME_LANGUAGES; absent or null for the last three fields
    value         the source's own text, or an integer for "usage_count"
    source        source id
    article_url, revision   optional
    origin        optional: "ai" for a name in our own words; otherwise "source"
    joined        optional: true for a fact of another tag that joined the entry.
                  It ranks after every claim without it, whatever the source
Apart from joined claims, a source makes at most one claim per key for each field
other than "synonyms" and "tag_aliases". Claims for a key that is not selected are
ignored once their field and source are checked.

The inputs folder holds these files. Keys and tags are compared after
`normalise`, so "wet_clothes" and "wet clothes" are the same.

sources.json      {"sources": {source id: source}, "priority": {field: [source id]}}
                  and optionally "removed": [source id] and "books": {ISBN-13:
                  language}, the printed books that a record may cite. Removing
                  the source of a book takes its names, and leaves it here for
                  the records that cite it
    source        a source of the output format, and optionally
                  "separate_descriptions": true to keep its descriptions in
                  descriptions-<source id>.jsonl
    priority      first source wins; fields are "names.zh", "descriptions.zh",
                  "danbooru_tag" and so on. "names.*" also ranks synonyms. A claim
                  whose source is not listed for its field fails the build
categories.json   {"domains": [domain]} of the output format, without "file". Each
                  subcategory of a category "style" names its "group"
selection.jsonl   the rows that `pipeline.selection` describes. A "merged_into" must
                  name an entry of the dataset, and only a retired row may have one
decisions.jsonl   {"key", "domain", "category", "subcategory",
                  "secondary_categories": [id], "source", "origin",
                  "derived_from": [source id]} and "exception_reason", required
                  for more than two secondary categories. "source" and "origin"
                  describe the category values
selection.jsonl   {"id", "key", "status": "selected" | "rejected" | "review" |
                  "retired", "reason", "core"}; also the id register. "id" is
                  null for a candidate that never had one
exclusions.jsonl  {"tag", "reason"}; each excluded alias has its own row
held.jsonl        {"tag"}: awaiting exclusion review
dropped-claims.jsonl  optional: {"key", "field", "language", "source", "hash",
                  "reason": "wrong"}, one claim to ignore. "field" is
                  "names", "synonyms", "descriptions" or "tag_aliases", and
                  "hash" the SHA-256 of the claim's value in UTF-8, in hex. The
                  text itself is never stored. "wrong" means that the text is
                  another thing: a wrong object, a wrong sense or Chinese in a
                  Japanese field
chinese-conversions.jsonl  optional: {"source", "traditional"}: a phrase that the
                  converter turns into wrong characters, or that the source
                  misspells, and the right Traditional of the same length. With
                  "whole": true it counts only as the whole text, for a character
                  such as "面" that means something else inside longer texts
corrections.jsonl {"id", "field", "language", "by": "ai" | "user"} and one change:
    "value"       the new value of the field, or null to empty it. A list field
                  accepts only null, which drops everything the sources gave
    "add", "remove"   one item of a list field
confirmations.jsonl {"id", "field", "language", "hash", "confirmed_by": "ai" | "user"}
colour-tables.json   optional: the regions and periods that the records of colours may
                  name, as `pipeline.colour_records` describes them
records/          optional, with stylebook.jsonl: the records of styles, terms and
                  creators. `pipeline.records` describes the files, and
                  `pipeline.type_records` types.jsonl, the types of the domain
                  "stock-characters". An entry of another domain that is a type
                  has its origin, a subcategory of that domain, as a secondary
                  category
mappings.jsonl    optional, as `pipeline.sources` describes it. The key of a row
                  with "danbooru_tag" or "same_tags" must be selected or retired,
                  and no tag of "same_tags" may be a selected key
references.jsonl  {"domain", "id"}: `domain` also shows the entry `id`, whose home
                  is another domain

Chinese becomes Traditional by OpenCC, except in a claim with "traditional": true,
whose text is Traditional already and stays as it is, and where a phrase of
chinese-conversions.jsonl occurs in the source text. Where phrases overlap, the
one that begins first counts, and of those the longest. So a longer phrase can
protect a word, as "粉发光" does from the rule for "粉发".

A name or synonym is shown without the form of a tag: in English, underscores
become spaces, except in an emoticon such as "^_^", and in each language a
qualifier at the end that only names the kind of the tag is left out, such as
"_(medium)" or "（媒介）". "original" then holds the Chinese without it. Anime
tags and aliases keep their exact form.

A selected key that is excluded or held, or whose anime tag is, fails the build.

Corrections and confirmations name any field of an entry except "id", "domain"
and "search_forms"; "language" is null for a field without languages. The list
fields are "synonyms", "tag_aliases" and "secondary_categories".

A dropped claim is ignored before the priorities apply: the next source fills
the field, and a dropped name does not become a synonym. The same text from
another source, or in another field, is another claim. Once a source changes the
text, the row matches nothing, the new text counts like any other, and
`Build.unmatched_drops` names the row. Rows for a removed source are not named.

A corrected value is stored as written, so Chinese is given in Traditional. It
gets the source "ekotoba", which sources.json must then hold. One made by the
user has the origin "manual" and counts as confirmed by the user. One made by
the AI has the origin "ai" and needs a confirmation like any other value. The
build fails if a correction does not say who made it, if the AI and the user
both correct the same value or item, or if the AI adds to a list that the user
emptied. Items to add or remove are compared after `normalise`; removing an item
the sources no longer give has no effect. An excluded or held tag cannot be
brought in by a correction: that fails the build. A correction holds its text,
so a dropped text is dropped, never removed by a correction.

A confirmation holds the `value_hash` of what was checked. In a list field each
item is confirmed by its own row, so a new item does not affect the others. A
usage count is confirmed like any other value, and so again after a source
update changed it; search forms are derived and need no confirmation. A name or
synonym that records/synonym-evidence.jsonl calls supported is confirmed by the AI
in any entry. Otherwise the AI confirms core entries only: those with the core flag, those in the main category
"style" of "visual-basics", and those whose record must be verified: the common
styles, the checked terms and the creators that common styles name. An entry of
that main category whose id is above LAST_ID_BEFORE_RECORDS, and so came with the
style records, is core only as a common style or as a technique that one names,
whatever its core flag. Every link of a common style must be verified, so in a
published dataset each such technique is a verified one. A name, synonym or anime
tag that the same file calls unsettled stays unconfirmed, whatever the AI
confirmed, and does not hold back the dataset. Neither does an origin of a type among
the secondary categories, which may stay unconfirmed.

To remove a source, move its id from "sources" and "priority" to "removed" and
pass the claims of every source, those of the removed one included. Its claims
then only tell which entries it named: such an entry left without a name is
retired, while any other entry without a name fails the build. Once the ids in
`Build.newly_retired` are stored as retired in selection.jsonl, the claims of the
removed source are no longer needed. `pipeline.sources.read_claims` leaves them
out, so `remove-source` reads them before it marks the source. A category decision made from a removed
source gives no value, so its entry needs a new decision or corrections. The
"derived_from" of a remaining source keeps naming the removed one.

To remove a domain, take it out of categories.json and retire its entries; the
build fails while references.jsonl still refers to one of them.
"""

import hashlib
import json
import re
import tempfile
from dataclasses import dataclass
from operator import itemgetter
from pathlib import Path

from opencc import OpenCC

import ekotoba.dataset as lexicon
from ekotoba.dataset import LANGUAGES, READING_LANGUAGES, TYPE_DOMAIN, load, normalise
from pipeline.colour_records import read_tables
from pipeline.files import read_rows
from pipeline.records import FAMILIES, BuildError, read_records
from pipeline.type_records import read_types

STATUSES = ("selected", "rejected", "review", "retired")
TEXT_FIELDS = ("names", "synonyms", "descriptions")
TAG_FIELDS = ("danbooru_tag", "tag_aliases", "usage_count")
CATEGORY_FIELDS = ("category", "subcategory", "secondary_categories")
LIST_FIELDS = ("synonyms", "tag_aliases", "secondary_categories")
CHANGES = ("value", "add", "remove")
DROP_FIELDS = ("key", "field", "language", "source", "hash", "reason")
DROP_REASONS = ("wrong",)
CORRECTION_SOURCE = "ekotoba"
STYLE_CATEGORY = ("visual-basics", "style")
# The highest id given before styles got records. Ids only ever grow and stay with
# their word, so this tells the older entries, which the AI confirmed all, from
# the hundreds of unverified styles that came later.
LAST_ID_BEFORE_RECORDS = "ek-007517"
SCHEMA_VERSION = 3
RECORD_FILES = {kind: f"records-{kind}.jsonl" for kind in ("styles", "terms", "creators", "types")}

# Script and character variants only; the "p" configurations also replace words.
# Configurations: https://github.com/BYVoid/OpenCC
_to_traditional = OpenCC("s2tw").convert
_to_simplified = OpenCC("tw2s").convert

# Qualifiers that say of what kind a tag is, not which of several meanings it has.
# The sources translated them by machine: "中" is "medium" in Japanese names.
_KIND_QUALIFIER = re.compile(
    r"(?<=[^\s_])[\s_]*[(（](?:medium|style|theme|texture|art[_ ]movement"
    r"|媒介|[风風]格|画风|畫風|主[题題]|[纹紋]理|画材|畫材|[软軟]件|[视視][觉覺][艺藝][术術]|[摄攝]影"
    r"|中|スタイル|美術)[)）]$",
    re.IGNORECASE,
)


@dataclass(frozen=True)
class Build:
    entries: list  # merged entries by id, all descriptions included
    core: set  # ids that the AI may confirm: the core, and the entries whose lost category may belong to it
    unconfirmed_core: list  # {"id", "field", "language"}; when not empty, `out` was not replaced
    records: dict  # "styles", "terms" and "creators" -> records by id, of the entries that have a category
    unverified_required: list  # {"id", "field", "language"} in records; when not empty, `out` was not replaced
    uncategorised: list  # ids that lost their category; when not empty, `out` was not replaced
    newly_retired: list  # ids that lost their last name, retired in `out` only
    orphaned_corrections: list  # rows of corrections.jsonl whose entry does not exist
    unmatched_drops: list  # rows of dropped-claims.jsonl that match no claim
    left_off_quotes: list  # rows of records/source-quotes.jsonl whose page the record does not cite
    left_off_paraphrases: list  # as in pipeline.records.Records


def value_hash(value):
    """The hash that a confirmation of `value` holds.

    It covers the displayed value and, for converted Chinese, the original, which
    is displayed too: the SHA-256 of the UTF-8 JSON text [value, original or null].
    """
    content = json.dumps([value["value"], value.get("original")], ensure_ascii=False)
    return hashlib.sha256(content.encode("utf-8")).hexdigest()


def claim_id(claim):
    """What a dropped claim is recognised by: key, field, language, source and the hash of its value."""
    digest = hashlib.sha256(str(claim["value"]).encode("utf-8")).hexdigest()
    return dropped_id({**claim, "hash": digest})


def dropped_id(row):
    """The `claim_id` of the claim that a row of dropped-claims.jsonl names."""
    return normalise(row["key"]), row["field"], row.get("language"), row["source"], row["hash"]


def build(inputs, claims, out):
    """Write the dataset folder `out` and return a Build.

    `out` stays as it was when the inputs are invalid, which raises, and when a
    core entry has an unconfirmed field, a required record value is missing or
    unverified, or an entry lost its category, which the Build reports for review.
    """
    inputs = Path(inputs)
    register = _read_json(inputs / "sources.json")
    sources = register["sources"]
    removed = _removed_sources(register)
    claims = list(claims)
    formerly_named = {normalise(row["key"]) for row in claims if row["source"] in removed and row["field"] == "names"}
    claims = [row for row in claims if row["source"] not in removed]
    catalogue = _catalogue(_read_json(inputs / "categories.json"))
    selection = _read_selection(inputs / "selection.jsonl")
    decisions = _read_decisions(inputs / "decisions.jsonl", sources, removed)
    exclusions = read_rows(inputs / "exclusions.jsonl")
    excluded = {normalise(row["tag"]) for row in exclusions}
    held = [row for row in read_rows(inputs / "held.jsonl") if normalise(row["tag"]) not in excluded]
    blocked = excluded | {normalise(row["tag"]) for row in held}
    dropped = _read_dropped_claims(inputs / "dropped-claims.jsonl", sources, removed)
    corrections = _read_corrections(inputs / "corrections.jsonl")
    confirmations = _read_confirmations(inputs / "confirmations.jsonl")
    convert = _converter(inputs / "chinese-conversions.jsonl")

    selected = {normalise(row["key"]): row["id"] for row in selection if row["status"] == "selected"}
    successors = {row["id"]: row["merged_into"] for row in selection if row.get("merged_into")}
    for key in selected:
        _check(key not in blocked, f"{key!r} is selected, but excluded or held")
    _check_tag_mappings(inputs / "mappings.jsonl", selection)
    claims_by_key, matched = _group_claims(claims, register, selected, blocked, dropped)
    entries, newly_retired = [], []
    for key, entry_id in sorted(selected.items(), key=lambda item: item[1]):
        entry = _entry(
            entry_id, key, decisions.get(key), claims_by_key[key], corrections.get(entry_id, {}), blocked, convert
        )
        if any(entry["names"].values()):
            entries.append(entry)
        else:
            _check(key in formerly_named, f"{key} has no name")
            newly_retired.append(entry_id)
    _check_tags_unique(entries)
    _check_successors(successors, {entry["id"] for entry in entries})
    references = _read_references(inputs / "references.jsonl", entries, catalogue)
    categorised = [entry for entry in entries if entry["category"] and entry["subcategory"]]
    uncategorised = [entry["id"] for entry in entries if not (entry["category"] and entry["subcategory"])]
    flagged = {row["id"] for row in selection if row.get("core")}
    records = read_records(inputs, categorised, removed)
    types = read_types(inputs, entries, removed)
    in_style = {
        entry["id"] for entry in categorised if (entry["domain"], entry["category"]["value"]) == STYLE_CATEGORY
    }
    new_styles = {entry_id for entry_id in in_style if entry_id > LAST_ID_BEFORE_RECORDS}
    core = (flagged | in_style) - (new_styles - records.techniques) | records.required
    core &= {entry["id"] for entry in entries}
    # Without a category an entry may still belong to the core.
    confirmable = core.union(uncategorised)
    _confirm(entries, confirmations, confirmable, records.verdicts)

    files = {
        "excluded.jsonl": _lines({"tag": row["tag"], "reason": row["reason"]} for row in _by_tag(exclusions)),
        "held.jsonl": _lines({"tag": row["tag"]} for row in _by_tag(held)),
        "retired.jsonl": _lines(
            {"id": entry_id, "merged_into": successors.get(entry_id)}
            for entry_id in sorted([row["id"] for row in selection if row["status"] == "retired"] + newly_retired)
        ),
        "sources.json": _document({
            source_id: {name: value for name, value in source.items() if name != "separate_descriptions"}
            for source_id, source in sources.items()
        }),
    }
    separate = {source_id for source_id, source in sources.items() if source.get("separate_descriptions")}
    stored_entries, description_files = _split_descriptions(categorised, separate)
    files.update(description_files)
    files.update(_category_files(stored_entries, catalogue))
    files.update(_reference_files(references, categorised, catalogue))
    by_kind = {**records.by_kind, "types": types}
    files.update((path, _lines(by_kind[kind])) for kind, path in RECORD_FILES.items())
    files["catalogue.json"] = _document({
        **catalogue,
        "description_files": sorted(description_files),
        "record_files": RECORD_FILES,
        "families": FAMILIES,
        **read_tables(inputs),
    })

    unconfirmed = _unconfirmed(entries, core, records.verdicts, _origins(catalogue))
    _replace(Path(out), files, only_check=bool(unconfirmed or records.unverified or uncategorised))
    existing = {entry["id"] for entry in entries}
    orphans = [
        row
        for entry_id, changes in sorted(corrections.items())
        if entry_id not in existing
        for rows in changes.values()
        for row in rows
    ]
    unmatched = [row for name, row in dropped.items() if name not in matched and row["source"] not in removed]
    return Build(
        entries, confirmable, unconfirmed, records.by_kind, records.unverified, uncategorised, newly_retired, orphans,
        unmatched, records.left_off_quotes, records.left_off_paraphrases,
    )


# Reading the inputs


def _read_json(path):
    return json.loads(path.read_text(encoding="utf-8"))


def _check(condition, reason):
    if not condition:
        raise BuildError(reason)


def _check_unique(names, what):
    seen = set()
    for name in names:
        _check(name not in seen, f"{what} {name!r} occurs twice")
        seen.add(name)


def _removed_sources(register):
    removed = set(register.get("removed", []))
    remaining = set(register["sources"]).union(*register["priority"].values())
    kept = ", ".join(sorted(removed & remaining))
    _check(not kept, f"removed, but still among the sources or priorities: {kept}")
    return removed


def _read_references(path, entries, catalogue):
    """Return the rows, checked against the entries and domains that exist."""
    rows = read_rows(path)
    _check_unique(((row["domain"], row["id"]) for row in rows), "reference")
    domains = {domain["id"] for domain in catalogue["domains"]}
    homes = {entry["id"]: entry["domain"] for entry in entries if entry["domain"] in domains}
    wrong = [
        f"{row['domain']} refers to {row['id']}"
        for row in sorted(rows, key=itemgetter("domain", "id"))
        if row["domain"] not in domains or homes.get(row["id"], row["domain"]) == row["domain"]
    ]
    _check(not wrong, f"a reference needs two existing domains and an entry at home in the other: {'; '.join(wrong)}")
    return rows


def _read_selection(path):
    rows = read_rows(path)
    for row in rows:
        _check(row["status"] in STATUSES, f"{row['key']} has the unknown status {row['status']!r}")
        _check(row["id"] or row["status"] in ("rejected", "review"), f"{row['key']} has no id")
    _check_unique((row["id"] for row in rows if row["id"]), "id")
    # A key may return with a new id after its old id was retired.
    _check_unique((normalise(row["key"]) for row in rows if row["status"] != "retired"), "selection key")
    return rows


def _check_tag_mappings(path, selection):
    known = {normalise(row["key"]) for row in selection if row["status"] in ("selected", "retired")}
    selected = {normalise(row["key"]) for row in selection if row["status"] == "selected"}
    for row in read_rows(path, optional=True):
        same_tags = row.get("same_tags", [])
        for tag in filter(None, [row.get("danbooru_tag"), *same_tags]):
            what = f"{row['key']} is mapped to the anime tag {tag!r}"
            _check(normalise(row["key"]) in known, f"{what}, but there is no such word")
        for tag in same_tags:
            _check(normalise(tag) not in selected, f"{row['key']} has the same tag {tag!r}, which is an entry of its own")


def _check_successors(successors, existing):
    for entry_id, successor in sorted(successors.items()):
        _check(entry_id not in existing, f"{entry_id} is merged into {successor}, but not retired")
        _check(successor in existing, f"{entry_id} is merged into {successor}, which is retired or missing")


def _read_decisions(path, sources, removed):
    """Return {key: row}, each with "withdrawn": whether it rests on a removed source."""
    rows = read_rows(path)
    _check_unique((normalise(row["key"]) for row in rows), "decision key")
    for row in rows:
        origins = {row.get("source"), *row.get("derived_from", [])} - {None}
        for source in sorted(origins - removed):
            _check(source in sources, f"{row['key']} has the unknown source {source!r}")
        row["withdrawn"] = bool(origins & removed)
        _check(
            len(row.get("secondary_categories", [])) <= 2 or row.get("exception_reason"),
            f"{row['key']} has more than two secondary categories and no reason",
        )
    return {normalise(row["key"]): row for row in rows}


def text_languages(field):
    """Return the languages that a field may take. The list of name languages is read at each call."""
    if field in ("names", "synonyms"):
        return lexicon.NAME_LANGUAGES
    return READING_LANGUAGES if field == "readings" else LANGUAGES


def _check_slot(row, what):
    """Check the field and language of a correction or confirmation."""
    field, language = row["field"], row.get("language")
    known = (field in TEXT_FIELDS and language in text_languages(field)) or (
        field in TAG_FIELDS + CATEGORY_FIELDS and language is None
    )
    _check(known, f"{what} of {row['id']} has the unknown field {field!r}, language {language!r}")


def _read_dropped_claims(path, sources, removed):
    """Return {claim id: row}, in an order that does not depend on the file's.

    No message repeats a content that could be a text put there by mistake.
    """
    dropped = {}
    rows = read_rows(path, optional=True)
    for row in sorted(rows, key=lambda row: json.dumps(row, sort_keys=True)):
        field, language = row["field"], row.get("language")
        what = f"a dropped claim of {row['key']}"
        _check(row.keys() <= set(DROP_FIELDS), f"{what} may only have {', '.join(DROP_FIELDS)}")
        known = (field in TEXT_FIELDS and language in text_languages(field)) or (field == "tag_aliases" and language is None)
        _check(known, f"{what} has an unknown field or language")
        _check(row["source"] in sources or row["source"] in removed, f"{what} has an unknown source")
        _check(re.fullmatch("[0-9a-f]{64}", str(row["hash"])), f"{what} has no SHA-256 hash")
        _check(row["reason"] in DROP_REASONS, f"{what} needs one of the reasons {', '.join(DROP_REASONS)}")
        _check(dropped_id(row) not in dropped, f"{what} occurs twice: {row['hash']}")
        dropped[dropped_id(row)] = row
    return dropped


def _converter(path):
    """Return the function that makes Chinese Traditional, with the phrases of `path` as exceptions."""
    rows = read_rows(path, optional=True)
    _check_unique((row["source"] for row in rows), "Chinese phrase")
    for row in rows:
        same_length = row["source"] and len(row["source"]) == len(row["traditional"])
        _check(same_length, f"the Traditional of {row['source']!r} must have the same length")
    whole = {row["source"]: row["traditional"] for row in rows if row.get("whole")}
    phrases = {row["source"]: row["traditional"] for row in rows if not row.get("whole")}
    longest_first = sorted(phrases, key=len, reverse=True)
    pattern = re.compile("|".join(map(re.escape, longest_first)) or "(?!)")  # without phrases, nothing matches

    def convert(text):
        if text in whole:
            return whole[text]
        # The whole text is converted first, because OpenCC looks at the context.
        shown = _to_traditional(text)
        matches = list(pattern.finditer(text))
        _check(not matches or len(shown) == len(text), f"OpenCC changed the length of {text!r}")
        for match in matches:
            shown = shown[:match.start()] + phrases[match[0]] + shown[match.end():]
        return shown

    return convert


def _read_corrections(path):
    """Return {id: {(field, language): rows}}, in an order that does not depend on the file's."""
    corrections, changed = {}, []
    for row in sorted(read_rows(path), key=lambda row: json.dumps(row, sort_keys=True)):
        _check_slot(row, "a correction")
        entry_id, field, language = row["id"], row["field"], row.get("language")
        what = f"the correction of {entry_id} {field} {language or ''}".rstrip()
        _check(row.get("by") in ("ai", "user"), f"{what} does not say whether ai or user made it")
        changes = [name for name in CHANGES if name in row]
        _check(len(changes) == 1, f"{what} needs exactly one of {', '.join(CHANGES)}")
        change = changes[0]
        content = row[change]
        if field in LIST_FIELDS:
            _check(change != "value" or content is None, f"{what} must add or remove items, or empty the list")
        else:
            _check(change == "value", f"{what} cannot add or remove items")
            _check(content is not None or field not in CATEGORY_FIELDS, f"{what} cannot empty it")
        kind = int if field == "usage_count" else str
        _check(type(content) is kind or (change == "value" and content is None), f"{what} has a wrong type")
        _check(type(content) is not str or content.strip(), f"{what} is blank")
        changed.append((entry_id, field, language, None if change == "value" else normalise(content)))
        corrections.setdefault(entry_id, {}).setdefault((field, language), []).append(row)
    _check_unique(changed, "correction")
    for entry_id, fields in corrections.items():
        for (field, language), rows in fields.items():
            emptied_by_user = any("value" in row and row["by"] == "user" for row in rows)
            added_by_ai = any("add" in row and row["by"] == "ai" for row in rows)
            what = " ".join(filter(None, [entry_id, field, language]))
            _check(not (emptied_by_user and added_by_ai), f"the AI adds to {what}, which the user emptied")
    return corrections


def _read_confirmations(path):
    rows = read_rows(path)
    for row in rows:
        _check_slot(row, "a confirmation")
        _check(row["confirmed_by"] in ("ai", "user"), f"a confirmation of {row['id']} names neither ai nor user")
        _check(type(row["hash"]) is str, f"a confirmation of {row['id']} has no hash")
    return rows


def _catalogue(categories):
    """Return the output catalogue, without its description files."""
    by_id = itemgetter("id")
    return {
        "domains": [
            {
                **domain,
                "categories": [
                    {
                        **category,
                        "file": f"{domain['id']}-{category['id']}.jsonl",
                        "subcategories": sorted(category["subcategories"], key=by_id),
                    }
                    for category in sorted(domain["categories"], key=by_id)
                ],
            }
            for domain in sorted(categories["domains"], key=by_id)
        ]
    }


# Merging the claims


def _group_claims(claims, register, selected, blocked, dropped):
    """Return {key: {(field, language): claims, best source first}} for the selected keys, without
    the `dropped` claims, and the ids of the dropped claims that occurred.
    """
    grouped, matched = {key: {} for key in selected}, set()
    keys_with_drops = {key for key, *_ in dropped}  # spares hashing every claim
    for claim in claims:
        key, field, language, source = normalise(claim["key"]), claim["field"], claim.get("language"), claim["source"]
        _check(source in register["sources"], f"{key} has a claim from the unknown source {source!r}")
        known = (field in TEXT_FIELDS and language in text_languages(field)) or (field in TAG_FIELDS and language is None)
        _check(known, f"{key} has a claim for the unknown field {field!r}, language {language!r}")
        ranked = "names" if field == "synonyms" else field
        slot = f"{ranked}.{language}" if language else ranked
        priority = register["priority"].get(slot)
        if priority is None and language not in (None, *LANGUAGES):
            priority = [source]  # a name language without a priority of its own ranks every source alike
        _check(source in (priority or []), f"{key}: source {source!r} has no priority for {slot}")
        if field == "tag_aliases" and key in blocked:
            alias = claim["value"]
            _check(normalise(alias) in blocked, f"{alias!r}, an alias of the excluded or held {key!r}, is not listed")
        if key in keys_with_drops and claim_id(claim) in dropped:
            matched.add(claim_id(claim))
            continue
        if key not in grouped:
            continue
        if field == "danbooru_tag":
            tag = claim["value"]
            _check(normalise(tag) not in blocked, f"{key!r} is selected, but its tag {tag!r} is excluded or held")
        if field in ("names", "synonyms", "tag_aliases") and normalise(claim["value"]) in blocked:
            continue
        if field in ("names", "synonyms"):
            claim = {**claim, "value": _without_tag_form(claim["value"], language)}
            if normalise(claim["value"]) in blocked:
                continue
        rank = claim.get("joined", False), priority.index(source)
        grouped[key].setdefault((field, language), []).append((rank, json.dumps(claim, sort_keys=True), claim))

    for key, fields in grouped.items():
        for (field, language), ranked_claims in fields.items():
            ordered = {text: claim for _, text, claim in sorted(ranked_claims, key=lambda item: item[:2])}
            fields[field, language] = list(ordered.values())
            if field not in LIST_FIELDS:
                what = f"{key}: {field} {language or ''}".rstrip()
                own = (claim["source"] for claim in ordered.values() if not claim.get("joined"))
                _check_unique(own, f"{what} from source")
    return grouped, matched


def _without_tag_form(text, language):
    # An emoticon has no two letters or digits in a row.
    if language == "en" and re.search("[^\\W_]{2}", text):
        text = text.replace("_", " ")
    return _KIND_QUALIFIER.sub("", text)


def _entry(entry_id, key, decision, fields, corrections, blocked, convert):
    decision = decision or {}
    for name in ("category", "subcategory", "domain", "source", "origin"):
        _check(decision.get(name), f"{key} has no {name} in its decision")

    def first(field, language=None):
        claims = fields.get((field, language))
        return _value(claims[0], convert, language) if claims else None

    def category(value):
        return {"value": value, "source": decision["source"], "origin": decision["origin"], "confirmed_by": None}

    withdrawn = decision["withdrawn"]
    secondary = [] if withdrawn else sorted(decision.get("secondary_categories", []))

    tags = [normalise(claim["value"]) for claim in fields.get(("danbooru_tag", None), [])]
    _check(len(set(tags)) <= 1, f"{key} has more than one anime tag: {', '.join(tags)}")
    names = {language: first("names", language) for language in lexicon.NAME_LANGUAGES}
    synonyms = {}
    for language in lexicon.NAME_LANGUAGES:
        others = fields.get(("names", language), [])[1:] + fields.get(("synonyms", language), [])
        others.sort(key=lambda claim: claim.get("joined", False))
        synonyms[language] = _distinct([_value(claim, convert, language) for claim in others], names[language])
    danbooru_tag = first("danbooru_tag")
    entry = {
        "id": entry_id,
        "domain": decision["domain"],
        "category": None if withdrawn else category(decision["category"]),
        "subcategory": None if withdrawn else category(decision["subcategory"]),
        "secondary_categories": [category(value) for value in secondary],
        "names": names,
        "synonyms": synonyms,
        "descriptions": {language: first("descriptions", language) for language in LANGUAGES},
        "danbooru_tag": danbooru_tag,
        "tag_aliases": _distinct(
            [_value(claim, convert) for claim in fields.get(("tag_aliases", None), [])], danbooru_tag
        ),
        "usage_count": first("usage_count"),
    }
    _correct(entry, corrections, blocked)
    # Only the languages of the long texts keep a key without content.
    for field in ("names", "synonyms"):
        entry[field] = {language: content for language, content in entry[field].items() if content or language in LANGUAGES}
    chinese = [value for value in [entry["names"]["zh"], *entry["synonyms"]["zh"]] if value]
    entry["search_forms"] = list(dict.fromkeys(form for value in chinese for form in _search_forms(value)))
    return entry


def _correct(entry, corrections, blocked):
    """Apply the corrections of one entry, {(field, language): rows}."""

    def corrected(content, by):
        is_tag_or_name = field in ("names", "synonyms", "danbooru_tag", "tag_aliases")
        _check(
            not is_tag_or_name or normalise(content) not in blocked,
            f"the correction of {entry['id']} brings in {content!r}, which is excluded or held",
        )
        made = {"origin": "manual", "confirmed_by": "user"} if by == "user" else {"origin": "ai", "confirmed_by": None}
        return {"value": content, "source": CORRECTION_SOURCE, **made}

    for (field, language), rows in corrections.items():
        holder, name = (entry[field], language) if language else (entry, field)
        if field not in LIST_FIELDS:
            content = rows[0]["value"]
            holder[name] = None if content is None else corrected(content, rows[0]["by"])
            continue
        emptied = any("value" in row for row in rows)
        # An added item replaces the same item from a source.
        replaced = {normalise(row[change]) for row in rows for change in ("add", "remove") if change in row}
        kept = [value for value in holder[name] if not emptied and normalise(value["value"]) not in replaced]
        holder[name] = kept + [corrected(row["add"], row["by"]) for row in rows if "add" in row]

    # A corrected name or tag may repeat one of the synonyms or aliases.
    for language in lexicon.NAME_LANGUAGES:
        entry["synonyms"][language] = _distinct(entry["synonyms"][language], entry["names"][language])
    entry["tag_aliases"] = _distinct(entry["tag_aliases"], entry["danbooru_tag"])


def _value(claim, convert, language=None):
    """Return the output value of a claim; Chinese text becomes Traditional, unless the claim says it is."""
    text = claim["value"]
    shown = convert(text) if language == "zh" and not claim.get("traditional") else text
    value = {"value": shown, "source": claim["source"], "origin": claim.get("origin", "source"), "confirmed_by": None}
    if shown != text:
        value["original"] = text
    for name in ("article_url", "revision"):
        if claim.get(name) is not None:
            value[name] = claim[name]
    return value


def _distinct(values, taken):
    """Return the values that differ from `taken` and from those before them."""
    seen = {normalise(taken["value"])} if taken else set()
    kept = []
    for value in values:
        form = normalise(value["value"])
        if form not in seen:
            seen.add(form)
            kept.append(value)
    return kept


def _search_forms(value):
    # Simplifying the source text keeps a Simplified original as it was written.
    return value["value"], _to_simplified(value.get("original", value["value"]))


def _check_tags_unique(entries):
    owners = {}
    for entry in entries:
        for value in filter(None, [entry["danbooru_tag"], *entry["tag_aliases"]]):
            owner = owners.setdefault(normalise(value["value"]), entry["id"])
            _check(owner == entry["id"], f"anime tag {value['value']!r} belongs to both {owner} and {entry['id']}")


# Confirmations


def _values(entry):
    """Yield (field, language, values) for every field that can be confirmed."""
    for field in CATEGORY_FIELDS + TEXT_FIELDS + TAG_FIELDS:
        contents = entry[field].items() if field in TEXT_FIELDS else [(None, entry[field])]
        for language, content in contents:
            yield field, language, content if field in LIST_FIELDS else [content] if content else []


def _verdict(entry, field, language, value, verdicts):
    """Return the verdict on a name, synonym or anime tag, or None if there is none."""
    has_verdict = field in ("names", "synonyms", "danbooru_tag")
    return verdicts.get((entry["id"], language, normalise(value["value"]))) if has_verdict else None


def _confirm(entries, confirmations, core, verdicts):
    """Set "confirmed_by" where a confirmation holds the hash of the present value.

    For a name, synonym or anime tag with a verdict, "supported" confirms it in
    the name of the AI, and "unsettled" leaves it to the user.
    """
    outside_core = {entry["id"] for entry in entries} - core
    confirmed_by = {}
    for row in confirmations:
        by_ai = row["confirmed_by"] == "ai"
        _check(not (by_ai and row["id"] in outside_core), f"the AI confirmed {row['id']}, which is not in the core")
        checked = row["id"], row["field"], row.get("language"), row["hash"]
        if not by_ai or checked not in confirmed_by:
            confirmed_by[checked] = row["confirmed_by"]
    for entry in entries:
        for field, language, values in _values(entry):
            for value in values:
                if value["confirmed_by"] is None:
                    by = confirmed_by.get((entry["id"], field, language, value_hash(value)))
                    if by != "user":
                        by = {"supported": "ai", "unsettled": None}.get(
                            _verdict(entry, field, language, value, verdicts), by
                        )
                    value["confirmed_by"] = by


def _origins(catalogue):
    """Return the ids of the cultural origins of types."""
    return {
        subcategory["id"]
        for domain in catalogue["domains"]
        if domain["id"] == TYPE_DOMAIN
        for category in domain["categories"]
        for subcategory in category["subcategories"]
    }


def _unconfirmed(entries, core, verdicts, origins):
    """Return the fields of core entries that need a confirmation; an origin as a secondary category needs none."""
    return [
        {"id": entry["id"], "field": field, "language": language}
        for entry in entries
        if entry["id"] in core
        for field, language, values in _values(entry)
        if not all(
            value["confirmed_by"] or _verdict(entry, field, language, value, verdicts) == "unsettled"
            or (field == "secondary_categories" and value["value"] in origins)
            for value in values
        )
    ]


# Writing the output


def _by_tag(rows):
    return sorted(rows, key=lambda row: (row["tag"], row.get("reason") or ""))


def _lines(rows):
    return "".join(json.dumps(row, ensure_ascii=False) + "\n" for row in rows)


def _document(content):
    return json.dumps(content, ensure_ascii=False, indent=2, sort_keys=True) + "\n"


def _split_descriptions(entries, separate):
    """Return the entries without the descriptions of the `separate` sources, and those as {path: text}."""
    stored, rows = [], {}
    for entry in entries:
        descriptions = dict(entry["descriptions"])
        for language, value in entry["descriptions"].items():
            if value and value["source"] in separate:
                rows.setdefault(value["source"], []).append({"id": entry["id"], "language": language, **value})
                descriptions[language] = None
        stored.append({**entry, "descriptions": descriptions})
    return stored, {f"descriptions-{source}.jsonl": _lines(source_rows) for source, source_rows in rows.items()}


def _category_files(entries, catalogue):
    rows = {
        (domain["id"], category["id"]): (category["file"], [])
        for domain in catalogue["domains"]
        for category in domain["categories"]
    }
    for entry in entries:
        place = entry["domain"], entry["category"]["value"]
        _check(place in rows, f"{entry['id']} has the unknown category {'/'.join(place)}")
        rows[place][1].append(entry)
    return {path: _lines(category_entries) for path, category_entries in rows.values()}


def _reference_files(references, entries, catalogue):
    homes = {entry["id"]: entry["domain"] for entry in entries}
    return {
        f"{domain['id']}-references.jsonl": _lines(
            {"domain": homes[entry_id], "id": entry_id}
            for entry_id in sorted(row["id"] for row in references if row["domain"] == domain["id"])
            if entry_id in homes
        )
        for domain in catalogue["domains"]
    }


def _replace(out, files, only_check):
    """Write and check `files` in a temporary folder, then put it in place of `out` unless `only_check`."""
    out.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory(prefix=f".{out.name}-", dir=out.parent) as temporary:
        new, old = Path(temporary, "new"), Path(temporary, "old")
        new.mkdir()
        checksums = {}
        for path, text in files.items():
            content = text.encode("utf-8")
            checksums[path] = hashlib.sha256(content).hexdigest()
            (new / path).write_bytes(content)
        (new / "manifest.json").write_bytes(_document({"schema_version": SCHEMA_VERSION, "files": checksums}).encode("utf-8"))
        load(new)
        if only_check:
            return
        # Two renames, so a process killed between them leaves the old dataset in
        # the temporary folder; a swap in one step needs a call Python lacks.
        if out.exists():
            out.rename(old)
        try:
            new.rename(out)
        except BaseException:
            if old.exists():
                old.rename(out)
            raise
