"""The show, sources and check commands. Data added by these tests is invented."""

import json

import pytest

from ekotoba.cli import main
from test_dataset import FACE, FIXTURE, STYLE, dataset, update_checksum  # noqa: F401 (dataset is a fixture)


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
    update_checksum(root, file)


def value(content, source, origin="source", confirmed_by=None, **more):
    return {"value": content, "source": source, "origin": origin, "confirmed_by": confirmed_by, **more}


JITOME = """\
ek-000001\t有 Danbooru 標籤\t未確認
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
中文來源說明：半閉著眼、帶有不屑或懷疑的眼神。［來源：wangjue520；未確認；由簡體轉換，原文：半闭着眼、带有不屑或怀疑的眼神。］
日文來源說明：（無資料）
英文來源說明：（無資料）
Danbooru 標籤：jitome［來源：tagcomplete；未確認］
標籤別名：scornful_eyes［來源：tagcomplete；未確認］
使用次數：20000［來源：tagcomplete；未確認］
慣用此技法的風格：（無資料）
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
        "schema_version": 3,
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
            "danbooru_tag": value("jitome", "tagcomplete"),
            "tag_aliases": [value("scornful_eyes", "tagcomplete")],
            "usage_count": value(20000, "tagcomplete"),
        },
        "record": None,
        "type": None,
        "used_by": [],
        "originators": [],
        "regional_forms": [],
        "regional_form_of": [],
        "merged_into": None,
    }


def test_empty_field_shown(run):
    code, output = run("show", "ek-000006")

    assert code == 0
    lines = output.splitlines()
    assert lines[0] == "ek-000006\t無 Danbooru 標籤\t未確認"
    empty = [line.removesuffix("：（無資料）") for line in lines if line.endswith("：（無資料）")]
    assert empty == ["次要分類", "日文名稱", "中文同義詞", "日文同義詞", "英文同義詞",
                     "中文來源說明", "日文來源說明", "英文來源說明", "Danbooru 標籤", "標籤別名", "使用次數", "慣用此技法的風格"]


def test_revision_shown(run):
    assert (
        "英文來源說明：Painting with pigments suspended in water.［來源：wikipedia；未確認；"
        "條目：https://en.wikipedia.org/wiki/Watercolor_painting；版本：1000000001］\n"
    ) in run("show", "watercolor_(medium)")[1]


def test_book_shown_with_title_and_page(run, dataset):
    book = {"title": "架空の髪型図鑑", "url": "urn:isbn:9780000000002#page=12", "language": "ja", "retrieved": "2026-12-27"}
    trait = {
        "value": "頭髮明亮。", "source": "ekotoba-research", "origin": "ai", "verified_by": None, "references": [book],
        "origin_language_note": None,
    }
    edit_entry(dataset, "records-terms.jsonl", "ek-000104", visual_traits={"zh": trait, "ja": None, "en": None}, source_quotes=[
        {"field": "visual_traits", "url": book["url"], "language": "ja", "quote": None, "reason": "reuse not allowed"}])
    names = {"zh": None, "ja": value("明るい髪", "ekotoba", article_url=book["url"]), "en": None}
    edit_entry(dataset, "visual-basics-light-colour.jsonl", "ek-000104", names=names)

    output = run("show", "ek-000104", root=dataset)[1]

    assert "日文名稱：明るい髪［來源：ekotoba；未確認；書籍：第 12 頁，ISBN 9780000000002］\n" in output
    assert "中文視覺特徵：頭髮明亮。［來源：ekotoba-research；AI 產生；未查證；依據 3］\n" in output
    assert (
        "依據 3：架空の髪型図鑑\t第 12 頁\tISBN 9780000000002\t日文\t取得日期 2026-12-27\n（無原句：不收錄書籍原文）\n"
    ) in output
    assert "urn:isbn" not in output


def test_local_wiki_text_shown_as_unconfirmed_and_local(run, tmp_path):
    wiki = tmp_path / "wiki.jsonl"
    row = {"tag": "jitome", **value("Invented text.", "danbooru-wiki", confirmed_by="ai")}
    wiki.write_text(json.dumps(row) + "\n", encoding="utf-8")

    output = run("show", "jitome", local_wiki=wiki)[1]

    assert "英文來源說明：Invented text.［來源：danbooru-wiki；未確認；僅存本機，不屬於資料集］\n" in output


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
    assert json.loads(output) == {
        "schema_version": 3, "status": status, "reason": reason, "entry": None, "record": None, "type": None,
        "used_by": None,
        "originators": [], "regional_forms": [], "regional_form_of": [], "merged_into": None}


def test_sources_listed(run):
    assert run("sources") == (0, """\
boorutan\thttps://example.org/boorutan\tMIT\t版本 fixture-1
comfyui-stylebook\thttps://example.org/comfyui-stylebook\tMIT\t版本 fixture-1
danbooru-wiki\thttps://example.org/danbooru-wiki\tunstated; local use only\t取得日期 2026-12-23
ekotoba\t（無資料）\t（無資料）\t版本 1
ekotoba-research\t（無資料）\t（無資料）\t版本 fixture-1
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
        "schema_version": 3,
        "sources": [
            source("boorutan", "MIT", version="fixture-1"),
            source("comfyui-stylebook", "MIT", version="fixture-1"),
            source("danbooru-wiki", "unstated; local use only", retrieved="2026-12-23"),
            source("ekotoba", None, version="1"),
            source("ekotoba-research", None, version="fixture-1"),
            source("tagcomplete", "MIT", version="fixture-1"),
            source("wangjue520", "MIT", version="fixture-1"),
            source("wikidata", "CC0-1.0", retrieved="2026-12-23"),
            source("wikipedia", "CC BY-SA 4.0", retrieved="2026-12-23"),
        ],
    }


NOT_COLLECTED = "這只代表資料集中沒有，不代表標籤不存在"
SIMILAR = "未獲確認，只是寫法或名稱相近"
JITOME_NAMES = {"zh": "鄙視眼", "ja": "ジト目", "en": "jitome"}
JITOME_CANDIDATE = {"id": "ek-000001", "names": JITOME_NAMES, "danbooru_tag": "jitome"}
WATERCOLOR_NAMES = {"zh": "水彩", "ja": "水彩", "en": "watercolor"}
UNTAGGED_CANDIDATE = {"id": "ek-000006", "names": {"zh": "濕畫法", "ja": None, "en": "wet-on-wet"}, "danbooru_tag": None}
UNTAGGED_LINE = "  沒有對應的 Danbooru 標籤\t濕畫法（ek-000006）"


@pytest.mark.parametrize(
    ("query", "code", "text", "answer"),
    [
        pytest.param("Jitome", 0, "確認\tJitome\tjitome",
                     {"status": "confirmed", "canonical_tag": "jitome", "entry_id": "ek-000001"}, id="tag"),
        pytest.param("scornful  _eyes", 0, "確認\tscornful _eyes\tjitome",
                     {"status": "confirmed", "canonical_tag": "jitome", "entry_id": "ek-000001"}, id="alias"),
        pytest.param("inseki", 1, "找不到\tinseki\t已排除：成人內容",
                     {"status": "not_found", "reason": "成人內容"}, id="excluded-reason"),
        pytest.param("not_a_real_tag", 1, f"找不到\tnot_a_real_tag\t{NOT_COLLECTED}", {"status": "not_found"}, id="unknown"),
        pytest.param("jitom", 1, f"候選\tjitom\t{SIMILAR}\n  jitome\t鄙視眼（ek-000001）",
                     {"status": "candidate", "candidates": [JITOME_CANDIDATE]}, id="part-of-a-tag"),
        # The English name of an entry whose tag is watercolor_(medium).
        pytest.param("watercolor", 1, f"候選\twatercolor\t{SIMILAR}\n  watercolor_(medium)\t水彩（ek-000003）",
                     {"status": "candidate",
                      "candidates": [{"id": "ek-000003", "names": WATERCOLOR_NAMES, "danbooru_tag": "watercolor_(medium)"}]},
                     id="name-of-a-tagged-entry"),
        pytest.param("Wet-on-wet", 1, f"候選\tWet-on-wet\t{SIMILAR}\n{UNTAGGED_LINE}",
                     {"status": "candidate", "candidates": [UNTAGGED_CANDIDATE]}, id="name-without-tag"),
        pytest.param("wet_technique", 1, f"候選\twet_technique\t{SIMILAR}\n{UNTAGGED_LINE}",
                     {"status": "candidate", "candidates": [UNTAGGED_CANDIDATE]}, id="synonym-without-tag"),
        pytest.param("wet-clothes", 1, f"找不到\twet-clothes\t{NOT_COLLECTED}。等待排除審查",
                     {"status": "not_found", "note": "awaiting_exclusion_review"}, id="held-with-a-hyphen"),
    ],
)
def test_check_tag(run, dataset, query, code, text, answer):
    synonyms = {"zh": [], "ja": [], "en": [value("wet technique", "wikidata")]}
    edit_entry(dataset, STYLE, "ek-000006", synonyms=synonyms)

    assert run("check", query, root=dataset) == (code, text + "\n")

    json_code, output = run("check", query, "--json", root=dataset)
    assert json_code == code
    empty = {"canonical_tag": None, "entry_id": None, "reason": None, "note": None, "candidates": []}
    result = {"query": " ".join(query.split()), **empty, **answer}
    assert json.loads(output) == {"schema_version": 4, "results": [result]}


def test_check_answers_every_tag_in_order(run):
    tags = ["xqzzy", "jitome", "jitom", "xqzzy", "-_-", "jitome"]
    labels = ["找不到", "確認", "候選", "找不到", "找不到", "確認"]
    text_code, text = run("check", *tags)
    json_code, output = run("check", *tags, "--json")

    assert text_code == json_code == 1
    lines = [line.split("\t")[:2] for line in text.splitlines() if not line.startswith("  ")]
    assert lines == [list(pair) for pair in zip(labels, tags)]
    assert [result["query"] for result in json.loads(output)["results"]] == tags


def test_check_lists_the_five_nearest_entries_once(run, dataset):
    def named(text):
        return {"zh": None, "ja": None, "en": value(text, "wikidata")}

    edit_entry(dataset, STYLE, "ek-000006", synonyms={"zh": [], "ja": [value("Soft Glow", "wikidata")], "en": []})
    edit_entry(dataset, FACE, "ek-000001", names=named("soft glowed"))
    edit_entry(dataset, FACE, "ek-000002", danbooru_tag=value("soft_glows", "tagcomplete"), names=named("soft-glowy"))
    edit_entry(dataset, STYLE, "ek-000003", names=named("glow of a very large and soft lamp"))
    edit_entry(dataset, STYLE, "ek-000005", names=named("glow of a soft lamp"))
    edit_entry(dataset, STYLE, "ek-000102", names=named("glow of a large soft lamp"))

    report = json.loads(run("check", "soft_glow", "--json", root=dataset)[1])

    [result] = report["results"]
    # The same name, then near spellings, then names with both words; the longest of these is the sixth.
    assert [found["id"] for found in result["candidates"]] == ["ek-000006", "ek-000002", "ek-000001", "ek-000005", "ek-000102"]


def test_held_tag_is_not_answered_from_an_alias(run, dataset):
    edit_entry(dataset, FACE, "ek-000001", tag_aliases=[value(tag, "tagcomplete") for tag in ("wet_clothes", "wet-clothes")])

    assert run("show", "wet_clothes", root=dataset) == (1, "找不到這筆詞彙\n")
    assert run("check", "wet_clothes", root=dataset) == (1, f"找不到\twet_clothes\t{NOT_COLLECTED}。等待排除審查\n")
    assert run("check", "wet-clothes", root=dataset)[0] == run("show", "wet-clothes", root=dataset)[0] == 0


@pytest.mark.parametrize(
    ("words", "as_json"),
    [
        (["-_-"], False), (["--", "-_-"], False), (["-_-", "--json"], True), (["--json", "-_-"], True),
        (["--", "--json"], False), (["--json", "--", "--json"], True),  # behind a lone --, --json is a tag
    ],
)
def test_tag_starting_with_a_hyphen(run, dataset, words, as_json):
    tags = {"danbooru_tag": value("-_-", "tagcomplete"), "tag_aliases": [value("--json", "tagcomplete")]}
    edit_entry(dataset, FACE, "ek-000001", **tags)

    for command in ("check", "show", "search"):
        code, output = run(command, *words, root=dataset)
        assert code == 0
        assert output.startswith("{") == as_json
    assert run("search", "-_-", "--domain", "visual-basics", "--all", root=dataset)[0] == 0


def test_search_omits_excluded_and_held_tags(run):
    assert "已排除" in run("check", "inseki")[1]
    assert run("search", "inse")[0] == 1

    # wet_clothes is held; only the collected wet-on-wet may be listed.
    code, output = run("search", "wet", "--all")
    assert code == 0
    assert [line.split("\t")[0] for line in output.splitlines()] == ["ek-000006"]
