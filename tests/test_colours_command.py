"""The colours command and the groups it lists by. All words and texts here are invented."""

import json

import pytest

from conftest import type_value
from ekotoba.colours import grouped
from test_cli_colours import PAGE, PAIR, RED, SHARED, TERMS, colours, period  # noqa: F401 (colours is a fixture)
from test_cli_entry import edit_entry, run  # noqa: F401 (run is a fixture)
from test_dataset import dataset, update_checksum  # noqa: F401 (dataset is a fixture)

REGIONS = {
    key: {"id": key, "within": "europe" if key in ("france", "italy") else None}
    for key in ("china", "europe", "france", "italy", "international")
}
USED = period(**{"from": 1600, "to": 1650})
USED_BY = period(to=927)
WORN = period(**{"from": 1700, "to": 1750, "kind": "fashion"})
WORN_ABOUT = period(**{"from": 1700, "to": 1800, "kind": "fashion", "years_from": "period-table"})


def in_region(region, content):
    return {**content, "region": region}


@pytest.mark.parametrize(
    ("periods", "years", "region", "group"),
    [
        ([USED], (1500, 1500), "china", "later"),
        ([USED], (1600, 1600), "china", "possible"),
        ([USED], (1650, 1650), "china", "existing"),
        ([USED], (1900, 1900), "china", "existing"),
        ([USED_BY], (900, 900), "china", "unknown"),
        ([USED_BY], (927, 927), "china", "existing"),
        ([WORN], (1699, 1699), "china", "later"),
        ([WORN], (1700, 1700), "china", "fashionable"),
        ([WORN], (1751, 1751), "china", "existing"),
        ([WORN_ABOUT], (1699, 1699), "china", "later"),
        ([WORN_ABOUT], (1750, 1750), "china", "possible"),
        ([WORN_ABOUT], (1800, 1800), "china", "existing"),
        ([{**WORN_ABOUT, "to": None}], (1900, 1900), "china", "possible"),
        ([{**WORN, "to": None}], (1900, 1900), "china", "existing"),
        # A dynasty: any shared year is enough for a fashion, and its last year for a certain bound.
        ([WORN], (1644, 1700), "china", "fashionable"),
        ([USED], (1368, 1644), "china", "possible"),
        ([USED], (1644, 1912), "china", "existing"),
        # The first group that any period meets; an earlier one without a start is never "later".
        ([USED, WORN], (1720, 1720), "china", "fashionable"),
        ([WORN, USED_BY], (900, 900), "china", "unknown"),
        ([], (1700, 1700), "china", "unknown"),
        # Periods of other regions count only for a wide region and its countries.
        ([in_region("france", WORN)], (1700, 1700), "italy", "unknown"),
        ([in_region("france", WORN)], (1700, 1700), "europe", "fashionable"),
        ([in_region("europe", WORN)], (1700, 1700), "italy", "fashionable"),
        ([in_region("international", WORN)], (1700, 1700), "italy", "unknown"),
        ([in_region("international", WORN)], (1700, 1700), "international", "fashionable"),
    ],
)
def test_periods_give_the_stated_group(periods, years, region, group):
    groups = grouped({"word": periods}, region, REGIONS, *years)

    assert [key for key, words in groups.items() if words] == [group]


@pytest.fixture
def eras(colours):  # noqa: F811
    """The dataset of `colours` with period rows, among them one name in two countries."""
    catalogue = json.loads((colours / "catalogue.json").read_text(encoding="utf-8"))
    catalogue["periods"] = [
        {"id": key, "name": {"zh": name}, "region": region, "from": first, "to": last, "source": PAGE}
        for key, name, region, first, last in (
            ("china-tang", "唐", "china", 618, 907), ("europe-baroque", "巴洛克", "europe", 1600, 1759),
            ("britain-regency", "攝政", "britain", 1811, 1820), ("france-regence", "攝政", "france", 1715, 1723),
            ("france-louis-xiv", "路易十四", "france", 1643, 1715),
        )
    ]
    (colours / "catalogue.json").write_text(json.dumps(catalogue, ensure_ascii=False), encoding="utf-8")
    update_checksum(colours, "catalogue.json")
    return colours


def test_colours_lists_a_region_by_time(run, eras):  # noqa: F811
    red = (
        f"{RED}\t朱紅\t（無資料）\t（無資料）\t（中國）\t已查證\t年代：中國，漢（西元前 202 年～220 年），開始使用，年份為朝代或世紀的起訖"
        "；中國，最晚 927 年，已在使用；中國，1700 年起，流行，未查證\n"
    )
    assert run("colours", "--region", "china", root=eras) == (0, f"中國：共 1 個色名\n{red}")
    assert run("colours", "--region", "中國", "--period", "唐", root=eras) == (0, (
        "中國，唐（618 年～907 年）：共 1 個色名\n"
        f"當時流行：0 個\n當時已有：1 個\n{red}可能已有：0 個\n"
        "年代未知：0 個（只表示年代資料不足以判斷，不表示不適合）\n較晚才有紀錄：0 個\n"
    ))
    assert "\n可能已有：1 個\n" in run("colours", "--region", "china", "--year", "-202", root=eras)[1]

    # A country with a wide era, a wide region with the era of a country, and the own row before others.
    for region, name, years in (
        ("france", "巴洛克", (1600, 1759)), ("europe", "路易十四", (1643, 1715)), ("france", "攝政", (1715, 1723)),
        ("europe", "britain-regency", (1811, 1820)),
    ):
        code, output = run("colours", "--region", region, "--period", name, "--json", root=eras)
        report = json.loads(output)
        assert code == 0 and (report["time"]["from"], report["time"]["to"]) == years
        assert [(word["id"], word["group"]) for word in report["results"]] == [(SHARED, "unknown")]

    report = json.loads(run("colours", "--region", "china", "--combinations", "--json", root=eras)[1])
    assert report["time"] is None and report["total"] == 1
    assert report["results"] == [{
        "id": PAIR, "names": {"zh": "朱芳", "ja": None, "en": None}, "has_record": True, "verified_by": None,
        "regions": [{"id": "china", "name": "中國", "verified_by": None}], "periods": [], "group": None,
    }]


def test_colours_of_a_wide_region_are_named_but_not_listed(run, eras):  # noqa: F811
    edit_entry(eras, TERMS, SHARED, regions=[type_value("europe", PAGE)])

    code, output = run("colours", "--region", "france", "--year", "1700", root=eras)

    assert code == 1
    assert output.startswith("找不到相符的詞\n") and "另有 1 個色名屬於整個歐洲" in output and "--region europe" in output


@pytest.mark.parametrize(
    ("argv", "error", "named"),
    [
        pytest.param([], "unknown_region", ["china", "中國", "france"], id="no-region"),
        pytest.param(["--region", "mars"], "unknown_region", ["mars", "china"], id="unknown-region"),
        pytest.param(["--region", "france", "--period", "唐"], "unknown_period", ["唐", "路易十四", "巴洛克"], id="unknown-period"),
        pytest.param(["--region", "france", "--period", "china-tang"], "unknown_period", ["路易十四"], id="id-of-elsewhere"),
        pytest.param(["--region", "europe", "--period", "攝政"], "ambiguous_period", ["britain-regency", "france-regence"],
                     id="ambiguous-period"),
        pytest.param(["--region", "china", "--year", "abc"], "usage", ["西元前", "--period"], id="bad-year"),
        pytest.param(["--region", "china", "--year", "0"], "usage", ["西元前"], id="year-zero"),
        pytest.param(["--region", "china", "--year", "700", "--period", "唐"], "usage", ["只能"], id="year-and-period"),
    ],
)
def test_colours_unusable_question_exits_2(run, eras, argv, error, named):  # noqa: F811
    code, output = run("colours", *argv, "--json", root=eras)
    report = json.loads(output)

    assert (code, report["error"]) == (2, error)
    assert all(text in report["message"] for text in named)
