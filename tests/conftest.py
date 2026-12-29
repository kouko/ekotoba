"""Settings for all tests, also in the workers that run them in parallel."""

import hashlib
import json
import shutil
import sys
from pathlib import Path

import pytest

sys.dont_write_bytecode = True  # a __pycache__ would be a second level of folders in the skill folder

from ekotoba import cli  # noqa: E402 (only after the setting above)

FIXTURE = Path(__file__).parent / "fixtures" / "dataset"


def type_value(value, url=None):
    """A record value of a type; it is checked by AI when it has the `url` of a page."""
    page = {"title": "Invented page", "url": url, "language": "zh", "retrieved": "2026-12-30"}
    return {"value": value, "source": "ekotoba-research", "origin": "ai", "verified_by": "ai" if url else None,
            "references": [page] if url else [], "origin_language_note": None}


def type_record(entry_id, **fields):
    """A type record that is empty but for `fields`."""
    empty = {"zh": None, "ja": None, "en": None}
    return {"id": entry_id, "roles": [], "genres": [], "personality": empty, "looks": [], "variations": empty,
            "expectation": empty, "broader": [], "similar": [], **fields}


@pytest.fixture
def typed_dataset(tmp_path):
    """The fixture dataset with the domain stock-characters. All its texts are invented.

    ek-000201 武術宗師 has every field, the broader type ek-000202 and the similar
    type ek-000104, a word of another domain that has a record of its own.
    """
    root = Path(shutil.copytree(FIXTURE, tmp_path / "plugin" / "skills" / "visual-lexicon" / "data"))

    def rows(file):
        return [json.loads(line) for line in (root / file).read_text(encoding="utf-8").splitlines()]

    def write_rows(file, content):
        lines = [json.dumps(row, ensure_ascii=False) + "\n" for row in content]
        (root / file).write_text("".join(lines), encoding="utf-8")

    def judged(value):
        return {"value": value, "source": "ekotoba", "origin": "ai", "confirmed_by": None}

    catalogue = json.loads((root / "catalogue.json").read_text(encoding="utf-8"))
    origins = {"west-modern": ("歐美現代作品與大眾文化", "Modern Western works"), "general": ("跨文化或來源不明", "General")}
    catalogue["domains"].append({
        "id": "stock-characters", "name": {"zh": "角色典型", "en": "Stock characters"},
        "categories": [{
            "id": "stock-character", "name": {"zh": "角色典型", "en": "Stock characters"}, "holds": "types", "serves": {},
            "file": "stock-characters-stock-character.jsonl",
            "subcategories": [{"id": f"stock-character/{key}", "name": {"zh": zh, "en": en}}
                              for key, (zh, en) in origins.items()],
        }],
    })
    catalogue["record_files"]["types"] = "records-types.jsonl"
    (root / "catalogue.json").write_text(json.dumps(catalogue, ensure_ascii=False), encoding="utf-8")

    light = rows("visual-basics-light-colour.jsonl")
    next(row for row in light if row["id"] == "ek-000104")["secondary_categories"] = [judged("stock-character/west-modern")]
    write_rows("visual-basics-light-colour.jsonl", light)
    write_rows("stock-characters-stock-character.jsonl", [
        {"id": entry_id, "domain": "stock-characters", "category": judged("stock-character"),
         "subcategory": judged("stock-character/general"), "secondary_categories": [],
         "names": {"zh": judged(name), "ja": None, "en": None}, "synonyms": {"zh": [], "ja": [], "en": []},
         "descriptions": {"zh": None, "ja": None, "en": None}, "danbooru_tag": None, "tag_aliases": [],
         "usage_count": None, "search_forms": [name]}
        for entry_id, name in (("ek-000201", "武術宗師"), ("ek-000202", "世外高人"))
    ])
    write_rows("stock-characters-references.jsonl", [])
    page = "https://example.org/zh/master"
    write_rows("records-types.jsonl", [
        type_record("ek-000104"),
        type_record(
            "ek-000201", roles=[type_value("ally", page)], genres=[type_value("wuxia", page)],
            personality={"zh": type_value("沉著寡言。", page), "ja": None, "en": type_value("Calm and sparing of words.")},
            looks=[{"period": {"zh": "1970 年代功夫片", "ja": None, "en": "Kung fu films of the 1970s"},
                    "text": {"zh": type_value("白眉長鬚。", page), "ja": None, "en": type_value("White brows, long beard.")}},
                   {"period": {"zh": "現代動作片", "ja": None, "en": None},
                    "text": {"zh": type_value("素色便服。"), "ja": None, "en": None}}],
            variations={"zh": type_value("年齡與門派。", page), "ja": None, "en": None},
            expectation={"zh": type_value("會收主角為徒。", page), "ja": None, "en": None},
            broader=[type_value("ek-000202", page)], similar=[type_value("ek-000104")]),
        type_record("ek-000202"),
    ])
    files = sorted(path.name for path in root.iterdir() if path.name != "manifest.json")
    checksums = {file: hashlib.sha256((root / file).read_bytes()).hexdigest() for file in files}
    (root / "manifest.json").write_text(json.dumps({"schema_version": 3, "files": checksums}), encoding="utf-8")
    return root


@pytest.fixture(scope="session", autouse=True)
def unchanging():
    """The folders that `cli.load` reads once per worker: the shipped one, and those that a fixture adds.

    A fixture adds a folder only when nothing changes it afterwards. The tests
    share the loaded Dataset, so they must not change it either. Every other
    folder, and any folder with a local wiki file, is loaded on every call.
    """
    folders, kept, load = {cli.DATA}, {}, cli.load

    def load_once(root, local_wiki=None):
        if root not in folders or (local_wiki and Path(local_wiki).exists()):
            return load(root, local_wiki)
        if root not in kept:
            kept[root] = load(root)
        return kept[root]

    with pytest.MonkeyPatch.context() as patch:
        patch.setattr(cli, "load", load_once)
        yield folders
