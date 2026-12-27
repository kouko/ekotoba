"""Records of styles, terms and creators in the build. All texts, pages and people here are invented."""

import json

import pytest

from ekotoba.dataset import load
from pipeline.build import BuildError, build
from pipeline.records import paraphrase_hash, research_hash
from test_build import CLAIMS, claim, contents, inputs, out  # noqa: F401 (inputs and out are fixtures)
from test_build_changes import edit_json, remove_sources
from test_build_decisions import add_rows
from test_sources import edit_rows, rows_in, write

# Below LAST_ID_BEFORE_DESIGN, so TERM is no new word.
CAMERA, FOG, CREATOR, OTHER_CREATOR, TERM = "ek-009201", "ek-009202", "ek-009203", "ek-009204", "ek-009205"
FLASH, GLAZE = "ek-009206", "ek-009207"
ENTRIES = {
    "disposable camera": (CAMERA, "visual-basics", "style/look"),
    "fog painting": (FOG, "visual-basics", "style/look"),
    "aoi example": (CREATOR, "visual-creators", "creator/film"),
    "ren sample": (OTHER_CREATOR, "visual-creators", "creator/film"),
    "top light": (TERM, "visual-basics", "face/look"),
    "hard flash": (FLASH, "visual-basics", "style/medium"),
    "grey glaze": (GLAZE, "visual-basics", "style/medium"),
}
RECORD_CLAIMS = CLAIMS + [claim(key, "names", key, "wikidata", "en") for key in ENTRIES]
CREATORS = {
    "id": "visual-creators",
    "name": {"zh": "創作者", "en": "Creators"},
    "categories": [{
        "id": "creator", "name": {"zh": "創作者", "en": "Creators"}, "holds": "creators",
        "subcategories": [{"id": "creator/film", "name": {"zh": "電影", "en": "Film"}}],
    }],
}
CAMERA_VALUES = [
    ("families", None, ["film-tv", "photography"]),
    ("visual_traits", "zh", "前景過亮、背景很暗。"),
    ("visual_traits", "ja", "前景が明るく、背景が暗い。"),
    ("visual_traits", "en", "Bright foreground, dark background."),
    ("conditions", "zh", ["機身正面閃光"]),
    ("conditions", "ja", ["カメラ正面からのフラッシュ"]),
    ("conditions", "en", ["frontal on-camera flash"]),
    ("historical_background", "zh", "閃光燈緊貼鏡頭，只照亮近處。"),
    ("historical_background", "ja", "発光部がレンズに近く、手前だけを照らす。"),
    ("historical_background", "en", "The flash sits beside the lens and lights only what is near."),
]
STYLEBOOK = [
    {"key": "fog", "kind": "style", "name": "fog painting", "traits": "Soft grey shapes."},
    {"key": "ren", "kind": "author", "name": "ren sample", "traits": "Long static shots."},
    {"key": "teapot", "kind": "style", "name": "teapot", "traits": "A teapot."},
]
FOG_DECISION = {
    "key": "fog", "id": FOG, "families": ["drawing-painting"], "conditions": None,
    "derived_from": ["comfyui-stylebook"],
}
REN_DECISION = {**FOG_DECISION, "key": "ren", "id": OTHER_CREATOR, "families": None}
TEAPOT_DECISION = {"key": "teapot", "omitted": "an object, not a look"}


def page(language, host=None):
    return {
        "title": f"Invented page ({language})", "url": f"https://{host or language}.example.org/page",
        "language": language, "retrieved": "2026-12-24",
    }


def wikipedia(language):
    return {**page(language), "url": f"https://{language}.wikipedia.org/wiki/Hair"}


def book(page_number=12, isbn="9780000000002", **changes):
    return {**page("ja"), "title": "架空の髪型図鑑", "url": f"urn:isbn:{isbn}#page={page_number}", **changes}


def research(entry_id, field, language, value, **changes):
    return {
        "id": entry_id, "field": field, "language": language, "value": value, "derived_from": [],
        "origin_language": "ja", "references": [page("ja"), page("en")], "origin_language_note": None, **changes,
    }


def check(row, **changes):
    return {
        "id": row["id"], "field": row["field"], "language": row["language"], "hash": research_hash(row),
        "result": "supported", "independent": [reference["url"] for reference in row["references"]], "reason": None,
        **changes,
    }


def add_checked(inputs, *rows):
    add_rows(inputs, "records/research.jsonl", *rows)
    add_rows(inputs, "records/checks.jsonl", *map(check, rows))


def require(inputs, entry_id, kind="style"):
    add_rows(inputs, "records/required.jsonl", {"id": entry_id, "kind": kind})


def original_name(entry_id=TERM, value="가상 조명", language="ko", **changes):
    return research(
        entry_id, "original_name", language, value, **{"origin_language": language, "references": [page("ko")], **changes}
    )


def camera_rows():
    return [research(CAMERA, *slot) for slot in CAMERA_VALUES]


def add_stylebook(inputs):
    add_rows(inputs, "stylebook.jsonl", *STYLEBOOK)
    add_rows(inputs, "records/stylebook-decisions.jsonl", FOG_DECISION, REN_DECISION, TEAPOT_DECISION)


def source_quote(entry_id=TERM, **changes):
    return {
        "id": entry_id, "field": "visual_traits", "url": page("ja")["url"], "language": "ja", "quote": "髪が明るく光る。",
        "reason": None, **changes,
    }


def banned_page(entry_id=TERM, **changes):
    return source_quote(entry_id, **{"quote": None, "reason": "reuse not allowed", **changes})


def source_paraphrase(entry_id=TERM, **changes):
    """A paraphrase of the Japanese page, with a check that supports it unless `changes` holds another."""
    row = {
        "id": entry_id, "field": "visual_traits", "url": page("ja")["url"], "language": "ja",
        "text": "光を受けた髪は明るい。", **changes,
    }
    passed = {"hash": paraphrase_hash(row), "result": "supported", "reason": None, "date": "2026-12-24"}
    return {"check": passed, **row}


def missing(entry_id, field, language=None):
    return {"id": entry_id, "field": field, "language": language}


@pytest.fixture
def stored(inputs):  # noqa: F811
    """The fixture inputs with a style category, a creator domain and seven entries without records."""
    def add_places(content):
        content["domains"][0]["categories"][0]["subcategories"].append(
            {"id": "style/look", "group": "style", "name": {"zh": "畫風", "en": "Look"}}
        )
        content["domains"].append(CREATORS)

    def add_sources(register):
        for name in ("ekotoba-research", "comfyui-stylebook"):
            register["sources"][name] = {**register["sources"]["ekotoba"], "name": name}
        for isbn in ("9780000000002", "9780000000019"):
            register["sources"][isbn] = {**register["sources"]["ekotoba"], "url": f"urn:isbn:{isbn}", "language": "ja"}

    edit_json(inputs / "categories.json", add_places)
    edit_json(inputs / "sources.json", add_sources)
    for key, (entry_id, domain, place) in ENTRIES.items():
        add_rows(inputs, "selection.jsonl", {"id": entry_id, "key": key, "status": "selected", "core": False})
        add_rows(inputs, "decisions.jsonl", {
            "key": key, "domain": domain, "category": place.split("/")[0], "subcategory": place,
            "source": "ekotoba", "origin": "ai",
        })
        # The user may confirm any entry, so the core never hides what these tests look at.
        for field, text in [("category", place.split("/")[0]), ("subcategory", place), ("names", key)]:
            add_rows(inputs, "corrections.jsonl", {
                "id": entry_id, "field": field, "language": "en" if field == "names" else None, "by": "user",
                "value": text,
            })
    (inputs / "records").mkdir()
    return inputs


def test_checked_common_style_is_published_as_verified(stored, out):  # noqa: F811
    add_checked(stored, *camera_rows())
    require(stored, CAMERA)

    result = build(stored, RECORD_CLAIMS, out)

    assert result.unverified_required == []
    record = load(out).records[CAMERA]

    def verified(value):
        return {
            "value": value, "source": "ekotoba-research", "origin": "ai", "verified_by": "ai",
            "references": [page("ja"), page("en")], "origin_language_note": None,
        }

    assert record == {
        "id": CAMERA,
        "common": True,
        "original_name": None,
        "source_quotes": [],
        "source_paraphrase": [],
        "historical_background": {
            "zh": verified("閃光燈緊貼鏡頭，只照亮近處。"),
            "ja": verified("発光部がレンズに近く、手前だけを照らす。"),
            "en": verified("The flash sits beside the lens and lights only what is near."),
        },
        "families": verified(["photography", "film-tv"]),
        "visual_traits": {
            "zh": verified("前景過亮、背景很暗。"),
            "ja": verified("前景が明るく、背景が暗い。"),
            "en": verified("Bright foreground, dark background."),
        },
        "conditions": {
            "zh": verified(["機身正面閃光"]),
            "ja": verified(["カメラ正面からのフラッシュ"]),
            "en": verified(["frontal on-camera flash"]),
        },
        "techniques": [],
        "creators": [],
    }
    assert json.loads((out / "manifest.json").read_text(encoding="utf-8"))["schema_version"] == 3
    catalogue = json.loads((out / "catalogue.json").read_text(encoding="utf-8"))
    assert catalogue["record_files"] == {
        "styles": "records-styles.jsonl", "terms": "records-terms.jsonl", "creators": "records-creators.jsonl",
    }
    assert [family["name"]["zh"] for family in catalogue["families"]] == [
        "攝影", "影視", "動畫", "手繪與繪畫", "印刷與平面", "3D 與遊戲",
    ]


def test_quote_built_from_input(stored, out):  # noqa: F811
    add_checked(stored, *camera_rows())
    refused = {"url": page("en")["url"], "language": "en", "quote": None, "reason": "The site forbids reuse."}
    longest = "光" * 300
    add_rows(
        stored, "records/source-quotes.jsonl",
        source_quote(CAMERA, field="conditions", quote=longest), source_quote(CAMERA, field="historical_background"),
        source_quote(CAMERA), source_quote(CAMERA, **refused),
    )

    assert build(stored, RECORD_CLAIMS, out).left_off_quotes == []

    ja = {"url": "https://ja.example.org/page", "language": "ja", "quote": "髪が明るく光る。", "reason": None}
    assert load(out).records[CAMERA]["source_quotes"] == [
        {
            "field": "visual_traits", "url": "https://en.example.org/page", "language": "en", "quote": None,
            "reason": "The site forbids reuse.",
        },
        {"field": "visual_traits", **ja},
        {"field": "historical_background", **ja},
        {"field": "conditions", **ja, "quote": longest},
    ]


@pytest.mark.parametrize("url", ["http://WWW.ja.example.org./%70age/#top", "https://ja.example.org:443/page"])
def test_banned_page_is_not_quoted_under_another_spelling(stored, out, url):  # noqa: F811
    add_rows(stored, "records/source-quotes.jsonl", banned_page(CAMERA), source_quote(TERM, url=url))

    with pytest.raises(BuildError, match=f"source-quotes.jsonl: {TERM} .*reuse not allowed"):
        build(stored, RECORD_CLAIMS, out)

    assert not out.exists()


def test_only_a_paraphrase_with_a_current_supporting_check_is_built(stored, out):  # noqa: F811
    add_checked(stored, *camera_rows())
    good, en = source_paraphrase(CAMERA), {"url": page("en")["url"], "language": "en"}
    failed = {**good["check"], "result": "unsupported", "reason": "The wording is too close."}
    unusable = {
        "unchecked": source_paraphrase(CAMERA, field="historical_background", check=None),
        "changed": source_paraphrase(CAMERA, field="conditions", text="別の文。", check=good["check"]),
        "unsupported": source_paraphrase(CAMERA, **en, check={**failed, "hash": source_paraphrase(**en)["check"]["hash"]}),
    }
    fields = ("visual_traits", "historical_background", "conditions")
    banned = [*(banned_page(CAMERA, field=field) for field in fields), banned_page(CAMERA, **en)]
    add_rows(stored, "records/source-quotes.jsonl", *banned)
    add_rows(stored, "records/source-paraphrases.jsonl", good, *unusable.values())

    result = build(stored, RECORD_CLAIMS, out)

    assert {item["reason"]: item["paraphrase"] for item in result.left_off_paraphrases} == unusable
    record = load(out).records[CAMERA]
    assert record["source_paraphrase"] == [
        {"field": "visual_traits", "url": "https://ja.example.org/page", "language": "ja", "text": "光を受けた髪は明るい。"},
    ]
    assert len(record["source_quotes"]) == 4


@pytest.mark.parametrize("changes", [
    {"quote": "髪が明るく光る。", "reason": None}, {"reason": "page refuses automated reading"},
    {"field": "conditions"}, {"language": "en"},
])
def test_paraphrase_of_a_page_without_a_ban_rejected(stored, out, changes):  # noqa: F811
    add_checked(stored, *camera_rows())
    add_rows(stored, "records/source-quotes.jsonl", banned_page(CAMERA, **changes))
    add_rows(stored, "records/source-paraphrases.jsonl", source_paraphrase(CAMERA))

    with pytest.raises(BuildError, match="source-paraphrases.jsonl row 1: .*reuse not allowed"):
        build(stored, RECORD_CLAIMS, out)

    assert not out.exists()


@pytest.mark.parametrize(
    "changes",
    [
        {"value": "Bright foreground."},
        {"references": [page("ja"), {**page("en"), "title": "Another title"}]},
        {"references": [page("ja"), page("en"), page("fr")]},
    ],
    ids=["value", "reference", "added-reference"],
)
def test_change_after_the_check_makes_a_value_unverified(stored, out, changes):  # noqa: F811
    row = research(TERM, "visual_traits", "en", "Bright hair.")
    add_rows(stored, "records/research.jsonl", {**row, **changes})
    add_rows(stored, "records/checks.jsonl", check(row))

    build(stored, RECORD_CLAIMS, out)

    trait = load(out).records[TERM]["visual_traits"]["en"]
    assert (trait["verified_by"], trait["references"]) == (None, [])


def test_unverified_text_keeps_its_book(stored, out):  # noqa: F811
    row = research(TERM, "visual_traits", "en", "Bright hair.", references=[page("ja"), book(), page("en")])
    add_rows(stored, "records/research.jsonl", row)
    add_rows(stored, "records/checks.jsonl", check(row, result="unsupported", reason="No page mentions hair."))
    add_rows(stored, "records/source-quotes.jsonl", banned_page(url=book()["url"]), banned_page())

    assert [quote["url"] for quote in build(stored, RECORD_CLAIMS, out).left_off_quotes] == [page("ja")["url"]]

    record = load(out).records[TERM]
    trait = record["visual_traits"]["en"]
    assert (trait["verified_by"], trait["references"]) == (None, [book()])
    assert [quote["url"] for quote in record["source_quotes"]] == ["urn:isbn:9780000000002#page=12"]


@pytest.mark.parametrize(
    ("changes", "result", "verified_by"),
    [
        ({"references": [page("ja"), page("ja", "other")]}, {}, None),
        ({"references": [page("ja"), {**page("en", "ja"), "url": "https://ja.example.org/en"}]}, {}, None),
        ({"references": [wikipedia("ja"), wikipedia("en")]}, {}, None),
        ({"references": [book(), book(isbn="9780000000019")]}, {}, None),
        ({"references": [book(), page("en")]}, {}, "ai"),
        ({"references": [wikipedia("ja"), page("en")]}, {}, "ai"),
        ({"references": [page("zh"), page("en")]}, {}, None),
        ({"references": [page("zh"), page("en")], "origin_language_note": "The only page is gone."}, {}, "ai"),
        ({}, {"independent": [page("ja")["url"]]}, None),
        ({}, {"result": "unsupported", "reason": "No page mentions hair."}, None),
        ({}, {}, "ai"),
    ],
    ids=["one-language", "one-host", "two-wikipedias", "books-of-one-language",
         "book-and-web-page", "wikipedia-and-another", "no-origin-language", "origin-language-explained", "copied-page", "unsupported",
         "two-sources"],
)
def test_source_rule(stored, out, changes, result, verified_by):  # noqa: F811
    row = research(TERM, "visual_traits", "en", "Bright hair.", **changes)
    add_rows(stored, "records/research.jsonl", row)
    add_rows(stored, "records/checks.jsonl", check(row, **result))

    build(stored, RECORD_CLAIMS, out)

    trait = load(out).records[TERM]["visual_traits"]["en"]
    assert trait["verified_by"] == verified_by
    assert trait["origin_language_note"] == (row["origin_language_note"] if verified_by else None)


@pytest.mark.parametrize(
    ("changes", "result", "verified_by"),
    [
        ({}, {}, "ai"),
        ({"references": [page("ja"), page("en")]}, {}, None),
        ({"references": [page("ko"), page("en")]}, {"independent": [page("en")["url"]]}, None),
        ({}, {"result": "unsupported", "reason": "The page names another light."}, None),
    ],
    ids=["one-native-page", "no-native-page", "native-page-not-counted", "unsupported"],
)
def test_original_name_needs_one_page_in_its_language(stored, out, changes, result, verified_by):  # noqa: F811
    row = original_name(**changes)
    traits = [research(TERM, "visual_traits", language, f"trait {language}") for language in ("zh", "ja", "en")]
    add_checked(stored, *traits)
    add_rows(stored, "records/research.jsonl", row)
    add_rows(stored, "records/checks.jsonl", check(row, **result))
    require(stored, TERM, "term")

    built = build(stored, RECORD_CLAIMS, out)

    assert built.unverified_required == ([] if verified_by else [missing(TERM, "original_name", "ko")])
    [record] = built.records["terms"]
    assert record["original_name"] == {
        "value": "가상 조명", "source": "ekotoba-research", "origin": "ai", "verified_by": verified_by,
        "references": [page("ko")] if verified_by else [], "origin_language_note": None, "language": "ko",
    }
    assert record["historical_background"] == {"zh": None, "ja": None, "en": None}


def test_background_of_a_required_term_must_be_verified(stored, out):  # noqa: F811
    rows = [
        research(TERM, field, language, f"{field} {language}")
        for field in ("visual_traits", "historical_background") for language in ("zh", "ja", "en")
    ]
    add_checked(stored, *rows[:-1])
    add_rows(stored, "records/research.jsonl", rows[-1])
    require(stored, TERM, "term")

    assert build(stored, RECORD_CLAIMS, out).unverified_required == [missing(TERM, "historical_background", "en")]

    add_rows(stored, "records/checks.jsonl", check(rows[-1]))
    assert build(stored, RECORD_CLAIMS, out).unverified_required == []
    assert load(out).records[TERM]["historical_background"]["en"]["verified_by"] == "ai"


def test_unverified_common_style_blocks_publish_but_is_reviewable(stored, out):  # noqa: F811
    build(stored, RECORD_CLAIMS, out)
    before = contents(out)
    families, zh, _, en, *_ = camera_rows()
    add_checked(stored, families, zh)
    add_rows(stored, "records/research.jsonl", en)
    require(stored, CAMERA)
    require(stored, TERM, "term")

    result = build(stored, RECORD_CLAIMS, out)

    assert result.unverified_required == [
        *(missing(CAMERA, "historical_background", language) for language in ("zh", "ja", "en")),
        missing(CAMERA, "visual_traits", "ja"), missing(CAMERA, "visual_traits", "en"),
        *(missing(CAMERA, "conditions", language) for language in ("zh", "ja", "en")),
        *(missing(TERM, "visual_traits", language) for language in ("zh", "ja", "en")),
    ]
    [record] = result.records["styles"]
    assert record["visual_traits"]["en"]["value"] == en["value"] and record["conditions"] is None
    assert {CAMERA, TERM} <= result.core and FOG not in result.core
    assert contents(out) == before


@pytest.mark.parametrize("checked", [True, False])
def test_style_without_conditions_needs_a_check_only(stored, out, checked):  # noqa: F811
    empty = [research(CAMERA, "conditions", language, [], references=[]) for language in ("zh", "ja", "en")]
    add_checked(stored, *camera_rows()[:4], *camera_rows()[7:])
    add_rows(stored, "records/research.jsonl", *empty)
    if checked:
        add_rows(stored, "records/checks.jsonl", *map(check, empty))
    require(stored, CAMERA)

    result = build(stored, RECORD_CLAIMS, out)

    assert result.unverified_required == (
        [] if checked else [missing(CAMERA, "conditions", language) for language in ("zh", "ja", "en")]
    )


def test_creator_named_by_a_common_style_is_required(stored, out):  # noqa: F811
    add_stylebook(stored)
    add_checked(stored, *camera_rows(), research(CAMERA, "creators", None, CREATOR))
    require(stored, CAMERA)

    result = build(stored, RECORD_CLAIMS, out)

    assert result.unverified_required == [missing(CREATOR, "visual_traits", language) for language in ("zh", "ja", "en")]
    assert CREATOR in result.core and OTHER_CREATOR not in result.core

    texts = {"zh": "天空明亮。", "ja": "空が明るい。", "en": "Bright skies."}
    add_checked(stored, *(research(CREATOR, "visual_traits", language, text) for language, text in texts.items()))
    assert build(stored, RECORD_CLAIMS, out).unverified_required == []
    records = load(out).records
    assert [link["value"] for link in records[CAMERA]["creators"]] == [CREATOR]
    assert records[OTHER_CREATOR]["visual_traits"]["en"]["verified_by"] is None


def test_roles_and_creations_are_built(stored, out):  # noqa: F811
    unchecked = research(CREATOR, "role", None, "artist", references=[])
    add_checked(stored, research(CREATOR, "role", None, "inventor"), research(CREATOR, "created", None, GLAZE))
    add_rows(stored, "records/research.jsonl", unchecked, research(OTHER_CREATOR, "created", None, TERM))
    add_rows(
        stored, "records/corrections.jsonl",
        {"id": OTHER_CREATOR, "field": "role", "language": None, "value": ["product-designer"]},
    )

    build(stored, RECORD_CLAIMS, out)

    def built(entry_id, field):
        return [(item["value"], item["verified_by"]) for item in load(out).records[entry_id][field]]

    assert (built(CREATOR, "role"), built(CREATOR, "created")) == ([("artist", None), ("inventor", "ai")], [(GLAZE, "ai")])
    assert (built(OTHER_CREATOR, "role"), built(OTHER_CREATOR, "created")) == (
        [("product-designer", "user")], [(TERM, None)])

    # A maker without traits keeps its role when its only creation goes.
    edit_rows(stored / "selection.jsonl", "key", "top light", status="retired")
    build(stored, RECORD_CLAIMS, out)
    assert (built(OTHER_CREATOR, "role"), built(OTHER_CREATOR, "created")) == ([("product-designer", "user")], [])


def test_inventor_without_a_creation_is_named(stored, out):  # noqa: F811
    add_checked(stored, research(CREATOR, "role", None, "inventor"))

    with pytest.raises(BuildError, match=f"{CREATOR} is an inventor, but no technique or piece of theirs is recorded"):
        build(stored, RECORD_CLAIMS, out)


def test_credit_note_of_a_creation_is_built_and_part_of_the_check(stored, out):  # noqa: F811
    noted = research(CREATOR, "created", None, GLAZE, credit_note="兩人合作。")
    add_checked(stored, noted)
    add_rows(stored, "records/research.jsonl", research(CREATOR, "created", None, TERM))

    build(stored, RECORD_CLAIMS, out)

    links = {link["value"]: link for link in load(out).records[CREATOR]["created"]}
    assert (links[GLAZE]["credit_note"], links[GLAZE]["verified_by"]) == ("兩人合作。", "ai")
    assert "credit_note" not in links[TERM]
    assert research_hash(noted) != research_hash({**noted, "credit_note": "單獨設計。"})


def test_named_creator_without_traits_needs_the_rest_verified(stored, out):  # noqa: F811
    role = research(CREATOR, "role", None, "company")
    add_checked(stored, *camera_rows(), research(CAMERA, "creators", None, CREATOR))
    add_rows(stored, "records/research.jsonl", role)
    require(stored, CAMERA)

    assert build(stored, RECORD_CLAIMS, out).unverified_required == [missing(CREATOR, "role")]

    add_rows(stored, "records/checks.jsonl", check(role))
    assert build(stored, RECORD_CLAIMS, out).unverified_required == []


def test_technique_links_are_built(stored, out):  # noqa: F811
    decision = {**FOG_DECISION, "techniques": [GLAZE, FLASH]}
    add_rows(stored, "stylebook.jsonl", *STYLEBOOK)
    add_rows(stored, "records/stylebook-decisions.jsonl", decision)
    add_checked(stored, *camera_rows(), research(CAMERA, "techniques", None, FLASH))
    require(stored, CAMERA)

    result = build(stored, RECORD_CLAIMS, out)

    assert result.unverified_required == []
    assert FLASH in result.core and GLAZE not in result.core

    def links(entry_id):
        found = load(out).records[entry_id]["techniques"]
        return [(link["value"], link["source"], link["verified_by"]) for link in found]

    assert links(CAMERA) == [(FLASH, "ekotoba-research", "ai")]
    assert links(FOG) == [(FLASH, "ekotoba", None), (GLAZE, "ekotoba", None)]
    assert load(out).groups["style/medium"] == "technique"

    add_rows(stored, "records/research.jsonl", research(FOG, "techniques", None, GLAZE))
    build(stored, RECORD_CLAIMS, out)
    assert links(FOG) == [(GLAZE, "ekotoba-research", None)]


def test_unverified_technique_of_a_common_style_is_named(stored, out):  # noqa: F811
    link = research(CAMERA, "techniques", None, FLASH)
    add_checked(stored, *camera_rows())
    add_rows(stored, "records/research.jsonl", link)
    require(stored, CAMERA)

    assert build(stored, RECORD_CLAIMS, out).unverified_required == [missing(CAMERA, "techniques")]
    assert not out.exists()

    add_rows(stored, "records/checks.jsonl", check(link))
    assert build(stored, RECORD_CLAIMS, out).unverified_required == []


def test_stylebook_item_outside_the_style_category_is_a_term(stored, out):  # noqa: F811
    decision = {**FOG_DECISION, "key": "teapot", "id": TERM, "families": None}
    add_rows(stored, "stylebook.jsonl", *STYLEBOOK)
    add_rows(stored, "records/stylebook-decisions.jsonl", decision)

    [record] = build(stored, RECORD_CLAIMS, out).records["terms"]

    trait = record["visual_traits"]["en"]
    assert (record["id"], trait["value"], trait["verified_by"]) == (TERM, "A teapot.", None)


def test_stylebook_style_is_unverified(stored, out):  # noqa: F811
    add_stylebook(stored)

    build(stored, RECORD_CLAIMS, out)

    def unverified(value, source, origin):
        return {
            "value": value, "source": source, "origin": origin, "verified_by": None, "references": [],
            "origin_language_note": None,
        }

    assert load(out).records == {
        FOG: {
            "id": FOG,
            "common": False,
            "original_name": None,
            "source_quotes": [],
            "source_paraphrase": [],
            "historical_background": {"zh": None, "ja": None, "en": None},
            "families": unverified(["drawing-painting"], "ekotoba", "ai"),
            "visual_traits": {"zh": None, "ja": None, "en": unverified("Soft grey shapes.", "comfyui-stylebook", "source")},
            "conditions": None,
            "techniques": [],
            "creators": [],
        },
        OTHER_CREATOR: {
            "id": OTHER_CREATOR,
            "original_name": None,
            "source_quotes": [],
            "source_paraphrase": [],
            "historical_background": {"zh": None, "ja": None, "en": None},
            "visual_traits": {"zh": None, "ja": None, "en": unverified("Long static shots.", "comfyui-stylebook", "source")},
            "role": [],
            "created": [],
        },
    }


def test_user_correction_is_verified_by_the_user(stored, out):  # noqa: F811
    add_checked(
        stored, *camera_rows()[:3], *camera_rows()[4:-1], research(CAMERA, "creators", None, CREATOR),
        original_name(CAMERA),
    )
    require(stored, CAMERA)
    add_rows(
        stored, "records/corrections.jsonl",
        {"id": CAMERA, "field": "visual_traits", "language": "en", "value": "A bright face before a dark room."},
        {"id": CAMERA, "field": "creators", "language": None, "value": []},
        {"id": CAMERA, "field": "historical_background", "language": "en", "value": "The flash reaches little."},
        {"id": CAMERA, "field": "original_name", "language": "fr", "value": "Appareil inventé"},
    )

    assert build(stored, RECORD_CLAIMS, out).unverified_required == []

    record = load(out).records[CAMERA]

    def corrected(value):
        return {
            "value": value, "source": "ekotoba", "origin": "manual", "verified_by": "user", "references": [],
            "origin_language_note": None,
        }

    assert record["visual_traits"]["en"] == corrected("A bright face before a dark room.")
    assert record["historical_background"]["en"] == corrected("The flash reaches little.")
    assert record["original_name"] == {**corrected("Appareil inventé"), "language": "fr"}
    assert record["creators"] == []


def test_removed_source_takes_its_texts_and_judgements(stored, out):  # noqa: F811
    add_stylebook(stored)
    families, *others = camera_rows()
    add_checked(
        stored, {**families, "derived_from": ["jp-assist"]}, *others,
        research(FOG, "visual_traits", "en", "Grey mist.", derived_from=["jp-assist"]),
        research(TERM, "visual_traits", "zh", "頭髮明亮。"),
        research(TERM, "visual_traits", "en", "Bright hair.", derived_from=["jp-assist"]),
        research(TERM, "historical_background", "zh", "玻璃屋頂採光。"),
        research(TERM, "historical_background", "ja", "ガラス屋根から採光した。"),
        research(TERM, "historical_background", "en", "Glass roofs.", derived_from=["jp-assist"]),
        original_name(derived_from=["jp-assist"]),
    )
    remove_sources(stored, "jp-assist")

    build(stored, RECORD_CLAIMS, out)

    records = load(out).records
    assert records.keys() == {FOG, OTHER_CREATOR, TERM}
    assert records[FOG]["visual_traits"]["en"]["value"] == "Soft grey shapes."
    assert records[TERM]["visual_traits"]["en"] is None
    assert records[TERM]["historical_background"] == {"zh": None, "ja": None, "en": None}
    assert records[TERM]["original_name"] is None

    remove_sources(stored, "comfyui-stylebook")
    edit_json(stored / "sources.json", lambda register: register["removed"].append("jp-assist"))
    (stored / "stylebook.jsonl").unlink()
    build(stored, RECORD_CLAIMS, out)
    assert load(out).records.keys() == {TERM}


def test_only_a_new_word_without_texts_gets_a_record(stored, out):  # noqa: F811
    new = "ek-010205"
    edit_rows(stored / "selection.jsonl", "key", "top light", id=new)
    add_rows(stored, "records/research.jsonl", original_name(new))

    build(stored, RECORD_CLAIMS, out)

    data = load(out)
    record = data.records[new]
    assert (record["visual_traits"], record["historical_background"]) == (dict.fromkeys(("zh", "ja", "en")),) * 2
    assert record["original_name"]["value"] == "가상 조명"
    assert data.entries["ek-000001"] and "ek-000001" not in data.records  # held before the design words


def test_only_checked_regional_links_are_built(stored, out):  # noqa: F811
    generic, unchecked = "ek-000001", "ek-000007"  # held before the design words, without any text
    add_checked(stored, research(TERM, "regional_form_of", None, generic))
    add_rows(stored, "records/research.jsonl", research(TERM, "regional_form_of", None, unchecked))

    build(stored, RECORD_CLAIMS, out)

    records = load(out).records
    assert records.keys() == {TERM, generic}
    assert [(link["value"], link["verified_by"]) for link in records[TERM]["regional_form_of"]] == [(generic, "ai")]
    assert (records[generic]["regional_form_of"], records[generic]["visual_traits"]) == (
        [], {"zh": None, "ja": None, "en": None})

    edit_rows(stored / "selection.jsonl", "key", "jitome", status="retired")
    build(stored, RECORD_CLAIMS, out)
    assert load(out).records == {}


@pytest.mark.parametrize(
    ("links", "named"),
    [
        ([(TERM, "ek-000001"), ("ek-000001", "ek-000007")], f"{TERM} .*ek-000001, which is itself a regional form"),
        ([(CAMERA, TERM)], f"{CAMERA} is a style"),
        ([(TERM, CAMERA)], f"{CAMERA} is a style"),
    ],
    ids=["form-of-a-form", "style-as-form", "style-as-generic"],
)
def test_impossible_regional_link_is_named(stored, out, links, named):  # noqa: F811
    add_checked(stored, *camera_rows(), *(research(form, "regional_form_of", None, generic) for form, generic in links))

    with pytest.raises(BuildError, match=named):
        build(stored, RECORD_CLAIMS, out)


def test_link_to_a_retired_entry_is_dropped(stored, out):  # noqa: F811
    links = [research(CAMERA, "creators", None, CREATOR), research(CAMERA, "techniques", None, FLASH)]
    add_checked(stored, *camera_rows(), *links)
    add_rows(stored, "stylebook.jsonl", *STYLEBOOK)
    add_rows(stored, "records/stylebook-decisions.jsonl", {**FOG_DECISION, "techniques": [FLASH]})
    require(stored, CAMERA)
    for key in ("aoi example", "hard flash"):
        edit_rows(stored / "selection.jsonl", "key", key, status="retired")

    assert build(stored, RECORD_CLAIMS, out).unverified_required == []
    records = load(out).records
    assert records[CAMERA]["creators"] == records[CAMERA]["techniques"] == records[FOG]["techniques"] == []


def test_row_and_list_order_do_not_change_the_result(stored, out, tmp_path):  # noqa: F811
    add_stylebook(stored)
    links = [research(CAMERA, "creators", None, creator) for creator in (CREATOR, OTHER_CREATOR)]
    add_checked(stored, *camera_rows(), *links)
    quotes = [source_quote(CAMERA, url=page(language)["url"], language=language) for language in ("ja", "en")]
    add_rows(stored, "records/source-quotes.jsonl", *quotes)
    build(stored, RECORD_CLAIMS, out)
    for path in (stored / "records").iterdir():
        write(path, *reversed(rows_in(path)))
    rows = rows_in(stored / "records" / "research.jsonl")
    for row in rows:
        row["references"].reverse()
        if row["field"] == "families":
            row["value"].reverse()
    write(stored / "records" / "research.jsonl", *rows)

    build(stored, RECORD_CLAIMS, tmp_path / "again")

    assert load(out).records[CAMERA]["families"]["verified_by"] == "ai"
    assert contents(tmp_path / "again") == contents(out)


TRAIT = research(TERM, "visual_traits", "en", "Bright hair.")


@pytest.mark.parametrize(
    ("file", "row", "named"),
    [
        ("research", {**TRAIT, "id": "ek-999999"}, "ek-999999"),
        ("research", {**TRAIT, "language": "fr"}, "language"),
        ("research", {**TRAIT, "value": " "}, "blank"),
        ("research", {**TRAIT, "reference": []}, "reference"),
        ("research", {name: TRAIT[name] for name in TRAIT if name != "origin_language"}, "origin_language"),
        ("research", {**TRAIT, "derived_from": ["nowhere"]}, "nowhere"),
        ("research", {**TRAIT, "references": [{**page("ja"), "url": "a book"}]}, "a book"),
        ("research", {**TRAIT, "references": [{**page("ja"), "url": "ftp://ja.example.org/page"}]}, "no web address"),
        pytest.param("research", {**TRAIT, "references": [book(isbn="9780000000003")]}, "check digit", id="isbn-check-digit"),
        pytest.param("research", {**TRAIT, "references": [book("")]}, "printed page", id="book-page-malformed"),
        pytest.param("source-quotes", source_quote(url="urn:isbn:9780000000002"), "printed page", id="book-page-missing"),
        pytest.param("research", {**TRAIT, "references": [book(), book(isbn="9780000000026", language="zh")]},
                     "no book .*9780000000026", id="unregistered-edition"),
        pytest.param("research", {**TRAIT, "references": [book(), book(13, language="en")]}, "is in 'ja', not 'en'",
                     id="book-in-another-language"),
        pytest.param("source-paraphrases", source_paraphrase(url=book(isbn="9780000000026")["url"]),
                     "no book .*9780000000026", id="paraphrase-of-an-unregistered-book"),
        pytest.param("source-quotes", source_quote(url=book()["url"]), "reuse not allowed", id="quoted-book"),
        pytest.param("source-quotes", banned_page(url=book()["url"], reason="The book is lost."), "reuse not allowed",
                     id="book-with-another-reason"),
        ("research", {**TRAIT, "references": [{**page("ja"), "retrieved": "yesterday"}]}, "yesterday"),
        ("research", {**TRAIT, "origin_language_note": "No page."}, "origin_language_note"),
        ("research", original_name(language="ja"), "'ja'"),
        ("research", original_name(origin_language="fr"), "origin_language"),
        ("research", {**original_name(), "language": None}, "None"),
        ("research", research(CAMERA, "families", None, ["sculpture"]), "sculpture"),
        ("research", research(CAMERA, "era", None, "both"), "'era'"),
        ("research", research(CAMERA, "creators", None, TERM), TERM),
        ("research", research(CREATOR, "families", None, ["film-tv"]), CREATOR),
        pytest.param("research", research(CREATOR, "role", None, "sculptor"), "sculptor", id="unknown-role-rejected"),
        ("research", research(TERM, "role", None, "architect"), TERM),
        pytest.param("research", research(CREATOR, "created", None, "ek-999999"), "ek-999999",
                     id="link-to-missing-entry-rejected"),
        ("research", research(CREATOR, "created", None, OTHER_CREATOR), OTHER_CREATOR),
        ("research", research(TERM, "regional_form_of", None, CREATOR), CREATOR),
        ("corrections", {"id": CREATOR, "field": "role", "language": None, "value": ["sculptor"]}, "sculptor"),
        ("research", research(CAMERA, "techniques", None, FOG), FOG),
        ("research", research(FLASH, "techniques", None, FLASH), "its own technique"),
        ("research", research(CAMERA, "techniques", None, "ek-999999"), "ek-999999"),
        ("checks", check(TRAIT, result="fine"), "fine"),
        ("checks", check(TRAIT, result="unreadable"), "reason"),
        ("checks", check(TRAIT, hash="abc"), "hash"),
        ("corrections", {"id": TERM, "field": "visual_traits", "language": "en", "value": None}, "None"),
        ("corrections", {"id": CAMERA, "field": "techniques", "language": None, "value": [FOG]}, FOG),
        ("required", {"id": TERM, "kind": "author"}, "author"),
        ("required", {"id": CREATOR, "kind": "style"}, CREATOR),
        ("stylebook-decisions", {**FOG_DECISION, "key": "mist"}, "mist"),
        ("stylebook-decisions", {**FOG_DECISION, "era": "both"}, "unknown field era"),
        ("stylebook-decisions", {**FOG_DECISION, "conditions": {"zh": [], "en": []}}, "no ja"),
        ("stylebook-decisions", {**FOG_DECISION, "techniques": [CAMERA]}, CAMERA),
        ("stylebook-decisions", {**FOG_DECISION, "techniques": None}, "None"),
        ("stylebook-decisions", {**FOG_DECISION, "families": None}, "None"),
        ("stylebook-decisions", {**FOG_DECISION, "id": TERM}, "outside the category style"),
        ("stylebook-decisions", {**REN_DECISION, "techniques": [FLASH]}, "creator"),
        ("synonym-evidence", {"id": TERM, "language": "en", "value": "glow", "verdict": "refuted", "references": []},
         "references"),
        ("synonym-evidence", {"id": TERM, "language": "en", "value": "glow", "verdict": "refuted",
                              "references": [{**page("ja"), "url": "https://dic.pixiv.net./a/x"}]}, "dic.pixiv.net"),
        pytest.param("synonym-evidence", {"id": TERM, "language": None, "value": "glow", "verdict": "supported",
                                          "references": [page("ja")]}, "unsettled", id="supported-tag"),
        pytest.param("source-quotes", source_quote(quote="光" * 301), "300", id="quote-over-300-characters-rejected"),
        ("source-quotes", source_quote(quote="髪が明るく\n光る。"), "line break"),
        ("source-quotes", source_quote(reason="The site forbids reuse."), "either a quote or a reason"),
        ("source-quotes", source_quote(quote=None), "either a quote or a reason"),
        ("source-quotes", source_quote(field="families"), "families"),
        ("source-quotes", source_quote(url="https://dic.pixiv.net/a/x"), "dic.pixiv.net"),
        ("source-quotes", source_quote(url="https://danbooru.donmai.us/wiki_pages/x"), "danbooru.donmai.us"),
        ("source-quotes", source_quote(url="https://github.com/x/visual-style-compendium/blob/main/README.md"),
         "visual-style-compendium"),
        pytest.param("source-paraphrases", source_paraphrase(text="光" * 301), "300", id="paraphrase-over-300-characters"),
        ("source-paraphrases", source_paraphrase(text="光を受けた\u2028髪は明るい。"), "line break"),
        ("source-paraphrases", source_paraphrase(url="https://dic.pixiv.net/a/x"), "dic.pixiv.net"),
        ("source-paraphrases", source_paraphrase(url="https://danbooru.donmai.us/wiki_pages/x"), "danbooru.donmai.us"),
        ("source-paraphrases", source_paraphrase(url="https://github.com/x/visual-style-compendium"),
         "visual-style-compendium"),
        ("source-paraphrases", source_paraphrase(), "does not cite"),
        ("research", {**research(CREATOR, "role", None, "artist"), "credit_note": "兩人合作。"}, "credit_note"),
        ("source-paraphrases", source_paraphrase(check={"result": "supported"}), "hash"),
    ],
)
def test_malformed_row_is_named_with_its_file(stored, out, file, row, named):  # noqa: F811
    add_rows(stored, "stylebook.jsonl", *STYLEBOOK)
    path = stored / "records" / f"{file}.jsonl"
    path.write_text("\n", encoding="utf-8")
    add_rows(stored, f"records/{file}.jsonl", row)

    with pytest.raises(BuildError, match=rf"records/{file}\.jsonl row 2: .*{named}"):
        build(stored, RECORD_CLAIMS, out)

    assert not out.exists()


def test_broken_and_repeated_rows_are_named(stored, out):  # noqa: F811
    add_rows(stored, "records/research.jsonl", TRAIT, TRAIT)
    with pytest.raises(BuildError, match="research.jsonl row 2: .*twice"):
        build(stored, RECORD_CLAIMS, out)

    write(stored / "records" / "research.jsonl", original_name(), original_name(language="fr"))
    with pytest.raises(BuildError, match="research.jsonl row 2: .*twice"):
        build(stored, RECORD_CLAIMS, out)

    write(stored / "records" / "source-quotes.jsonl", source_quote(), source_quote(quote="別の文。"))
    write(stored / "records" / "research.jsonl")
    with pytest.raises(BuildError, match="source-quotes.jsonl row 2: .*twice"):
        build(stored, RECORD_CLAIMS, out)

    (stored / "records" / "research.jsonl").write_text("{", encoding="utf-8")
    with pytest.raises(BuildError, match="research.jsonl row 1"):
        build(stored, RECORD_CLAIMS, out)


@pytest.mark.parametrize(("left_out", "named"), [(0, "families"), (5, "conditions ja"), (8, "historical_background ja")])
def test_incomplete_style_is_named(stored, out, left_out, named):  # noqa: F811
    rows = camera_rows()
    del rows[left_out]
    add_checked(stored, *rows)

    with pytest.raises(BuildError, match=f"{CAMERA}.*{named}"):
        build(stored, RECORD_CLAIMS, out)


@pytest.mark.parametrize(
    ("row", "named"),
    [
        (original_name(), "visual_traits"),
        (original_name(CREATOR), "visual_traits"),
        (research(TERM, "historical_background", "zh", "玻璃屋頂採光。"), "historical_background ja"),
    ],
    ids=["no-trait-text", "creator-without-traits-role-or-creations", "background-in-one-language"],
)
def test_incomplete_term_or_creator_is_named(stored, out, row, named):  # noqa: F811
    add_checked(stored, row)

    with pytest.raises(BuildError, match=f"{row['id']}.*{named}"):
        build(stored, RECORD_CLAIMS, out)
