"""The committed dataset in plugin/data, as it ships.

A text that sexualises minors is known here only by its hash and never appears
in this file or in a failure message.
"""

import hashlib
import json
import re
import shutil

import pytest

from ekotoba.cli import DATA, main
from ekotoba.dataset import LANGUAGES, load, normalise
from pipeline import maintain
from test_build import contents
from test_inputs import cache, stored  # noqa: F401 (cache is a fixture)
from test_selection import INPUTS, read_rows, write_rows

KNOWN_BAD_NAMES = [  # from source-research.md: the tag, and what a source wrongly calls it
    ("cowboy_shot", "中景鏡頭"),
    ("cowboy_shot", "上半身"),
    ("light_particles", "チンダル現象"),
    ("half-closed_eyes", "はんめ"),
    ("backlighting", "リムライティング"),
    ("jitome", "三白眼"),
]


@pytest.fixture(scope="module")
def dataset():
    return load(DATA)


@pytest.fixture
def lookup(capsys, tmp_path):
    """Run a command on the shipped files only and return its exit code and JSON object."""

    def lookup(*argv):
        code = main([*argv, "--json"], local_wiki=tmp_path / "absent.jsonl")
        return code, json.loads(capsys.readouterr().out)

    return lookup


def texts(entry, *fields):
    """Yield every text of these fields, and the source's own text where it was converted."""
    for field in fields:
        content = entry[field]
        for part in content.values() if field in ("names", "synonyms", "descriptions") else [content]:
            for value in part if isinstance(part, list) else [part] if part else []:
                yield value["value"]
                if "original" in value:
                    yield value["original"]


def spelling(text):
    """The text without the marks in which spellings of a tag differ."""
    return re.sub(r"[\s_-]", "", normalise(text))


# Acceptance 8


def test_entries_hold_no_excluded_tag(dataset, lookup):
    tags = [row["tag"] for row in stored("exclusions")]
    blocked = {spelling(tag) for tag in tags}

    found = {
        entry["id"]
        for entry in dataset.entries.values()
        if blocked & {spelling(text) for text in texts(entry, "names", "synonyms", "anime_tag", "tag_aliases")}
    }

    assert {"loli", "shota", "mesugaki"} <= set(tags) and not found
    for tag in [*tags, *(tag.translate({ord("_"): "-", ord("-"): "_"}) for tag in tags)]:
        code, report = lookup("check", tag)
        assert (code, report["status"], bool(report["reason"])) == (1, "excluded", True), tag
    assert lookup("check", "nipples")[1]["status"] == "in_dataset"  # adult tags are ordinary entries


def test_text_dropped_as_sexualising_minors_is_absent_from_its_entry(dataset):
    ids = {normalise(row["key"]): row["id"] for row in stored("selection") if row["status"] == "selected"}
    minor = [row for row in stored("dropped-claims") if row["reason"] == "minor"]

    present = []
    for row in minor:
        entry = dataset.entries[ids[normalise(row["key"])]]
        shown = texts(entry, "names", "synonyms", "descriptions", "tag_aliases")
        if row["hash"] in {hashlib.sha256(text.encode("utf-8")).hexdigest() for text in shown}:
            present.append((row["key"], row["field"]))

    assert minor and present == []


def test_exclusion_list_holds_name_and_reason_only():
    rows = read_rows(DATA / "excluded.jsonl")

    assert all(row.keys() == {"tag", "reason"} for row in rows)
    assert {row["tag"] for row in rows} == {row["tag"] for row in stored("exclusions")}


# Acceptance 1


@pytest.mark.parametrize("query", ["ジト目", "輕蔑眼神", "轻蔑眼神", "jitome"])
def test_jitome_by_name(lookup, query):
    code, report = lookup("search", query)

    assert code == 0
    assert "jitome" in [result["anime_tag"] for result in report["results"]]


@pytest.mark.parametrize("language", LANGUAGES)
@pytest.mark.parametrize("field", ["names", "synonyms"])
def test_entry_is_found_by_its_names(dataset, lookup, field, language):
    named = [entry for _, entry in sorted(dataset.entries.items()) if entry[field][language]]

    # A few spread over the whole dataset, because each search reads all of it.
    for entry in named[:: len(named) // 4]:
        value = (entry[field][language] if field == "synonyms" else [entry[field][language]])[-1]
        for query in {value["value"], value.get("original", value["value"])}:
            _, report = lookup("search", query, "--all")
            assert entry["id"] in [result["id"] for result in report["results"]], query


@pytest.mark.parametrize("tag, name", KNOWN_BAD_NAMES)
def test_known_bad_names_absent(lookup, tag, name):
    assert lookup("check", tag)[1]["status"] == "in_dataset"
    assert tag not in [result["anime_tag"] for result in lookup("search", name, "--all")[1]["results"]]


# Acceptance 9


def rebuilt(inputs, cache, tmp_path):
    out = tmp_path / "built" / "data"
    assert maintain.main(["rebuild"], inputs=inputs, cache=cache, out=out) == 0
    return contents(out)


def differing(files, others):
    return sorted(path for path in files.keys() | others.keys() if files.get(path) != others.get(path))


def test_real_rebuild_identical(cache, tmp_path):  # noqa: F811
    assert differing(rebuilt(INPUTS, cache, tmp_path), contents(DATA)) == []


def test_input_change_detected(cache, tmp_path):  # noqa: F811
    inputs = shutil.copytree(INPUTS, tmp_path / "inputs")
    rows = read_rows(inputs / "decisions.jsonl")
    [jitome] = [row for row in rows if row["key"] == "jitome"]
    jitome["subcategory"] = "face/eye-shape"
    write_rows(inputs / "decisions.jsonl", *rows)

    changed = differing(rebuilt(inputs, cache, tmp_path), contents(DATA))

    assert changed == ["manifest.json", "visual-basics/face.jsonl"]
