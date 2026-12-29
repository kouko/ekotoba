"""Type records in the build. All words, texts and pages here are invented."""

import json

import pytest

from conftest import type_record
from ekotoba.dataset import DatasetError, load
from pipeline.build import BuildError, build
from pipeline.type_records import type_hash
from test_build import claim, inputs, out  # noqa: F401 (inputs and out are fixtures)
from test_build_changes import edit_json, remove_sources
from test_build_decisions import add_rows
from test_records import RECORD_CLAIMS, page, research, stored  # noqa: F401 (stored is a fixture)
from test_sources import edit_rows, write

MASTER, HERMIT, RIVAL, OLD_RIVAL, GONE = "ek-009701", "ek-009702", "ek-009703", "ek-009704", "ek-009705"
WET_ON_WET = "ek-000002"  # a core word of the style category, all of whose values the AI confirmed
WORDS = {"master": MASTER, "hermit": HERMIT, "rival": RIVAL}
TYPE_CLAIMS = RECORD_CLAIMS + [claim(key, "names", key, "wikidata", "en") for key in WORDS]
STOCK = {
    "id": "stock-characters", "name": {"zh": "角色典型", "en": "Stock characters"},
    "categories": [{
        "id": "stock-character", "name": {"zh": "角色典型", "en": "Stock characters"}, "holds": "types",
        "subcategories": [
            {"id": f"stock-character/{name}", "name": {"zh": name, "en": name}} for name in ("general", "wuxia-stage")
        ],
    }],
}


def part(value, **changes):
    """One value of a type, as types.jsonl holds it, that nobody checked."""
    return {
        "value": value, "origin_language": "ja", "references": [page("ja"), page("en")], "origin_language_note": None,
        "check": None, **changes,
    }


def checked(entry_id, field, language, content):
    """The part with a check that supports it."""
    return {**content, "check": {
        "hash": type_hash(entry_id, field, language, content), "result": "supported",
        "independent": [reference["url"] for reference in content["references"]], "reason": None,
    }}


def published(value, is_verified):
    return {
        "value": value, "source": "ekotoba-research", "origin": "ai", "verified_by": "ai" if is_verified else None,
        "references": [page("ja"), page("en")], "origin_language_note": None,
    }


def only_chinese(content):
    return {"zh": content, "ja": None, "en": None}


@pytest.fixture
def typed(stored):  # noqa: F811
    """The inputs of the records with the domain and three words of it, which have no type record yet."""
    edit_json(stored / "categories.json", lambda content: content["domains"].append(STOCK))
    for key, entry_id in WORDS.items():
        add_rows(stored, "selection.jsonl", {"id": entry_id, "key": key, "status": "selected", "core": False})
        add_rows(stored, "decisions.jsonl", {
            "key": key, "domain": "stock-characters", "category": "stock-character",
            "subcategory": "stock-character/general", "source": "ekotoba", "origin": "ai",
        })
    add_rows(
        stored, "selection.jsonl",
        {"id": OLD_RIVAL, "key": "old rival", "status": "retired", "core": False, "merged_into": RIVAL},
        {"id": GONE, "key": "gone", "status": "retired", "core": False},
    )
    return stored


def built(inputs, out, *rows):  # noqa: F811
    """Build with these rows of types.jsonl and return the loaded dataset."""
    write(inputs / "records" / "types.jsonl", *rows)
    result = build(inputs, TYPE_CLAIMS, out)
    assert (result.unconfirmed_core, result.uncategorised) == ([], [])
    return load(out)


def test_type_is_published_with_its_links_and_marks(typed, out):  # noqa: F811
    look = {**part("白い眉。"), "period": "1970 年代功夫片"}
    row = type_record(
        MASTER,
        roles=[part("opponent"), checked(MASTER, "roles", None, part("ally"))],
        genres=[part("wuxia")],
        personality=only_chinese(checked(MASTER, "personality", "zh", part("沉著。"))),
        looks=[only_chinese(checked(MASTER, "looks", "zh", look)), only_chinese({**look, "value": "便服。"})],
        broader=[checked(MASTER, "broader", None, part(HERMIT))],
        similar=[part(OLD_RIVAL)],
    )

    dataset = built(typed, out, row, type_record(RIVAL), type_record(HERMIT))

    assert dataset.types == {
        HERMIT: type_record(HERMIT),
        RIVAL: type_record(RIVAL),
        MASTER: type_record(
            MASTER,
            roles=[published("ally", True), published("opponent", False)],
            genres=[published("wuxia", False)],
            personality=only_chinese(published("沉著。", True)),
            looks=[
                {"period": only_chinese("1970 年代功夫片"), "text": only_chinese(published("白い眉。", True))},
                {"period": only_chinese("1970 年代功夫片"), "text": only_chinese(published("便服。", False))},
            ],
            broader=[published(HERMIT, True)],
            similar=[published(RIVAL, False)],
        ),
    }


@pytest.mark.parametrize(
    ("rows", "named"),
    [
        ([type_record(MASTER, similar=[part(MASTER)])], MASTER),
        ([type_record(MASTER, similar=[part(GONE)])], GONE),
        ([type_record(MASTER, similar=[part("ek-999999")])], "ek-999999"),
        ([type_record(MASTER, similar=[part(HERMIT)])], HERMIT),
        ([type_record(MASTER, broader=[part(RIVAL)], similar=[part(OLD_RIVAL)]), type_record(RIVAL)], RIVAL),
        ([type_record(MASTER, similar=[part(HERMIT)]), type_record(HERMIT, similar=[part(MASTER)])], MASTER),
        ([type_record(MASTER, broader=[part(HERMIT)]), type_record(HERMIT, broader=[part(RIVAL)]),
          type_record(RIVAL, broader=[part(MASTER)])], "cycle"),
        ([type_record(WET_ON_WET)], WET_ON_WET),
        ([type_record("ek-999999")], "ek-999999"),
    ],
    ids=["itself", "retired", "unknown", "no-type", "two-relations-by-a-merger", "both-ways", "cycle", "no-origin",
         "unknown-type"],
)
def test_wrong_link_or_place_of_a_type_stops_the_build(typed, out, rows, named):  # noqa: F811
    with pytest.raises((BuildError, DatasetError), match=named):
        built(typed, out, *rows)
    assert not out.exists()


def test_unverified_type_text_keeps_all_its_pages(typed, out):  # noqa: F811
    text = checked(MASTER, "variations", "zh", part("年齡。"))
    text["check"].update(result="unsupported", reason="the page names no age")

    dataset = built(typed, out, type_record(MASTER, variations=only_chinese(text)))

    assert dataset.types[MASTER]["variations"]["zh"] == published("年齡。", False)


@pytest.mark.parametrize(
    "changes",
    [
        {"value": "黑眉。"}, {"period": "現代"}, {"origin_language": "zh"},
        {"references": [page("ja"), {**page("en"), "title": "Another page"}]},
    ],
    ids=["text", "period", "origin", "page"],
)
def test_check_of_a_changed_look_is_ignored(typed, out, changes):  # noqa: F811
    look = checked(MASTER, "looks", "zh", {**part("白眉。"), "period": "1970 年代"})

    def verified_by(content):
        dataset = built(typed, out, type_record(MASTER, looks=[only_chinese(content)]))
        return dataset.types[MASTER]["looks"][0]["text"]["zh"]["verified_by"]

    assert verified_by(look) == "ai"
    assert verified_by({**look, **changes}) is None


def test_check_does_not_move_to_another_type(typed, out):  # noqa: F811
    text = checked(HERMIT, "expectation", "zh", part("會收徒。"))

    dataset = built(typed, out, type_record(MASTER, expectation=only_chinese(text)))

    assert dataset.types[MASTER]["expectation"]["zh"]["verified_by"] is None


@pytest.mark.parametrize(
    ("field", "content"),
    [
        ("personality", only_chinese(part("沉著。", references=[]))),
        ("personality", only_chinese(part("沉著。", references=[{**page("ja"), "url": "https://dic.pixiv.net/a/x"}]))),
        ("personality", only_chinese(part("沉著。", origin_language_note="no page"))),
        ("personality", {"zh": None, "ja": part("静か。"), "en": None}),
        ("personality", {"zh": part("沉著。")}),
        ("looks", [only_chinese(part("白眉。"))]),
        ("looks", [only_chinese({**part("白眉。"), "period": " "})]),
        ("roles", [part("villain")]),
        ("genres", part("wuxia")),
    ],
    ids=["no-page", "forbidden-page", "needless-note", "no-chinese", "absent-language", "no-period", "blank-period",
         "unknown-role", "no-list"],
)
def test_malformed_type_stops_the_build(typed, out, field, content):  # noqa: F811
    with pytest.raises((BuildError, DatasetError), match="types.jsonl"):
        built(typed, out, type_record(MASTER, **{field: content}))


def test_new_type_has_a_terms_record_only_with_a_value_of_one(typed, out):  # noqa: F811
    name = research(HERMIT, "original_name", "ko", "은자", origin_language="ko", references=[page("ko")])
    add_rows(typed, "records/research.jsonl", name)

    dataset = built(typed, out, type_record(MASTER), type_record(HERMIT))

    assert dataset.records.keys() & {MASTER, HERMIT} == {HERMIT}
    assert dataset.records[HERMIT]["original_name"]["value"] == "은자"


def test_unconfirmed_origin_leaves_a_core_word_as_it_was(typed, out):  # noqa: F811
    before = built(typed, out).entries[WET_ON_WET]
    edit_rows(typed / "decisions.jsonl", "key", "wet-on-wet", secondary_categories=["stock-character/general"])

    dataset = built(typed, out, type_record(WET_ON_WET))

    entry = dataset.entries[WET_ON_WET]
    [origin] = entry["secondary_categories"]
    assert (origin["value"], origin["confirmed_by"]) == ("stock-character/general", None)
    assert {**entry, "secondary_categories": []} == before
    assert WET_ON_WET in dataset.domain_entries["stock-characters"]


def test_other_unconfirmed_secondary_category_still_holds_back_a_core_word(typed, out):  # noqa: F811
    edit_rows(typed / "decisions.jsonl", "key", "wet-on-wet", secondary_categories=["style/medium"])

    result = build(typed, TYPE_CLAIMS, out)

    assert [row["field"] for row in result.unconfirmed_core] == ["secondary_categories"]


def test_type_without_a_category_is_reported_and_its_links_left_out(typed, out):  # noqa: F811
    edit_json(typed / "sources.json", lambda register: register.update(removed=["old-list"]))
    edit_rows(typed / "decisions.jsonl", "key", "hermit", derived_from=["old-list"])
    write(typed / "records" / "types.jsonl", type_record(MASTER, broader=[part(HERMIT)]), type_record(HERMIT))

    assert build(typed, TYPE_CLAIMS, out).uncategorised == [HERMIT]


def test_removed_research_takes_the_types(typed, out):  # noqa: F811
    remove_sources(typed, "ekotoba-research")

    assert built(typed, out, type_record(MASTER, roles=[part("ally")])).types == {}


def test_order_of_rows_and_marks_does_not_matter(typed, out):  # noqa: F811
    marks = [part("school"), part("history")]
    built(typed, out, type_record(MASTER, genres=marks), type_record(HERMIT))
    first = (out / "records-types.jsonl").read_bytes()
    built(typed, out, type_record(HERMIT), type_record(MASTER, genres=marks[::-1]))

    assert (out / "records-types.jsonl").read_bytes() == first
    assert [json.loads(line)["id"] for line in first.splitlines()] == [MASTER, HERMIT]
