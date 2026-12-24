"""The styles command, and records in the show command. The fixture's styles, traits and pages are invented."""

import json

import pytest

from test_cli_entry import run  # noqa: F401 (a fixture)
from test_dataset import STYLES, dataset, edit_record, replace_once  # noqa: F401 (dataset is a fixture)

FAMILIES = ["攝影", "影視", "動畫", "手繪與繪畫", "印刷與平面", "3D 與遊戲"]
CAMERA = "ek-000101\t即可拍\t写ルンです風\tdisposable camera look\t類比\t已查證"
VAPORWAVE = "ek-000102\t（無資料）\t（無資料）\tvaporwave\t數位\t未查證"
CEL = "ek-000103\t賽璐珞動畫\tセルアニメ\tcel animation\t兩者皆可\t已查證"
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
    assert report["schema_version"] == 2
    assert [family["name"] for family in report["families"]] == FAMILIES
    assert report["families"][4] == {
        "id": "print-graphic", "name": "印刷與平面", "verified_total": 0, "unverified_total": 1}

    totals = {"schema_version": 2, "family": "print-graphic", "verified_total": 0, "unverified_total": 1}
    assert json.loads(run("styles", "印刷與平面", "--json")[1]) == {**totals, "results": []}
    assert json.loads(run("styles", "印刷與平面", "--all", "--json")[1]) == {**totals, "results": [{
        "id": "ek-000102",
        "names": {"zh": None, "ja": None, "en": "vaporwave"},
        "era": "digital",
        "families": ["print-graphic"],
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
    replace_once(dataset, "manifest.json", '"schema_version": 2', '"schema_version": 1')

    assert run("styles", root=dataset) == (1, "這份資料集還沒有畫風資料\n")
    assert json.loads(run("styles", "--json", root=dataset)[1]) == {"schema_version": 2, "families": []}
    assert run("styles", "攝影", root=dataset) == (2, "沒有這個畫風大類\n這份資料集還沒有畫風資料\n")
    assert run("search", "即可拍", root=dataset)[1].endswith("\t未確認\n")


# Acceptance 2 to 4

CHECKED = "［來源：ekotoba-research；AI 產生；已查證（AI 依來源核對）；依據 2、3］"
CAMERA_RECORD = f"""\
原文名稱：가상 필름 카메라（韓文）［來源：ekotoba-research；AI 產生；已查證（AI 依來源核對）；依據 1］
畫風大類：攝影、影視{CHECKED}
製作方式：類比{CHECKED}
中文歷史背景：閃光燈緊貼鏡頭且只照亮近處，所以前景過亮。{CHECKED}
日文歷史背景：発光部がレンズに近く手前しか照らさないため、手前が明るく飛ぶ。{CHECKED}
英文歷史背景：The flash sits beside the lens and lights only what is near, so the foreground is too bright.{CHECKED}
中文視覺特徵：前景過亮、背景很暗，顏色偏暖。{CHECKED}
日文視覺特徵：手前が明るく飛び、背景は暗く沈む。色は暖かい。{CHECKED}
英文視覺特徵：Bright foreground, dark background, warm colours.{CHECKED}
中文必要條件：機身正面閃光{CHECKED}
日文必要條件：カメラ正面からのフラッシュ{CHECKED}
英文必要條件：frontal on-camera flash{CHECKED}
相關作者：（無資料）
依據 1：Invented page on disposable-camera (ko)\thttps://example.org/ko/disposable-camera\t韓文\t取得日期 2026-12-24
依據 2：Invented page on disposable-camera (ja)\thttps://example.org/ja/disposable-camera\t日文\t取得日期 2026-12-24
依據 3：Invented page on disposable-camera (en)\thttps://example.org/en/disposable-camera\t英文\t取得日期 2026-12-24
"""


def record_lines(output):
    """Return the lines after those of the entry itself, which end with the usage count."""
    return output.partition("使用次數：")[2].partition("\n")[2]


def test_style_shown_with_its_record_and_sources(run):  # noqa: F811
    code, output = run("show", "ek-000101")

    assert code == 0
    assert output.startswith("ek-000101\t無動漫標籤\t未確認\n")
    assert "中文名稱：即可拍［來源：wikidata；未確認］\n" in output
    assert record_lines(output) == CAMERA_RECORD


def test_unverified_style_shown_with_the_dataset_of_its_text(run):  # noqa: F811
    judged = "［來源：ekotoba-research；AI 產生；未查證］"

    assert record_lines(run("show", "ek-000102")[1]) == f"""\
原文名稱：（無資料）
畫風大類：印刷與平面{judged}
製作方式：數位{judged}
中文歷史背景：（無資料）
日文歷史背景：（無資料）
英文歷史背景：（無資料）
中文視覺特徵：（無資料）
日文視覺特徵：（無資料）
英文視覺特徵：Pink and cyan gradients with classical busts.［來源：comfyui-stylebook；未查證］
必要條件：未整理
相關作者：（無資料）
"""


def test_user_correction_is_not_shown_as_checked_by_ai(run, dataset):  # noqa: F811
    edit_record(dataset, STYLES, "ek-000103", ["era", "verified_by"], "user")
    lines = record_lines(run("show", "ek-000103", root=dataset)[1]).splitlines()

    assert lines[2] == "製作方式：兩者皆可［來源：ekotoba-research；人工修正；依據 1、2］"
    assert lines[6] == "中文視覺特徵：輪廓線清楚，陰影是邊緣分明的色塊。［來源：ekotoba；人工修正］"
    assert lines[9:13] == [
        "中文必要條件：無［來源：ekotoba-research；AI 產生；已查證（AI 依來源核對）］",
        "日文必要條件：無［來源：ekotoba-research；AI 產生；已查證（AI 依來源核對）］",
        "英文必要條件：無［來源：ekotoba-research；AI 產生；已查證（AI 依來源核對）］",
        "相關作者：新海誠（ek-000105）［來源：ekotoba-research；AI 產生；已查證（AI 依來源核對）；依據 1、2］",
    ]


def test_missing_origin_language_source_is_explained(run):  # noqa: F811
    assert ("；依據 1、2；沒有可用的原生語言來源：Invented reason: no usable page in the origin language.］\n"
            in run("show", "ek-000104")[1])


def test_show_json_holds_the_stored_record(run, dataset):  # noqa: F811
    camera = json.loads(run("show", "ek-000101", "--json")[1])["record"]
    assert camera == json.loads((dataset / STYLES).read_text(encoding="utf-8").splitlines()[0])
    assert camera["original_name"]["language"] == "ko" and camera["historical_background"]["ja"]["verified_by"] == "ai"

    stored = [json.loads(line) for line in (dataset / STYLES).read_text(encoding="utf-8").splitlines()][2]
    [author] = stored["authors"]
    author["names"] = {"zh": "新海誠", "ja": "新海誠", "en": "Makoto Shinkai"}

    assert json.loads(run("show", "ek-000103", "--json")[1])["record"] == stored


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
