"""The search command. Entries added by these tests are invented."""

import json
import os
import shutil
import subprocess
from functools import partial
from pathlib import Path

import pytest

from ekotoba.cli import main
from test_cli_entry import run  # noqa: F401 (a fixture)
from test_dataset import CREATORS, FACE, FIXTURE, TYPE_ENTRIES, dataset, edit_record, update_checksum  # noqa: F401 (dataset is a fixture)

SKILL = Path(__file__).parent.parent / "plugin" / "skills" / "visual-lexicon"


@pytest.fixture
def search(run):  # noqa: F811
    return partial(run, "search")


def value(text, confirmed_by=None):
    return {"value": text, "source": "ekotoba", "origin": "manual", "confirmed_by": confirmed_by}


def add_entry(root, number, zh, synonyms=(), description=None, tag=None, aliases=(), count=None,
              forms=(), confirmed_by=None, en=None, other_names={}, other_synonyms={}):
    def optional(content):
        return None if content is None else value(content, confirmed_by)

    entry = {
        "id": f"ek-{number:06}",
        "domain": "visual-basics",
        "category": value("face", confirmed_by),
        "subcategory": value("face/look", confirmed_by),
        "secondary_categories": [],
        "names": {"zh": optional(zh), "ja": None, "en": optional(en),
                  **{language: optional(text) for language, text in other_names.items()}},
        "synonyms": {"zh": [value(text, confirmed_by) for text in synonyms], "ja": [], "en": [],
                     **{language: [value(text, confirmed_by)] for language, text in other_synonyms.items()}},
        "descriptions": {"zh": optional(description), "ja": None, "en": None},
        "danbooru_tag": optional(tag),
        "tag_aliases": [value(text, confirmed_by) for text in aliases],
        "usage_count": optional(count),
        "search_forms": list(forms),
    }
    with (root / FACE).open("a", encoding="utf-8") as file:
        file.write(json.dumps(entry, ensure_ascii=False) + "\n")
    update_checksum(root, FACE)


def ids(output):
    return [line.split("\t")[0] for line in output.splitlines()]


JITOME_LINE = "ek-000001\t鄙視眼\tジト目\tjitome\t使用 20000 次\t未確認\n"
LOCAL_MATCH = "\t符合的文字僅存本機，不屬於資料集\n"


@pytest.mark.parametrize(
    "query",
    ["ジト目", "鄙視眼", "鄙视眼", "Jitome", "輕蔑的眼神", "轻蔑的眼神", "scornful_eyes", "ｼﾞﾄ目", "懷疑"],
)
def test_search_three_languages(search, query):
    assert search(query) == (0, JITOME_LINE)


@pytest.mark.parametrize("dot", "·・･．‧•˙∙")
def test_name_is_found_with_any_middle_dot_and_shown_as_stored(search, dataset, dot):
    stored = {f"ek-{number:06}": f"安娜{mark}範例" for number, mark in enumerate("·・．‧•˙", 10)}
    for entry_id, name in stored.items():
        add_entry(dataset, int(entry_id[3:]), name)

    found = json.loads(search(f"安娜{dot}範例", "--json", root=dataset)[1])["results"]

    assert {result["id"]: result["matched_text"] for result in found} == stored


def test_dot_that_joins_no_two_words_stays_what_it_is(search, dataset):
    add_entry(dataset, 10, None, en="V.R. sample", tag="._.")
    add_entry(dataset, 11, None, en="V·R sample", tag="•_•")

    for query, entry_id in [("v.r", "ek-000010"), ("v・r", "ek-000011"), ("._.", "ek-000010"), ("•_•", "ek-000011")]:
        assert ids(search(query, root=dataset)[1])[0] == entry_id, query


@pytest.mark.parametrize(
    ("name", "query"),
    [("安娜·範例", "安娜範例"), ("安娜 範例", "安娜・範例"), ("安娜 · 範例", "安娜範例"), ("アンナチェア", "アンナ・チェア"),
     ("M.C. Example", "MC Example")],
)
def test_whole_name_is_found_without_its_dots_and_spaces(search, dataset, name, query):
    file = "visual-creators-creator.jsonl"
    creator = json.loads((dataset / file).read_text(encoding="utf-8").splitlines()[0])["id"]
    edit_record(dataset, file, creator, ["names", "zh"], value(name))
    add_entry(dataset, 10, "甲", synonyms=[name])

    for entry_id, options in [("ek-000010", []), (creator, ["--domain", "visual-creators"])]:
        results = json.loads(search(query, *options, "--json", root=dataset)[1])["results"]
        assert [(result["id"], result["matched_text"]) for result in results] == [(entry_id, name)]


def test_name_without_dots_ranks_between_exact_and_partial_and_only_when_whole(search, dataset):
    add_entry(dataset, 10, "星星燈", count=9000)
    add_entry(dataset, 11, "星・星", count=8000)
    add_entry(dataset, 12, "甲", synonyms=["星星"])
    add_entry(dataset, 13, "星・星眼", count=9000)
    add_entry(dataset, 14, "乙", description="星・星", count=9000)
    add_entry(dataset, 15, "・ ・")

    assert ids(search("星星", root=dataset)[1]) == ["ek-000012", "ek-000011", "ek-000010"]
    assert ids(search("・", root=dataset)[1]) == ["ek-000013", "ek-000011", "ek-000015", "ek-000014"]


def test_json_reports_the_stored_text_that_matched(search):
    code, output = search("轻蔑的眼神", "--json")

    assert code == 0
    assert json.loads(output) == {
        "schema_version": 3,
        "total": 1,
        "creator_total": 0,
        "results": [
            {
                "id": "ek-000001",
                "names": {"zh": "鄙視眼", "ja": "ジト目", "en": "jitome"},
                "danbooru_tag": "jitome",
                "usage_count": 20000,
                "confirmed": False,
                "has_record": False,
                "verified_by": None,
                "stock_character": None,
                "matched_field": "synonyms.zh",
                "matched_text": "輕蔑的眼神",
            }
        ],
    }


@pytest.mark.parametrize(
    ("query", "field", "text"),
    [
        ("鄙视眼", "names.zh", "鄙視眼"),
        ("怀疑", "descriptions.zh", "半閉著眼、帶有不屑或懷疑的眼神。"),
        ("scornful eyes", "tag_aliases", "scornful_eyes"),
        ("眼窩", "visual_traits.zh", "頭頂與肩膀明亮，眼窩落在陰影裡。"),
        ("目元", "visual_traits.ja", "頭頂と肩が明るく、目元に影が落ちる。"),
        ("shadowed eye", "visual_traits.en", "Bright hair and shoulders, shadowed eye sockets."),
        ("가상 필름 카메라", "original_name", "가상 필름 카메라"),
        ("緊貼鏡頭", "historical_background.zh", "閃光燈緊貼鏡頭且只照亮近處，所以前景過亮。"),
        ("発光部", "historical_background.ja", "発光部がレンズに近く手前しか照らさないため、手前が明るく飛ぶ。"),
        ("beside the lens", "historical_background.en",
         "The flash sits beside the lens and lights only what is near, so the foreground is too bright."),
    ],
)
def test_matched_field_names_where_the_text_is_stored(search, query, field, text):
    result = json.loads(search(query, "--json")[1])["results"][0]

    assert (result["matched_field"], result["matched_text"]) == (field, text)


def test_search_form_that_fits_two_stored_texts_is_reported_itself(search, dataset):
    add_entry(dataset, 10, "紅眼", synonyms=["藍眼"], forms=["紅眼", "红眼", "藍眼", "蓝眼"])

    result = json.loads(search("蓝眼", "--json", root=dataset)[1])["results"][0]

    assert (result["matched_field"], result["matched_text"]) == ("search_forms", "蓝眼")


def test_local_wiki_searched_when_present(search, tmp_path):
    wiki = tmp_path / "wiki.jsonl"
    assert search("half-lidded", local_wiki=wiki)[0] == 1

    row = {"tag": "jitome", **value("Invented half-lidded text."), "source": "danbooru-wiki"}
    wiki.write_text(json.dumps(row) + "\n", encoding="utf-8")

    assert search("half-lidded", local_wiki=wiki) == (0, JITOME_LINE.replace("\n", LOCAL_MATCH))
    marks = [json.loads(search(query, "--json", local_wiki=wiki)[1])["results"][0].get("local_only")
             for query in ("half-lidded", "jitome", "懷疑")]
    assert marks == [True, None, None]


def test_domain_filters_results(search):
    grain = "ek-000004\t膠片顆粒\t（無資料）\tfilm_grain\t使用 9000 次\t未確認\n"

    assert search("顆粒", "--domain", "visual-basics") == (0, grain)
    assert search("顆粒", "--domain", "storyboard") == (0, grain)
    assert search("微笑", "--domain", "storyboard")[0] == 1


# Acceptance 9 of the styles change

SHINKAI = "ek-000105\t新海誠\t新海誠\t無 Danbooru 標籤\t無使用次數\t已查證\n"
CREATOR_LEFT = "另有 1 位創作者相符；加上 --domain visual-creators 可查看\n"


def test_creator_found_in_the_creator_domain(search):
    for query in ("新海誠", "新海诚", "makoto shinkai", "天空"):
        assert search(query, "--domain", "visual-creators") == (0, SHINKAI)

    report = json.loads(search("新海誠", "--domain", "visual-creators", "--json")[1])
    [creator] = report["results"]
    assert report["creator_total"] == 0
    assert (creator["has_record"], creator["verified_by"], creator["confirmed"]) == (True, "ai", False)


def test_general_search_counts_creators_and_lists_none(search, dataset):
    assert search("新海誠") == (0, CREATOR_LEFT)
    code, output = search("新海誠", "--json")
    assert (code, json.loads(output)) == (0, {"schema_version": 3, "total": 0, "creator_total": 1, "results": []})

    add_entry(dataset, 10, "天空", confirmed_by="ai")
    sky = "ek-000010\t天空\t（無資料）\t無 Danbooru 標籤\t無使用次數\t已確認\n"
    assert search("天空", root=dataset) == (0, sky + CREATOR_LEFT)
    assert search("天空", "--domain", "visual-basics", root=dataset) == (0, sky)


def test_trait_text_is_searched_at_the_level_of_descriptions(search, dataset):
    add_entry(dataset, 10, "甲", description="眼窩", count=5)
    add_entry(dataset, 11, "乙", description="眼窩")
    add_entry(dataset, 200, "大眼窩")

    code, output = search("眼窩", "--sort", "tag", root=dataset)

    assert ids(output) == ["ek-000200", "ek-000010", "ek-000011", "ek-000104"]
    assert output.splitlines()[-1] == "ek-000104\t頂光\tトップライト\t無 Danbooru 標籤\t無使用次數\t已查證"


def test_original_name_is_searched_like_a_synonym_and_background_like_descriptions(search, dataset):
    add_entry(dataset, 10, "가상 필름 카메라")
    add_entry(dataset, 11, "乙", synonyms=["가상 필름 카메라"])
    add_entry(dataset, 12, "大緊貼鏡頭")
    add_entry(dataset, 200, "대형 가상 필름 카메라")
    add_entry(dataset, 201, "丙", description="緊貼鏡頭")

    names = search("가상 필름 카메라", "--sort", "tag", root=dataset)[1]
    assert ids(names) == ["ek-000010", "ek-000011", "ek-000101", "ek-000200"]
    assert ids(search("緊貼鏡頭", "--sort", "tag", root=dataset)[1]) == ["ek-000012", "ek-000101", "ek-000201"]


def test_original_name_of_a_creator_follows_the_rules_on_domains(search, dataset):
    name = {
        "value": "가상 감독", "source": "ekotoba", "origin": "manual", "verified_by": "user", "references": [],
        "origin_language_note": None, "language": "ko",
    }
    edit_record(dataset, CREATORS, "ek-000105", ["original_name"], name)

    assert search("가상 감독", root=dataset) == (0, CREATOR_LEFT)
    assert search("가상 감독", "--domain", "visual-creators", root=dataset) == (0, SHINKAI)


def test_unknown_domain_exit_2(search):
    code, output = search("微笑", "--domain", "manga")
    assert code == 2
    assert "沒有這個領域" in output
    assert "visual-basics" in output and "storyboard" in output

    code, output = search("微笑", "--domain", "manga", "--json")
    assert code == 2
    assert json.loads(output) == {
        "schema_version": 3,
        "error": "unknown_domain",
        "message": output_message(output),
        "domains": ["visual-basics", "storyboard", "visual-creators"],
    }


def output_message(output):
    message = json.loads(output)["message"]
    assert message
    return message


def test_count_shown_and_no_tag_stated(search):
    assert search("水彩") == (0, "ek-000003\t水彩\t水彩\twatercolor_(medium)\t使用 22913 次\t未確認\n")
    assert search("濕畫法") == (0, "ek-000006\t濕畫法\t（無資料）\t無 Danbooru 標籤\t無使用次數\t未確認\n")

    result = json.loads(search("濕畫法", "--json")[1])["results"][0]
    assert result["danbooru_tag"] is None
    assert result["usage_count"] is None


def test_confirmed_only_when_every_filled_field_is(search, dataset, tmp_path):
    add_entry(dataset, 10, "測試詞", tag="test_word", count=5, confirmed_by="ai")

    line = "ek-000010\t測試詞\t（無資料）\ttest_word\t使用 5 次\t已確認\n"
    assert search("測試詞", root=dataset) == (0, line)

    # Local wiki text is not part of the dataset.
    wiki = tmp_path / "wiki.jsonl"
    row = {"tag": "test_word", **value("Invented local text."), "source": "danbooru-wiki"}
    wiki.write_text(json.dumps(row) + "\n", encoding="utf-8")
    assert search("local text", root=dataset, local_wiki=wiki) == (0, line.replace("\n", LOCAL_MATCH))


def test_english_name_shown_when_it_is_the_only_name(search, dataset):
    add_entry(dataset, 10, None, en="side glance")

    assert search("side glance", root=dataset) == (0, "ek-000010\tside glance\t（無資料）\t無 Danbooru 標籤\t無使用次數\t未確認\n")


def test_order_is_match_kind_then_count_then_id(search, dataset):
    add_entry(dataset, 19, "甲", description="有星星", count=9000)
    add_entry(dataset, 18, "星星眼", count=8000)
    add_entry(dataset, 17, "乙", synonyms=["大星星"], count=8500)
    add_entry(dataset, 16, "丙", aliases=["星星"], count=10)
    add_entry(dataset, 15, "丁", synonyms=["星星"], count=20)
    add_entry(dataset, 14, "戊", tag="星星", count=0)
    add_entry(dataset, 13, "星星")
    add_entry(dataset, 12, "星星")
    add_entry(dataset, 11, "星星", count=1)

    code, output = search("星星", root=dataset)

    assert code == 0
    assert ids(output) == [f"ek-0000{n}" for n in (11, 14, 12, 13, 15, 16, 17, 18, 19)]


def test_every_word_must_occur_in_the_entry(search, dataset):
    add_entry(dataset, 10, "grain of film", count=99999)
    add_entry(dataset, 11, "grain", description="seen on film", count=5)
    add_entry(dataset, 12, "grain", count=5)

    for words in (["film", "grain"], ["film grain"], ["film_grain"]):
        code, output = search(*words, root=dataset)
        assert code == 0
        assert ids(output) == ["ek-000004", "ek-000010", "ek-000011"]


def test_more_than_ten_matches(search, dataset):
    for number in range(10, 20):
        add_entry(dataset, number, "星星")
    first_ten = [f"ek-0000{n}" for n in range(10, 20)]
    assert ids(search("星星", root=dataset)[1]) == first_ten

    add_entry(dataset, 20, "星星")
    code, output = search("星星", root=dataset)
    assert code == 0
    assert output.splitlines()[-1] == "共 11 筆，顯示前 10 筆；加上 --all 可看全部"
    assert ids(output)[:-1] == first_ten
    assert ids(search("星星", "--all", root=dataset)[1]) == [*first_ten, "ek-000020"]

    limited = json.loads(search("星星", "--json", root=dataset)[1])
    assert (limited["total"], len(limited["results"])) == (11, 10)
    full = json.loads(search("星星", "--json", "--all", root=dataset)[1])
    assert (full["total"], len(full["results"])) == (11, 11)


@pytest.mark.parametrize("query", ["沒有這種詞", "inseki", "wet_clothes"])
def test_no_match(search, query):
    code, output = search(query)
    assert code == 1
    assert output.startswith("找不到相符的詞")
    assert "agent" in output

    code, output = search(query, "--json")
    assert code == 1
    assert json.loads(output) == {"schema_version": 3, "total": 0, "creator_total": 0, "results": []}


# The find command


@pytest.fixture
def find(run):  # noqa: F811
    return partial(run, "find")


def found_by(output):
    """Return [(id, matched phrasing)] of the candidates of each idea."""
    return [[(found["id"], found["matched_query"]) for found in result["candidates"]] for result in json.loads(output)["results"]]


def test_find_shows_each_idea_in_the_given_order(find):
    wash = "濕畫法\t1 筆相符\n  ek-000006\t濕畫法\t（無資料）\t無 Danbooru 標籤\t無使用次數\t未確認\t畫風與質感／媒材\t由「濕畫法」找到\n"
    jitome = "沒有這種詞| |jitome\t1 筆相符\n  " + JITOME_LINE.replace("\n", "\t臉部與表情／眼神\t由「jitome」找到\n")

    assert find("濕畫法", "沒有這種詞| |jitome", "濕畫法") == (0, wash + jitome + wash)
    assert find("沒有這種詞|也沒有", "濕畫法") == (1, "沒有這種詞|也沒有\t找不到對應的詞\n" + wash)


def test_find_json(search, find):
    [jitome] = json.loads(search("scornful eyes", "--json")[1])["results"]
    category = {"category": {"id": "face", "name": "臉部與表情"}, "subcategory": {"id": "face/look", "name": "眼神"}}

    code, output = find("沒有這種詞", " bad  idea | scornful  eyes", "--json")

    assert (code, json.loads(output)) == (1, {
        "schema_version": 3,
        "results": [
            {"query": "沒有這種詞", "total": 0, "creator_total": 0, "candidates": []},
            {"query": "bad idea | scornful eyes", "total": 1, "creator_total": 0,
             "candidates": [{**jitome, **category, "matched_query": "scornful eyes"}]},
        ],
    })


def test_find_lists_each_word_once_under_its_best_match_and_five_at_most(find, dataset):
    add_entry(dataset, 10, "星星燈", synonyms=["月亮"], count=5)
    add_entry(dataset, 11, "月亮星星", count=9000)
    add_entry(dataset, 12, "甲", description="星星", count=99999)
    add_entry(dataset, 13, "月亮燈")
    add_entry(dataset, 14, "星星", count=1)
    ranked = [("ek-000014", "星星"), ("ek-000010", "月亮"), ("ek-000011", "星星"), ("ek-000013", "月亮"), ("ek-000012", "星星")]

    code, output = find("星星|月亮", "--json", root=dataset)
    assert (code, found_by(output)) == (0, [ranked])

    add_entry(dataset, 15, "大月亮", count=7)
    first, *words = find("星星|月亮", root=dataset)[1].splitlines()
    assert first == "星星|月亮\t6 筆相符，顯示前 5 筆"
    assert [word.split("\t")[0].strip() for word in words] == [f"ek-0000{n}" for n in (14, 10, 11, 15, 13)]


def test_find_marks_a_word_that_only_a_text_mentions(find, tmp_path):
    wiki = tmp_path / "wiki.jsonl"
    row = {"tag": "jitome", **value("Invented half-lidded text."), "source": "danbooru-wiki"}
    wiki.write_text(json.dumps(row) + "\n", encoding="utf-8")
    mark = "\t只在說明文字中提到\n"

    for query in ("懷疑", "眼窩", "緊貼鏡頭"):  # a description, a trait and a background
        assert find(query)[1].endswith(mark), query
    assert mark not in find("jitome")[1]
    output = find("half-lidded", local_wiki=wiki)[1]
    assert LOCAL_MATCH.strip() in output and output.endswith(mark)


def test_find_counts_creators_and_lists_none(find):
    code, output = find("新海誠|makoto shinkai")

    assert code == 1
    assert output == "新海誠|makoto shinkai\t找不到對應的詞\n  " + CREATOR_LEFT.replace("加上", "用 ekotoba search 加上")
    assert json.loads(find("新海誠|makoto shinkai", "--json")[1])["results"][0]["creator_total"] == 1


def test_find_takes_an_idea_that_starts_with_a_hyphen(find, dataset):
    add_entry(dataset, 10, "甲", tag="-_-")
    add_entry(dataset, 11, "乙", tag="--x")

    assert found_by(find("-_-|沒有", "--json", root=dataset)[1])[0][0] == ("ek-000010", "-_-")
    assert found_by(find("--json", "--", "--x", root=dataset)[1]) == [[("ek-000011", "--x")]]


@pytest.mark.parametrize(
    "argv",
    [[], ["seek", "眼"], ["find"], ["find", "眼", " "], ["find", "|_ "], ["find", "眼", "--all"], ["search"], ["search", ""], ["search", "_ "], ["search", "眼", "--domain"], ["search", "眼", "--al"],
     ["show"], ["show", "_"], ["show", "jitome", "smile"], ["check"], ["check", " "], ["check", "jitome", " "],
     ["check", "jitome", "--all"], ["sources", "extra"], ["styles", " "], ["sources", "-_-"],
     ["check", "jitome", "--jsn"], ["show", "jitome", "--jsn"], ["search", "jitome", "--jsn"]],
)
def test_incomplete_command(capsys, tmp_path, argv):
    # The dataset is missing, so reading it would give another message.
    assert main(argv, root=tmp_path) == 2
    output = capsys.readouterr().out
    assert output.startswith("用法：ekotoba search") and all(f"ekotoba {name}" in output for name in ("show", "styles", "sources", "check"))
    assert "<標籤...>" in output and "單引號" in output and "ekotoba find '留聲機' '空椅子|椅子|chair'" in output

    assert main([*argv, "--json"], root=tmp_path) == 2
    output = capsys.readouterr().out
    assert json.loads(output) == {"schema_version": 3, "error": "usage", "message": output_message(output)}


def test_damaged_dataset_names_file_and_recovery(search, find, dataset, tmp_path):
    (dataset / FACE).write_text("damaged", encoding="utf-8")
    rebuild = "uv run python -m pipeline.maintain rebuild"

    code, output = search("眼", root=dataset)
    assert code == 2
    assert FACE in output
    assert "重新安裝或更新" in output
    assert rebuild not in output
    assert find("眼", root=dataset) == (code, output)

    (tmp_path / "pipeline").mkdir()
    code, output = search("眼", root=dataset)
    assert code == 2
    assert FACE in output
    assert rebuild in output

    code, output = search("眼", "--json", root=dataset)
    assert code == 2
    assert json.loads(output) == {
        "schema_version": 3,
        "error": "dataset_unusable",
        "message": output_message(output),
        "file": FACE,
        "recovery": "rebuild",
    }


def test_damaged_local_wiki_names_the_fetch_command(search, dataset, tmp_path):
    (tmp_path / "pipeline").mkdir()
    wiki = tmp_path / "wiki.jsonl"
    wiki.write_text("damaged\n", encoding="utf-8")

    code, output = search("眼", root=dataset, local_wiki=wiki)
    assert code == 2
    assert str(wiki) in output
    assert "uv run python -m pipeline.maintain fetch" in output
    assert "rebuild" not in output

    code, output = search("眼", "--json", root=dataset, local_wiki=wiki)
    assert code == 2
    assert json.loads(output) == {
        "schema_version": 3,
        "error": "dataset_unusable",
        "message": output_message(output),
        "file": str(wiki),
        "recovery": "fetch",
    }


def test_script_runs_through_a_symlink_from_any_directory(tmp_path):
    skill = tmp_path / "repo" / "plugin" / "skills" / "visual-lexicon"
    shutil.copytree(SKILL, skill, ignore=shutil.ignore_patterns("__pycache__", "data"))
    shutil.copytree(FIXTURE, skill / "data")
    wiki = tmp_path / "repo" / ".local" / "danbooru-wiki.jsonl"
    wiki.parent.mkdir()
    row = {"tag": "jitome", **value("Invented half-lidded text."), "source": "danbooru-wiki"}
    wiki.write_text(json.dumps(row) + "\n", encoding="utf-8")
    link = tmp_path / "ekotoba"
    link.symlink_to(skill / "bin" / "ekotoba")
    before = sorted(tmp_path.rglob("*"))

    environment = {name: text for name, text in os.environ.items() if not name.startswith("PYTHON")}
    environment["PYTHONIOENCODING"] = "cp950"  # it lacks characters of the dataset
    done = subprocess.run([link, "search", "half-lidded"], cwd="/", env=environment, capture_output=True, encoding="utf-8")

    assert (done.returncode, done.stdout, done.stderr) == (0, JITOME_LINE.replace("\n", LOCAL_MATCH), "")
    found = subprocess.run([link, "find", "half-lidded"], cwd="/", env=environment, capture_output=True, encoding="utf-8")
    assert (found.returncode, "\tjitome\t" in found.stdout, found.stderr) == (0, True, "")
    assert sorted(tmp_path.rglob("*")) == before

    reader, writer = os.pipe()
    os.close(reader)  # as `head` does once it has enough
    assert subprocess.run([link, "sources"], stdout=writer, stderr=subprocess.PIPE).stderr == b""
    os.close(writer)


def test_word_boundary_ranks_ahead_of_intra_word_substring(capsys):
    from ekotoba.cli import main

    code = main(["search", "chair", "--json"])
    assert code == 0
    data = json.loads(capsys.readouterr().out)
    assert data["schema_version"] == 3
    tags = [r["danbooru_tag"] for r in data["results"]]
    assert "chair" in tags
    assert "pubic_hair" not in tags


def test_sort_modes_and_invalid_sort(capsys):
    from ekotoba.cli import main

    # --sort record puts entries with research records ahead of unrecorded ones within the same level
    code = main(["search", "chair", "--sort", "record", "--json"])
    assert code == 0
    data = json.loads(capsys.readouterr().out)
    partial_flags = [r["has_record"] for r in data["results"] if r["danbooru_tag"] != "chair"]
    assert partial_flags == sorted(partial_flags, reverse=True)

    # --sort tag preserves usage_count ordering
    code = main(["search", "chair", "--sort", "tag", "--json"])
    assert code == 0
    data = json.loads(capsys.readouterr().out)
    assert data["results"][0]["danbooru_tag"] == "chair"

    # --sort balanced is default and keeps schema_version 3
    code = main(["find", "椅子|chair", "--sort", "balanced", "--limit", "10", "--json"])
    assert code == 0
    found = json.loads(capsys.readouterr().out)
    assert found["schema_version"] == 3
    assert found["results"][0]["total"] > 0

    # invalid --sort exits 2 with invalid_sort error
    code = main(["search", "chair", "--sort", "bogus", "--json"])
    assert code == 2
    err = json.loads(capsys.readouterr().out)
    assert err["error"] == "invalid_sort"


def test_subcategory_filter_on_search_and_find(capsys):
    from ekotoba.cli import main

    code = main(["search", "chair", "--subcategory", "objects/furniture", "--json"])
    assert code == 0
    data = json.loads(capsys.readouterr().out)
    assert data["total"] > 0
    assert "pubic_hair" not in [r["danbooru_tag"] for r in data["results"]]

    code = main(["find", "椅子|chair", "--subcategory", "objects/furniture", "--limit", "10", "--json"])
    assert code == 0
    found = json.loads(capsys.readouterr().out)
    assert found["results"][0]["total"] > 0
    assert "pubic_hair" not in [c["danbooru_tag"] for c in found["results"][0]["candidates"]]

    # unknown subcategory exits 2
    code = main(["search", "chair", "--subcategory", "objects/does-not-exist", "--json"])
    assert code == 2
    err = json.loads(capsys.readouterr().out)
    assert err["error"] == "unknown_subcategory"


def test_pool_sample_and_seed(capsys):
    from ekotoba.cli import main

    code = main(["pool", "--subcategory", "objects/furniture", "--sample", "5", "--seed", "42", "--json"])
    assert code == 0
    first = json.loads(capsys.readouterr().out)
    assert first["schema_version"] == 3
    assert len(first["entries"]) == 5

    code = main(["pool", "--subcategory", "objects/furniture", "--sample", "5", "--seed", "42", "--json"])
    assert code == 0
    repeat = json.loads(capsys.readouterr().out)
    assert [r["id"] for r in repeat["entries"]] == [r["id"] for r in first["entries"]]

    code = main(["pool", "--subcategory", "objects/furniture", "--sample", "5", "--seed", "99", "--json"])
    assert code == 0
    other = json.loads(capsys.readouterr().out)
    assert [r["id"] for r in other["entries"]] != [r["id"] for r in first["entries"]]

    code = main(["pool", "--subcategory", "objects/furniture", "--sample", "0", "--json"])
    assert code == 2
    assert json.loads(capsys.readouterr().out)["error"] == "usage"


def test_search_and_find_sample_and_seed(capsys):
    from ekotoba.cli import main

    code = main(["search", "chair", "--subcategory", "objects/furniture", "--sample", "5", "--seed", "42", "--json"])
    assert code == 0
    s1 = json.loads(capsys.readouterr().out)
    assert len(s1["results"]) == 5

    code = main(["search", "chair", "--subcategory", "objects/furniture", "--sample", "5", "--seed", "42", "--json"])
    assert code == 0
    s1_repeat = json.loads(capsys.readouterr().out)
    assert [r["id"] for r in s1_repeat["results"]] == [r["id"] for r in s1["results"]]

    code = main(["search", "chair", "--subcategory", "objects/furniture", "--sample", "5", "--seed", "99", "--json"])
    assert code == 0
    s2 = json.loads(capsys.readouterr().out)
    assert [r["id"] for r in s2["results"]] != [r["id"] for r in s1["results"]]

    code = main(["search", "chair", "--sample", "0", "--json"])
    assert code == 2
    assert json.loads(capsys.readouterr().out)["error"] == "usage"

    code = main(["find", "椅子|chair", "--subcategory", "objects/furniture", "--sample", "5", "--seed", "42", "--json"])
    assert code == 0
    f1 = json.loads(capsys.readouterr().out)
    assert len(f1["results"][0]["candidates"]) == 5

    code = main(["find", "椅子|chair", "--subcategory", "objects/furniture", "--sample", "5", "--seed", "99", "--json"])
    assert code == 0
    f2 = json.loads(capsys.readouterr().out)
    assert [c["id"] for c in f2["results"][0]["candidates"]] != [c["id"] for c in f1["results"][0]["candidates"]]

    code = main(["find", "椅子|chair", "--sample", "0", "--json"])
    assert code == 2
    assert json.loads(capsys.readouterr().out)["error"] == "usage"



def add_korean_entry(root):
    add_entry(root, 10, None, other_names={"ko": "츤데레"}, other_synonyms={"ko": "새침데기"})


@pytest.mark.parametrize(("query", "field", "text"), [("츤데레", "names.ko", "츤데레"), ("새침데기", "synonyms.ko", "새침데기")])
def test_entry_is_found_by_its_korean_name_and_synonym(search, dataset, query, field, text):
    add_korean_entry(dataset)

    [result] = json.loads(search(query, "--json", root=dataset)[1])["results"]

    assert (result["id"], result["matched_field"], result["matched_text"]) == ("ek-000010", field, text)
    assert result["names"] == {"zh": None, "ja": None, "en": None, "ko": "츤데레"}
    assert search("ジト目", root=dataset) == (0, JITOME_LINE)


def test_unknown_korean_word_is_not_found(search, dataset):
    add_korean_entry(dataset)

    assert search("얀데레", root=dataset) == search("沒有這種詞", root=dataset)


def test_show_has_the_korean_name_and_synonym_lines(run, dataset):  # noqa: F811
    add_korean_entry(dataset)

    lines = run("show", "ek-000010", root=dataset)[1].splitlines()

    assert "韓文名稱：츤데레［來源：ekotoba；人工修正；未確認］" in lines
    assert "韓文同義詞：새침데기［來源：ekotoba；人工修正；未確認］" in lines


def test_entry_with_only_a_korean_name_has_it_in_the_name_column(run, search, typed_dataset):  # noqa: F811
    edit_record(typed_dataset, TYPE_ENTRIES, "ek-000202", ["names"],
                {"zh": None, "ja": None, "en": None, "ko": value("츤데레")})

    assert search("츤데레", root=typed_dataset)[1].split("\t")[:3] == ["ek-000202", "츤데레", "（無資料）"]
    listed = run("types", "--origin", "general", root=typed_dataset)[1].splitlines()
    assert "ek-000202\t츤데레\t（無資料）\t（無資料）" in [line.rsplit("\t", 4)[0] for line in listed]


def test_name_language_added_to_the_list_is_looked_up_and_shown(run, search, dataset, monkeypatch):  # noqa: F811
    monkeypatch.setattr("ekotoba.dataset.NAME_LANGUAGES", ("zh", "ja", "en", "ko", "fr"))
    add_entry(dataset, 10, None, other_names={"fr": "ombre portée"})

    assert ids(search("ombre portée", root=dataset)[1]) == ["ek-000010"]
    assert "法文名稱：ombre portée［" in run("show", "ek-000010", root=dataset)[1]
