"""Build the dataset folder from claims and stored decisions.

The result depends only on the arguments: the build uses no network, clock or
environment, and the order of claims, rows and lists never changes the output.
`ekotoba.dataset` defines the output format.

A claim is one fact read from a source, a dict of
    key           the anime tag, or an authored key for a term without one
    field         "names", "synonyms" or "descriptions", each with a language;
                  "anime_tag", "tag_aliases" or "usage_count"
    language      "zh", "ja" or "en"; absent or null for the last three fields
    value         the source's own text, or an integer for "usage_count"
    source        source id
    article_url, revision   optional
A source makes at most one claim per key for each field other than "synonyms"
and "tag_aliases". Claims for a key that is not selected are ignored once
their field and source are checked.

The inputs folder holds these files. Keys and tags are compared after
`normalise`, so "wet_clothes" and "wet clothes" are the same.

sources.json      {"sources": {source id: source}, "priority": {field: [source id]}}
    source        a source of the output format, and optionally
                  "separate_descriptions": true to keep its descriptions in
                  descriptions/<source id>.jsonl
    priority      first source wins; fields are "names.zh", "descriptions.zh",
                  "anime_tag" and so on. "names.*" also ranks synonyms. A claim
                  whose source is not listed for its field fails the build
categories.json   {"domains": [domain]} of the output format, without "file"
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

A selected key that is excluded or held gets no entry.
"""

import hashlib
import json
import tempfile
from operator import itemgetter
from pathlib import Path

from opencc import OpenCC

from ekotoba.dataset import LANGUAGES, load, normalise

STATUSES = ("selected", "rejected", "review", "retired")
TEXT_FIELDS = ("names", "synonyms", "descriptions")
TAG_FIELDS = ("anime_tag", "tag_aliases", "usage_count")
LIST_FIELDS = ("synonyms", "tag_aliases")

# Script and character variants only; the "p" configurations also replace words.
_to_traditional = OpenCC("s2tw").convert
_to_simplified = OpenCC("tw2s").convert


class BuildError(Exception):
    """The inputs or claims contradict each other or are incomplete."""


def build(inputs, claims, out):
    """Write the dataset folder `out`; on any failure `out` stays as it was."""
    inputs = Path(inputs)
    register = _read_json(inputs / "sources.json")
    sources = register["sources"]
    catalogue = _catalogue(_read_json(inputs / "categories.json"))
    selection = _read_selection(inputs / "selection.jsonl")
    decisions = _read_decisions(inputs / "decisions.jsonl", sources)
    exclusions = _read_rows(inputs / "exclusions.jsonl")
    excluded = {normalise(row["tag"]) for row in exclusions}
    held = [row for row in _read_rows(inputs / "held.jsonl") if normalise(row["tag"]) not in excluded]
    blocked = excluded | {normalise(row["tag"]) for row in held}

    selected = {
        normalise(row["key"]): row["id"]
        for row in selection
        if row["status"] == "selected" and normalise(row["key"]) not in blocked
    }
    claims_by_key = _group_claims(claims, register, selected, blocked)
    entries = [
        _entry(entry_id, key, decisions.get(key), claims_by_key[key])
        for key, entry_id in sorted(selected.items(), key=lambda item: item[1])
        if not _has_blocked_tag(claims_by_key[key], blocked)
    ]
    _check_tags_unique(entries)

    files = {
        "excluded.jsonl": _lines({"tag": row["tag"], "reason": row["reason"]} for row in _by_tag(exclusions)),
        "held.jsonl": _lines({"tag": row["tag"]} for row in _by_tag(held)),
        "retired.jsonl": _lines(
            {"id": entry_id} for entry_id in sorted(row["id"] for row in selection if row["status"] == "retired")
        ),
        "sources.json": _document({
            source_id: {name: value for name, value in source.items() if name != "separate_descriptions"}
            for source_id, source in sources.items()
        }),
    }
    separate = {source_id for source_id, source in sources.items() if source.get("separate_descriptions")}
    description_files = _split_descriptions(entries, separate)
    files.update(description_files)
    files.update(_category_files(entries, catalogue))
    files["catalogue.json"] = _document({**catalogue, "description_files": sorted(description_files)})
    _replace(Path(out), files)


# Reading the inputs


def _read_json(path):
    return json.loads(path.read_text(encoding="utf-8"))


def _read_rows(path):
    # Not splitlines(): it also splits at U+2028, which JSON strings may contain.
    return [json.loads(line) for line in path.read_text(encoding="utf-8").split("\n") if line.strip()]


def _check(condition, reason):
    if not condition:
        raise BuildError(reason)


def _check_unique(names, what):
    seen = set()
    for name in names:
        _check(name not in seen, f"{what} {name!r} occurs twice")
        seen.add(name)


def _read_selection(path):
    rows = _read_rows(path)
    for row in rows:
        _check(row["status"] in STATUSES, f"{row['key']} has the unknown status {row['status']!r}")
        _check(row["id"] or row["status"] in ("rejected", "review"), f"{row['key']} has no id")
    _check_unique((row["id"] for row in rows if row["id"]), "id")
    # A key may return with a new id after its old id was retired.
    _check_unique((normalise(row["key"]) for row in rows if row["status"] != "retired"), "selection key")
    return rows


def _read_decisions(path, sources):
    rows = _read_rows(path)
    _check_unique((normalise(row["key"]) for row in rows), "decision key")
    for row in rows:
        for source in [row.get("source"), *row.get("derived_from", [])]:
            _check(source is None or source in sources, f"{row['key']} has the unknown source {source!r}")
        _check(
            len(row.get("secondary_categories", [])) <= 2 or row.get("exception_reason"),
            f"{row['key']} has more than two secondary categories and no reason",
        )
    return {normalise(row["key"]): row for row in rows}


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
                        "file": f"{domain['id']}/{category['id']}.jsonl",
                        "subcategories": sorted(category["subcategories"], key=by_id),
                    }
                    for category in sorted(domain["categories"], key=by_id)
                ],
            }
            for domain in sorted(categories["domains"], key=by_id)
        ]
    }


# Merging the claims


def _group_claims(claims, register, selected, blocked):
    """Return {key: {(field, language): claims, best source first}} for the selected keys."""
    grouped = {key: {} for key in selected}
    for claim in claims:
        key, field, language, source = normalise(claim["key"]), claim["field"], claim.get("language"), claim["source"]
        _check(source in register["sources"], f"{key} has a claim from the unknown source {source!r}")
        known = (field in TEXT_FIELDS and language in LANGUAGES) or (field in TAG_FIELDS and language is None)
        _check(known, f"{key} has a claim for the unknown field {field!r}, language {language!r}")
        ranked = "names" if field == "synonyms" else field
        slot = f"{ranked}.{language}" if language else ranked
        _check(source in register["priority"].get(slot, []), f"{key}: source {source!r} has no priority for {slot}")
        if field == "tag_aliases" and key in blocked:
            alias = claim["value"]
            _check(normalise(alias) in blocked, f"{alias!r}, an alias of the excluded or held {key!r}, is not listed")
        if key not in grouped:
            continue
        if field in ("names", "synonyms", "tag_aliases") and normalise(claim["value"]) in blocked:
            continue
        rank = register["priority"][slot].index(source)
        grouped[key].setdefault((field, language), []).append((rank, json.dumps(claim, sort_keys=True), claim))

    for key, fields in grouped.items():
        for (field, language), ranked_claims in fields.items():
            ordered = {text: claim for _, text, claim in sorted(ranked_claims, key=lambda item: item[:2])}
            fields[field, language] = list(ordered.values())
            if field not in LIST_FIELDS:
                what = f"{key}: {field} {language or ''}".rstrip()
                _check_unique((claim["source"] for claim in ordered.values()), f"{what} from source")
    return grouped


def _has_blocked_tag(fields, blocked):
    return any(normalise(claim["value"]) in blocked for claim in fields.get(("anime_tag", None), []))


def _entry(entry_id, key, decision, fields):
    decision = decision or {}
    for name in ("category", "subcategory", "domain", "source", "origin"):
        _check(decision.get(name), f"{key} has no {name} in its decision")

    def first(field, language=None):
        claims = fields.get((field, language))
        return _value(claims[0], language) if claims else None

    def category(value):
        return {"value": value, "source": decision["source"], "origin": decision["origin"], "confirmed_by": None}

    tags = [normalise(claim["value"]) for claim in fields.get(("anime_tag", None), [])]
    _check(len(set(tags)) <= 1, f"{key} has more than one anime tag: {', '.join(tags)}")
    names = {language: first("names", language) for language in LANGUAGES}
    _check(any(names.values()), f"{key} has no name")
    synonyms = {}
    for language in LANGUAGES:
        others = fields.get(("names", language), [])[1:] + fields.get(("synonyms", language), [])
        synonyms[language] = _distinct([_value(claim, language) for claim in others], names[language])
    anime_tag = first("anime_tag")
    chinese = [value for value in [names["zh"], *synonyms["zh"]] if value]
    return {
        "id": entry_id,
        "domain": decision["domain"],
        "category": category(decision["category"]),
        "subcategory": category(decision["subcategory"]),
        "secondary_categories": [category(value) for value in sorted(decision.get("secondary_categories", []))],
        "names": names,
        "synonyms": synonyms,
        "descriptions": {language: first("descriptions", language) for language in LANGUAGES},
        "anime_tag": anime_tag,
        "tag_aliases": _distinct([_value(claim) for claim in fields.get(("tag_aliases", None), [])], anime_tag),
        "usage_count": first("usage_count"),
        "search_forms": list(dict.fromkeys(form for value in chinese for form in _search_forms(value))),
    }


def _value(claim, language=None):
    """Return the output value of a claim; Chinese text becomes Traditional."""
    text = claim["value"]
    shown = _to_traditional(text) if language == "zh" else text
    value = {"value": shown, "source": claim["source"], "origin": "source", "confirmed_by": None}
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
        for value in filter(None, [entry["anime_tag"], *entry["tag_aliases"]]):
            owner = owners.setdefault(normalise(value["value"]), entry["id"])
            _check(owner == entry["id"], f"anime tag {value['value']!r} belongs to both {owner} and {entry['id']}")


# Writing the output


def _by_tag(rows):
    return sorted(rows, key=lambda row: (row["tag"], row.get("reason") or ""))


def _lines(rows):
    return "".join(json.dumps(row, ensure_ascii=False) + "\n" for row in rows)


def _document(content):
    return json.dumps(content, ensure_ascii=False, indent=2, sort_keys=True) + "\n"


def _split_descriptions(entries, separate):
    """Move descriptions of the `separate` sources out of the entries; return {path: text}."""
    rows = {}
    for entry in entries:
        for language, value in entry["descriptions"].items():
            if value and value["source"] in separate:
                rows.setdefault(value["source"], []).append({"id": entry["id"], "language": language, **value})
                entry["descriptions"][language] = None
    return {f"descriptions/{source}.jsonl": _lines(source_rows) for source, source_rows in rows.items()}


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
    files = {path: _lines(category_entries) for path, category_entries in rows.values()}
    files.update({f"{domain['id']}/references.jsonl": "" for domain in catalogue["domains"]})
    return files


def _replace(out, files):
    """Write and check `files` in a temporary folder, then put it in place of `out`."""
    out.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory(prefix=f".{out.name}-", dir=out.parent) as temporary:
        new, old = Path(temporary, "new"), Path(temporary, "old")
        checksums = {}
        for path, text in files.items():
            content = text.encode("utf-8")
            checksums[path] = hashlib.sha256(content).hexdigest()
            (new / path).parent.mkdir(parents=True, exist_ok=True)
            (new / path).write_bytes(content)
        (new / "manifest.json").write_bytes(_document({"schema_version": 1, "files": checksums}).encode("utf-8"))
        load(new)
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
