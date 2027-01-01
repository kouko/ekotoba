"""Colour names and combinations in search, pool and show. All words and texts here are invented."""

import json

import pytest

from conftest import FIXTURE, type_value
from test_cli_entry import edit_entry, run, value  # noqa: F401 (run is a fixture)
from test_dataset import dataset, update_checksum  # noqa: F401 (dataset is a fixture)

PAGE = "https://example.org/zh/colour"
RED, SHARED, PAIR, OTHER = "ek-000301", "ek-000302", "ek-000303", "ek-000104"
TERMS = "records-terms.jsonl"
EMPTY = {"zh": None, "ja": None, "en": None}
CHECKED = "［來源：ekotoba-research；AI 產生；已查證（AI 依來源核對）；依據 1］"
UNCHECKED = "［來源：ekotoba-research；AI 產生；未查證］"
COLOUR_LABELS = ("命名由來", "讀音", "地區", "年代", "文化意義", "參考色碼", "用於配色", "組成顏色", "整筆詞彙")


def texts(content, url=PAGE):
    return {language: type_value(f"{content} {language}", url) for language in EMPTY}


def period(**fields):
    return {"name": None, "from": None, "to": None, "region": "china", "kind": "in-use", "years_from": "source", **fields}


def term(entry_id, **fields):
    return {
        "id": entry_id, "historical_background": EMPTY, "original_name": None, "visual_traits": EMPTY, "source_quotes": [],
        "source_paraphrase": [], "regional_form_of": [], "regions": [], "periods": [], "cultural_meaning": EMPTY,
        "name_origin": EMPTY, "reference_colour": None, "readings": [], "colour_sets": [], **fields,
    }


@pytest.fixture
def colours(dataset):  # noqa: F811
    """The fixture dataset with a colour of China that has every field, one shared in Europe and a combination of both."""
    catalogue = json.loads((dataset / "catalogue.json").read_text(encoding="utf-8"))
    names = {"china": "中國", "europe": "歐洲", "britain": "英國", "france": "法國"}
    catalogue["regions"] = [
        {"id": key, "name": {"zh": name, "en": key}, "within": "europe" if key in ("britain", "france") else None}
        for key, name in names.items()
    ]
    for category, name in (("colour-name", "色名"), ("colour-combination", "配色組合")):
        catalogue["domains"][0]["categories"].append({
            "id": category, "name": {"zh": name, "en": category}, "holds": "colours", "file": f"visual-basics-{category}.jsonl",
            "subcategories": [
                {"id": f"{category}/{culture}", "name": {"zh": culture, "en": culture}} for culture in ("chinese", "european")
            ],
        })
    (dataset / "catalogue.json").write_text(json.dumps(catalogue, ensure_ascii=False), encoding="utf-8")

    def entry(entry_id, name, place):
        judged = {part: value(content, "ekotoba", "ai") for part, content in
                  (("category", place.split("/")[0]), ("subcategory", place))}
        return {"id": entry_id, "domain": "visual-basics", **judged, "secondary_categories": [],
                "names": {**EMPTY, "zh": value(name, "wikidata")}, "synonyms": {"zh": [], "ja": [], "en": []},
                "descriptions": EMPTY, "danbooru_tag": None, "tag_aliases": [], "usage_count": None, "search_forms": []}

    members = [{"colour": RED, "wording": "朱", "role": "表"}, {"colour": None, "wording": "蘇芳", "role": None}]
    rows = {
        "visual-basics-colour-name.jsonl": [
            entry(RED, "朱紅", "colour-name/chinese"), entry(SHARED, "朱紅", "colour-name/european")],
        "visual-basics-colour-combination.jsonl": [entry(PAIR, "朱芳", "colour-combination/chinese")],
        TERMS: [
            *map(json.loads, (dataset / TERMS).read_text(encoding="utf-8").splitlines()),
            term(
                RED, name_origin=texts("origin"), historical_background=texts("history"), visual_traits=texts("look"),
                cultural_meaning=texts("meaning"), regions=[type_value("china", PAGE)],
                periods=[
                    type_value(period(**{"name": "漢", "from": -202, "to": 220, "years_from": "period-table"}), PAGE),
                    type_value(period(to=927), PAGE), type_value(period(**{"from": 1700, "kind": "fashion"}))],
                readings=[{**type_value("zhu-hong", PAGE), "language": "zh"}],
                reference_colour=type_value("#E34234", PAGE)),
            term(SHARED, regions=[type_value("britain"), type_value("france", PAGE)]),
            term(PAIR, regions=[type_value("china")], colour_sets=[
                type_value(members, PAGE), type_value([members[1], {"colour": SHARED, "wording": "朱", "role": None}])]),
        ],
    }
    for file, content in rows.items():
        (dataset / file).write_text("".join(json.dumps(row, ensure_ascii=False) + "\n" for row in content), encoding="utf-8")
        update_checksum(dataset, file)
    update_checksum(dataset, "catalogue.json")
    return dataset


def test_search_by_reading_shows_region(run, colours):  # noqa: F811
    assert run("search", "zhu-hong", root=colours) == (
        0, f"{RED}\t朱紅（中國）\t（無資料）\t無 Danbooru 標籤\t無使用次數\t已查證\n")
    [found] = json.loads(run("search", "zhu-hong", "--json", root=colours)[1])["results"]
    assert (found["matched_field"], found["matched_text"]) == ("readings.zh", "zhu-hong")
    assert found["regions"] == [{"id": "china", "name": "中國", "verified_by": "ai"}]

    # The same name in two cultures, and a region that is not verified.
    named = [line.split("\t")[:2] for line in run("search", "朱紅", root=colours)[1].splitlines()]
    assert named == [[RED, "朱紅（中國）"], [SHARED, "朱紅（法國；英國，未查證）"]]
    assert f"  {PAIR}\t朱芳（中國，未查證）\t" in run("pool", "--subcategory", "colour-combination/chinese", root=colours)[1]
    assert "（無資料）\t茜（中國）\t" in _line_of_japanese_name(run, colours)


def _line_of_japanese_name(run, root):  # noqa: F811
    edit_entry(root, "visual-basics-colour-name.jsonl", RED, names={**EMPTY, "ja": value("茜", "wikidata")})
    return run("search", "茜", root=root)[1]


def test_search_unheld_exits_1(run, colours):  # noqa: F811
    code, output = run("search", "zhuhuang", root=colours)

    assert code == 1 and output.startswith("找不到相符的詞\n")


def test_show_colour_fields(run, colours):  # noqa: F811
    code, output = run("show", RED, root=colours)

    def lines(label, text):
        return "".join(f"{name}{label}：{text} {key}{CHECKED}\n" for key, name in (("zh", "中文"), ("ja", "日文"), ("en", "英文")))

    assert code == 0
    assert output.partition("原文名稱：（無資料）\n")[2] == (
        lines("命名由來", "origin")
        + f"讀音：zhu-hong（中文）{CHECKED}\n"
        + f"地區：中國{CHECKED}\n"
        + f"年代：中國，漢（西元前 202 年～220 年），開始使用，年份為朝代或世紀的起訖{CHECKED}\n"
        + f"年代：中國，最晚 927 年，已在使用{CHECKED}\n"
        + f"年代：中國，1700 年起，流行{UNCHECKED}\n"
        + lines("歷史背景", "history") + lines("文化意義", "meaning") + lines("視覺特徵", "look")
        + f"參考色碼：#E34234（參考值）{CHECKED}\n"
        + f"用於配色：朱芳（{PAIR}）［已查證（AI 依來源核對）］\n"
        + f"依據 1：Invented page\t{PAGE}\t中文\t取得日期 2026-12-30\n"
        + "整筆詞彙：已查證\n"
    )
    shared = run("show", SHARED, root=colours)[1]
    for label in ("中文命名由來", "讀音", "年代", "中文文化意義", "參考色碼"):
        assert f"\n{label}：（無資料）\n" in shared
    assert shared.endswith("\n整筆詞彙：未查證\n")


def test_show_other_word_unchanged(run, colours):  # noqa: F811
    for options in ([], ["--json"]):
        assert run("show", OTHER, *options, root=colours) == run("show", OTHER, *options, root=FIXTURE)
        assert run("search", "頂光", *options, root=colours) == run("search", "頂光", *options, root=FIXTURE)
    shown = run("show", OTHER, root=colours)[1]
    assert not [label for label in COLOUR_LABELS if f"{label}：" in shown]
    report = json.loads(run("show", OTHER, "--json", root=colours)[1])
    assert "used_in" not in report
    assert "regions" not in json.loads(run("search", "頂光", "--json", root=colours)[1])["results"][0]


def test_show_lists_used_in(run, colours):  # noqa: F811
    shown = json.loads(run("show", SHARED, "--json", root=colours)[1])
    assert shown["used_in"] == [{"id": PAIR, "names": {**EMPTY, "zh": "朱芳"}, "verified_by": None}]

    output = run("show", PAIR, root=colours)[1]
    assert (
        f"組成顏色：表：朱紅（{RED}）、蘇芳{CHECKED}\n組成顏色：蘇芳、朱紅（{SHARED}）{UNCHECKED}\n"
    ) in output
    assert not [label for label in ("參考色碼", "用於配色", "讀音") if f"\n{label}：" in output]
    [first, _] = json.loads(run("show", PAIR, "--json", root=colours)[1])["record"]["colour_sets"]
    assert [member["names"] for member in first["value"]] == [{**EMPTY, "zh": "朱紅"}, None]


def test_traits_verified_without_background_unverified(run, colours):  # noqa: F811
    edit_entry(colours, TERMS, OTHER, historical_background=EMPTY)
    assert "\t已查證" in run("search", "頂光", root=colours)[1]

    places = [value("colour-name/european", "ekotoba", "ai")]  # a held word whose main subcategory is another
    edit_entry(colours, "visual-basics-light-colour.jsonl", OTHER, secondary_categories=places)

    assert "\t未查證" in run("search", "頂光", root=colours)[1]
    assert "\t未查證" in run("find", "頂光", root=colours)[1]
    shown = run("show", OTHER, root=colours)[1]
    assert "已查證（AI 依來源核對）" in shown and shown.endswith("\n整筆詞彙：未查證\n")
