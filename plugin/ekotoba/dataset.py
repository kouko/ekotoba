"""Load and check a dataset folder.

All files are UTF-8. A `.jsonl` file holds one JSON object per line, each line
ending in a newline; it may be empty. Paths are relative to the folder, with
forward slashes.

manifest.json     {"schema_version": 1, "files": {path: sha256 hex}}, covering
                  every other file of the dataset
catalogue.json    {"domains": [domain], "description_files": [path]}
    domain        {"id", "name": {"zh", "en"}, "categories": [category]}
    category      {"id", "name", "holds", "serves", "file",
                  "subcategories": [{"id", "name"} and optionally "holds"]}
                  a subcategory id is qualified: "scene/nature"
    holds         what belongs there, in English
    serves        {skill: what that skill uses the category for}
sources.json      {source id: {"name", "url", "licence", "derived_from": [source id],
                  and "version" or "retrieved"}}
                  every source id used by a value is listed, including those of
                  AI, manual and local wiki values; "url" and "licence" are null
                  for the project's own content
<domain>/<category>.jsonl   entries, in the file its category names
<domain>/references.jsonl   {"domain", "id"}: an entry of another domain, with
                  that entry's home domain; present for every domain
descriptions/<source>.jsonl {"id", "language", **value}: a description kept
                  apart for its licence; the entry's own field is null
excluded.jsonl    {"tag", "reason"}
held.jsonl        {"tag"}: awaiting exclusion review
retired.jsonl     {"id"}

An entry has these fields, all present:
    id, domain                    strings
    category, subcategory         value holding a catalogue id
    secondary_categories          list of values holding catalogue ids
    names, descriptions           {"zh", "ja", "en"}: value or null; one name at least
    synonyms                      {"zh", "ja", "en"}: list of values
    anime_tag, usage_count        value or null; the count is an integer
    tag_aliases                   list of values
    search_forms                  list of strings

A value is {"value", "source", "origin": "source" | "ai" | "manual",
"confirmed_by": "ai" | "user" | null} and, where they apply, "original",
"article_url" and "revision".

The local Danbooru wiki file is not part of the folder. Its rows are
{"tag", **value} with an English description. A value joined from it is not part
of the dataset: it is unconfirmed and carries "local_only": true.
"""

import hashlib
import json
import unicodedata
from contextlib import contextmanager
from dataclasses import dataclass
from pathlib import Path

LANGUAGES = ("zh", "ja", "en")


class DatasetError(Exception):
    """The dataset cannot be used; `file` is the missing or damaged file."""

    def __init__(self, file, reason):
        super().__init__(f"{file}: {reason}")
        self.file = file


@dataclass(frozen=True)
class Dataset:
    entries: dict  # id -> entry, descriptions joined
    domain_entries: dict  # domain id -> ids of its own and its referenced entries
    catalogue: dict
    sources: dict
    excluded: dict  # normalised tag -> reason
    held: set  # normalised tags
    retired: set  # ids


def normalise(text):
    """The form in which queries, names and tags are compared; any run of spaces and underscores is one space."""
    return " ".join(unicodedata.normalize("NFKC", text).lower().replace("_", " ").split())


def load(root, local_wiki=None):
    """Return the Dataset in folder `root`, or raise DatasetError.

    `local_wiki` is the path of the optional local wiki file. It fills English
    descriptions that are empty; when it does not exist they stay empty.
    """
    files = _read_verified(Path(root))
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
            domain["id"]: files[f"{domain['id']}/references.jsonl"]
            for domain in catalogue["domains"]
        }
        description_files = {path: files[path] for path in catalogue["description_files"]}
        category_ids = {domain["id"]: _category_ids(domain) for domain in catalogue["domains"]}

    entries = {}
    domain_entries = {domain: set() for domain in reference_files}
    for domain, category, text in category_files:
        with _blaming(category["file"]):
            for entry in _rows(text):
                _check_entry(entry, domain, category, category_ids[domain], sources)
                _check(entry["id"] not in entries, f"{entry['id']} occurs twice")
                entries[entry["id"]] = entry
                domain_entries[domain].add(entry["id"])

    for domain, text in reference_files.items():
        with _blaming(f"{domain}/references.jsonl"):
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

    if local_wiki is not None and Path(local_wiki).exists():
        _join_local_wiki(Path(local_wiki), entries, sources)

    with _blaming("excluded.jsonl"):
        excluded = {normalise(row["tag"]): row["reason"] for row in _rows(files["excluded.jsonl"])}
    with _blaming("held.jsonl"):
        held = {normalise(row["tag"]) for row in _rows(files["held.jsonl"])}
    with _blaming("retired.jsonl"):
        retired = {row["id"] for row in _rows(files["retired.jsonl"])}
    return Dataset(entries, domain_entries, catalogue, sources, excluded, held, retired)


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
    """Return {path: text} for every file in the manifest."""
    with _blaming("manifest.json"):
        manifest = json.loads((root / "manifest.json").read_text(encoding="utf-8"))
        _check(manifest["schema_version"] == 1, "unsupported schema version")
        checksums = dict(manifest["files"])
    texts = {}
    for path, checksum in checksums.items():
        with _blaming(path):
            content = (root / path).read_bytes()
            _check(hashlib.sha256(content).hexdigest() == checksum, "checksum mismatch")
            texts[path] = content.decode("utf-8")
    return texts


def _rows(text):
    # Not splitlines(): it also splits at U+2028, which JSON strings may contain.
    return [json.loads(line) for line in text.removesuffix("\n").split("\n")] if text else []


def _category_ids(domain):
    return {category["id"] for category in domain["categories"]} | {
        subcategory["id"]
        for category in domain["categories"]
        for subcategory in category["subcategories"]
    }


def _check_source(source):
    _check(source["name"], "a source has no name")
    source["url"], source["licence"], source["derived_from"]  # KeyError when absent
    _check(source.get("version") or source.get("retrieved"), f"{source['name']} has no version or date")


def _check_value(value, sources, kind=str):
    content = value["value"]
    _check(type(content) is kind, f"{content!r} is not of type {kind.__name__}")
    _check(kind is not str or content.strip(), "a value is blank")
    _check(value["source"] in sources, f"unknown source {value['source']!r}")
    _check(value["origin"] in ("source", "ai", "manual"), f"unknown origin {value['origin']!r}")
    _check(value["confirmed_by"] in ("ai", "user", None), "unknown confirmed_by")


def _check_entry(entry, domain, category, category_ids, sources):
    entry_id = entry["id"]
    _check(entry["domain"] == domain, f"{entry_id} is in the folder of another domain")
    names = [entry["names"][language] for language in LANGUAGES]
    _check(any(names), f"{entry_id} has no name in any language")

    optional = names + [entry["descriptions"][language] for language in LANGUAGES] + [entry["anime_tag"]]
    lists = [entry["synonyms"][language] for language in LANGUAGES]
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


def _join_local_wiki(path, entries, sources):
    by_tag = {
        normalise(entry["anime_tag"]["value"]): entry
        for entry in entries.values()
        if entry["anime_tag"]
    }
    with _blaming(str(path)):
        for row in _rows(path.read_text(encoding="utf-8")):
            entry = by_tag.get(normalise(row.pop("tag")))
            _check_value(row, sources)
            if entry and entry["descriptions"]["en"] is None:
                entry["descriptions"]["en"] = {**row, "confirmed_by": None, "local_only": True}
