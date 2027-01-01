"""Read the stored research, checks and decisions about styles, terms and creators into records.

`read_records` does all of it; `pipeline.build` writes the result into the
dataset, whose record format is in `ekotoba.dataset`. Nothing here reads a page
or calls a model: what a person or an agent found is stored in the files below.

All files are JSON Lines in inputs/records/ and optional. A row has exactly the
fields shown, null where nothing applies. Rows name an entry by its "id" of
selection.jsonl; an id that was never given fails the build, and a row whose
entry is not selected any more is ignored. The order of rows never matters.

research.jsonl    one researched value per row:
    "id"
    "field", "language", "value"   what the value is, see below
    "derived_from"        [source id] of sources.json that the value rests on;
                          [] when it rests on the pages in "references" alone
    "origin_language"     language of the subject's place of origin, or the
                          native language of a creator, such as "ja"
    "references"          [{"title", "url", "language", "retrieved"}], the pages
                          read; "retrieved" is a date like "2026-12-24". A page of a
                          printed book has the url
                          "urn:isbn:<ISBN-13, digits only>#page=<printed page>" and
                          the title of the book. "books" of sources.json must
                          hold the ISBN and the language. So may every "url" below
    "origin_language_note"  why no page in the origin language was usable, else null.
                          It cannot stand beside a page in that language
    "credit_note"         only with the field "created", and optional: a text in Chinese
                          on who shares, limits or disputes the credit

    field         language               value
    "visual_traits"
                  "zh", "ja" or "en"     text: what is visible
    "historical_background"
                  "zh", "ja" or "en"     text: why it looks that way. Needs a row
                                         for each language
    "original_name"
                  the original one       the name in the language of the place of
                                         origin: a code such as "ko", never Chinese,
                                         Japanese or English, and the same language
                                         as "origin_language". One row for an entry
    "conditions"  "zh", "ja" or "en"     list of texts; [] when there are none.
                                         Needs a row for each language
    "families"    null                   list of ids of FAMILIES, one at least
    "techniques"  null                   id of one entry in the group "technique" that the
                                         style habitually uses; a row for each technique
    "creators"    null                   id of one creator entry; a row for each creator
    "role"        null                   one id of `ekotoba.dataset.ROLES`, only for a creator;
                                         a row for each role
    "created"     null                   id of one technique or named piece that the creator
                                         originated or designed; a row for each
    "regional_form_of"
                  null                   id of one generic word that the entry is the version
                                         of one region of; a row for each generic word

    Only for an entry that is neither a style nor a creator, in the form that
    `ekotoba.dataset` gives under the same names, which also says which entry may
    have them. A row for each region, period, reading and account:
    "cultural_meaning", "name_origin"
                  "zh", "ja" or "en"     text. Needs a row for each language
    "regions"     null                   id of one region of colour-tables.json
    "periods"     null                   {"name", "from", "to", "region", "kind", "years_from"}
    "readings"    "zh", "ja" or "ko"     text: one romanised reading of the name in that
                                         language
    "reference_colour"
                  null                   text like "#B7282E", with capital letters
    "colour_sets"
                  null                   [{"colour", "wording", "role"}]: one account of all
                                         the colours in a combination, in order

checks.jsonl      the checker's result for one value of research.jsonl:
    "id", "field", "language"   as in the row that was checked
    "hash"                `research_hash` of that row
    "result"              "supported" when the pages support every statement of the
                          value; "unsupported" or "unreadable" when any fails
    "independent"         [url] of the references that could be read, support the
                          value, and neither copy nor translate one another
    "reason"              which statement failed and why; null when supported

reliable-sites.jsonl    the closed list of the sites that alone can verify a text of a colour name:
    "site"                a host without "www.", such as "encykorea.aks.ac.kr", or a host
                          and the beginning of a path, when only that part of it is
                          reliable. "wikipedia.org" stands for all its editions
    "kind"                one of SITE_KINDS
    "reason"              who runs it and why that makes it reliable
    "about"               the address of the page that shows who runs it

stylebook-decisions.jsonl   one row for each item of inputs/stylebook.jsonl, either
    {"key", "omitted"}    left out, for the reason in "omitted", or
    {"key", "id", "families", "conditions", "derived_from"} and optionally "techniques"
                          what the AI judged; "conditions" is {"zh": [text],
                          "ja": [text], "en": [text]}, or null when not assessed.
                          "techniques" is the list of the ids of all techniques
                          that the text names, [] when it is absent. For an
                          creator, and for an item whose entry is outside the
                          category "style", such as an object or a work form,
                          "families" and "conditions" are null and there are no
                          techniques

corrections.jsonl   what the user decided: {"id", "field", "language", "value"} as in
                  research.jsonl, except that the value of a field with a row for
                  each item, such as "techniques" or "periods", is the list of all
                  its items, for "readings" those of the language. A correction
                  replaces the value of its field and language, or gives one
                  that was missing. That of "original_name" replaces the name in
                  whatever language it was

required.jsonl    {"id", "kind": "style" | "term"}: the common styles and the checked
                  terms, all of whose values must be verified, with traits, and for a
                  style conditions and historical background, in every language of
                  LANGUAGES. A term may lack the background and any entry the
                  original name, but what is there must be verified. So must every
                  link of a common style to a technique or creator, but it may
                  have none. The fields of `pipeline.colour_records` never hold back
                  an entry. A creator named by a common style is required
                  without a row, like a term; a technique is not. Its roles and
                  creations must be verified too, and it needs no traits where
                  `may_lack_traits` says so

synonym-evidence.jsonl    {"id", "language", "value", "verdict", "references"}: whether a
                  name or synonym, given as the dataset shows it, names the entry.
                  "verdict" is "supported" or "refuted", which need references, or
                  "unsettled". A supported one counts as confirmed by the AI, in
                  any entry. An unsettled one is kept, the AI cannot confirm it,
                  and it does not block the build. With "language" null the value is
                  the anime tag of the entry, whose verdict can only be "unsettled"

source-quotes.jsonl   what a page says, as evidence for a field of a record:
    "id"
    "field"               one of `ekotoba.dataset.QUOTED_FIELDS`
    "url"                 the page, as in the references of that field. One row for
                          each page and field
    "language"            language of the page
    "quote"               the passage word for word, at most QUOTE_LIMIT characters,
                          or null when it cannot be read or reused
    "reason"              why there is no quote, else null. A page with the reason
                          REUSE_BANNED in one row is quoted in none. A page of a
                          book always has it

source-paraphrases.jsonl   what a page that forbids quoting or reprinting says, reworded:
    "id", "field", "url", "language"   as in the row of source-quotes.jsonl for that
                          page, which must exist and have the reason REUSE_BANNED.
                          A row of research.jsonl for the field must cite the page
    "text"                the paraphrase in the language of the page, at most
                          QUOTE_LIMIT characters
    "check"               null until a second AI compared the text with the page, then
        "hash"            `paraphrase_hash` of the row that was checked
        "result"          "supported" when the text is faithful to the page and not too
                          close to its wording, "unsupported" when either fails
        "reason"          what failed; null when supported
        "date"            the day of the check, like "2026-12-24"

inputs/stylebook.jsonl, which `pipeline.stylebook` writes, holds the English
texts as published: {"key", "kind": "style" | "author", "name", "traits"}. "key"
is unique in the file. "traits" is null for an item without a text. Other fields
are ignored here.

No reference, quote or paraphrase may be a page of FORBIDDEN_HOSTS or
FORBIDDEN_PROJECT. Quotes and paraphrases are one line each.

A value comes from the correction, else the research, else the stylebook and the
decision about it. The links to techniques count as one value here, and so do
those to creators, the roles, the creations and the generic words: one row of research replaces all
techniques of the decision.
An entry gets a style record when it has a value that only styles have, is
required as a style, or is in the main category "style", whatever its group. A
style record needs families and a trait text: a style with only some of
them fails the build, unless a removed source took the others. Other entries get
a record when they have a trait text, and a creator also when it has a role or a
creation; one with other values only fails the build in the same way. So does
historical background, conditions, cultural meaning or name origin, in some languages
only, and a creator with the role "inventor" without a creation, unless a removed source or a retired entry took it.
A new word, one with an id above LAST_ID_BEFORE_DESIGN that is neither a
style nor a creator, always gets a record of the kind "terms", also without any
value, which marks it as unverified. It needs a trait text only beside a background.
The same holds for both words of a link in "regional_form_of", whatever their ids.
A colour name or combination that is no style always gets such a record too, and
needs no trait text even beside a background.
Another word whose home is the domain "stock-characters" gets one only when it has a
value of it: what makes it a type is in types.jsonl, which `pipeline.type_records` describes.

A link in "regional_form_of" enters the record only when it is verified; another one
is left out, which does not fail the build. A regional form of a word that is itself a
regional form fails the build, and so does a style on either side.

Research counts as verified by the AI when a check with its hash says
"supported" and the independent references are on two hosts at least, in two
languages at least, and one is in the origin language or the note says why not.
All editions of Wikipedia count as one host, and so do all pages of one ISBN.
"zh-TW" and "zh-CN" are one language. An empty list of conditions needs the
check only, and an original name the check and one independent reference in its
own language. A region, period, reading, reference colour or account of a combination
needs the check and one independent reference in any language. A text of a colour
name, one of ONE_RELIABLE_FIELDS, may also be verified by the check and one independent
reference on a site of reliable-sites.jsonl. Then every reference must be on such a
site, since the check does not tell which page supports which statement. Of Wikipedia
only the edition in the origin language counts. A combination and any other word do not
have this second way. Any change to the
value, its references, origin language or notes changes the hash. An unverified
value is published with its references to books only, or with all of them in a field
of `pipeline.colour_records`.

A quote is outside the hash: it adds evidence and changes no statement. It is on
the record while a published value of its field, in any language, has the page in
its references. A quote whose page left them, or a web page whose values are all
unverified, is left off, which does not fail the build; `Records.left_off_quotes` names it.
The same holds for a paraphrase. It is also left off unless its check has its hash
and says "supported"; `Records.left_off_paraphrases` names it with the reason.

Removing a source removes its texts and every value with that id in
"derived_from". A style that thereby loses its families or all trait texts
loses its record, and so does any other entry without a trait text, unless it
is a new word or still in a link of "regional_form_of". Conditions
that lose a language count as not assessed, and historical background that loses
one is left out in every language. Links to a technique, creator, creation or generic word whose
entry is gone are dropped, and a creator without traits and roles loses its record with
its last creation; a link to an entry that is no technique, to the style itself or
to an unknown id fails the build. A member colour whose entry is gone keeps its
wording. References are pages, not register sources.
"""

import hashlib
import json
import re
from collections import defaultdict
from dataclasses import dataclass
from datetime import date
from pathlib import Path
from urllib.parse import unquote, urlsplit

import ekotoba.dataset as lexicon
from ekotoba.dataset import (
    BOOK_ADDRESS, COLOUR_CATEGORY, COLOUR_FIELDS, COLOUR_TEXTS, COMBINATION_CATEGORY, CREATOR_DOMAIN, LANGUAGES,
    QUOTE_LIMIT, QUOTED_FIELDS, REUSE_BANNED, ROLES, STYLE_CATEGORY, TYPE_DOMAIN, check_colour_value, entry_groups, is_within,
    may_lack_traits, normalise, quoted_values,
)
from pipeline.colour_records import COLOUR_SLOTS, LIST_SLOTS, ONE_PAGE_FIELDS, TEXT_SLOTS, colour_fields, read_tables
from pipeline.files import read_rows

RESEARCH_SOURCE = "ekotoba-research"
STYLEBOOK_SOURCE = "comfyui-stylebook"
OWN_SOURCE = "ekotoba"
# The highest id given before the design words. Ids only ever grow and stay with
# their word, so this tells the words that always get a record.
LAST_ID_BEFORE_DESIGN = "ek-009593"
# No text may rest on these: their hosts, subdomains included, and the repository of 《画风图鉴》.
FORBIDDEN_HOSTS = ("pixiv.net", "donmai.us")
FORBIDDEN_PROJECT = "visual-style-compendium"
CHECK_FIELDS = ("hash", "result", "independent", "reason")  # of a check, beside what it is about
FAMILIES = [
    {"id": "photography", "name": {"zh": "攝影", "en": "Photography"}},
    {"id": "film-tv", "name": {"zh": "影視", "en": "Film and television"}},
    {"id": "animation", "name": {"zh": "動畫", "en": "Animation"}},
    {"id": "drawing-painting", "name": {"zh": "手繪與繪畫", "en": "Drawing and painting"}},
    {"id": "print-graphic", "name": {"zh": "印刷與平面", "en": "Print and graphic design"}},
    {"id": "3d-games", "name": {"zh": "3D 與遊戲", "en": "3D and games"}},
]
SITE_KINDS = ("dictionary", "encyclopedia", "institution", "publisher")  # of a reliable site
WIKIPEDIA = "wikipedia.org"
FAMILY_IDS = [family["id"] for family in FAMILIES]

# A slot is the (field, language) of a value; SLOTS is also the order of reports.
# That of the original name is without its language, because an entry has only one.
FAMILY, TECHNIQUES, CREATORS = ("families", None), ("techniques", None), ("creators", None)
ROLE, CREATED = ("role", None), ("created", None)
REGIONAL = ("regional_form_of", None)  # of a term
LINKS = (TECHNIQUES, CREATORS)  # of a style
CREATOR_SLOTS = (ROLE, CREATED)
ID_LISTS = (*LINKS, *CREATOR_SLOTS, REGIONAL)
LISTS = (*ID_LISTS, *LIST_SLOTS)  # each holds a list of record values
ORIGINAL_NAME = ("original_name", None)
BACKGROUND = [("historical_background", language) for language in LANGUAGES]
TRAITS = [("visual_traits", language) for language in LANGUAGES]
CONDITIONS = [("conditions", language) for language in LANGUAGES]
SLOTS = [ORIGINAL_NAME, FAMILY, *BACKGROUND, *TRAITS, *CONDITIONS, *ID_LISTS, *COLOUR_SLOTS]
STYLE_SLOTS = {FAMILY, *CONDITIONS, *LINKS}
ONE_RELIABLE_FIELDS = ("visual_traits", "historical_background", *COLOUR_TEXTS)  # of a colour name


class BuildError(Exception):
    """The inputs or claims contradict each other or are incomplete."""


@dataclass(frozen=True)
class Records:
    by_kind: dict  # "styles", "terms" and "creators" -> records by id
    required: set  # ids of the entries whose values must be verified, the named creators included
    techniques: set  # ids of the entries that common styles name as techniques
    unverified: list  # {"id", "field", "language"} of each required value that is missing or unverified
    verdicts: dict  # (entry id, language or None, normalised text) of a name, synonym or tag -> its verdict
    left_off_quotes: list  # rows of source-quotes.jsonl whose page no published value of the field cites
    left_off_paraphrases: list  # {"paraphrase": row of source-paraphrases.jsonl, "reason": "uncited", "unchecked",
    #                              "changed" since its check, or "unsupported"}


def slot_of(field, language):
    """Return the slot of the value that a row with this field and language gives, or None if there is none."""
    if field == "original_name":
        is_foreign = _is_language(language) and _main_language(language) not in LANGUAGES
        return ORIGINAL_NAME if is_foreign else None
    return (field, language) if (field, language) in SLOTS else None


def research_hash(row):
    """The hash that a check of this row of research.jsonl holds; the order of families and references is ignored."""
    value = sorted(row["value"]) if row["field"] == "families" else row["value"]
    references = sorted(json.dumps(reference, sort_keys=True) for reference in row["references"])
    notes = [row["origin_language_note"], *([row["credit_note"]] if "credit_note" in row else [])]
    content = json.dumps([value, references, row["origin_language"], *notes], sort_keys=True)
    return hashlib.sha256(content.encode("utf-8")).hexdigest()


def paraphrase_hash(row):
    """The hash that the check of this row of source-paraphrases.jsonl holds."""
    content = json.dumps([row["url"], row["language"], row["text"]])
    return hashlib.sha256(content.encode("utf-8")).hexdigest()


def read_records(inputs, entries, removed):
    """Return the Records of `entries`, the merged entries that have a category, without the `removed` sources."""
    rows = _Files(Path(inputs), entries, removed)
    kinds = {row["id"]: row["kind"] for row in rows.required if row["id"] in rows.entries}
    values, shortened = _values(rows, removed)
    styles = {entry_id for entry_id, kind in kinds.items() if kind == "style"}
    techniques, creators = (
        {link["value"] for entry_id in styles for link in values.get(entry_id, {}).get(slot, [])} for slot in LINKS
    )
    required = creators.union(kinds)
    styles |= {entry_id for entry_id, entry in rows.entries.items() if entry["category"]["value"] == STYLE_CATEGORY}
    styles |= {entry_id for entry_id, slots in values.items() if slots.keys() & STYLE_SLOTS}
    new_words = {
        entry_id for entry_id, entry in rows.entries.items()
        if entry_id > LAST_ID_BEFORE_DESIGN and entry["domain"] != CREATOR_DOMAIN and entry_id not in styles
        and (entry["domain"] != TYPE_DOMAIN or entry_id in values)
    }
    colours = {
        entry_id for entry_id, entry in rows.entries.items()
        if entry["domain"] != CREATOR_DOMAIN and entry_id not in styles
        and any(is_within(entry, category) for category in (COLOUR_CATEGORY, COMBINATION_CATEGORY))
    }
    always_recorded = new_words | colours | _regional_words(values, styles)

    by_kind = {"styles": [], "terms": [], "creators": []}
    for entry_id in sorted(values.keys() | always_recorded):
        slots, needs_no_text = values.get(entry_id, {}), entry_id in always_recorded
        is_style = entry_id in styles
        if is_style and kinds.get(entry_id) == "term":
            reason = f"is a term, but has style values or is in the category {STYLE_CATEGORY}"
            raise BuildError(f"records/required.jsonl: {entry_id} {reason}")
        if is_style and slots.keys() & set(COLOUR_SLOTS):
            raise BuildError(f"records/: {entry_id} is a style, so it has none of the fields {', '.join(COLOUR_FIELDS)}")
        if slots and entry_id not in shortened:
            _check_complete(entry_id, slots, is_style, needs_no_text, is_colour=entry_id in colours)
        if is_style:
            kind, record = "styles", _style(entry_id, slots, common=entry_id in kinds)
        elif rows.entries[entry_id]["domain"] == CREATOR_DOMAIN:
            kind, record = "creators", _creator(entry_id, slots)
        else:
            kind, record = "terms", _term(entry_id, slots, needs_no_text, rows.entries)
        if record:
            by_kind[kind].append(record)
    records = {record["id"]: record for kind in by_kind.values() for record in kind}
    left_off_quotes = _add_quotes(records, _passages(rows.quotes, rows.entries))
    left_off_paraphrases = _add_paraphrases(records, _passages(rows.paraphrases, rows.entries))

    unverified = [
        {"id": entry_id, "field": field, "language": language}
        for entry_id in sorted(required)
        for field, language in _unverified_slots(values.get(entry_id, {}), is_style=entry_id in styles)
    ]
    verdicts = {(row["id"], row["language"], normalise(row["value"])): row["verdict"] for row in rows.evidence}
    return Records(by_kind, required, techniques, unverified, verdicts, left_off_quotes, left_off_paraphrases)


def _regional_words(values, styles):
    """Return the ids of all regional forms and their generic words, or raise BuildError for an impossible link."""
    generics = {
        entry_id: [link["value"] for link in slots[REGIONAL]] for entry_id, slots in values.items() if REGIONAL in slots
    }
    words = set()
    for form in sorted(generics):
        for generic in generics[form]:
            if generics.get(generic):
                reason = f"is a regional form of {generic}, which is itself a regional form"
                raise BuildError(f"records/: {form} {reason}")
            words |= {form, generic}
    for word in sorted(words & styles):
        raise BuildError(f"records/: {word} is a style, so it can be neither a regional form nor have one")
    return words


# Joining the rows


def _values(rows, removed):
    """Return {entry id: {slot: record value}}, with a list of them for each of LISTS, and the ids that lost a
    value to a removed source, or a creation or generic word to a retired entry.
    """
    values, shortened = defaultdict(dict), set()
    for row in rows.decisions:
        if "omitted" in row or row["id"] not in rows.entries:
            continue
        if STYLEBOOK_SOURCE in removed:
            shortened.add(row["id"])
            continue
        slots = values[row["id"]]
        text = rows.stylebook[row["key"]]["traits"]
        if text is not None:
            slots["visual_traits", "en"] = _value(text, STYLEBOOK_SOURCE, "source")
        if removed.intersection(row["derived_from"]):
            shortened.add(row["id"])
        elif row["families"] is not None:
            slots[FAMILY] = _value(_in_order(row["families"]), OWN_SOURCE, "ai")
            for language, texts in (row["conditions"] or {}).items():
                slots["conditions", language] = _value(texts, OWN_SOURCE, "ai")
            slots[TECHNIQUES] = [
                _value(technique, OWN_SOURCE, "ai")
                for technique in row.get("techniques", []) if technique in rows.entries
            ]

    links = defaultdict(list)
    for row in rows.research:
        entry_id, slot = row["id"], slot_of(row["field"], row["language"])
        if entry_id not in rows.entries:
            continue
        if removed.intersection([RESEARCH_SOURCE, *row["derived_from"]]):
            shortened.add(entry_id)
            continue
        check = rows.checks.get((entry_id, row["field"], row["language"], research_hash(row)))
        has_second_way = row["field"] in ONE_RELIABLE_FIELDS and _is_colour_name(rows.entries[entry_id])
        value = researched(
            row, check, keeps_pages=row["field"] in COLOUR_FIELDS, reliable_sites=rows.reliable_sites if has_second_way else (),
        )
        if slot == ORIGINAL_NAME:
            value["language"] = row["language"]
        if "credit_note" in row:
            value["credit_note"] = row["credit_note"]
        if slot not in LISTS:
            values[entry_id][slot] = value
            continue
        found = links[entry_id, slot]  # stays empty when no linked entry is left, and still replaces the decision
        if slot == REGIONAL and not value["verified_by"]:
            continue  # the dataset holds only verified links between regions
        if slot == ROLE or slot in LIST_SLOTS or row["value"] in rows.entries:
            found.append(value)
        elif slot in (CREATED, REGIONAL):
            shortened.add(entry_id)
    for (entry_id, slot), found in links.items():
        if found or slot in values[entry_id]:
            values[entry_id][slot] = found

    for row in rows.corrections:
        if row["id"] not in rows.entries:
            continue

        def corrected(content):
            return _value(content, OWN_SOURCE, "manual", verified_by="user")

        content = row["value"]
        slot = slot_of(row["field"], row["language"])
        if slot in LISTS:
            kept = [item for item in content if slot == ROLE or slot in LIST_SLOTS or item in rows.entries]
            if slot in (CREATED, REGIONAL) and kept != content:
                shortened.add(row["id"])
            content = [corrected(item) for item in kept]
        else:
            content = corrected(_in_order(content) if row["field"] == "families" else content)
        if slot == ORIGINAL_NAME:
            content["language"] = row["language"]
        values[row["id"]][slot] = content
    return values, shortened


def _value(content, source, origin, verified_by=None, references=(), note=None):
    return {
        "value": content, "source": source, "origin": origin, "verified_by": verified_by,
        "references": list(references), "origin_language_note": note,
    }


def _in_order(families):
    return sorted(families, key=FAMILY_IDS.index)


def _is_colour_name(entry):
    return is_within(entry, COLOUR_CATEGORY) and not is_within(entry, COMBINATION_CATEGORY)


def researched(row, check, keeps_pages=False, reliable_sites=()):
    """Return the record value of a row of research.jsonl, or of one with the same fields.

    `check` is the check of the row as it is now, or None. An unverified value
    names only the books among its references, or all of them if it `keeps_pages`.
    One page on `reliable_sites` is enough to verify it.
    """
    content = _in_order(row["value"]) if row["field"] == "families" else row["value"]
    origin = _main_language(row["origin_language"])
    references = sorted(
        row["references"], key=lambda page: (_main_language(page["language"]) != origin, page["language"], page["url"])
    )
    if not _is_verified(row, check, reliable_sites):
        kept = [page for page in references if keeps_pages or _is_book(page["url"])]
        return _value(content, RESEARCH_SOURCE, "ai", references=kept)
    return _value(content, RESEARCH_SOURCE, "ai", "ai", references, row["origin_language_note"])


def _site(url):
    """Return the host of the address, or the ISBN of a book.

    The Wikipedias of all languages are one, as they copy from each other.
    """
    host = _page(url)[0]
    return WIKIPEDIA if host.endswith(f".{WIKIPEDIA}") else host


def _is_reliable(url, origin_language, sites):
    """Return whether the page is on one of `sites`; of Wikipedia only the edition in the origin language is."""
    host, path, _ = _page(url)
    if _site(url) == WIKIPEDIA:
        return WIKIPEDIA in sites and host == f"{_main_language(origin_language)}.{WIKIPEDIA}"
    parts = [site.partition("/") for site in sites]
    return any(host == site_host and path.startswith(slash + start) for site_host, slash, start in parts)


def _is_verified(row, check, reliable_sites):
    if check is None or check["result"] != "supported":
        return False
    if row["value"] == []:
        return True
    pages = [reference for reference in row["references"] if reference["url"] in check["independent"]]
    languages = {_main_language(page["language"]) for page in pages}
    if row["field"] == "original_name":
        return _main_language(row["language"]) in languages
    if row["field"] in ONE_PAGE_FIELDS:
        return bool(pages)
    if pages and all(_is_reliable(page["url"], row["origin_language"], reliable_sites) for page in row["references"]):
        return True
    # With two hosts and two languages, some two pages differ in both.
    hosts = {_site(page["url"]) for page in pages}
    origin_settled = _main_language(row["origin_language"]) in languages or row["origin_language_note"] is not None
    return len(hosts) > 1 and len(languages) > 1 and origin_settled


def _main_language(code):
    return code.split("-")[0]


def _unverified_slots(slots, is_style):
    """Return the (field, language) of the values that a required entry needs, but that are missing or unverified."""
    needed = [FAMILY, *BACKGROUND, *TRAITS, *CONDITIONS]
    if not is_style:
        background = BACKGROUND if all(slot in slots for slot in BACKGROUND) else []
        needed = [*background, *([] if _is_without_traits(slots) else TRAITS)]
    unverified = [slot for slot in needed if slot not in slots or not slots[slot]["verified_by"]]
    unverified += [slot for slot in ID_LISTS if not all(item["verified_by"] for item in slots.get(slot, []))]
    name = slots.get(ORIGINAL_NAME)
    if name and not name["verified_by"]:
        unverified.insert(0, ("original_name", name["language"]))
    return unverified


def _is_without_traits(slots):
    """Return whether these are the values of a creator that has no trait text and needs none to be verified."""
    roles = [role["value"] for role in slots.get(ROLE, [])]
    return not any(slot in slots for slot in TRAITS) and may_lack_traits(roles, slots.get(CREATED))


def _may_have_no_text(slots, needs_no_text):
    """Return whether an entry with these values has a record without a trait text; only creators have CREATOR_SLOTS."""
    return needs_no_text or any(slots.get(slot) for slot in CREATOR_SLOTS)


def _check_complete(entry_id, slots, is_style, needs_no_text, is_colour):
    absent = [FAMILY] if is_style and FAMILY not in slots else []
    has_background = any(slot in slots for slot in BACKGROUND)
    may_lack = _may_have_no_text(slots, is_colour or (needs_no_text and not has_background))
    if not any(slot in slots for slot in TRAITS) and not may_lack:
        absent.append(("visual_traits", None))
    for group in (BACKGROUND, CONDITIONS, *TEXT_SLOTS):
        if any(slot in slots for slot in group):
            absent += [slot for slot in group if slot not in slots]
    names = ", ".join(" ".join(filter(None, slot)) for slot in absent)
    if absent:
        raise BuildError(f"records/: {'the style ' if is_style else ''}{entry_id} has some values, but lacks {names}")
    if any(role["value"] == "inventor" for role in slots.get(ROLE, [])) and not slots.get(CREATED):
        raise BuildError(f"records/: {entry_id} is an inventor, but no technique or piece of theirs is recorded as created")


def _with_texts(record, slots, needs_no_text=False):
    """Return the record with the fields that every kind has, or None when it lacks a trait text that it needs."""
    traits = {language: slots.get((field, language)) for field, language in TRAITS}
    if not any(traits.values()) and not _may_have_no_text(slots, needs_no_text):
        return None
    background = {language: slots.get((field, language)) for field, language in BACKGROUND}
    if not all(background.values()):
        background = dict.fromkeys(LANGUAGES)
    return {
        **record, "original_name": slots.get(ORIGINAL_NAME), "historical_background": background, "visual_traits": traits,
        "source_quotes": [], "source_paraphrase": [],  # filled once the record has all its fields
    }


def _style(entry_id, slots, common):
    """Return the record, or None when it lacks a part that a record needs."""
    if FAMILY not in slots:
        return None
    record = _with_texts({"id": entry_id, "common": common, "families": slots[FAMILY]}, slots)
    assessed = all(slot in slots for slot in CONDITIONS)
    return record and {
        **record,
        "conditions": {language: slots[field, language] for field, language in CONDITIONS} if assessed else None,
        **_lists(slots, LINKS),
    }


def _term(entry_id, slots, needs_no_text, entries):
    """Return the record, or None when it lacks a trait text that it needs."""
    record = _with_texts({"id": entry_id}, slots, needs_no_text)
    return record and {**record, **_lists(slots, (REGIONAL,)), **colour_fields(slots, entries)}


def _creator(entry_id, slots):
    """Return the record, or None when it lacks a trait text that it needs."""
    record = _with_texts({"id": entry_id}, slots)
    return record and {**record, **_lists(slots, CREATOR_SLOTS)}


def _lists(slots, names):
    return {slot[0]: sorted(slots.get(slot, []), key=lambda item: item["value"]) for slot in names}


def _passages(rows, entries):
    """Return the quotes or paraphrases that belong to `entries`, in the order of the dataset."""
    kept = [row for row in rows if row["id"] in entries]
    return sorted(kept, key=lambda row: (row["id"], QUOTED_FIELDS.index(row["field"]), row["url"]))


def _is_cited(row, record):
    """Return whether a published value of the field cites the page of this quote or paraphrase."""
    return any(page["url"] == row["url"] for value in quoted_values(record, row["field"]) for page in value["references"])


def _add_quotes(records, rows):
    """Put each quote on its record if the field there cites its page, and return the rows left off."""
    left_off = []
    for row in rows:
        record = records.get(row["id"], {})
        if _is_cited(row, record):
            record["source_quotes"].append({name: content for name, content in row.items() if name != "id"})
        else:
            left_off.append(row)
    return left_off


def _add_paraphrases(records, rows):
    """Put each usable paraphrase on its record, and return the others as `Records.left_off_paraphrases`."""
    left_off = []
    for row in rows:
        record, check = records.get(row["id"], {}), row["check"]
        if not _is_cited(row, record):
            reason = "uncited"
        elif check is None:
            reason = "unchecked"
        elif check["hash"] != paraphrase_hash(row):
            reason = "changed"
        elif check["result"] != "supported":
            reason = "unsupported"
        else:
            record["source_paraphrase"].append({name: row[name] for name in ("field", "url", "language", "text")})
            continue
        left_off.append({"paraphrase": row, "reason": reason})
    return left_off


# Reading and checking the files


def read_checked(inputs, name, key_of):
    """Return {key: row} of an optional file. `key_of` checks a row and returns its key."""
    path, rows = inputs / name, {}
    if not path.exists():
        return rows
    # Not splitlines(): it also splits at U+2028, which JSON strings may contain.
    for number, line in enumerate(path.read_text(encoding="utf-8").split("\n"), 1):
        if not line.strip():
            continue
        try:
            row = json.loads(line)
            key = key_of(row)
            _check(key not in rows, f"{key} occurs twice")
        except (LookupError, TypeError, AttributeError, ValueError) as error:
            raise BuildError(f"{name} row {number}: {type(error).__name__}: {error}") from error
        rows[key] = row
    return rows


class _Files:
    """The checked rows of every file, and the entries by id."""

    def __init__(self, inputs, entries, removed):
        self.entries = {entry["id"]: entry for entry in entries}
        self._groups = _groups(inputs)
        self._regions = {region["id"] for region in read_tables(inputs)["regions"]}
        self._removed = removed
        register = json.loads((inputs / "sources.json").read_text(encoding="utf-8"))
        self._sources = removed.union(register["sources"])
        self._books = register.get("books", {})
        self._ids = {row["id"] for row in read_rows(inputs / "selection.jsonl") if row["id"]}
        self._decided = set()
        self.stylebook = read_checked(inputs, "stylebook.jsonl", self._stylebook_key)
        self.decisions = read_checked(inputs, "records/stylebook-decisions.jsonl", self._decision_key).values()
        self.research = read_checked(inputs, "records/research.jsonl", self._research_key).values()
        self.checks = read_checked(inputs, "records/checks.jsonl", self._check_key)
        self.reliable_sites = read_checked(inputs, "records/reliable-sites.jsonl", _site_key)
        self.corrections = read_checked(inputs, "records/corrections.jsonl", self._correction_key).values()
        self.required = read_checked(inputs, "records/required.jsonl", self._required_key).values()
        self.evidence = read_checked(inputs, "records/synonym-evidence.jsonl", self._evidence_key).values()
        quotes = read_checked(inputs, "records/source-quotes.jsonl", self._quote_key)
        self.quotes = quotes.values()
        _check_bans(self.quotes)
        self._cited = {(row["id"], row["field"], page["url"]) for row in self.research for page in row["references"]}
        self._banned = {(*place, row["language"]) for place, row in quotes.items() if row["reason"] == REUSE_BANNED}
        self.paraphrases = read_checked(inputs, "records/source-paraphrases.jsonl", self._paraphrase_key).values()

    def _stylebook_key(self, row):
        _check(row["kind"] in ("style", "author"), f"unknown kind {row['kind']!r}")
        if row["traits"] is not None:
            check_text(row["traits"])
        return row["key"]

    def _decision_key(self, row):
        key, is_omitted = row["key"], "omitted" in row
        if is_omitted:
            check_fields(row, "key", "omitted")
            check_text(row["omitted"])
        else:
            check_fields(row, "key", "id", "families", "conditions", "derived_from", optional=("techniques",))
            self._check_origins(row, STYLEBOOK_SOURCE)
            _check(row["id"] not in self._decided, f"{row['id']} is already the entry of another item")
            self._decided.add(row["id"])
        # The texts may be gone together with their source.
        if STYLEBOOK_SOURCE in self._removed:
            return key
        _check(key in self.stylebook, f"{key!r} is not in stylebook.jsonl")
        if not is_omitted:
            is_creator = self.stylebook[key]["kind"] == "author"
            self._check_entry(row["id"], is_creator)
            self._check_judgement(row, is_creator)
        return key

    def _check_judgement(self, row, is_creator):
        entry, techniques = self.entries.get(row["id"]), row.get("techniques", [])
        _check_texts(techniques)
        judged = row["families"] is not None or row["conditions"] is not None or techniques
        if is_creator:
            _check(not judged, "a creator has no families, conditions or techniques")
            return
        if entry and entry["category"]["value"] != STYLE_CATEGORY:
            what = f"{row['id']} is outside the category {STYLE_CATEGORY}"
            _check(not judged, f"{what}, so it has no families, conditions or techniques")
            return
        if entry is None and not judged:
            return  # without the entry it is unknown whether the item is a style
        _check_value("families", row["families"])
        for technique in techniques:
            self._check_item("techniques", row["id"], technique)
        if row["conditions"] is not None:
            check_fields(row["conditions"], *LANGUAGES)
            for texts in row["conditions"].values():
                _check_value("conditions", texts)

    def _research_key(self, row):
        check_fields(
            row, "id", "field", "language", "value", "derived_from", "origin_language", "references",
            "origin_language_note", optional=("credit_note",) if row.get("field") == "created" else (),
        )
        if "credit_note" in row:
            check_text(row["credit_note"])
        self._check_slot(row)
        slot = slot_of(row["field"], row["language"])
        is_item = slot in LISTS
        if slot in COLOUR_SLOTS:
            self._check_colour(row["field"], row["id"], row["value"])
        elif is_item:
            self._check_item(row["field"], row["id"], row["value"])
        else:
            _check_value(row["field"], row["value"])
        self._check_origins(row, RESEARCH_SOURCE)
        check_basis(row, self._books)
        if slot == ORIGINAL_NAME:
            is_same = _main_language(row["origin_language"]) == _main_language(row["language"])
            _check(is_same, "an original name is in another language than origin_language")
        return row["id"], *slot, json.dumps(row["value"], sort_keys=True) if is_item else None

    def _check_key(self, row):
        check_fields(row, "id", "field", "language", *CHECK_FIELDS)
        self._check_slot(row)
        check_result(row)
        return row["id"], row["field"], row["language"], row["hash"]

    def _correction_key(self, row):
        check_fields(row, "id", "field", "language", "value")
        self._check_slot(row)
        slot = slot_of(row["field"], row["language"])
        if slot in COLOUR_SLOTS:
            if slot in LISTS:
                _check(type(row["value"]) is list, f"{row['value']!r} is no list")
            for content in row["value"] if slot in LISTS else [row["value"]]:
                self._check_colour(row["field"], row["id"], content)
            return row["id"], *slot
        _check_value(row["field"], row["value"])
        if slot in LISTS:
            for item in row["value"]:
                self._check_item(row["field"], row["id"], item)
        return row["id"], *slot

    def _required_key(self, row):
        check_fields(row, "id", "kind")
        _check(row["kind"] in ("style", "term"), f"unknown kind {row['kind']!r}")
        self._check_entry(row["id"], is_creator=False)
        return row["id"]

    def _evidence_key(self, row):
        check_fields(row, "id", "language", "value", "verdict", "references")
        self._check_entry(row["id"])
        is_tag = row["language"] is None
        _check(is_tag or row["language"] in lexicon.NAME_LANGUAGES, f"unknown language {row['language']!r}")
        check_text(row["value"])
        _check(row["verdict"] in ("supported", "refuted", "unsettled"), f"unknown verdict {row['verdict']!r}")
        _check(not is_tag or row["verdict"] == "unsettled", "the verdict on an anime tag can only be unsettled")
        _check_references(row["references"], self._books)
        _check(row["references"] or row["verdict"] == "unsettled", f"{row['verdict']} without references")
        return row["id"], row["language"], normalise(row["value"])

    def _quote_key(self, row):
        check_fields(row, "id", "field", "url", "language", "quote", "reason")
        quote, reason = row["quote"], row["reason"]
        self._check_place(row, "quote")
        _check((quote is None) != (reason is None), "a row needs either a quote or a reason")
        if quote is None:
            check_text(reason)
        else:
            _check_passage(quote, "quote")
        _check(not _is_book(row["url"]) or reason == REUSE_BANNED, f"a book page needs the reason {REUSE_BANNED!r}")
        return row["id"], row["field"], row["url"]

    def _paraphrase_key(self, row):
        check_fields(row, "id", "field", "url", "language", "text", "check")
        self._check_place(row, "paraphrase")
        _check_passage(row["text"], "paraphrase")
        check, place = row["check"], (row["id"], row["field"], row["url"])
        if check is not None:
            check_fields(check, "hash", "result", "reason", "date")
            _check(check["result"] in ("supported", "unsupported"), f"unknown result {check['result']!r}")
            _check_outcome(check)
            _check_date(check["date"])
        _check(place in self._cited, f"research.jsonl does not cite {row['url']} for this field")
        is_banned = (*place, row["language"]) in self._banned
        _check(is_banned, f"source-quotes.jsonl has no {REUSE_BANNED!r} for this field, page and language")
        return place

    def _check_place(self, row, what):
        """Check the entry, field, page and language of a quote or paraphrase."""
        field = row["field"]
        _check(field in QUOTED_FIELDS, f"a {what} for the field {field!r}")
        self._check_entry(row["id"], is_creator=False if field in ("conditions", *COLOUR_FIELDS) else None)
        _check_page(row, self._books)

    def _check_slot(self, row):
        slot = slot_of(row["field"], row["language"])
        _check(slot, f"unknown field {row['field']!r} with language {row['language']!r}")
        is_creator = False if slot in {*STYLE_SLOTS, REGIONAL, *COLOUR_SLOTS} else True if slot in CREATOR_SLOTS else None
        self._check_entry(row["id"], is_creator)

    def _check_entry(self, entry_id, is_creator=None):
        """Check that the id was given once and, unless `is_creator` is None, whether the entry is a creator."""
        _check(entry_id in self._ids, f"unknown id {entry_id!r}")
        if is_creator is not None and entry_id in self.entries:
            in_domain = self.entries[entry_id]["domain"] == CREATOR_DOMAIN
            _check(in_domain == is_creator, f"{entry_id} is {'a' if in_domain else 'no'} creator")

    def _check_item(self, field, entry_id, linked):
        """Check the id `linked` that the entry `entry_id` names in one of LISTS."""
        if field == "role":
            _check(linked in ROLES, f"unknown role {linked!r}")
            return
        if field in ("creators", "created", "regional_form_of"):
            self._check_entry(linked, is_creator=field == "creators")
            return
        self._check_entry(linked)
        _check(linked != entry_id, f"{entry_id} is its own technique")
        entry = self.entries.get(linked)
        _check(entry is None or "technique" in entry_groups(entry, self._groups), f"{linked} is no technique")

    def _check_colour(self, field, entry_id, content):
        """Check a value of one of COLOUR_FIELDS, or one item of it. An entry that is not selected has no record."""
        if entry_id not in self.entries:
            return
        check_colour_value(field, content, self.entries[entry_id], self._regions)
        if field == "colour_sets":
            for colour in filter(None, (member["colour"] for member in content)):
                self._check_entry(colour)
                is_colour = colour not in self.entries or is_within(self.entries[colour], COLOUR_CATEGORY)
                _check(is_colour, f"{colour} is no colour name")

    def _check_origins(self, row, source):
        _check(type(row["derived_from"]) is list, "derived_from is no list")
        unknown = sorted({source, *row["derived_from"]} - self._sources)
        _check(not unknown, f"sources.json lacks {', '.join(unknown)}")


def _site_key(row):
    check_fields(row, "site", "kind", "reason", "about")
    site = row["site"]
    is_plain = re.fullmatch(r"[a-z0-9-]+(\.[a-z0-9-]+)+(/\S*[^/\s])?", site) and not site.startswith("www.")
    _check(is_plain, f"{site!r} is not written as host or host/path, without scheme and www.")
    _check(row["kind"] in SITE_KINDS, f"unknown kind {row['kind']!r}")
    check_text(row["reason"])
    _check_address(row["about"])
    return site


def _check(condition, reason):
    if not condition:
        raise ValueError(reason)


def _groups(inputs):
    """Return {id of each subcategory of the category "style": its group, None if it names none}."""
    domains = json.loads((inputs / "categories.json").read_text(encoding="utf-8"))["domains"]
    return {
        subcategory["id"]: subcategory.get("group")
        for domain in domains
        for category in domain["categories"]
        if category["id"] == STYLE_CATEGORY
        for subcategory in category["subcategories"]
    }


def check_fields(row, *names, optional=()):
    absent, unknown = sorted(set(names) - row.keys()), sorted(row.keys() - {*names, *optional})
    _check(not absent, f"no {', '.join(absent)}")
    _check(not unknown, f"unknown field {', '.join(unknown)}")


def check_text(content):
    _check(type(content) is str, f"{content!r} is no text")
    _check(content.strip(), "a text is blank")


def _check_texts(content):
    _check(type(content) is list, f"{content!r} is no list")
    for text in content:
        check_text(text)
    _check(len(set(content)) == len(content), "a text occurs twice in a list")


def _check_value(field, content):
    if field in ("visual_traits", "historical_background", "original_name"):
        check_text(content)
    else:
        _check_texts(content)
    if field == "families":
        _check(content, "no family")
        unknown = [family for family in content if family not in FAMILY_IDS]
        _check(not unknown, f"unknown family {', '.join(unknown)}")


def _is_language(code):
    return type(code) is str and re.fullmatch("[a-z]{2,3}(-[A-Za-z0-9]+)*", code) is not None


def _check_language(code):
    _check(_is_language(code), f"{code!r} is no language code")


def _is_book(url):
    return urlsplit(url).scheme == "urn"


def _check_book(url):
    book = BOOK_ADDRESS.fullmatch(url)
    _check(book, f"{url!r} is not of the form urn:isbn:<ISBN-13>#page=<printed page>")
    weighted = sum(int(digit) * (3 if place % 2 else 1) for place, digit in enumerate(book[1]))
    _check(weighted % 10 == 0, f"the ISBN of {url!r} has a wrong check digit")


def _check_address(url):
    if _is_book(url):
        _check_book(url)
        return
    address = urlsplit(url)
    _check(address.scheme in ("http", "https") and address.hostname, f"{url!r} is no web address")
    host, path, query = _page(url)
    is_forbidden = any(f".{host}".endswith(f".{name}") for name in FORBIDDEN_HOSTS)
    _check(not is_forbidden and FORBIDDEN_PROJECT not in f"{path}?{query}".lower(), f"no text may rest on {url}")


def _page(url):
    """Return the host, path and query, the same for each spelling of the address of one page.

    A book is one page here, whose host is its ISBN.
    """
    if _is_book(url):
        return BOOK_ADDRESS.fullmatch(url)[1], "", ""
    address = urlsplit(url)
    return address.hostname.rstrip(".").removeprefix("www."), unquote(address.path).rstrip("/"), unquote(address.query)


def _check_page(page, books):
    """Check the address and language of a page; that of a book must be in `books`, the "books" of sources.json."""
    _check_address(page["url"])
    _check_language(page["language"])
    if _is_book(page["url"]):
        isbn = _page(page["url"])[0]
        _check(isbn in books, f"sources.json has no book with the ISBN {isbn}")
        _check(page["language"] == books[isbn], f"the book {isbn} is in {books[isbn]!r}, not {page['language']!r}")


def _check_references(references, books):
    _check(type(references) is list, "references is no list")
    for reference in references:
        check_fields(reference, "title", "url", "language", "retrieved")
        check_text(reference["title"])
        _check_page(reference, books)
        _check_date(reference["retrieved"])
    urls = [reference["url"] for reference in references]
    _check(len(set(urls)) == len(urls), "a page occurs twice in references")


def check_basis(row, books):
    """Check the pages that a researched value rests on, its origin language and the note about it."""
    _check_language(row["origin_language"])
    _check_references(row["references"], books)
    if row["origin_language_note"] is not None:
        check_text(row["origin_language_note"])
        languages = {_main_language(reference["language"]) for reference in row["references"]}
        has_origin = _main_language(row["origin_language"]) in languages
        _check(not has_origin, "origin_language_note stands beside a page in the origin language")


def _check_passage(text, what):
    check_text(text)
    _check(len(text) <= QUOTE_LIMIT, f"the {what} is over {QUOTE_LIMIT} characters")
    _check(len(text.splitlines()) == 1, f"the {what} has a line break")


def _check_bans(quotes):
    """Check that a page whose reuse one row bans is quoted in no row."""
    banned = {_page(row["url"]) for row in quotes if row["reason"] == REUSE_BANNED}
    for row in quotes:
        if row["quote"] is not None and _page(row["url"]) in banned:
            reason = f"{row['id']} quotes {row['url']}, which another row marks {REUSE_BANNED!r}"
            raise BuildError(f"records/source-quotes.jsonl: {reason}")


def check_result(check):
    """Check the CHECK_FIELDS of the check of a researched value."""
    _check(check["result"] in ("supported", "unsupported", "unreadable"), f"unknown result {check['result']!r}")
    _check_texts(check["independent"])
    _check_outcome(check)


def _check_outcome(check):
    """Check the hash of a check, and that it has a reason exactly when it does not support the value."""
    _check(re.fullmatch("[0-9a-f]{64}", check["hash"]), "hash is no SHA-256 in hex")
    is_supported = check["result"] == "supported"
    _check((check["reason"] is None) == is_supported, "reason is for a value that is not supported")
    if not is_supported:
        check_text(check["reason"])


def _check_date(content):
    _check(re.fullmatch(r"\d{4}-\d\d-\d\d", content), f"{content!r} is no date")
    date.fromisoformat(content)
