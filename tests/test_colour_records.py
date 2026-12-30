"""Colour names and colour combinations in the build and the loader. All texts and pages here are invented."""

import json

import pytest

from ekotoba.dataset import DatasetError, load
from pipeline.build import BuildError, build
from test_build import claim, inputs, out  # noqa: F401 (inputs and out are fixtures)
from test_build_changes import edit_json
from test_build_decisions import add_rows
from test_dataset import edit_record
from test_real_dataset import DATA
from test_records import (  # noqa: F401 (stored is a fixture)
    RECORD_CLAIMS, TERM, add_checked, banned_page, check, page, require, research, source_paraphrase, source_quote, stored, wikipedia,
)

# Below LAST_ID_BEFORE_DESIGN: a colour has a record for its place alone.
RED, PAIR = "ek-009301", "ek-009302"
CULTURES = ["chinese", "japanese", "korean", "european", "cross-cultural"]
PERIOD = {"name": "平安", "from": 794, "to": 1185, "region": "japan", "kind": "in-use", "years_from": "period-table"}
MEMBERS = [{"colour": RED, "wording": "紅", "role": "outer"}, {"colour": None, "wording": "蘇芳", "role": None}]
COLOUR_CLAIMS = RECORD_CLAIMS + [claim(key, "names", key, "wikidata", "en") for key in ("madder red", "red over sappan")]
TERMS = "records-terms.jsonl"
SITES = "records/reliable-sites.jsonl"
MUSEUM = {
    "site": "ja.example.org", "kind": "institution", "reason": "An invented museum.",
    "about": "https://ja.example.org/about",
}
WIKIPEDIA = {**MUSEUM, "site": "wikipedia.org", "kind": "encyclopedia"}
ONE_PAGE = [page("ja")]


@pytest.fixture
def colours(stored):  # noqa: F811
    """The fixture inputs with both colour categories, a colour name and a combination without records."""
    def add_places(content):
        content["domains"][0]["categories"] += [
            {"id": category, "name": {"zh": category, "en": category}, "holds": "colours", "subcategories": [
                {"id": f"{category}/{culture}", "name": {"zh": culture, "en": culture}} for culture in CULTURES
            ]}
            for category in ("colour-name", "colour-combination")
        ]

    edit_json(stored / "categories.json", add_places)
    (stored / "colour-tables.json").write_text(json.dumps({
        "regions": [{"id": "japan", "name": {"zh": "日本", "en": "Japan"}, "within": None}],
        "periods": [{"id": "japan-heian", "name": {"zh": "平安"}, "region": "japan", "from": 794, "to": 1185,
                     "source": "https://ja.example.org/heian"}],
    }), encoding="utf-8")
    for key, entry_id, category in (("madder red", RED, "colour-name"), ("red over sappan", PAIR, "colour-combination")):
        add_rows(stored, "selection.jsonl", {"id": entry_id, "key": key, "status": "selected", "core": False})
        add_rows(stored, "decisions.jsonl", {
            "key": key, "domain": "visual-basics", "category": category, "subcategory": f"{category}/japanese",
            "source": "ekotoba", "origin": "ai",
        })
    return stored


@pytest.fixture
def built(colours, out):  # noqa: F811
    """A built dataset with one combination, whose second colour is no entry."""
    add_checked(colours, research(PAIR, "colour_sets", None, MEMBERS))
    build(colours, COLOUR_CLAIMS, out)
    return out


def test_unverified_new_field_keeps_its_page(colours, out):  # noqa: F811
    texts = [
        research(RED, field, language, f"{field} {language}")
        for field in ("cultural_meaning", "name_origin") for language in ("zh", "ja", "en")
    ]
    others = [
        research(RED, "regions", None, "japan"), research(RED, "periods", None, PERIOD),
        research(RED, "reference_colour", None, "#B7282E"), research(RED, "readings", "ja", "akane-iro"),
    ]
    add_rows(colours, "records/research.jsonl", *texts, *others)
    # Texts need two pages; a region needs one, and a checker that found none does not verify it.
    one_page = {"independent": [page("ja")["url"]]}
    add_rows(
        colours, "records/checks.jsonl", check(texts[0]), check(texts[1], **one_page), check(others[1], **one_page),
        check(others[2], independent=[]),
    )
    place = {"field": "periods", "url": page("en")["url"], "language": "en"}
    add_rows(colours, "records/source-quotes.jsonl", source_quote(RED, field="name_origin"), banned_page(RED, **place))
    add_rows(colours, "records/source-paraphrases.jsonl", source_paraphrase(RED, **place, text="Worn at the court."))
    add_checked(colours, *(research(RED, "visual_traits", language, f"red {language}") for language in ("zh", "ja", "en")))

    result = build(colours, COLOUR_CLAIMS, out)

    assert result.left_off_quotes == result.left_off_paraphrases == []
    data = load(out)
    record = data.records[RED]
    [region], [period], [reading] = record["regions"], record["periods"], record["readings"]
    assert (region["value"], period["value"]) == ("japan", PERIOD)
    assert (reading["value"], reading["language"]) == ("akane-iro", "ja")
    assert record["reference_colour"]["value"] == "#B7282E" and record["colour_sets"] == []
    assert record["name_origin"]["ja"]["value"] == "name_origin ja"
    values = [region, period, reading, record["reference_colour"], *record["cultural_meaning"].values()]
    assert [value["verified_by"] for value in values] == [None, "ai", None, None, "ai", None, None]
    assert all(value["references"] == [page("ja"), page("en")] for value in values)
    assert [quote["field"] for quote in record["source_quotes"]] == ["name_origin", "periods"]
    assert data.periods["japan-heian"]["from"] == 794 and data.regions["japan"]["name"]["zh"] == "日本"
    # What nobody checked does not hold back a required word.
    require(colours, RED, "term")
    assert build(colours, COLOUR_CLAIMS, out).unverified_required == []


@pytest.mark.parametrize(
    ("entry_id", "field", "references", "verified_by"),
    [
        (RED, "visual_traits", ONE_PAGE, "ai"),
        (RED, "historical_background", ONE_PAGE, "ai"),
        (RED, "name_origin", ONE_PAGE, "ai"),
        (RED, "cultural_meaning", ONE_PAGE, "ai"),
        (RED, "visual_traits", [wikipedia("ja")], "ai"),
        (RED, "visual_traits", [wikipedia("en")], None),
        (RED, "visual_traits", [page("ja", "shop")], None),
        (RED, "visual_traits", [page("ja"), page("ja", "shop")], None),
        (RED, "visual_traits", [{**page("ja"), "url": "https://ja.example.org.shop.example/page"}], None),
        (PAIR, "visual_traits", ONE_PAGE, None),
        (TERM, "visual_traits", ONE_PAGE, None),
    ],
    ids=["traits", "background", "name-origin", "meaning", "origin-wikipedia", "other-wikipedia", "unlisted",
         "listed-beside-unlisted", "host-that-only-begins-alike", "combination", "ordinary-word"],
)
def test_one_reliable_source_verifies_only_a_text_of_a_colour_name(  # noqa: F811
    colours, out, entry_id, field, references, verified_by,
):
    add_rows(colours, SITES, MUSEUM, WIKIPEDIA)
    fields = {"visual_traits", field}  # a background needs traits beside it
    add_checked(colours, *(
        research(entry_id, name, language, f"{name} {language}", references=references)
        for name in sorted(fields) for language in ("zh", "ja", "en")
    ))

    build(colours, COLOUR_CLAIMS, out)

    texts = load(out).records[entry_id][field]
    assert {text["verified_by"] for text in texts.values()} == {verified_by}


@pytest.mark.parametrize(
    ("rows", "named"),
    [
        ([{**MUSEUM, "kind": "shop"}], "unknown kind 'shop'"),
        ([{**MUSEUM, "reason": " "}], "a text is blank"),
        ([{**MUSEUM, "about": "the museum"}], "no web address"),
        ([{**MUSEUM, "site": "https://www.example.org/"}], "is not written as host or host/path"),
        ([MUSEUM, MUSEUM], "occurs twice"),
    ],
    ids=["kind", "reason", "about", "site", "twice"],
)
def test_malformed_reliable_site_stops_the_build(colours, out, rows, named):  # noqa: F811
    add_rows(colours, SITES, *rows)

    with pytest.raises(BuildError, match="reliable-sites.jsonl") as error:
        build(colours, COLOUR_CLAIMS, out)
    assert named in str(error.value)


@pytest.mark.parametrize(
    ("entry_id", "field", "language", "value", "named"),
    [
        pytest.param(RED, "periods", None, {**PERIOD, "from": 1200}, "1200 is after 1185", id="from-after-to"),
        pytest.param(RED, "periods", None, {**PERIOD, "from": 0}, "year", id="year-zero"),
        pytest.param(RED, "periods", None, {**PERIOD, "to": None}, "in-use needs", id="in-use-without-to"),
        pytest.param(RED, "periods", None, {**PERIOD, "kind": "fashion", "from": None}, "fashion needs",
                     id="fashion-without-from"),
        pytest.param(RED, "periods", None, {**PERIOD, "region": "mars"}, "mars", id="period-of-unknown-region"),
        pytest.param(RED, "regions", None, "mars", "mars", id="unknown-region"),
        pytest.param(RED, "reference_colour", None, "b7282e", "b7282e", id="malformed-hex"),
        pytest.param(RED, "colour_sets", None, MEMBERS, "colour-combination", id="set-on-a-colour-name"),
        pytest.param(PAIR, "reference_colour", None, "#B7282E", "combination", id="hex-on-a-combination"),
        pytest.param(PAIR, "colour_sets", None, [{**MEMBERS[0], "colour": "ek-999999"}], "ek-999999", id="unknown-member"),
        pytest.param(RED, "readings", "en", "akane-iro", "readings", id="reading-of-an-english-name"),
    ],
)
def test_malformed_colour_value_stops_the_build(colours, out, entry_id, field, language, value, named):  # noqa: F811
    add_rows(colours, "records/research.jsonl", research(entry_id, field, language, value))

    with pytest.raises(BuildError, match=f"research.jsonl row 1: .*{named}"):
        build(colours, COLOUR_CLAIMS, out)


def test_member_without_an_entry_loads(built):
    records = load(built).records

    assert [account["value"] for account in records[PAIR]["colour_sets"]] == [MEMBERS]
    assert (records[RED]["regions"], records[RED]["reference_colour"], records[RED]["name_origin"]) == (
        [], None, {"zh": None, "ja": None, "en": None})


@pytest.mark.parametrize(
    ("entry_id", "field", "content", "named"),
    [
        pytest.param(PAIR, "colour_sets", [{**MEMBERS[0], "colour": "ek-999999"}], "ek-999999", id="unknown-member-id"),
        pytest.param(PAIR, "colour_sets", [{**MEMBERS[0], "colour": PAIR}], "no colour name", id="combination-as-member"),
        pytest.param(PAIR, "reference_colour", "#B7282E", "combination", id="hex-on-combination"),
        pytest.param(RED, "cultural_meaning", {"zh": "喜慶。", "ja": None, "en": None}, "some languages",
                     id="meaning-in-one-language"),
    ],
)
def test_load_refuses_a_damaged_colour_record(built, entry_id, field, content, named):
    def record_value(value):
        return {"value": value, "source": "ekotoba", "origin": "ai", "verified_by": None, "references": [],
                "origin_language_note": None}

    if field == "cultural_meaning":
        content = {language: text and record_value(text) for language, text in content.items()}
    else:
        content = [record_value(content)] if field == "colour_sets" else record_value(content)
    edit_record(built, TERMS, entry_id, [field], content)

    with pytest.raises(DatasetError, match=named) as caught:
        load(built)

    assert caught.value.file == TERMS


def test_shipped_categories_hold_the_five_cultures():
    categories = {
        category["id"]: category for domain in load(DATA).catalogue["domains"] for category in domain["categories"]
    }

    for category_id, name in (("colour-name", "色名"), ("colour-combination", "配色組合")):
        assert categories[category_id]["name"]["zh"] == name
        places = {place["id"]: place["name"]["zh"] for place in categories[category_id]["subcategories"]}
        assert places == {
            f"{category_id}/chinese": "華語", f"{category_id}/japanese": "日本", f"{category_id}/korean": "韓國",
            f"{category_id}/european": "歐洲", f"{category_id}/cross-cultural": "跨文化",
        }


def test_empty_colour_category_loads(colours, out):  # noqa: F811
    for key in ("madder red", "red over sappan"):
        rows = [json.loads(line) for line in (colours / "selection.jsonl").read_text(encoding="utf-8").splitlines()]
        rows = [{**row, "status": "retired"} if row["key"] == key else row for row in rows]
        (colours / "selection.jsonl").write_text("".join(json.dumps(row) + "\n" for row in rows), encoding="utf-8")

    build(colours, COLOUR_CLAIMS, out)

    assert (out / "visual-basics-colour-name.jsonl").read_text(encoding="utf-8") == ""
    assert not {RED, PAIR} & load(out).entries.keys()
