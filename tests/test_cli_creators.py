"""Roles, creations and originators in the search and show commands. All facts here are invented."""

import json

import pytest

from test_cli_entry import edit_entry, run, value  # noqa: F401 (run is a fixture)
from test_cli_search import add_entry, ids
from test_cli_styles import record_lines
from test_dataset import CREATORS, TERMS, dataset, edit_record, replace_once, update_checksum  # noqa: F401 (dataset is a fixture)

LIGHT = "visual-basics/light-colour.jsonl"
SHINKAI, TOP_LIGHT = "ek-000105", "ek-000104"
CHECKED, UNCHECKED = "已查證（AI 依來源核對）", "未查證"
NOTHING = {"zh": None, "ja": None, "en": None}


def linked(content, verified_by="ai"):
    page = {"title": "Invented page", "url": "https://example.org/en/light", "language": "en", "retrieved": "2026-12-25"}
    return {"value": content, "source": "ekotoba-research", "origin": "ai", "verified_by": verified_by,
            "references": [page] if verified_by else [], "origin_language_note": None}


def set_creator(root, **fields):
    for field, content in fields.items():
        edit_record(root, CREATORS, SHINKAI, [field], content)


def add_creator(root, number, name, roles, **fields):
    """Add a creator like the one of the fixture, with other names and `fields` of the record."""
    entries, records = root / "visual-creators/creator.jsonl", root / CREATORS
    entry, record = (json.loads(path.read_text(encoding="utf-8").splitlines()[0]) for path in (entries, records))
    entry_id = f"ek-{number:06}"
    entry.update(id=entry_id, names={**NOTHING, "zh": value(name, "wikidata")}, search_forms=[name])
    record.update(id=entry_id, role=roles, **fields)
    for path, row in ((entries, entry), (records, record)):
        with path.open("a", encoding="utf-8") as file:
            file.write(json.dumps(row, ensure_ascii=False) + "\n")
        update_checksum(root, path.relative_to(root).as_posix())


def make_technique(root):
    edit_entry(root, LIGHT, TOP_LIGHT, secondary_categories=[value("style/medium", "ekotoba", "ai")])


def show(run, entry_id, root):  # noqa: F811
    return json.loads(run("show", entry_id, "--json", root=root)[1])


# Acceptance 6


def test_role_shown(run, dataset):  # noqa: F811
    set_creator(dataset, role=[linked("artist"), linked("inventor", None)])

    assert record_lines(run("show", SHINKAI, root=dataset)[1]).splitlines()[:3] == [
        f"角色：藝術家［來源：ekotoba-research；AI 產生；{CHECKED}；依據 1］",
        f"角色：發明者［來源：ekotoba-research；AI 產生；{UNCHECKED}］",
        "原文名稱：（無資料）",
    ]
    record = show(run, SHINKAI, dataset)["record"]
    assert [(role["value"], role["label"], role["verified_by"]) for role in record["role"]] == [
        ("artist", "藝術家", "ai"), ("inventor", "發明者", None)]
    assert (record["verified_by"], record["created"]) == ("ai", [])


@pytest.mark.parametrize(
    ("changes", "verified_by"),
    [
        ({}, "ai"),
        ({"role": [linked("inventor"), linked("company", None)]}, None),
        ({"created": [linked(TOP_LIGHT, None)]}, None),
        ({"role": [linked("architect")], "created": []}, None),
        ({"role": [linked("theorist")], "created": []}, "ai"),
        ({"historical_background": {"zh": linked("甲"), "ja": linked("乙"), "en": linked("c", None)}}, None),
    ],
    ids=["all-verified", "role-unverified", "creation-unverified", "maker-without-creation", "theorist", "background-unverified"],
)
def test_creator_without_traits_is_verified_by_all_the_rest(run, dataset, changes, verified_by):  # noqa: F811
    fields = {"role": [linked("inventor")], "created": [linked(TOP_LIGHT)], "visual_traits": NOTHING, **changes}
    set_creator(dataset, **{field: content for field, content in fields.items() if content})  # nothing created as it is

    assert show(run, SHINKAI, dataset)["record"]["verified_by"] == verified_by
    line = run("search", "新海誠", "--domain", "visual-creators", root=dataset)[1]
    assert line.endswith("\t已查證\n" if verified_by else "\t未查證\n")


# Acceptance 8


def test_inventor_shows_technique_effect(run, dataset):  # noqa: F811
    make_technique(dataset)
    set_creator(dataset, role=[linked("inventor")], created=[linked(TOP_LIGHT)])

    lines = record_lines(run("show", SHINKAI, root=dataset)[1]).splitlines()
    start = lines.index(f"創造的技術：頂光（{TOP_LIGHT}）［來源：ekotoba-research；AI 產生；{CHECKED}；依據 1］")
    assert lines[start + 1:start + 4] == [
        f"  中文視覺效果：頭頂與肩膀明亮，眼窩落在陰影裡。［{CHECKED}］",
        f"  日文視覺效果：頭頂と肩が明るく、目元に影が落ちる。［{CHECKED}］",
        f"  英文視覺效果：Bright hair and shoulders, shadowed eye sockets.［{CHECKED}］",
    ]
    [created] = show(run, SHINKAI, dataset)["record"]["created"]
    assert (created["value"], created["names"]["zh"]) == (TOP_LIGHT, "頂光")
    assert created["visual_traits"]["zh"]["value"] == "頭頂與肩膀明亮，眼窩落在陰影裡。"

    assert f"\n發明者：新海誠（{SHINKAI}）［{CHECKED}］\n" in run("show", TOP_LIGHT, root=dataset)[1]


@pytest.mark.parametrize("subcategory", ["design/finish", "design/material"])
def test_finish_or_material_counts_as_an_invention(run, dataset, subcategory):  # noqa: F811
    replace_once(dataset, "catalogue.json", "light-colour/direction", subcategory)
    edit_entry(dataset, LIGHT, TOP_LIGHT, subcategory=value(subcategory, "ekotoba", "ai"))
    set_creator(dataset, role=[linked("inventor")], created=[linked(TOP_LIGHT)])

    assert f"\n發明者：新海誠（{SHINKAI}）" in run("show", TOP_LIGHT, root=dataset)[1]


# Acceptance 9


def test_role_query_lists_holders(run, dataset):  # noqa: F811
    unverified = {language: linked("x", None) for language in NOTHING}
    add_creator(dataset, 106, "甲", [linked("architect")], visual_traits=unverified)
    add_creator(dataset, 107, "乙", [linked("artist"), linked("architect", None)])
    add_creator(dataset, 108, "丙", [linked("interior-designer")])

    def search(*argv):
        return run("search", *argv, root=dataset)

    code, output = search("建築師", "--domain", "visual-creators")
    assert (code, ids(output)) == (0, ["ek-000107", "ek-000106"])
    assert search("Architect", "--domain", "visual-creators") == (code, output)
    assert ids(search("interior-designer", "--domain", "visual-creators")[1]) == ["ek-000108"]
    report = json.loads(search("建築師", "--domain", "visual-creators", "--json")[1])
    assert (report["total"], report["creator_total"]) == (2, 0)
    assert [(item["matched_field"], item["matched_text"]) for item in report["results"]] == [("role", "architect")] * 2

    assert json.loads(search("建築師", "--json")[1])["creator_total"] == 0


def test_word_in_text_not_listed(run, dataset):  # noqa: F811
    edit_record(dataset, CREATORS, SHINKAI, ["visual_traits", "zh", "value"], "畫面像建築師的草圖。")

    assert run("search", "建築師", "--domain", "visual-creators", root=dataset)[0] == 1
    assert ids(run("search", "建築師的草圖", "--domain", "visual-creators", root=dataset)[1]) == [SHINKAI]


# Acceptance 12


def test_piece_shows_designer(run, dataset):  # noqa: F811
    set_creator(dataset, role=[linked("product-designer"), linked("inventor")], created=[linked(TOP_LIGHT)])

    lines = run("show", TOP_LIGHT, root=dataset)[1].splitlines()
    line = f"設計者：新海誠（{SHINKAI}）［{CHECKED}］"
    assert lines[lines.index(line) - 1].startswith("英文視覺特徵：") and lines[lines.index(line) + 1].startswith("依據 1：")
    assert show(run, TOP_LIGHT, dataset)["originators"] == [
        {"id": SHINKAI, "names": {"zh": "新海誠", "ja": "新海誠", "en": "Makoto Shinkai"}, "verified_by": "ai"}]

    lines = run("show", SHINKAI, root=dataset)[1].splitlines()
    [start] = [number for number, line in enumerate(lines) if line.startswith(f"設計的作品：頂光（{TOP_LIGHT}）［")]
    assert lines[start + 1] == f"  中文視覺特徵：頭頂與肩膀明亮，眼窩落在陰影裡。［{CHECKED}］"


def test_credit_note_shown_on_both_sides(run, dataset):  # noqa: F811
    note = "與另一人合作，分工有爭議。"
    set_creator(dataset, role=[linked("product-designer")], created=[{**linked(TOP_LIGHT), "credit_note": note}])

    assert f"\n設計者：新海誠（{SHINKAI}）［{CHECKED}；歸屬說明：{note}］\n" in run("show", TOP_LIGHT, root=dataset)[1]
    assert f"；依據 1；歸屬說明：{note}］\n" in run("show", SHINKAI, root=dataset)[1]
    [originator] = show(run, TOP_LIGHT, dataset)["originators"]
    assert originator["credit_note"] == note


def test_no_designer_recorded(run, dataset):  # noqa: F811
    assert show(run, TOP_LIGHT, dataset)["originators"] == []
    output = run("show", TOP_LIGHT, root=dataset)[1]
    assert "設計者" not in output and "發明者" not in output


def test_piece_without_a_record_shows_designer_and_no_traits(run, dataset):  # noqa: F811
    add_entry(dataset, 110, "無紀錄的椅子")
    set_creator(dataset, role=[linked("product-designer")], created=[linked("ek-000110", None)])

    assert run("show", "ek-000110", root=dataset)[1].endswith(f"\n設計者：新海誠（{SHINKAI}）［{UNCHECKED}］\n")
    assert "\n  視覺特徵：（無資料）\n" in run("show", SHINKAI, root=dataset)[1]
    assert show(run, SHINKAI, dataset)["record"]["created"][0]["visual_traits"] == NOTHING
