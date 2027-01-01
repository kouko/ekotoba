"""Load and check a dataset folder.

All files are UTF-8. A `.jsonl` file holds one JSON object per line, each line
ending in a newline; it may be empty. A path is the name of a file in the folder,
which holds no other folder.

manifest.json     {"schema_version": 3, "files": {path: sha256 hex}}, covering
                  every other file of the dataset. Version 1 is also read: it
                  has no records, "record_files" or "families"
catalogue.json    {"domains": [domain], "description_files": [path],
                  "record_files": {"styles": path, "terms": path, "creators": path
                  and optionally "types": path},
                  "families": [{"id", "name": {"zh", "en"}}],
                  "regions": [region], "periods": [period]}
    region        {"id", "name": {"zh", "en"}, "within": id of the wide region
                  around it, which is in none itself, or null}: every region that
                  a colour may have
    period        {"id", "name": {"zh"}, "region": id, "from", "to", "source": url}: a
                  dynasty or era and its years, whole numbers, negative before the
                  common era and never 0; "source" is the page that gives them
    domain       {"id", "name": {"zh", "en"}, "categories": [category]}
    category      {"id", "name", "holds", "serves", "file",
                  "subcategories": [{"id", "name"} and optionally "holds"]}
                  a subcategory id is qualified: "scene/nature"
    group         in each subcategory of a category "style": "technique",
                  "style" or "concept". An entry is in the group of its main
                  subcategory and of each secondary one. A dataset made before
                  groups has none at all
    holds         what belongs there, in English
    serves        {skill: what that skill uses the category for}
sources.json      {source id: {"name", "url", "licence", "derived_from": [source id],
                  and "version" or "retrieved"}}
                  every source id used by a value is listed, including those of
                  AI, manual and local wiki values; "url" and "licence" are null
                  for the project's own content
<domain>-<category>.jsonl   entries, in the file its category names
<domain>-references.jsonl   {"domain", "id"}: an entry of another domain, with
                  that entry's home domain; present for every domain
descriptions-<source>.jsonl {"id", "language", **value}: a description kept
                  apart for its licence; the entry's own field is null
records-<kind>.jsonl        one record per line, sorted by id; records-types.jsonl
                  holds type records, described at the end
excluded.jsonl    {"tag", "reason"}
held.jsonl        {"tag"}: awaiting exclusion review
retired.jsonl     {"id", "merged_into"}: the id of the entry that replaced it, or
                  null; version 1 has no "merged_into"

An entry has these fields, all present:
    id, domain                    strings
    category, subcategory         value holding a catalogue id
    secondary_categories          list of values holding catalogue ids of the home
                                  domain, or subcategories of "stock-characters": the
                                  origins of a type. An entry with an origin is a member
                                  of that domain too, without a line in its references
    names                         {"zh", "ja", "en"}: value or null, and a key for each
                                  other language of NAME_LANGUAGES only when it has a
                                  name; one name at least
    synonyms                      {"zh", "ja", "en"}: list of values, and a key for each
                                  other language only when its list is not empty
    descriptions                  {"zh", "ja", "en"}: value or null
    danbooru_tag, usage_count        value or null; the count is an integer
    tag_aliases                   list of values
    search_forms                  list of strings

A value is {"value", "source", "origin": "source" | "ai" | "manual",
"confirmed_by": "ai" | "user" | null} and, where they apply, "original",
"article_url" and "revision".

A record holds what was researched or judged about an entry, apart from the
entry and joined to it by "id". An entry has at most one. Records of the kind
"creators" belong to entries of the domain "visual-creators", the others to
entries of other domains. All fields of its kind are present:
    id                            string, the id of the entry
    visual_traits                 {"zh", "ja", "en"}: record value holding what is
                                  visible, or null. A style has one language at
                                  least, and so has a creator except as said below.
                                  A term may lack all texts: then it is unverified
    historical_background         {"zh", "ja", "en"}: record value holding why it
                                  looks that way: the materials, equipment, process,
                                  limits or circumstances behind the visible traits;
                                  null in all languages or in none
    original_name                 null, or a record value holding the name in the
                                  language of the place of origin, with one more
                                  field "language": its code, such as "ko", never
                                  Chinese, Japanese or English
    source_quotes                 list of {"field": one of QUOTED_FIELDS, "url",
                                  "language", "quote", "reason"}: the passage of a
                                  page that supports the field, word for word in the
                                  language of the page, at most 300 characters, or
                                  the reason why there is none; the other is null.
                                  "url" is among the references of the field in some
                                  language. Empty when nothing was collected
    source_paraphrase             list of {"field", "url", "language", "text"}: what a
                                  page says, restated in the language of the page, at
                                  most 300 characters. It is no quote and must be
                                  shown as a paraphrase. "source_quotes" holds an
                                  item with this field and url whose reason is "reuse
                                  not allowed". Empty when nothing was collected
and in the kind "styles" only:
    common                        boolean, true for a common style
    families                      record value holding a list of family ids, never empty
    conditions                    null when not assessed, else {"zh", "ja", "en"}:
                                  record value holding a list of texts, empty in
                                  every language when the style has no necessary
                                  condition, otherwise in none
    techniques                    list of record values, each holding the id of an
                                  entry in the group "technique", never that of the
                                  record itself
    creators                      list of record values, each holding the id of an
                                  entry of "visual-creators"
and in the kind "creators" only:
    role                          list of record values, each holding an id of ROLES;
                                  empty when nobody has judged it
    created                       list of record values, each holding the id of a
                                  technique or named piece that the creator
                                  originated or designed, never that of a creator.
                                  It may have one more field "credit_note": a text in
                                  Chinese on who shares, limits or disputes the
                                  credit. The other direction is not stored
and in the kind "terms" only:
    regional_form_of              list of record values, each holding the id of the
                                  generic word that this one is the version of one
                                  region of, such as thatched roof for Gassho-zukuri.
                                  "verified_by" is never null here. The generic word
                                  has a record of the kind "terms" too, and is itself
                                  no regional form. The other direction is not stored
    regions                       list of record values, each holding the id of a region
    periods                       list of record values, each holding {"name": text or
                                  null, "from", "to": year or null, "region": id,
                                  "kind", "years_from"}, with years as in the catalogue.
                                  "name" is the dynasty or era, null when the source
                                  gives only years. "kind" is "in-use", the time in
                                  which the colour came into use, not how long it was
                                  used, which needs "to"; or "fashion", the time it was
                                  in vogue, which needs "from". "years_from" is
                                  "source", or "period-table" for years that only bound
                                  the true ones, those of a century included
    cultural_meaning, name_origin {"zh", "ja", "en"}: record value holding what the colour
                                  stands for, or where its name comes from; null in all
                                  languages or in none
    reference_colour              record value holding an approximate "#RRGGBB", or null.
                                  Only a colour name that is no combination has one
    readings                      list of record values, each holding a romanised reading,
                                  with one more field "language", that of the name it
                                  reads: one of READING_LANGUAGES
    colour_sets                   list of record values, one for each account of the
                                  colours in a combination, each holding an ordered list
                                  of {"colour": id of a colour name or null, "wording":
                                  what the source calls it, "role": text or null}. Only
                                  a combination has any
A colour name is an entry in COLOUR_CATEGORY, a combination one in COMBINATION_CATEGORY,
by its own subcategory or by a secondary one.
The traits of a creator may be null in every language when "created" or "role" is
not empty. Without traits and creations, one of MAKER_ROLES leaves it unverified.

A record value is {"value", "source", "origin": as in a value,
"verified_by": "ai" | "user" | null, "references": [reference],
"origin_language_note": text or null}. A null "verified_by" means unverified.
"references" is never empty when "verified_by" is "ai", unless the value itself
is an empty list. The note says why no source in the language of the subject's
place of origin was usable. A reference is {"title", "url", "language",
"retrieved"}, all texts: a language code such as "ja", and a date. The "url" of a
printed book has the form of BOOK_ADDRESS, and its "title" is that of the book. The
references of an unverified value name only the books that it rests on, except in the
fields of COLOUR_FIELDS, where they name every page.

A type record holds what makes an entry a stock character. It is no record in the
sense above: it is kept apart, and may stand beside the record that the entry has.
Its entry has an origin, a subcategory of the domain "stock-characters", as its own
subcategory or as a secondary one. All fields are present, and any may be empty:
    id                            string, the id of the entry
    roles                         list of record values, each holding an id of TYPE_ROLES
    genres                        list of record values, each holding an id of TYPE_GENRES
    personality                   {"zh", "ja", "en"}: record value or null, holding the
                                  personality and conduct. As in every text of a type,
                                  the Chinese one is there when another one is
    looks                         list of usual looks, each {"period", "text"}:
                                  "period" is {"zh", "ja", "en"}: the period or kind of
                                  work, a plain text or null; "text" is {"zh", "ja",
                                  "en"}: record value or null. Both have the same
                                  languages, Chinese always among them. The check of
                                  the text covers its period
    variations                    {"zh", "ja", "en"}: record value or null, holding what
                                  may be changed
    expectation                   {"zh", "ja", "en"}: record value or null, holding the
                                  story role and what an audience expects
    broader                       list of record values, each holding the id of a broader
                                  type. They form no cycle. The other direction is not
                                  stored
    similar                       list of record values, each holding the id of a similar
                                  type. The link is stored on one of the two only
Every linked entry has a type record, and two types have one relation at most. An
unverified value of a type record names all its references, not only books.

The local Danbooru wiki file is not part of the folder. Its rows are
{"tag", **value} with an English description. A value joined from it is not part
of the dataset: it is unconfirmed and carries "local_only": true.
"""

import graphlib
import hashlib
import json
import re
import unicodedata
from contextlib import contextmanager
from dataclasses import dataclass
from pathlib import Path

LANGUAGES = ("zh", "ja", "en")  # of the long texts; every entry has these keys in its names too
NAME_LANGUAGES = (*LANGUAGES, "ko")  # of names and synonyms, in the order of display
CREATOR_DOMAIN = "visual-creators"
TYPE_DOMAIN = "stock-characters"
STYLE_CATEGORY = "style"
GROUPS = ("technique", "style", "concept")
ROLES = {  # id -> its Chinese label
    "artist": "藝術家", "architect": "建築師", "interior-designer": "室內設計師", "product-designer": "產品設計師",
    "fashion-designer": "時尚設計師", "studio": "工作室", "group": "團體", "inventor": "發明者", "theorist": "理論家",
    "publisher": "出版者", "producer": "製作者", "company": "公司",
}
MAKER_ROLES = {  # those whose holders make pictures or objects
    "artist", "architect", "interior-designer", "product-designer", "fashion-designer", "studio", "group",
}
TYPE_ROLES = {  # id -> its Chinese label, in the order of display
    "lead": "主角", "ally": "夥伴與導師", "opponent": "對手", "love": "戀愛對象", "comic": "搞笑", "bystander": "旁人",
}
TYPE_GENRES = {
    "school": "校園", "everyday": "家庭與職場", "crime": "犯罪", "wuxia": "江湖武俠", "court": "宮廷權貴",
    "fantasy": "奇幻神怪", "scifi": "科幻與超級英雄", "history": "歷史與戰爭",
}
TYPE_TEXTS = ("personality", "variations", "expectation")
COLOUR_CATEGORY = "colour-name"
COMBINATION_CATEGORY = "colour-combination"
READING_LANGUAGES = ("zh", "ja", "ko")
COLOUR_TEXTS = ("cultural_meaning", "name_origin")
COLOUR_LISTS = ("regions", "periods", "readings", "colour_sets")
COLOUR_FIELDS = (*COLOUR_LISTS, *COLOUR_TEXTS, "reference_colour")  # of a term
PERIOD_FIELDS = {"name", "from", "to", "region", "kind", "years_from"}
MEMBER_FIELDS = {"colour", "wording", "role"}
QUOTED_FIELDS = ("visual_traits", "historical_background", "conditions", *COLOUR_TEXTS, "regions", "periods")
QUOTE_LIMIT = 300  # characters, also of a paraphrase
# A page of a printed book: its ISBN-13 and the printed page number.
BOOK_ADDRESS = re.compile("urn:isbn:(97[89][0-9]{10})#page=([1-9][0-9]*)")
REUSE_BANNED = "reuse not allowed"  # the reason of a missing quote that a paraphrase may stand in for


class DatasetError(Exception):
    """The dataset cannot be used; `file` is the missing or damaged file."""

    def __init__(self, file, reason):
        super().__init__(f"{file}: {reason}")
        self.file = file


@dataclass(frozen=True)
class Dataset:
    entries: dict  # id -> entry, descriptions joined
    domain_entries: dict  # domain id -> ids of its own and its referenced entries, and of those with an origin in it
    catalogue: dict
    sources: dict
    excluded: dict  # normalised tag -> reason
    held: set  # normalised tags
    retired: set  # ids
    successors: dict  # retired id -> id of the entry it was merged into; one merged into none is absent
    records: dict  # entry id -> its record; an entry without one is absent
    families: dict  # family id -> its name, in catalogue order
    groups: dict  # id of each subcategory of a category "style" -> its group; empty when the dataset has none
    types: dict  # entry id -> its type record; an entry that is no type is absent
    regions: dict  # region id -> region, in catalogue order
    periods: dict  # period id -> period, in catalogue order


def normalise(text):
    """The form in which queries, names and tags are compared; any run of spaces and underscores is one space."""
    return " ".join(unicodedata.normalize("NFKC", text).lower().replace("_", " ").split())


def entry_groups(entry, groups):
    """Return the set of groups `entry` is in; `groups` is that of its Dataset."""
    places = [entry["subcategory"], *entry["secondary_categories"]]
    return {groups[place["value"]] for place in places if place["value"] in groups}


def is_within(entry, category):
    """Return whether the subcategory of `entry`, or a secondary one, is in the category with this id."""
    places = [entry["subcategory"], *entry["secondary_categories"]]
    return any(place["value"].split("/")[0] == category for place in places)


def quoted_values(record, field):
    """Return the record values that `record` has in `field`, one of QUOTED_FIELDS that its kind may lack."""
    content = record.get(field) or []
    return [value for value in (content.values() if type(content) is dict else content) if value]


def check_colour_value(field, content, entry, regions):
    """Raise ValueError unless `content` can be a value of `field`, one of COLOUR_FIELDS, for `entry`.

    `regions` holds the known region ids. Whether the members of a combination
    are entries is for the caller to check.
    """
    is_combination = is_within(entry, COMBINATION_CATEGORY)
    if field == "regions":
        _check(content in regions, f"unknown region {content!r}")
    elif field == "periods":
        _check_period(content, regions)
    elif field == "reference_colour":
        _check(re.fullmatch("#[0-9A-F]{6}", content), f"{content!r} is not of the form #RRGGBB")
        is_colour = is_within(entry, COLOUR_CATEGORY) and not is_combination
        _check(is_colour, f"{entry['id']} is a combination or no colour name, so it has no reference colour")
    elif field == "colour_sets":
        _check(is_combination, f"{entry['id']} is not in {COMBINATION_CATEGORY}, so it has no member colours")
        _check_content(content, list)
        _check(content, "a combination without colours")
        for member in content:
            _check(member.keys() == MEMBER_FIELDS, f"a member colour needs exactly {sorted(MEMBER_FIELDS)}")
            _check_content(member["wording"])
            for name in ("colour", "role"):
                if member[name] is not None:
                    _check_content(member[name])
    else:
        _check_content(content)


def _check_period(period, regions):
    _check(period.keys() == PERIOD_FIELDS, f"a period needs exactly {sorted(PERIOD_FIELDS)}")
    if period["name"] is not None:
        _check_content(period["name"])
    _check(period["region"] in regions, f"unknown region {period['region']!r}")
    _check(period["years_from"] in ("source", "period-table"), f"unknown years_from {period['years_from']!r}")
    _check_years(period["from"], period["to"])
    needed = {"in-use": "to", "fashion": "from"}
    _check(period["kind"] in needed, f"unknown kind {period['kind']!r}")
    end = needed[period["kind"]]
    _check(period[end] is not None, f"a period of the kind {period['kind']} needs {end!r}")


def _check_years(first, last):
    for year in (first, last):
        _check(year is None or (type(year) is int and year != 0), f"{year!r} is no year")
    _check(first is None or last is None or first <= last, f"the year {first} is after {last}")


def name_languages(keyed):
    """Return the name languages that are keys of `keyed`, the names or synonyms of an entry, in list order."""
    return [language for language in NAME_LANGUAGES if language in keyed]


def may_lack_traits(roles, created):
    """Return whether a creator with these role ids and created entries needs no trait text to be verified."""
    return bool(created) or (bool(roles) and MAKER_ROLES.isdisjoint(roles))


def load(root, local_wiki=None):
    """Return the Dataset in folder `root`, or raise DatasetError.

    `local_wiki` is the path of the optional local wiki file. It fills English
    descriptions that are empty; when it does not exist they stay empty.
    """
    version, files = _read_verified(Path(root))
    with _blaming("sources.json"):
        sources = json.loads(files["sources.json"])
        for source in sources.values():
            _check_source(source)
    with _blaming("catalogue.json"):
        catalogue = json.loads(files["catalogue.json"])
        category_files = [
            (domain["id"], category, files[category["file"]])
            for domain in catalogue["domains"]
            for category in domain["categories"]
        ]
        reference_files = {
            domain["id"]: files[f"{domain['id']}-references.jsonl"]
            for domain in catalogue["domains"]
        }
        description_files = {path: files[path] for path in catalogue["description_files"]}
        origins = {
            subcategory["id"]
            for domain in catalogue["domains"]
            if domain["id"] == TYPE_DOMAIN
            for category in domain["categories"]
            for subcategory in category["subcategories"]
        }
        category_ids = {domain["id"]: _category_ids(domain) | origins for domain in catalogue["domains"]}
        groups = _groups(catalogue)
        record_files, families, types_file, regions, periods = {}, {}, None, {}, {}
        if version > 1:
            record_files = {kind: catalogue["record_files"][kind] for kind in ("styles", "terms", "creators")}
            record_texts = {kind: files[path] for kind, path in record_files.items()}
            families = {family["id"]: family["name"] for family in catalogue["families"]}
            types_file = catalogue["record_files"].get("types")
            types_text = files[types_file] if types_file else ""
            regions, periods = _colour_tables(catalogue)

    entries = {}
    domain_entries = {domain: set() for domain in reference_files}
    for domain, category, text in category_files:
        with _blaming(category["file"]):
            for entry in _rows(text):
                _check_entry(entry, domain, category, category_ids[domain], sources)
                _check(entry["id"] not in entries, f"{entry['id']} occurs twice")
                entries[entry["id"]] = entry
                domain_entries[domain].add(entry["id"])
                if _has_origin(entry, origins):
                    domain_entries[TYPE_DOMAIN].add(entry["id"])

    for domain, text in reference_files.items():
        with _blaming(f"{domain}-references.jsonl"):
            for row in _rows(text):
                home = entries[row["id"]]["domain"]
                _check(home == row["domain"], f"{row['id']} belongs to {home}")
                domain_entries[domain].add(row["id"])

    for path, text in description_files.items():
        with _blaming(path):
            for row in _rows(text):
                entry_id, language = row.pop("id"), row.pop("language")
                descriptions = entries[entry_id]["descriptions"]
                _check(descriptions[language] is None, f"{entry_id} already has a {language} description")
                _check_value(row, sources)
                descriptions[language] = row

    records = {}
    for kind, path in record_files.items():
        with _blaming(path):
            for record in _rows(record_texts[kind]):
                _check(record["id"] not in records, f"{record['id']} has two records")
                _check_record(record, kind, entries, families, groups, sources)
                if kind == "terms":
                    _check_colour_fields(record, entries, regions, sources)
                records[record["id"]] = record
            if kind == "terms":
                _check_regional_forms(records)

    types = {}
    if types_file:
        with _blaming(types_file):
            for record in _rows(types_text):
                _check(record["id"] not in types, f"{record['id']} has two type records")
                _check(_has_origin(entries[record["id"]], origins), f"{record['id']} is a type with no origin")
                _check_type(record, sources)
                types[record["id"]] = record
            _check_type_links(types)

    if local_wiki is not None and Path(local_wiki).exists():
        _join_local_wiki(Path(local_wiki), entries, sources)

    with _blaming("excluded.jsonl"):
        excluded = {normalise(row["tag"]): row["reason"] for row in _rows(files["excluded.jsonl"])}
    with _blaming("held.jsonl"):
        held = {normalise(row["tag"]) for row in _rows(files["held.jsonl"])}
    with _blaming("retired.jsonl"):
        rows = _rows(files["retired.jsonl"])
        retired = {row["id"] for row in rows}
        successors = {row["id"]: row["merged_into"] for row in rows if version > 1 and row["merged_into"]}
        for entry_id, successor in successors.items():
            _check(successor in entries, f"{entry_id} was merged into {successor}, which is no entry")
    return Dataset(
        entries, domain_entries, catalogue, sources, excluded, held, retired, successors, records, families, groups,
        types, regions, periods,
    )


@contextmanager
def _blaming(file):
    """Report any failure to read or interpret `file` as a DatasetError."""
    try:
        yield
    except (OSError, LookupError, TypeError, AttributeError, ValueError) as error:
        raise DatasetError(file, f"{type(error).__name__}: {error}") from error


def _check(condition, reason):
    if not condition:
        raise ValueError(reason)


def _read_verified(root):
    """Return the schema version and {path: text} for every file in the manifest."""
    with _blaming("manifest.json"):
        manifest = json.loads((root / "manifest.json").read_text(encoding="utf-8"))
        version = manifest["schema_version"]
        _check(version in (1, 3), "unsupported schema version")
        checksums = dict(manifest["files"])
    texts = {}
    for path, checksum in checksums.items():
        with _blaming(path):
            content = (root / path).read_bytes()
            _check(hashlib.sha256(content).hexdigest() == checksum, "checksum mismatch")
            texts[path] = content.decode("utf-8")
    return version, texts


def _rows(text):
    # Not splitlines(): it also splits at U+2028, which JSON strings may contain.
    return [json.loads(line) for line in text.removesuffix("\n").split("\n")] if text else []


def _category_ids(domain):
    return {category["id"] for category in domain["categories"]} | {
        subcategory["id"]
        for category in domain["categories"]
        for subcategory in category["subcategories"]
    }


def _groups(catalogue):
    groups = {
        subcategory["id"]: subcategory.get("group")
        for domain in catalogue["domains"]
        for category in domain["categories"]
        if category["id"] == STYLE_CATEGORY
        for subcategory in category["subcategories"]
    }
    if not any(groups.values()):
        return {}
    for subcategory_id, group in groups.items():
        _check(group in GROUPS, f"{subcategory_id} has an unknown group {group!r}")
    return groups


def _colour_tables(catalogue):
    """Return the regions and the periods of the catalogue, each by id."""
    regions, periods = ({row["id"]: row for row in catalogue[table]} for table in ("regions", "periods"))
    _check(len(regions) == len(catalogue["regions"]), "a region occurs twice")
    _check(len(periods) == len(catalogue["periods"]), "a period occurs twice")
    for region in regions.values():
        _check_content(region["name"]["zh"])
        _check_content(region["name"]["en"])
        wide = region["within"]
        _check(wide is None or regions[wide]["within"] is None, f"{region['id']} is within {wide!r}, no wide region")
    for period in periods.values():
        _check_content(period["name"]["zh"])
        _check_content(period["source"])
        _check(period["region"] in regions, f"{period['id']} has the unknown region {period['region']!r}")
        _check_content(period["from"], int)
        _check_content(period["to"], int)
        _check_years(period["from"], period["to"])
    return regions, periods


def _check_source(source):
    _check(source["name"], "a source has no name")
    source["url"], source["licence"], source["derived_from"]  # KeyError when absent
    _check(source.get("version") or source.get("retrieved"), f"{source['name']} has no version or date")


def _check_value(value, sources, kind=str):
    _check_content(value["value"], kind)
    _check_origin(value, sources)
    _check(value["confirmed_by"] in ("ai", "user", None), "unknown confirmed_by")


def _check_content(content, kind=str):
    _check(type(content) is kind, f"{content!r} is not of type {kind.__name__}")
    _check(kind is not str or content.strip(), "a value is blank")


def _check_origin(value, sources):
    _check(value["source"] in sources, f"unknown source {value['source']!r}")
    _check(value["origin"] in ("source", "ai", "manual"), f"unknown origin {value['origin']!r}")


def _check_entry(entry, domain, category, category_ids, sources):
    entry_id = entry["id"]
    _check(entry["domain"] == domain, f"{entry_id} is in the folder of another domain")
    for field, empty in (("names", None), ("synonyms", [])):
        unlisted = entry[field].keys() - set(NAME_LANGUAGES)
        _check(not unlisted, f"{entry_id} has {field} in the unlisted languages {sorted(unlisted)}")
        blank = [key for key, content in entry[field].items() if key not in LANGUAGES and content == empty]
        _check(not blank, f"{entry_id} has empty {field} keys {blank}")
    other = [language for language in name_languages(entry["names"]) if language not in LANGUAGES]
    names = [entry["names"][language] for language in (*LANGUAGES, *other)]
    _check(any(names), f"{entry_id} has no name in any language")

    optional = names + [entry["descriptions"][language] for language in LANGUAGES] + [entry["danbooru_tag"]]
    other = [language for language in name_languages(entry["synonyms"]) if language not in LANGUAGES]
    lists = [entry["synonyms"][language] for language in (*LANGUAGES, *other)]
    lists += [entry["tag_aliases"], entry["secondary_categories"]]
    for items in [*lists, entry["search_forms"]]:
        _check(type(items) is list, f"{entry_id}: {items!r} is not a list")
    values = [entry["category"], entry["subcategory"]]
    values += [value for value in optional if value is not None]
    values += [value for items in lists for value in items]
    for value in values:
        _check_value(value, sources)
    if entry["usage_count"] is not None:
        _check_value(entry["usage_count"], sources, kind=int)

    _check(entry["category"]["value"] == category["id"], f"{entry_id} is in the file of another category")
    subcategories = {subcategory["id"] for subcategory in category["subcategories"]}
    _check(entry["subcategory"]["value"] in subcategories, f"{entry_id} has an unknown subcategory")
    secondary = {value["value"] for value in entry["secondary_categories"]}
    _check(secondary <= category_ids, f"{entry_id} has an unknown secondary category")


def _check_record(record, kind, entries, families, groups, sources):
    record_id = record["id"]
    is_creator = entries[record_id]["domain"] == CREATOR_DOMAIN
    _check(is_creator == (kind == "creators"), f"{record_id} does not belong in the {kind} records")
    if is_creator:
        _check_creations(record, entries, sources)
    traits = [record["visual_traits"][language] for language in LANGUAGES]
    is_exempt = kind == "terms" or (is_creator and (record["role"] or record["created"]))
    _check(any(traits) or is_exempt, f"{record_id} has no trait text in any language")
    for value in traits:
        if value is not None:
            _check_record_value(value, sources)
    backgrounds = [record["historical_background"][language] for language in LANGUAGES]
    if any(backgrounds):
        _check(all(backgrounds), f"{record_id} has a historical background in some languages only")
        for value in backgrounds:
            _check_record_value(value, sources)
    original_name = record["original_name"]
    if original_name is not None:
        _check_record_value(original_name, sources)
        _check_content(original_name["language"])
        is_foreign = original_name["language"].split("-")[0] not in LANGUAGES
        _check(is_foreign, f"{record_id} has an original name in a language of the names")
    _check_content(record["source_quotes"], list)
    for item in record["source_quotes"]:
        _check_source_quote(item, record)
    _check_paraphrases(record)
    if kind == "terms":
        _check_content(record["regional_form_of"], list)
        for link in record["regional_form_of"]:
            _check_record_value(link, sources)
            _check(link["verified_by"], f"{record_id} has an unverified link to the generic word {link['value']}")
    if kind != "styles":
        return

    _check_content(record["common"], bool)
    _check_record_value(record["families"], sources, kind=list)
    family_ids = record["families"]["value"]
    _check(family_ids, f"{record_id} has no family")
    _check(set(family_ids) <= families.keys(), f"{record_id} has an unknown family")
    if record["conditions"] is not None:
        for language in LANGUAGES:
            _check_record_value(record["conditions"][language], sources, kind=list)
        filled = {bool(record["conditions"][language]["value"]) for language in LANGUAGES}
        _check(len(filled) == 1, f"{record_id} has conditions in some languages only")
    _check_content(record["techniques"], list)
    for technique in record["techniques"]:
        _check_record_value(technique, sources)
        technique_id = technique["value"]
        _check(technique_id != record_id, f"{record_id} is its own technique")
        _check("technique" in entry_groups(entries[technique_id], groups), f"{technique_id} is no technique")
    _check_content(record["creators"], list)
    for creator in record["creators"]:
        _check_record_value(creator, sources)
        _check(entries[creator["value"]]["domain"] == CREATOR_DOMAIN, f"{creator['value']} is no creator entry")


def _check_colour_fields(record, entries, regions, sources):
    record_id, entry = record["id"], entries[record["id"]]

    def check(field, value):
        check_colour_value(field, value["value"], entry, regions)
        _check_support(value, sources)

    for field in COLOUR_LISTS:
        _check_content(record[field], list)
        for value in record[field]:
            check(field, value)
    for field in COLOUR_TEXTS:
        texts = [record[field][language] for language in LANGUAGES]
        _check(all(texts) or not any(texts), f"{record_id} has a {field} in some languages only")
        for value in filter(None, texts):
            check(field, value)
    if record["reference_colour"] is not None:
        check("reference_colour", record["reference_colour"])
    for reading in record["readings"]:
        _check(reading["language"] in READING_LANGUAGES, f"{record_id} has a reading in {reading['language']!r}")
    for member in (member for account in record["colour_sets"] for member in account["value"] if member["colour"]):
        colour = member["colour"]
        _check(colour in entries, f"{record_id} has the unknown member colour {colour}")
        _check(is_within(entries[colour], COLOUR_CATEGORY), f"{colour}, a member colour of {record_id}, is no colour name")


def _check_creations(record, entries, sources):
    """Check the roles of a creator and the links to what it created."""
    for field in ("role", "created"):
        _check_content(record[field], list)
        for value in record[field]:
            _check_record_value(value, sources)
    for role in record["role"]:
        _check(role["value"] in ROLES, f"{record['id']} has an unknown role {role['value']!r}")
    for link in record["created"]:
        _check(entries[link["value"]]["domain"] != CREATOR_DOMAIN, f"{link['value']} is a creator, not a creation")
        if "credit_note" in link:
            _check_content(link["credit_note"])


def _check_regional_forms(records):
    """Check that every generic word named in `records` has a record of the kind terms and no generic word of its own."""
    for record in records.values():
        for link in record.get("regional_form_of", []):
            generic = records.get(link["value"], {})
            _check("regional_form_of" in generic, f"{link['value']} has no record of the kind terms")
            _check(not generic["regional_form_of"], f"{link['value']} is itself a regional form")


def _has_origin(entry, origins):
    return any(place["value"] in origins for place in (entry["subcategory"], *entry["secondary_categories"]))


def _check_type(record, sources):
    record_id = record["id"]
    for field, known in (("roles", TYPE_ROLES), ("genres", TYPE_GENRES)):
        _check_content(record[field], list)
        for mark in record[field]:
            _check_record_value(mark, sources)
            _check(mark["value"] in known, f"{record_id} has in {field} the unknown value {mark['value']!r}")
        given = [mark["value"] for mark in record[field]]
        _check(len(given) == len(set(given)), f"{record_id} has a value twice in {field}")
    for field in TYPE_TEXTS:
        _check_type_text(record[field], f"{field} of {record_id}", sources)
    _check_content(record["looks"], list)
    for look in record["looks"]:
        period, text = look["period"], look["text"]
        _check_type_text(text, f"look of {record_id}", sources)
        _check(text["zh"], f"look of {record_id} has no Chinese text")
        for language in LANGUAGES:
            is_paired = (period[language] is None) == (text[language] is None)
            _check(is_paired, f"look of {record_id} needs both period and text in {language}")
            if period[language] is not None:
                _check_content(period[language])
    for field in ("broader", "similar"):
        _check_content(record[field], list)
        for link in record[field]:
            _check_record_value(link, sources)


def _check_type_text(text, place, sources):
    values = [text[language] for language in LANGUAGES]
    _check(text["zh"] or not any(values), f"{place} has no Chinese text")
    for value in values:
        if value is not None:
            _check_record_value(value, sources)


def _check_type_links(types):
    """Check that links join two types, a pair once at most, and that no type is broader than itself."""
    pairs = set()
    for record_id, record in types.items():
        for link in [*record["broader"], *record["similar"]]:
            linked = link["value"]
            _check(linked in types, f"{record_id} is linked to {linked}, which has no type record")
            _check(linked != record_id, f"{record_id} is linked to itself")
            pair = frozenset((record_id, linked))
            _check(pair not in pairs, f"{record_id} and {linked} have two relations")
            pairs.add(pair)
    broader = {record_id: [link["value"] for link in record["broader"]] for record_id, record in types.items()}
    graphlib.TopologicalSorter(broader).prepare()  # CycleError, a ValueError, names the types of a cycle


def _check_source_quote(item, record):
    field, url, quote, reason = item["field"], item["url"], item["quote"], item["reason"]
    _check(field in QUOTED_FIELDS, f"a quote for the field {field!r}")
    cited = {page["url"] for value in quoted_values(record, field) for page in value["references"]}
    _check(url in cited, f"{record['id']} has a quote from {url}, which its {field} does not cite")
    _check_content(item["language"])
    _check((quote is None) != (reason is None), f"{record['id']} needs either a quote or a reason for {url}")
    _check_content(reason if quote is None else quote)
    _check(quote is None or len(quote) <= QUOTE_LIMIT, f"{record['id']} has a quote over {QUOTE_LIMIT} characters")


def _check_paraphrases(record):
    record_id, paraphrases = record["id"], record["source_paraphrase"]
    banned = {(item["field"], item["url"]) for item in record["source_quotes"] if item["reason"] == REUSE_BANNED}
    _check_content(paraphrases, list)
    for item in paraphrases:
        url, text = item["url"], item["text"]
        _check((item["field"], url) in banned, f"{record_id} has a paraphrase of {url}, but no {REUSE_BANNED!r} for it")
        _check_content(item["language"])
        _check_content(text)
        _check(len(text) <= QUOTE_LIMIT, f"{record_id} has a paraphrase over {QUOTE_LIMIT} characters")


def _check_record_value(value, sources, kind=str):
    """`kind` is str, or list for a list of texts."""
    content = value["value"]
    _check_content(content, kind)
    if kind is list:
        for text in content:
            _check_content(text)
    _check_support(value, sources)


def _check_support(value, sources):
    """Check everything in a record value but its content."""
    content, references = value["value"], value["references"]
    _check_origin(value, sources)
    _check(value["verified_by"] in ("ai", "user", None), "unknown verified_by")
    _check_content(references, list)
    for reference in references:
        for field in ("title", "url", "language", "retrieved"):
            _check_content(reference[field])
    _check(value["verified_by"] != "ai" or references or content == [], "verified by AI without references")
    if value["origin_language_note"] is not None:
        _check_content(value["origin_language_note"])


def _join_local_wiki(path, entries, sources):
    by_tag = {
        normalise(entry["danbooru_tag"]["value"]): entry
        for entry in entries.values()
        if entry["danbooru_tag"]
    }
    with _blaming(str(path)):
        for row in _rows(path.read_text(encoding="utf-8")):
            entry = by_tag.get(normalise(row.pop("tag")))
            _check_value(row, sources)
            if entry and entry["descriptions"]["en"] is None:
                entry["descriptions"]["en"] = {**row, "confirmed_by": None, "local_only": True}
