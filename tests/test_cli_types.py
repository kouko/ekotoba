"""Stock characters in show, find, search and pool. All words and texts here are invented."""

import json

import pytest

from conftest import FIXTURE, type_value
from test_cli_entry import run  # noqa: F401 (run is a fixture)
from test_dataset import TYPES, edit_record

PAGE = "https://example.org/zh/master"
CHECKED = "［來源：ekotoba-research；AI 產生；已查證（AI 依來源核對）；依據 1］"
UNCHECKED = "［來源：ekotoba-research；AI 產生；未查證］"
MASTER = f"""\
角色典型
故事作用：夥伴與導師{CHECKED}
常見題材：江湖武俠{CHECKED}
個性與行為：沉著寡言。{CHECKED}
  英文：Calm and sparing of words.{UNCHECKED}
常見樣子：1970 年代功夫片：白眉長鬚。{CHECKED}
  英文：Kung fu films of the 1970s：White brows, long beard.{UNCHECKED}
常見樣子：現代動作片：素色便服。{UNCHECKED[:-1]}；依據 2］
可以改的部分：年齡與門派。{CHECKED}
故事作用與觀眾預期：會收主角為徒。{CHECKED}
上層典型：世外高人（ek-000202）{CHECKED}
下層典型：（無資料）
相近典型：頂光（ek-000104）{UNCHECKED}
依據 1：Invented page\t{PAGE}\t中文\t取得日期 2026-12-30
依據 2：Invented page\thttps://example.org/zh/modern\t中文\t取得日期 2026-12-30
"""


def report(run, *argv, root):  # noqa: F811
    return json.loads(run(*argv, "--json", root=root)[1])


def verify_all(root):
    """Give every part of ek-000201 a check by AI."""
    [record] = [json.loads(line) for line in (root / TYPES).read_text(encoding="utf-8").splitlines() if "ek-000201" in line]

    def checked(part):
        if isinstance(part, dict) and "verified_by" in part:
            return type_value(part["value"], PAGE)
        if isinstance(part, dict):
            return {key: checked(value) for key, value in part.items()}
        return [checked(value) for value in part] if isinstance(part, list) else part

    for field, value in checked(record).items():
        if value != record[field]:
            edit_record(root, TYPES, "ek-000201", [field], value)


def test_show_type_with_two_looks(run, typed_dataset):  # noqa: F811
    unchecked = {**type_value("素色便服。", "https://example.org/zh/modern"), "verified_by": None}
    edit_record(typed_dataset, TYPES, "ek-000201", ["looks", 1, "text", "zh"], unchecked)

    code, output = run("show", "ek-000201", root=typed_dataset)
    assert code == 0 and output.startswith("ek-000201\t") and "子分類：跨文化或來源不明［" in output
    assert output.endswith(f"（無資料）\n{MASTER}")

    shown = report(run, "show", "ek-000201", root=typed_dataset)
    assert shown["record"] is None
    assert [look["period"]["zh"] for look in shown["type"]["looks"]] == ["1970 年代功夫片", "現代動作片"]
    [broader], [similar] = shown["type"]["broader"], shown["type"]["similar"]
    assert (broader["value"], broader["names"]["zh"], broader["verified_by"]) == ("ek-000202", "世外高人", "ai")
    assert (similar["value"], similar["names"]["zh"], similar["verified_by"]) == ("ek-000104", "頂光", None)
    assert shown["type"]["narrower"] == []


def test_links_are_shown_from_both_sides(run, typed_dataset):  # noqa: F811
    wide = report(run, "show", "ek-000202", root=typed_dataset)["type"]
    assert [(link["value"], link["names"]["zh"], link["verified_by"]) for link in wide["narrower"]] == [("ek-000201", "武術宗師", "ai")]
    assert "\n下層典型：武術宗師（ek-000201）［" in run("show", "ek-000202", root=typed_dataset)[1]

    # A word of another home keeps its entry and record, and its origin is named.
    code, output = run("show", "ek-000104", root=typed_dataset)
    assert code == 0 and "\n次要分類：歐美現代作品與大眾文化［" in output
    assert "\n故事作用：（無資料）\n" in output and "\n常見樣子：（無資料）\n" in output
    assert "\n相近典型：武術宗師（ek-000201）［" in output
    before, after = (report(run, "show", "ek-000104", root=root) for root in (FIXTURE, typed_dataset))
    assert before["type"] is None and after["type"]["similar"][0]["value"] == "ek-000201"
    assert after["record"] == before["record"] and after["entry"]["confirmed"] == before["entry"]["confirmed"]


@pytest.mark.parametrize("query", ["ek-000001", "ek-000005", "ek-000102", "ek-000006"])
def test_show_word_that_is_no_type_unchanged(run, typed_dataset, query):  # noqa: F811
    assert run("show", query, root=typed_dataset) == run("show", query)
    assert report(run, "show", query, root=typed_dataset)["type"] is None


def test_pool_lists_one_id_from_both_sides(run, typed_dataset):  # noqa: F811
    for place in ("light-colour/direction", "stock-character/west-modern"):
        [found] = report(run, "pool", "--subcategory", place, root=typed_dataset)["entries"]
        assert found["id"] == "ek-000104"
        assert found["stock_character"] == {"origins": ["west-modern"], "verified_by": None}
    _, output = run("search", "頂光", "--domain", "stock-characters", root=typed_dataset)
    assert output.startswith("ek-000104\t")


def test_find_keeps_mark_and_rank_of_word_with_type(run, typed_dataset):  # noqa: F811
    _, before = run("find", "頂光")
    _, after = run("find", "頂光", root=typed_dataset)
    place = "\t光線與色彩／光線方向\t"
    assert before.count(place) == 1 and after == before.replace(place, f"{place}也是角色典型（未查證）\t")

    [[old], [new]] = [report(run, "find", "頂光", root=root)["results"][0]["candidates"] for root in (FIXTURE, typed_dataset)]
    assert old.pop("stock_character") is None
    assert new.pop("stock_character") == {"origins": ["west-modern"], "verified_by": None}
    assert new == old and new["confirmed"] == old["confirmed"]


def test_origin_does_not_change_the_confirmation_of_a_word(run, typed_dataset):  # noqa: F811
    file = "visual-basics-light-colour.jsonl"
    word = json.loads((typed_dataset / file).read_text(encoding="utf-8"))
    confirmed = {"confirmed_by": "user"}
    for field in ("category", "subcategory"):
        edit_record(typed_dataset, file, "ek-000104", [field], {**word[field], **confirmed})
    names = {language: {**name, **confirmed} for language, name in word["names"].items()}
    edit_record(typed_dataset, file, "ek-000104", ["names"], names)

    assert report(run, "show", "ek-000104", root=typed_dataset)["entry"]["confirmed"] is True


def test_mark_of_a_type_covers_every_part_but_the_origin(run, typed_dataset):  # noqa: F811
    def found(entry_id="ek-000201"):
        [candidate] = report(run, "find", "武術宗師", root=typed_dataset)["results"][0]["candidates"]
        assert candidate["id"] == entry_id and candidate["has_record"]
        assert candidate["verified_by"] == candidate["stock_character"]["verified_by"]
        return candidate["verified_by"]

    assert found() is None
    verify_all(typed_dataset)
    assert found() == "ai"
    assert run("find", "武術宗師", root=typed_dataset)[1].splitlines()[1] == (
        "  ek-000201\t武術宗師\t（無資料）\t無 Danbooru 標籤\t無使用次數\t已查證\t角色典型／跨文化或來源不明\t由「武術宗師」找到"
    )
    # A similar link stored on the other type is a part of this one too.
    edit_record(typed_dataset, TYPES, "ek-000201", ["similar"], [])
    assert found() == "ai"
    edit_record(typed_dataset, TYPES, "ek-000104", ["similar"], [type_value("ek-000201")])
    assert found() is None


@pytest.mark.parametrize(
    ("query", "field"),
    [("沉著寡言", "personality.zh"), ("White brows", "looks.en"), ("功夫片", "looks.zh"), ("門派", "variations.zh"),
     ("為徒", "expectation.zh")],
)
def test_type_is_found_by_its_texts_after_names(run, typed_dataset, query, field):  # noqa: F811
    [found] = report(run, "search", query, root=typed_dataset)["results"]
    assert (found["id"], found["matched_field"]) == ("ek-000201", field)
    code, output = run("find", query, root=typed_dataset)
    assert code == 0 and output.endswith("\t只在說明文字中提到\n")
