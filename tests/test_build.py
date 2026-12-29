"""Building a dataset. The fixture's names, descriptions, counts and revisions are partly invented."""

import json
import os
import random
import shutil
import subprocess
import sys
from pathlib import Path

import pytest

from ekotoba.dataset import DatasetError, load
from pipeline.build import BuildError, build

ROOT = Path(__file__).parents[1]
INPUTS = Path(__file__).parent / "fixtures" / "inputs"


def claim(key, field, value, source, language=None, **extra):
    return {"key": key, "field": field, "language": language, "value": value, "source": source, **extra}


CLAIMS = [
    claim("jitome", "danbooru_tag", "jitome", "tagcomplete"),
    claim("jitome", "usage_count", 20000, "tagcomplete"),
    claim("jitome", "tag_aliases", "scornful_eyes", "tagcomplete"),
    claim("jitome", "tag_aliases", "adult_alias", "tagcomplete"),
    claim("jitome", "names", "jitome", "tagcomplete", "en"),
    claim("jitome", "names", "鄙夷的眼神", "amenorira", "zh"),
    claim("jitome", "names", "鄙视眼", "wangjue520", "zh"),
    claim("jitome", "synonyms", "三白眼", "wangjue520", "zh"),
    claim("jitome", "synonyms", "鄙視眼", "wangjue520", "zh"),
    claim("jitome", "names", "半目", "jp-assist", "ja"),
    claim("jitome", "names", "ジト目", "boorutan", "ja"),
    claim("jitome", "synonyms", "inseki", "tagcomplete", "en"),
    claim("jitome", "synonyms", "Wet Clothes", "tagcomplete", "en"),
    claim("jitome", "descriptions", "半闭着眼。", "amenorira", "zh"),
    claim("jitome", "descriptions", "不屑的眼神。", "wangjue520", "zh"),
    claim("wet-on-wet", "names", "濕畫法", "wikidata", "zh"),
    claim("wet-on-wet", "names", "wet-on-wet", "wikidata", "en"),
    claim(
        "wet-on-wet", "descriptions", "A painting technique.", "wikipedia", "en",
        article_url="https://en.wikipedia.org/wiki/Wet-on-wet", revision=1000000002,
    ),
    claim("inseki", "danbooru_tag", "inseki", "tagcomplete"),
    claim("inseki", "names", "inseki", "tagcomplete", "en"),
    claim("inseki", "tag_aliases", "adult_alias", "tagcomplete"),
    claim("wet_clothes", "danbooru_tag", "wet_clothes", "tagcomplete"),
    claim("wet_clothes", "names", "濕衣服", "wangjue520", "zh"),
    claim("soaked look", "danbooru_tag", "wet_clothes", "tagcomplete"),
    claim("soaked look", "names", "濕透", "wangjue520", "zh"),
    claim("glare", "names", "glare", "tagcomplete", "en"),
    claim("not selected", "names", "未選", "wangjue520", "zh"),
]


def value(text, source, origin="source", **extra):
    return {"value": text, "source": source, "origin": origin, "confirmed_by": None, **extra}


def contents(folder):
    """Return {path: bytes} of the files in `folder`, without those that the macOS Finder adds."""
    files = (path for path in folder.rglob("*") if path.is_file() and path.name != ".DS_Store")
    return {str(path.relative_to(folder)): path.read_bytes() for path in files}


@pytest.fixture
def inputs(tmp_path):
    return Path(shutil.copytree(INPUTS, tmp_path / "inputs"))


@pytest.fixture
def out(tmp_path):
    return tmp_path / "built" / "data"


def test_priority_and_conversion(out):
    build(INPUTS, CLAIMS, out)

    assert load(out).entries["ek-000001"] == {
        "id": "ek-000001",
        "domain": "visual-basics",
        "category": value("face", "ekotoba", "ai"),
        "subcategory": value("face/look", "ekotoba", "ai"),
        "secondary_categories": [value("face/expression", "ekotoba", "ai")],
        "names": {
            "zh": value("鄙視眼", "wangjue520", original="鄙视眼"),
            "ja": value("ジト目", "boorutan"),
            "en": value("jitome", "tagcomplete"),
        },
        "synonyms": {
            "zh": [value("鄙夷的眼神", "amenorira"), value("三白眼", "wangjue520")],
            "ja": [value("半目", "jp-assist")],
            "en": [],
        },
        "descriptions": {"zh": value("半閉著眼。", "amenorira", original="半闭着眼。"), "ja": None, "en": None},
        "danbooru_tag": value("jitome", "tagcomplete"),
        "tag_aliases": [value("scornful_eyes", "tagcomplete")],
        "usage_count": value(20000, "tagcomplete"),
        "search_forms": ["鄙視眼", "鄙视眼", "鄙夷的眼神", "三白眼"],
    }


def test_text_known_to_be_traditional_stays_as_its_source_gives_it(inputs, out):
    text = claim("glare", "descriptions", "遠征用的家具。", "amenorira", "zh", traditional=True)
    build(inputs, CLAIMS + [text], out)

    assert load(out).entries["ek-000007"]["descriptions"]["zh"] == value("遠征用的家具。", "amenorira")


def test_stored_phrase_replaces_a_wrong_conversion(inputs, out):
    rows = [
        {"source": "粉发", "traditional": "粉髮"},
        {"source": "粉发光", "traditional": "粉發光"},
        {"source": "面", "traditional": "麵", "whole": True},
    ]
    path = inputs / "chinese-conversions.jsonl"
    path.write_text("".join(json.dumps(row) + "\n" for row in rows), encoding="utf-8")
    texts = [claim("glare", "synonyms", text, "wangjue520", "zh") for text in ("浅粉发", "粉发光", "发光", "面", "面纱")]
    build(inputs, CLAIMS + texts, out)

    assert load(out).entries["ek-000007"]["synonyms"]["zh"] == [
        value("發光", "wangjue520", original="发光"),
        value("淺粉髮", "wangjue520", original="浅粉发"),
        value("粉發光", "wangjue520", original="粉发光"),
        value("麵", "wangjue520", original="面"),
        value("面紗", "wangjue520", original="面纱"),
    ]

    path.write_text(json.dumps({"source": "粉发", "traditional": "粉紅髮"}), encoding="utf-8")
    with pytest.raises(BuildError, match="粉发"):
        build(inputs, CLAIMS, out)


@pytest.mark.parametrize(
    ("language", "source", "text", "shown"),
    [
        ("en", "tagcomplete", "canvas_board_(medium)", "canvas board"),
        ("en", "tagcomplete", "long_bow_(weapon)", "long bow (weapon)"),
        ("en", "tagcomplete", "(medium)", "(medium)"),
        ("en", "tagcomplete", "^_^", "^_^"),
        ("en", "tagcomplete", "o_o", "o_o"),
        ("zh", "wangjue520", "畫布（媒介）", "畫布"),
        ("zh", "wangjue520", "極簡主義 （視覺藝術）", "極簡主義"),
        ("zh", "wangjue520", "弓（武器）", "弓（武器）"),
        ("ja", "boorutan", "ブラシ（中）", "ブラシ"),
    ],
)
def test_name_is_shown_without_tag_form(out, language, source, text, shown):
    others = [row for row in CLAIMS if row["key"] != "glare"]
    build(INPUTS, others + [claim("glare", "names", text, source, language)], out)

    assert load(out).entries["ek-000007"]["names"][language] == value(shown, source)


def test_separately_licensed_descriptions_have_own_file(out):
    build(INPUTS, CLAIMS, out)

    entries = [
        json.loads(line)
        for file in ("face", "style")
        for line in (out / f"visual-basics-{file}.jsonl").read_text(encoding="utf-8").splitlines()
    ]
    assert [entry["descriptions"] for entry in entries] == [{"zh": None, "ja": None, "en": None}] * 3
    wikipedia = (out / "descriptions-wikipedia.jsonl").read_text(encoding="utf-8")
    assert json.loads(wikipedia) == {
        "id": "ek-000002",
        "language": "en",
        **value("A painting technique.", "wikipedia"),
        "confirmed_by": "ai",
        "article_url": "https://en.wikipedia.org/wiki/Wet-on-wet",
        "revision": 1000000002,
    }


def test_excluded_tag_and_aliases_absent(out):
    build(INPUTS, CLAIMS, out)

    files = contents(out)
    exclusion_list = files.pop("excluded.jsonl").decode("utf-8")
    assert [json.loads(line) for line in exclusion_list.splitlines()] == [
        {"tag": "adult_alias", "reason": "成人內容"},
        {"tag": "inseki", "reason": "成人內容"},
    ]
    text = b"".join(files.values()).lower()
    assert b"inseki" not in text and b"adult_alias" not in text


def test_undecided_tag_held_back(out):
    build(INPUTS, CLAIMS, out)

    data = load(out)
    assert data.held == {"wet clothes"}
    assert list(data.entries) == ["ek-000001", "ek-000007", "ek-000002"]
    assert data.entries["ek-000001"]["synonyms"]["en"] == []


def test_two_builds_byte_identical(inputs, tmp_path):
    for path in inputs.glob("*.jsonl"):
        lines = path.read_text(encoding="utf-8").splitlines(keepends=True)
        path.write_text("".join(reversed(lines)), encoding="utf-8")
    shuffled = random.Random(7).sample(CLAIMS, len(CLAIMS))
    script = "import json, sys; from pipeline.build import build; build(sys.argv[1], json.load(sys.stdin), sys.argv[2])"

    results = []
    for seed, folder, claims in [("1", INPUTS, CLAIMS), ("2", inputs, shuffled)]:
        subprocess.run(
            [sys.executable, "-c", script, str(folder), str(tmp_path / seed)],
            input=json.dumps(claims), text=True, check=True, cwd=ROOT,
            env={**os.environ, "PYTHONHASHSEED": seed, "PYTHONPATH": f"{ROOT}{os.pathsep}{ROOT / 'plugin' / 'skills' / 'visual-lexicon'}"},
        )
        results.append(contents(tmp_path / seed))

    assert "visual-basics-face.jsonl" in results[0]
    assert results[0] == results[1]


def test_failed_check_keeps_old_dataset(inputs, out):
    build(INPUTS, CLAIMS, out)
    before = contents(out)
    decisions = inputs / "decisions.jsonl"
    text = decisions.read_text(encoding="utf-8")
    assert text.count('"style/brushwork"') == 1
    decisions.write_text(text.replace('"style/brushwork"', '"style/unknown"'), encoding="utf-8")

    with pytest.raises(DatasetError, match="ek-000002"):
        build(inputs, CLAIMS, out)

    assert contents(out) == before
    assert list(out.parent.iterdir()) == [out]


@pytest.mark.parametrize(
    ("file", "row", "claims", "named"),
    [
        ("selection.jsonl", {"id": "ek-000009", "key": "smile", "status": "selected"},
         [claim("smile", "names", "smile", "tagcomplete", "en")], "smile"),
        ("selection.jsonl", {"id": "ek-000001", "key": "smile", "status": "retired"}, [], "ek-000001"),
        ("selection.jsonl", {"id": "ek-000009", "key": "Jitome", "status": "selected"}, [], "jitome"),
        ("selection.jsonl", {"id": "ek-000009", "key": "x", "status": "retired", "merged_into": "ek-000003"}, [],
         "ek-000009 .*ek-000003"),
        ("selection.jsonl", {"id": "ek-000009", "key": "x", "status": "retired", "merged_into": "ek-000099"}, [],
         "ek-000009 .*ek-000099"),
        ("decisions.jsonl", {"key": "wet_on_wet"},
         [claim("wet-on-wet", "danbooru_tag", "jitome", "tagcomplete")], "jitome"),
        ("decisions.jsonl", {"key": "smile"},
         [claim("jitome", "names", "睨み", "unregistered", "ja")], "unregistered"),
        ("exclusions.jsonl", {"tag": "masterpiece", "reason": "x"},
         [claim("masterpiece", "tag_aliases", "best_alias", "tagcomplete")], "best_alias"),
        ("exclusions.jsonl", {"tag": "Glare", "reason": "x"}, [], "glare"),
        ("held.jsonl", {"tag": "Glare"}, [], "glare"),
        ("decisions.jsonl", {"key": "smile"},
         [claim("wet-on-wet", "danbooru_tag", "wet_clothes", "tagcomplete")], "wet_clothes"),
    ],
    ids=["no-category", "duplicate-id", "duplicate-key", "successor-that-is-retired-rejected",
         "successor-missing", "tag-in-two-entries", "unknown-source", "alias-not-excluded",
         "selected-key-excluded", "selected-key-held", "selected-tag-held"],
)
def test_contradictory_input_is_named(inputs, out, file, row, claims, named):
    with (inputs / file).open("a", encoding="utf-8") as stream:
        stream.write(json.dumps(row) + "\n")

    with pytest.raises(BuildError, match=named):
        build(inputs, CLAIMS + claims, out)

    assert not out.exists()


def test_selected_key_without_name_is_named(out):
    with pytest.raises(BuildError, match="wet-on-wet"):
        build(INPUTS, [c for c in CLAIMS if c["key"] != "wet-on-wet"], out)
