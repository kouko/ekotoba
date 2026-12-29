"""Read what makes a word a stock character from inputs/records/types.jsonl.

`read_types` returns the type records that `pipeline.build` writes into the
dataset; `ekotoba.dataset` describes them. As in `pipeline.records`, nothing here
reads a page or calls a model.

types.jsonl is JSON Lines and optional, and has one row for each type. The order
of the rows never matters. A row has exactly these fields, where a text is
{"zh", "ja", "en"}: a part or null, with the Chinese one there when another one is:

    "id"            the id of selection.jsonl. An id that was never given fails the
                    build, and a row whose entry is not selected any more is ignored
    "roles"         [part], each with an id of `ekotoba.dataset.TYPE_ROLES`
    "genres"        [part], each with an id of TYPE_GENRES
    "personality"   text: the personality and conduct
    "looks"         [text]: the usual looks, in the order of display. Each part of a
                    look has one more field "period": the period or kind of work of
                    this look, a text in the language of the part
    "variations"    text: what may be changed
    "expectation"   text: the story role and what an audience expects
    "broader"       [part], each with the id of a broader type
    "similar"       [part], each with the id of a similar type, on one of the two only

A list or text without content is [] or {"zh": null, "ja": null, "en": null}. A
part is one value with what it rests on:

    "value"         the text, or the id of a role, genre or type
    "origin_language", "references", "origin_language_note"
                    as in a row of research.jsonl. A text has one page at least; a
                    role, genre or link may have none
    "check"         null until a second AI compared the value with its pages, then
                    {"hash", "result", "independent", "reason"} as in checks.jsonl,
                    but with the `type_hash` of the part

An example row, on several lines here for reading:

    {"id": "ek-009701",
     "roles": [{"value": "ally", "origin_language": "zh", "references": [],
                "origin_language_note": null, "check": null}],
     "genres": [],
     "personality": {"zh": {"value": "沉著寡言。", "origin_language": "zh",
         "references": [
             {"title": "宗師", "url": "https://example.org/zh/master", "language": "zh",
              "retrieved": "2026-12-30"},
             {"title": "Master", "url": "https://example.com/master", "language": "en",
              "retrieved": "2026-12-30"}],
         "origin_language_note": null,
         "check": {"hash": "<type_hash of this part>", "result": "supported",
             "independent": ["https://example.org/zh/master", "https://example.com/master"],
             "reason": null}}, "ja": null, "en": null},
     "looks": [{"zh": {"value": "白眉長鬚。", "period": "1970 年代功夫片", "origin_language": "zh",
         "references": [{"title": "宗師", "url": "https://example.org/zh/master",
                         "language": "zh", "retrieved": "2026-12-30"}],
         "origin_language_note": null, "check": null}, "ja": null, "en": null}],
     "variations": {"zh": null, "ja": null, "en": null},
     "expectation": {"zh": null, "ja": null, "en": null},
     "broader": [],
     "similar": [{"value": "ek-009702", "origin_language": "zh", "references": [],
                  "origin_language_note": null, "check": null}]}

The origin of a type is not here. It is the subcategory of the entry, or one of its
secondary categories, in decisions.jsonl.

A part counts as verified under the rule for research in `pipeline.records`. Its
check counts only while the hash is right, so a change of the value, period, pages,
origin language or note loses it, and so does a move to another type, field or
language. An unverified part is published as such and keeps all its pages.

A link to a merged id becomes one to its successor, and keeps its check. A link to
an entry that lost its category is left out, as the build reports that entry.
`ekotoba.dataset.load`, which checks every built dataset, refuses the rest: a link to
an entry without a type record, retired or not, to the type itself, two links between
one pair, a cycle of broader types, and a type without an origin. Removing the source
"ekotoba-research" removes all types.
"""

import json
from pathlib import Path

from ekotoba.dataset import LANGUAGES, TYPE_GENRES, TYPE_ROLES, TYPE_TEXTS
from pipeline.files import read_rows
from pipeline.records import (
    CHECK_FIELDS, RESEARCH_SOURCE, check_basis, check_fields, check_result, check_text, read_checked, research_hash,
    researched,
)

FILE = "records/types.jsonl"
MARKS = {"roles": list(TYPE_ROLES), "genres": list(TYPE_GENRES)}
LINKS = ("broader", "similar")
PART_FIELDS = ("value", "origin_language", "references", "origin_language_note", "check")


def type_hash(entry_id, field, language, part):
    """The hash that the check of this part holds; `language` is None for a role, genre or link."""
    place = [entry_id, field, language, part.get("period"), part["value"]]
    return research_hash({**part, "field": field, "value": place})


def read_types(inputs, entries, removed):
    """Return the type records, sorted by id, of those `entries` that have a category, without the `removed` sources."""
    inputs = Path(inputs)
    selection = read_rows(inputs / "selection.jsonl")
    known = {row["id"] for row in selection if row["id"]}
    successors = {row["id"]: row["merged_into"] for row in selection if row.get("merged_into")}
    books = json.loads((inputs / "sources.json").read_text(encoding="utf-8")).get("books", {})

    def key_of(row):
        check_type_row(row, known, books)
        return row["id"]

    rows = read_checked(inputs, FILE, key_of)
    if RESEARCH_SOURCE in removed:
        return []
    placed = {entry["id"] for entry in entries if entry["category"] and entry["subcategory"]}
    unplaced = {entry["id"] for entry in entries} - placed
    return [_record(rows[entry_id], successors, unplaced) for entry_id in sorted(rows.keys() & placed)]


def _record(row, successors, unplaced):
    entry_id = row["id"]

    def value(field, part, language=None):
        check = part["check"]
        if check and check["hash"] != type_hash(entry_id, field, language, part):
            check = None
        return researched({**part, "field": field}, check, keeps_pages=True)

    def text(field, parts):
        return {language: parts[language] and value(field, parts[language], language) for language in LANGUAGES}

    def links(field):
        values = [value(field, part) for part in row[field]]
        values = [{**link, "value": successors.get(link["value"], link["value"])} for link in values]
        return sorted((link for link in values if link["value"] not in unplaced), key=lambda link: link["value"])

    def marks(field):
        parts = sorted(row[field], key=lambda part: MARKS[field].index(part["value"]))
        return [value(field, part) for part in parts]

    return {
        "id": entry_id,
        "roles": marks("roles"),
        "genres": marks("genres"),
        "personality": text("personality", row["personality"]),
        "looks": [
            {
                "period": {language: look[language] and look[language]["period"] for language in LANGUAGES},
                "text": text("looks", look),
            }
            for look in row["looks"]
        ],
        "variations": text("variations", row["variations"]),
        "expectation": text("expectation", row["expectation"]),
        "broader": links("broader"),
        "similar": links("similar"),
    }


# Checking the file


def _check(condition, reason):
    if not condition:
        raise ValueError(reason)


def check_type_row(row, known, books):
    """Check one row of the file; `known` holds every id ever given, and `books` is that of sources.json."""
    check_fields(row, "id", *MARKS, *TYPE_TEXTS, "looks", *LINKS)
    _check(row["id"] in known, f"unknown id {row['id']!r}")
    for field in (*MARKS, "looks", *LINKS):
        _check(type(row[field]) is list, f"{field} is no list")
    for field in (*MARKS, *LINKS):
        for part in row[field]:
            _check_part(part, books)
    for field, known_values in MARKS.items():
        for part in row[field]:
            _check(part["value"] in known_values, f"{field} has the unknown value {part['value']!r}")
        _check(len({part["value"] for part in row[field]}) == len(row[field]), f"{field} has a value twice")
    for field in TYPE_TEXTS:
        _check_text_parts(row[field], field, books)
    for look in row["looks"]:
        _check_text_parts(look, "looks", books)


def _check_text_parts(parts, field, books):
    check_fields(parts, *LANGUAGES)
    given = [part for part in parts.values() if part is not None]
    needs_chinese = given or field == "looks"
    _check(parts["zh"] or not needs_chinese, f"{field} has no Chinese text")
    for part in given:
        _check_part(part, books, *(["period"] if field == "looks" else []))
        _check(part["references"], f"{field} has a text without a page")
        if field == "looks":
            check_text(part["period"])


def _check_part(part, books, *more_fields):
    check_fields(part, *PART_FIELDS, *more_fields)
    check_text(part["value"])
    check_basis(part, books)
    if part["check"] is not None:
        check_fields(part["check"], *CHECK_FIELDS)
        check_result(part["check"])
