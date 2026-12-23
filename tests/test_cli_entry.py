"""The show, sources and check commands. Data added by these tests is invented."""

import hashlib
import json
import shutil
from pathlib import Path

import pytest

from ekotoba.cli import main

FIXTURE = Path(__file__).parent / "fixtures" / "dataset"
FACE = "visual-basics/face.jsonl"
STYLE = "visual-basics/style.jsonl"


@pytest.fixture
def dataset(tmp_path):
    return Path(shutil.copytree(FIXTURE, tmp_path / "plugin" / "data"))


@pytest.fixture
def run(capsys, tmp_path):
    """Run a command and return its exit code and what it printed."""

    def run(*argv, root=FIXTURE, local_wiki=tmp_path / "absent.jsonl"):
        code = main(argv, root=root, local_wiki=local_wiki)
        return code, capsys.readouterr().out

    return run


def edit_entry(root, file, entry_id, **changes):
    path = root / file
    rows = [json.loads(line) for line in path.read_text(encoding="utf-8").splitlines()]
    next(row for row in rows if row["id"] == entry_id).update(changes)
    path.write_text("".join(json.dumps(row, ensure_ascii=False) + "\n" for row in rows), encoding="utf-8")
    manifest = json.loads((root / "manifest.json").read_text(encoding="utf-8"))
    manifest["files"][file] = hashlib.sha256(path.read_bytes()).hexdigest()
    (root / "manifest.json").write_text(json.dumps(manifest), encoding="utf-8")


def value(content, source, origin="source", confirmed_by=None, **more):
    return {"value": content, "source": source, "origin": origin, "confirmed_by": confirmed_by, **more}


JITOME = """\
ek-000001\t有動漫標籤\t未確認
領域：基礎視覺
分類：臉部與表情［來源：ekotoba；AI 產生；未確認］
子分類：眼神［來源：ekotoba；AI 產生；未確認］
次要分類：媒材［來源：ekotoba；AI 產生；已確認（AI）］
中文名稱：鄙視眼［來源：wangjue520；已確認（使用者）；由簡體轉換，原文：鄙视眼］
日文名稱：ジト目［來源：boorutan；已確認（使用者）］
英文名稱：jitome［來源：tagcomplete；已確認（使用者）］
中文同義詞：輕蔑的眼神［來源：ekotoba；人工修正；已確認（使用者）］
日文同義詞：（無資料）
英文同義詞：（無資料）
中文說明：半閉著眼、帶有不屑或懷疑的眼神。［來源：wangjue520；未確認；由簡體轉換，原文：半闭着眼、带有不屑或怀疑的眼神。］
日文說明：（無資料）
英文說明：（無資料）
動漫標籤：jitome［來源：tagcomplete；未確認］
標籤別名：scornful_eyes［來源：tagcomplete；未確認］
使用次數：20000［來源：tagcomplete；未確認］
"""


@pytest.mark.parametrize("query", ["ek-000001", "jitome", "Scornful Eyes"])
def test_show_all_fields_with_origin_and_confirmation(run, dataset, query):
    secondary = [value("style/medium", "ekotoba", "ai", "ai")]
    edit_entry(dataset, FACE, "ek-000001", secondary_categories=secondary)

    assert run("show", query, root=dataset) == (0, JITOME)


def test_show_json(run, dataset):
    secondary = [value("style/medium", "ekotoba", "ai", "ai")]
    edit_entry(dataset, FACE, "ek-000001", secondary_categories=secondary)

    code, output = run("show", "jitome", "--json", root=dataset)

    assert code == 0
    assert json.loads(output) == {
        "schema_version": 1,
        "status": "found",
        "reason": None,
        "entry": {
            "id": "ek-000001",
            "confirmed": False,
            "domain": "visual-basics",
            "domain_name": "基礎視覺",
            "category": value("face", "ekotoba", "ai", name="臉部與表情"),
            "subcategory": value("face/look", "ekotoba", "ai", name="眼神"),
            "secondary_categories": [value("style/medium", "ekotoba", "ai", "ai", name="媒材")],
            "names": {
                "zh": value("鄙視眼", "wangjue520", confirmed_by="user", original="鄙视眼"),
                "ja": value("ジト目", "boorutan", confirmed_by="user"),
                "en": value("jitome", "tagcomplete", confirmed_by="user"),
            },
            "synonyms": {"zh": [value("輕蔑的眼神", "ekotoba", "manual", "user")], "ja": [], "en": []},
            "descriptions": {
                "zh": value("半閉著眼、帶有不屑或懷疑的眼神。", "wangjue520",
                            original="半闭着眼、带有不屑或怀疑的眼神。"),
                "ja": None,
                "en": None,
            },
            "anime_tag": value("jitome", "tagcomplete"),
            "tag_aliases": [value("scornful_eyes", "tagcomplete")],
            "usage_count": value(20000, "tagcomplete"),
        },
    }


def test_empty_field_shown(run):
    code, output = run("show", "ek-000006")

    assert code == 0
    lines = output.splitlines()
    assert lines[0] == "ek-000006\t無動漫標籤\t未確認"
    empty = [line.removesuffix("：（無資料）") for line in lines if line.endswith("：（無資料）")]
    assert empty == ["次要分類", "日文名稱", "中文同義詞", "日文同義詞", "英文同義詞",
                     "中文說明", "日文說明", "英文說明", "動漫標籤", "標籤別名", "使用次數"]


def test_revision_shown(run):
    assert (
        "英文說明：Painting with pigments suspended in water.［來源：wikipedia；未確認；"
        "條目：https://en.wikipedia.org/wiki/Watercolor_painting；版本：1000000001］\n"
    ) in run("show", "watercolor_(medium)")[1]


def test_local_wiki_text_shown_as_unconfirmed_and_local(run, tmp_path):
    wiki = tmp_path / "wiki.jsonl"
    row = {"tag": "jitome", **value("Invented text.", "danbooru-wiki", confirmed_by="ai")}
    wiki.write_text(json.dumps(row) + "\n", encoding="utf-8")

    output = run("show", "jitome", local_wiki=wiki)[1]

    assert "英文說明：Invented text.［來源：danbooru-wiki；未確認；僅存本機，不屬於資料集］\n" in output


@pytest.mark.parametrize(
    ("query", "status", "reason", "text"),
    [
        ("not_a_real_tag", "not_found", None, "找不到這筆詞彙"),
        ("鄙視眼", "not_found", None, "找不到這筆詞彙"),
        ("wet_clothes", "not_found", None, "找不到這筆詞彙"),
        ("ek-000007", "retired", None, "這筆詞彙已移除"),
        ("Inseki", "excluded", "成人內容", "已排除：成人內容"),
    ],
)
def test_show_nothing(run, query, status, reason, text):
    assert run("show", query) == (1, text + "\n")

    code, output = run("show", query, "--json")
    assert code == 1
    assert json.loads(output) == {"schema_version": 1, "status": status, "reason": reason, "entry": None}


def test_sources_listed(run):
    assert run("sources") == (0, """\
boorutan\thttps://example.org/boorutan\tMIT\t版本 fixture-1
danbooru-wiki\thttps://example.org/danbooru-wiki\tunstated; local use only\t取得日期 2026-12-23
ekotoba\t（無資料）\t（無資料）\t版本 1
tagcomplete\thttps://example.org/tagcomplete\tMIT\t版本 fixture-1
wangjue520\thttps://example.org/wangjue520\tMIT\t版本 fixture-1
wikidata\thttps://example.org/wikidata\tCC0-1.0\t取得日期 2026-12-23
wikipedia\thttps://example.org/wikipedia\tCC BY-SA 4.0\t取得日期 2026-12-23
""")


def test_sources_json(run):
    def source(name, licence, version=None, retrieved=None):
        url = f"https://example.org/{name}" if licence else None
        return {"id": name, "name": name, "url": url, "licence": licence, "version": version, "retrieved": retrieved}

    code, output = run("sources", "--json")

    assert code == 0
    assert json.loads(output) == {
        "schema_version": 1,
        "sources": [
            source("boorutan", "MIT", version="fixture-1"),
            source("danbooru-wiki", "unstated; local use only", retrieved="2026-12-23"),
            source("ekotoba", None, version="1"),
            source("tagcomplete", "MIT", version="fixture-1"),
            source("wangjue520", "MIT", version="fixture-1"),
            source("wikidata", "CC0-1.0", retrieved="2026-12-23"),
            source("wikipedia", "CC BY-SA 4.0", retrieved="2026-12-23"),
        ],
    }


NOT_COLLECTED = "不在資料集中；Danbooru 上仍可能有這個標籤"
NO_ANIME_TAG = NOT_COLLECTED + "。這個名稱有收錄，但沒有對應的動漫標籤：ek-000006"


@pytest.mark.parametrize(
    ("query", "code", "text", "answer"),
    [
        pytest.param("Jitome", 0, "在資料集中",
                     {"status": "in_dataset", "canonical_tag": "jitome", "entry_id": "ek-000001"}, id="tag"),
        pytest.param("scornful  _eyes", 0, "在資料集中\n對應的標籤：jitome",
                     {"status": "in_dataset", "canonical_tag": "jitome", "entry_id": "ek-000001"}, id="alias"),
        pytest.param("inseki", 1, "已排除：成人內容", {"status": "excluded", "reason": "成人內容"}, id="excluded-reason"),
        pytest.param("not_a_real_tag", 1, NOT_COLLECTED, {"status": "not_in_dataset"}, id="unknown"),
        pytest.param("jitom", 1, NOT_COLLECTED, {"status": "not_in_dataset"}, id="part-of-a-tag"),
        # The English name of an entry whose tag is watercolor_(medium).
        pytest.param("watercolor", 1, NOT_COLLECTED, {"status": "not_in_dataset"}, id="name-of-a-tagged-entry"),
        pytest.param("Wet-on-wet", 1, NO_ANIME_TAG,
                     {"status": "not_in_dataset", "entry_id": "ek-000006", "note": "no_anime_tag"}, id="name-without-tag"),
        pytest.param("wet_technique", 1, NO_ANIME_TAG,
                     {"status": "not_in_dataset", "entry_id": "ek-000006", "note": "no_anime_tag"}, id="synonym-without-tag"),
        pytest.param("wet_clothes", 1, NOT_COLLECTED + "。等待排除審查",
                     {"status": "not_in_dataset", "note": "awaiting_exclusion_review"}, id="held"),
    ],
)
def test_check_tag(run, dataset, query, code, text, answer):
    synonyms = {"zh": [], "ja": [], "en": [value("wet technique", "wikidata")]}
    edit_entry(dataset, STYLE, "ek-000006", synonyms=synonyms)

    assert run("check", query, root=dataset) == (code, text + "\n")

    json_code, output = run("check", query, "--json", root=dataset)
    assert json_code == code
    empty = {"canonical_tag": None, "reason": None, "entry_id": None, "note": None}
    assert json.loads(output) == {"schema_version": 1, **empty, **answer}


def test_held_tag_is_not_answered_from_an_alias(run, dataset):
    edit_entry(dataset, FACE, "ek-000001", tag_aliases=[value("wet_clothes", "tagcomplete")])

    assert run("show", "wet_clothes", root=dataset) == (1, "找不到這筆詞彙\n")
    assert run("check", "wet_clothes", root=dataset) == (1, NOT_COLLECTED + "。等待排除審查\n")


@pytest.mark.parametrize("words", [["-_-"], ["--", "-_-"], ["-_-", "--json"], ["--json", "-_-"]])
def test_tag_starting_with_a_hyphen(run, dataset, words):
    edit_entry(dataset, FACE, "ek-000001", anime_tag=value("-_-", "tagcomplete"))

    for command in ("check", "show", "search"):
        code, output = run(command, *words, root=dataset)
        assert code == 0
        assert output.startswith("{") == ("--json" in words)
    assert run("search", "-_-", "--domain", "visual-basics", "--all", root=dataset)[0] == 0


def test_search_omits_excluded_and_held_tags(run):
    assert run("check", "inseki")[1].startswith("已排除")
    assert run("search", "inse")[0] == 1

    # wet_clothes is held; only the collected wet-on-wet may be listed.
    code, output = run("search", "wet", "--all")
    assert code == 0
    assert [line.split("\t")[0] for line in output.splitlines()] == ["ek-000006"]


@pytest.mark.parametrize(
    "argv",
    [["show"], ["show", "_"], ["show", "jitome", "smile"], ["check"], ["check", " "], ["check", "jitome", "smile"],
     ["check", "jitome", "--all"], ["sources", "extra"], ["sources", "-_-"],
     ["check", "jitome", "--jsn"], ["show", "jitome", "--jsn"], ["search", "jitome", "--jsn"]],
)
def test_incomplete_command(run, tmp_path, argv):
    # The dataset is missing, so reading it would give another message.
    code, output = run(*argv, root=tmp_path)

    assert code == 2
    for command in ("search", "show", "sources", "check"):
        assert f"ekotoba {command}" in output
