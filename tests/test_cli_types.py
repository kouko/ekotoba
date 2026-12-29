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


# The types command

EVERY_ROLE = {"lead": "主角", "ally": "夥伴與導師", "opponent": "對手", "love": "戀愛對象", "comic": "搞笑", "bystander": "旁人"}
MASTER_LINE = "ek-000201\t武術宗師\t（無資料）\t（無資料）\t跨文化或來源不明\t夥伴與導師\t江湖武俠\t未查證"
HERMIT_LINE = "ek-000202\t世外高人\t（無資料）\t（無資料）\t跨文化或來源不明\t夥伴與導師、對手\t（無資料）\t未查證"
NO_MATCH = (1, "沒有符合全部條件的典型，請減少一個條件\n")


@pytest.fixture
def types(run, typed_dataset):  # noqa: F811
    """Run the types command on the dataset with a second type that has roles: ek-000202."""
    edit_record(typed_dataset, TYPES, "ek-000202", ["roles"], [type_value("ally"), type_value("opponent")])
    return lambda *argv: run("types", *argv, root=typed_dataset)


def test_types_overview(types):
    code, output = types()
    assert code == 0
    assert output == "\n".join([
        "文化來源", "  歐美現代作品與大眾文化\twest-modern\t1 個", "  跨文化或來源不明\tgeneral\t2 個",
        "故事作用", "  主角\tlead\t0 個", "  夥伴與導師\tally\t2 個", "  對手\topponent\t1 個", "  戀愛對象\tlove\t0 個",
        "  搞笑\tcomic\t0 個", "  旁人\tbystander\t0 個",
        "常見題材", "  校園\tschool\t0 個", "  家庭與職場\teveryday\t0 個", "  犯罪\tcrime\t0 個", "  江湖武俠\twuxia\t1 個",
        "  宮廷權貴\tcourt\t0 個", "  奇幻神怪\tfantasy\t0 個", "  科幻與超級英雄\tscifi\t0 個", "  歷史與戰爭\thistory\t0 個",
        "沒有故事作用也沒有常見題材\t1 個", "",
    ])
    overview = json.loads(types("--json")[1])
    assert list(overview) == ["schema_version", "origins", "roles", "genres", "total", "unmarked_total"]
    assert overview["origins"][1] == {"id": "general", "name": "跨文化或來源不明", "total": 2}
    assert (overview["total"], overview["unmarked_total"]) == (3, 1)


def test_types_combined_filter_lists_exact_matches(types):
    assert types("--role", "夥伴與導師") == (0, f"2 筆相符\n{MASTER_LINE}\n{HERMIT_LINE}\n")
    combined = types("--origin", "跨文化或來源不明", "--role", "夥伴與導師", "--genre", "江湖武俠")
    assert combined == (0, f"1 筆相符\n{MASTER_LINE}\n")
    assert types("--genre", "wuxia", "--role=ally", "--origin", "general") == combined
    assert types("--origin", "west-modern", "--role", "ally") == NO_MATCH

    assert json.loads(types("--genre", "wuxia", "--json")[1]) == {
        "schema_version": 3, "total": 1,
        "results": [{"id": "ek-000201", "names": {"zh": "武術宗師", "ja": None, "en": None}, "origins": ["general"],
                     "roles": ["ally"], "genres": ["wuxia"], "verified_by": None}],
    }


def test_types_second_origin_and_mark(types, typed_dataset):
    file = "stock-characters-stock-character.jsonl"
    second = {"value": "stock-character/west-modern", "source": "ekotoba", "origin": "ai", "confirmed_by": None}
    edit_record(typed_dataset, file, "ek-000201", ["secondary_categories"], [second])
    verify_all(typed_dataset)

    line = MASTER_LINE.replace("來源不明", "來源不明、歐美現代作品與大眾文化").replace("未查證", "已查證")
    assert types("--origin", "west-modern", "--genre", "wuxia") == (0, f"1 筆相符\n{line}\n")
    assert types()[1].splitlines()[1:3] == ["  歐美現代作品與大眾文化\twest-modern\t2 個", "  跨文化或來源不明\tgeneral\t2 個"]


def test_types_without_marks_and_random_picks(types):
    unmarked = types("--unmarked")
    assert unmarked[0] == 0 and unmarked[1].startswith("1 筆相符\nek-000104\t頂光\tトップライト\ttop light\t")
    assert types("--unmarked", "--origin", "west-modern") == unmarked
    assert types("--unmarked", "--origin", "general") == NO_MATCH

    code, output = types("--role", "ally", "--sample", "1")
    first, line = output.splitlines()
    assert (code, first) == (0, "2 筆相符，隨機顯示 1 筆") and line in (MASTER_LINE, HERMIT_LINE)
    assert sorted(types("--role", "ally", "--sample", "5")[1].splitlines()) == ["2 筆相符", MASTER_LINE, HERMIT_LINE]


def test_types_unknown_option_exits_2(types):
    names = [{"id": key, "name": name} for key, name in EVERY_ROLE.items()]
    message = f"沒有這個故事作用：反派\n可用的故事作用：{'、'.join(EVERY_ROLE.values())}"
    assert types("--role", "反派") == (2, message + "\n")
    assert json.loads(types("--role", "反派", "--json")[1]) == {
        "schema_version": 3, "error": "unknown_role", "message": message, "roles": names,
    }
    assert types("--origin", "火星") == (2, "沒有這個文化來源：火星\n可用的文化來源：歐美現代作品與大眾文化、跨文化或來源不明\n")
    assert types("--genre", "料理")[1].startswith("沒有這個常見題材：料理\n可用的常見題材：校園、")


@pytest.mark.parametrize(
    "argv",
    [
        ("--unmarked", "--role", "ally"), ("--unmarked", "--genre", "wuxia"), ("--role", "ally", "--role", "opponent"),
        ("--origin=general", "--origin", "general"), ("--unmarked", "--unmarked"), ("--role", "ally", "--sample", "0"),
        ("--role", "ally", "--sample", "1", "--sample", "2"), ("--sample", "1"), ("--role", " "), ("對手",),
    ],
)
def test_types_conflicting_options_exit_2(types, argv):
    code, output = types(*argv)
    assert code == 2 and output.startswith("用法：") and "ekotoba types [--origin" in output
