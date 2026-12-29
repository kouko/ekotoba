"""The styles command, and records in the show command. The fixture's styles, traits and pages are invented."""

import json

import pytest

from test_cli_entry import run  # noqa: F401 (a fixture)
from test_dataset import STYLE, STYLES, dataset, edit_record, replace_once  # noqa: F401 (dataset is a fixture)

FAMILIES = ["攝影", "影視", "動畫", "手繪與繪畫", "印刷與平面", "3D 與遊戲"]
CAMERA = "ek-000101\t即可拍\t写ルンです風\tdisposable camera look\t已查證"
VAPORWAVE = "ek-000102\t（無資料）\t（無資料）\tvaporwave\t未查證"
CEL = "ek-000103\t賽璐珞動畫\tセルアニメ\tcel animation\t已查證"
UNVERIFIED_LEFT = "另有 1 種未查證；加上 --all 可看全部"


# Acceptance 1


def test_style_under_each_family(run, dataset):  # noqa: F811
    edit_record(dataset, STYLES, "ek-000102", ["families", "value"], ["print-graphic", "animation"])

    def styles(*argv):
        code, output = run("styles", *argv, root=dataset)
        return code, output.splitlines()

    assert styles() == (0, [
        "攝影\t已查證 1 種\t未查證 0 種",
        "影視\t已查證 1 種\t未查證 0 種",
        "動畫\t已查證 1 種\t未查證 1 種",
        "手繪與繪畫\t已查證 0 種\t未查證 0 種",
        "印刷與平面\t已查證 0 種\t未查證 1 種",
        "3D 與遊戲\t已查證 0 種\t未查證 0 種",
    ])
    assert styles("攝影") == styles("影視") == styles("film-tv") == (0, [CAMERA])
    assert styles("動畫") == (0, [CEL, UNVERIFIED_LEFT])
    assert styles("印刷與平面") == (0, [UNVERIFIED_LEFT])
    assert styles("動畫", "--all") == styles("--all", "動畫") == (0, [CEL, VAPORWAVE])
    assert styles("3D", "與遊戲") == (1, ["這個畫風大類還沒有畫風"])


def test_styles_json(run):  # noqa: F811
    code, output = run("styles", "--json")
    assert code == 0
    report = json.loads(output)
    assert report["schema_version"] == 3
    assert [family["name"] for family in report["families"]] == FAMILIES
    assert report["families"][4] == {
        "id": "print-graphic", "name": "印刷與平面", "verified_total": 0, "unverified_total": 1}

    totals = {"schema_version": 3, "family": "print-graphic", "verified_total": 0, "unverified_total": 1}
    assert json.loads(run("styles", "印刷與平面", "--json")[1]) == {**totals, "results": []}
    assert json.loads(run("styles", "印刷與平面", "--all", "--json")[1]) == {**totals, "results": [{
        "id": "ek-000102",
        "names": {"zh": None, "ja": None, "en": "vaporwave"},
        "families": ["print-graphic"],
        "has_record": True,
        "verified_by": None,
    }]}


def test_unknown_family_exit_2(run):  # noqa: F811
    code, output = run("styles", "雕塑")
    assert code == 2
    assert output == f"沒有這個畫風大類\n可用的畫風大類：{'、'.join(FAMILIES)}\n"

    code, output = run("styles", "雕塑", "--json")
    assert code == 2
    report = json.loads(output)
    assert report["error"] == "unknown_family"
    assert [family["name"] for family in report["families"]] == FAMILIES
    assert report["families"][5] == {"id": "3d-games", "name": "3D 與遊戲"}


def test_dataset_without_records(run, dataset):  # noqa: F811
    replace_once(dataset, "manifest.json", '"schema_version": 3', '"schema_version": 1')

    assert run("styles", root=dataset) == (1, "這份資料集還沒有畫風資料\n")
    assert json.loads(run("styles", "--json", root=dataset)[1]) == {"schema_version": 3, "families": []}
    assert run("styles", "攝影", root=dataset) == (2, "沒有這個畫風大類\n這份資料集還沒有畫風資料\n")
    assert run("search", "即可拍", root=dataset)[1].endswith("\t未確認\n")


# Acceptance 2 to 4

CHECKED = "［來源：ekotoba-research；AI 產生；已查證（AI 依來源核對）；依據 2、3］"
CAMERA_RECORD = f"""\
原文名稱：가상 필름 카메라（韓文）［來源：ekotoba-research；AI 產生；已查證（AI 依來源核對）；依據 1］
畫風大類：攝影、影視{CHECKED}
中文歷史背景：閃光燈緊貼鏡頭且只照亮近處，所以前景過亮。{CHECKED}
日文歷史背景：発光部がレンズに近く手前しか照らさないため、手前が明るく飛ぶ。{CHECKED}
英文歷史背景：The flash sits beside the lens and lights only what is near, so the foreground is too bright.{CHECKED}
中文視覺特徵：前景過亮、背景很暗，顏色偏暖。{CHECKED}
日文視覺特徵：手前が明るく飛び、背景は暗く沈む。色は暖かい。{CHECKED}
英文視覺特徵：Bright foreground, dark background, warm colours.{CHECKED}
中文必要條件：機身正面閃光{CHECKED}
日文必要條件：カメラ正面からのフラッシュ{CHECKED}
英文必要條件：frontal on-camera flash{CHECKED}
慣用技法：（無資料）
相關創作者：（無資料）
依據 1：Invented page on disposable-camera (ko)\thttps://example.org/ko/disposable-camera\t韓文\t取得日期 2026-12-24
依據 2：Invented page on disposable-camera (ja)\thttps://example.org/ja/disposable-camera\t日文\t取得日期 2026-12-24
來源原句：手前の被写体は白く飛び、背景は暗く沈みます。
依據 3：Invented page on disposable-camera (en)\thttps://example.org/en/disposable-camera\t英文\t取得日期 2026-12-24
（無原句：Invented reason: the page forbids reuse.）
"""


def record_lines(output):
    """Return the lines after those of the entry itself, which end with the usage count."""
    return output.partition("使用次數：")[2].partition("\n")[2]


def test_style_shown_with_its_record_and_sources(run):  # noqa: F811
    code, output = run("show", "ek-000101")

    assert code == 0
    assert output.startswith("ek-000101\t無 Danbooru 標籤\t未確認\n")
    assert "中文名稱：即可拍［來源：wikidata；未確認］\n" in output
    assert record_lines(output) == CAMERA_RECORD


def test_repeated_quote_shown_once_under_its_page(run, dataset):  # noqa: F811
    path = ["historical_background", "zh", "references", 0, "title"]
    edit_record(dataset, STYLES, "ek-000101", path, "Another title of the same page")
    traits, reason = json.loads(run("show", "ek-000101", "--json")[1])["record"]["source_quotes"]
    background = {**traits, "field": "historical_background"}
    part = {**traits, "field": "conditions", "quote": "手前の被写体は白く飛び"}  # stands inside the other quote
    edit_record(dataset, STYLES, "ek-000101", ["source_quotes"], [part, traits, reason, background])

    lines = run("show", "ek-000101", root=dataset)[1].splitlines()

    quote = "來源原句：手前の被写体は白く飛び、背景は暗く沈みます。"
    assert [line for line in lines if line.startswith("來源原句：")] == [quote]
    assert "\thttps://example.org/ja/disposable-camera\t" in lines[lines.index(quote) - 1]
    # One page is one source under the title seen first, here that of the families.
    assert [line for line in lines if line.startswith("依據 ") and "/ja/disposable-camera\t" in line] == [
        "依據 2：Invented page on disposable-camera (ja)\thttps://example.org/ja/disposable-camera\t日文\t取得日期 2026-12-24"]


def test_paraphrase_shown_as_no_quote_under_its_page(run, dataset):  # noqa: F811
    page = {"field": "visual_traits", "url": "https://example.org/en/disposable-camera", "language": "en"}
    edit_record(dataset, STYLES, "ek-000101", ["source_quotes", 1, "reason"], "reuse not allowed")
    assert "\n（無原句：網頁禁止轉載）" in run("show", "ek-000101", root=dataset)[1]
    edit_record(dataset, STYLES, "ek-000101", ["source_paraphrase"], [{**page, "text": "What is near looks too bright."}])

    output = run("show", "ek-000101", root=dataset)[1]

    expected = CAMERA_RECORD.replace(
        "（無原句：Invented reason: the page forbids reuse.）", "來源改寫（非原文）：What is near looks too bright.",
    )
    assert record_lines(output) == expected != CAMERA_RECORD


def test_unverified_style_shown_with_the_dataset_of_its_text(run):  # noqa: F811
    judged = "［來源：ekotoba-research；AI 產生；未查證］"

    assert record_lines(run("show", "ek-000102")[1]) == f"""\
原文名稱：（無資料）
畫風大類：印刷與平面{judged}
中文歷史背景：（無資料）
日文歷史背景：（無資料）
英文歷史背景：（無資料）
中文視覺特徵：（無資料）
日文視覺特徵：（無資料）
英文視覺特徵：Pink and cyan gradients with classical busts.［來源：comfyui-stylebook；未查證］
必要條件：未整理
慣用技法：（無資料）
相關創作者：（無資料）
"""


def test_user_correction_is_not_shown_as_checked_by_ai(run, dataset):  # noqa: F811
    edit_record(dataset, STYLES, "ek-000103", ["families", "verified_by"], "user")
    lines = record_lines(run("show", "ek-000103", root=dataset)[1]).splitlines()

    assert lines[1] == "畫風大類：動畫［來源：ekotoba-research；人工修正；依據 1、2］"
    assert lines[5] == "中文視覺特徵：輪廓線清楚，陰影是邊緣分明的色塊。［來源：ekotoba；人工修正］"
    assert lines[8:13] == [
        "中文必要條件：無［來源：ekotoba-research；AI 產生；已查證（AI 依來源核對）］",
        "日文必要條件：無［來源：ekotoba-research；AI 產生；已查證（AI 依來源核對）］",
        "英文必要條件：無［來源：ekotoba-research；AI 產生；已查證（AI 依來源核對）］",
        "慣用技法：厚塗（ek-000005）［來源：ekotoba-research；AI 產生；已查證（AI 依來源核對）；依據 1、2］",
        "相關創作者：新海誠（ek-000105）［來源：ekotoba-research；AI 產生；已查證（AI 依來源核對）；依據 1、2］",
    ]


def test_missing_origin_language_source_is_explained(run):  # noqa: F811
    assert ("；依據 1、2；沒有可用的原生語言來源：Invented reason: no usable page in the origin language.］\n"
            in run("show", "ek-000104")[1])


def test_show_json_holds_the_stored_record(run, dataset):  # noqa: F811
    camera = json.loads(run("show", "ek-000101", "--json")[1])["record"]
    assert camera.pop("verified_by") == "ai"
    assert camera == json.loads((dataset / STYLES).read_text(encoding="utf-8").splitlines()[0])
    assert camera["original_name"]["language"] == "ko" and camera["historical_background"]["ja"]["verified_by"] == "ai"

    stored = [json.loads(line) for line in (dataset / STYLES).read_text(encoding="utf-8").splitlines()][2]
    [creator] = stored["creators"]
    creator["names"] = {"zh": "新海誠", "ja": "新海誠", "en": "Makoto Shinkai"}
    [technique] = stored["techniques"]
    technique["names"] = {"zh": "厚塗", "ja": "厚塗り", "en": None}

    assert json.loads(run("show", "ek-000103", "--json")[1])["record"] == {**stored, "verified_by": "user"}


def test_mark_in_lists_is_that_of_the_traits_only(run, dataset):  # noqa: F811
    edit_record(dataset, STYLES, "ek-000101", ["historical_background", "zh", "verified_by"], None)
    edit_record(dataset, STYLES, "ek-000101", ["original_name", "verified_by"], None)

    assert run("styles", "攝影", root=dataset) == (0, CAMERA + "\n")
    assert "（韓文）［來源：ekotoba-research；AI 產生；未查證；依據 1］\n" in run("show", "ek-000101", root=dataset)[1]


@pytest.mark.parametrize(
    ("changes", "mark", "verified_by"),
    [
        pytest.param({}, "已查證", "user", id="user-corrected-chinese"),
        pytest.param({"ja": None}, "未查證", None, id="japanese-unverified"),
        pytest.param({"en": None}, "未查證", None, id="english-unverified"),
    ],
)
def test_one_mark_for_the_traits_in_all_languages(run, dataset, changes, mark, verified_by):  # noqa: F811
    for language, verifier in changes.items():
        edit_record(dataset, STYLES, "ek-000103", ["visual_traits", language, "verified_by"], verifier)

    assert run("styles", "動畫", "--all", root=dataset)[1].endswith(f"\t{mark}\n")
    [style] = json.loads(run("styles", "動畫", "--all", "--json", root=dataset)[1])["results"]
    assert style["verified_by"] == verified_by


# Acceptance 11


def test_technique_lists_its_styles(run, dataset):  # noqa: F811
    link = {"value": "ek-000005", "source": "ekotoba", "origin": "ai", "verified_by": None,
            "references": [], "origin_language_note": None}
    edit_record(dataset, STYLES, "ek-000102", ["techniques"], [link])

    assert record_lines(run("show", "ek-000005", root=dataset)[1]) == """\
慣用此技法的風格：vaporwave（ek-000102）［未查證］
慣用此技法的風格：賽璐珞動畫（ek-000103）［已查證（AI 依來源核對）］
"""
    assert json.loads(run("show", "ek-000005", "--json", root=dataset)[1])["used_by"] == [
        {"id": "ek-000102", "names": {"zh": None, "ja": None, "en": "vaporwave"}, "verified_by": None},
        {"id": "ek-000103", "names": {"zh": "賽璐珞動畫", "ja": "セルアニメ", "en": "cel animation"}, "verified_by": "ai"},
    ]
    assert json.loads(run("show", "ek-000103", "--json", root=dataset)[1])["used_by"] is None

    edit_record(dataset, STYLE, "ek-000102", ["subcategory", "value"], "style/concept")
    edit_record(dataset, STYLE, "ek-000103", ["subcategory", "value"], "style/medium")
    used_by = json.loads(run("show", "ek-000005", "--json", root=dataset)[1])["used_by"]
    assert [user["id"] for user in used_by] == ["ek-000102"]


@pytest.mark.parametrize(
    ("subcategory", "shows_techniques", "shows_users"),
    [("style/look", True, False), ("style/medium", False, True), ("style/concept", False, False)],
)
def test_style_without_techniques_shown(run, dataset, subcategory, shows_techniques, shows_users):  # noqa: F811
    if subcategory != "style/look":
        edit_record(dataset, STYLE, "ek-000102", ["subcategory", "value"], subcategory)
    lines = run("show", "ek-000102", root=dataset)[1].splitlines()

    assert ("慣用技法：（無資料）" in lines) == shows_techniques
    assert ("慣用此技法的風格：（無資料）" in lines) == shows_users


def test_styles_of_one_group(run, dataset):  # noqa: F811
    for entry_id, subcategory in (("ek-000101", "style/medium"), ("ek-000102", "style/concept")):
        place = {"value": subcategory, "source": "ekotoba", "origin": "ai", "confirmed_by": None}
        edit_record(dataset, STYLE, entry_id, ["secondary_categories"], [place])

    def styles(*argv):
        code, output = run("styles", *argv, root=dataset)
        return code, output.splitlines()

    # The other four techniques, ek-000003 to ek-000006, have no record.
    without_family = "另有 4 個詞沒有畫風大類；用 --group 技法 --all 可看全部"
    assert styles("--group", "技法") == styles("--group", "Technique") == (
        0, [CAMERA, "另有 4 種未查證；加上 --all 可看全部"])
    code, lines = styles("--group", "技法", "--all")
    assert (code, len(lines), lines[:2]) == (0, 5, [CAMERA, "ek-000003\t水彩\t水彩\twatercolor\t未查證"])
    assert styles("攝影", "--group", "技法") == styles("--group", "技法", "攝影") == (0, [CAMERA, without_family])
    assert styles("動畫", "--group=技法") == (1, ["這個畫風大類還沒有這個分組的詞", without_family])
    assert styles("動畫", "--group", "風格") == (0, [CEL])
    assert styles("--group", "風格") == (0, [CAMERA, CEL, UNVERIFIED_LEFT])
    assert styles("--all", "--group", "風格") == (0, [CAMERA, CEL, VAPORWAVE])
    assert styles("--group", "概念") == (0, [UNVERIFIED_LEFT])

    report = json.loads(run("styles", "--group", "概念", "--all", "--json", root=dataset)[1])
    assert [style["id"] for style in report.pop("results")] == ["ek-000102"]
    assert report == {
        "schema_version": 3, "group": "concept", "family": None, "verified_total": 0, "unverified_total": 1}
    report = json.loads(run("styles", "--group", "技法", "--all", "--json", root=dataset)[1])
    assert (report["verified_total"], report["unverified_total"]) == (1, 4)
    assert report["results"][1] == {
        "id": "ek-000003", "names": {"zh": "水彩", "ja": "水彩", "en": "watercolor"},
        "families": [], "has_record": False, "verified_by": None}
    report = json.loads(run("styles", "攝影", "--group", "技法", "--json", root=dataset)[1])
    assert (report["group"], report["without_family"]) == ("technique", 4)


def test_unknown_group_exit_2(run):  # noqa: F811
    assert run("styles", "--group", "流派") == (2, "沒有這個分組\n可用的分組：技法、風格、概念\n")

    code, output = run("styles", "攝影", "--group", "流派", "--json")
    assert code == 2
    report = json.loads(output)
    assert (report["error"], report["groups"]) == ("unknown_group", [
        {"id": "technique", "name": "技法"}, {"id": "style", "name": "風格"}, {"id": "concept", "name": "概念"}])
