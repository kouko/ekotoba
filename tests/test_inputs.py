"""The committed inputs themselves: categories, exclusion rules and judging guide.

The candidates are written here, so no downloaded snapshot is needed.
"""

import json
import re
import shutil

import pytest

from pipeline.selection import THRESHOLD, SelectionError
from pipeline.sources import SourceError
from test_selection import (  # noqa: F401 (root is a fixture)
    INPUTS, listed, read_rows, root, save, select, write_rows, write_sources,
)

MAIN_CATEGORIES = [
    "subject", "body", "hair", "face", "pose", "clothing", "objects", "nature", "scene", "composition",
    "light-colour", "style", "symbols",
]
PLACED = {  # the examples of the spec for words that combine two parts
    "torn_shorts": "clothing/bottoms-dresses",
    "grey_shirt": "clothing/tops",
    "blonde_hair": "hair/colour",
    "muscular_female": "body/build",
    "holding_sword": "pose/holding",
    "lifting_person": "pose/interaction",
    "cat_ears": "body/non-human",
    "nurse": "subject/occupation",
    "lens_flare": "light-colour/effects",
    "film_grain": "style/effects",
}
MAPPED_TAGS = """
3d abstract acrylic_paint_(medium) airbrush_(medium) analogous_colors art_nouveau backlighting ballpoint_pen_(medium)
bloom bokeh calligraphy_brush_(medium) caustics charcoal_(medium) chibi chromatic_aberration collage
colored_pencil_(medium) crayon_(medium) cyberpunk depth_of_field dithering embroidery film_grain glitch
gouache_(medium) graffiti greyscale halftone hatching_(texture) isometric latte_art_(medium) lens_flare lineart
marker_(medium) mixed_media monochrome motion_blur nihonga oil_painting_(medium) origami painting_(medium)
paper_cutout_(medium) papercraft_(medium) pastel_(medium) pastel_colors photo_(medium) photorealistic pixel_art
print_(medium) screentones sepia silhouette sketch stained_glass steampunk sunbeam vignetting watercolor_(medium)
""".split()  # candidates by their use alone, so not style terms, that a mapping gives names and descriptions
WRONG_SENSES = {  # tag or term -> the item and article that its name leads to, but that mean something else
    "brush_stroke": ("Q4979739", "Brushstroke"),  # one painting of that name
    "butterfly_lighting": ("Q5002923", "Butterfly (lighting)"),  # a frame that holds cloth in front of a lamp
    "dunhuang_style": ("Q43286", "Mogao Caves"),  # the place
    "halation": ("Q4774373", "Anti-halation backing"),  # the film layer that prevents it
    "spot_color": ("Q1751288", "Spot color"),  # a printing ink
    "synthwave": ("Q19938910", "Synthwave"),  # the music
}


def categories():
    [domain] = json.loads((INPUTS / "categories.json").read_text(encoding="utf-8"))["domains"]
    return domain["categories"]


def tag(name):
    return (name, 0, 5000, "", "", "", "")


def test_categories_are_the_agreed_ones_with_unique_qualified_ids():
    ids = [subcategory["id"] for category in categories() for subcategory in category["subcategories"]]

    assert [category["id"] for category in categories()] == MAIN_CATEGORIES
    assert len(ids) == len(set(ids))
    for category in categories():
        for subcategory in category["subcategories"]:
            assert re.fullmatch(rf"{category['id']}/[a-z]+(-[a-z]+)*", subcategory["id"])


def test_guide_names_only_existing_categories():
    ids = {subcategory["id"] for category in categories() for subcategory in category["subcategories"]}
    guide = (INPUTS / "judging-guide.md").read_text(encoding="utf-8")
    named = set(re.findall(rf"[`\"]((?:{'|'.join(MAIN_CATEGORIES)})/[^`\"]*)[`\"]", guide))

    assert "clothing/wearing-state" in named
    assert named <= ids


def test_trial_tags_have_a_valid_category(root):  # noqa: F811
    write_sources(root, [tag(name) for name in PLACED])

    counts = save(root, *(select(name, place, derived_from=["tagcomplete"]) for name, place in PLACED.items()))

    assert counts["verdicts"] == {"select": len(PLACED)}


def test_unknown_category_id_is_rejected(root):  # noqa: F811
    write_sources(root, [tag("grey_shirt")])

    with pytest.raises(SelectionError, match="no subcategory 'clothing/shirts'"):
        save(root, select("grey_shirt", "clothing/shirts", derived_from=["tagcomplete"]))


def test_known_adult_tags_are_excluded(root):  # noqa: F811
    write_sources(root, [tag(name) for name in ("nipples", "condom", "sex_toy", "pubic_hair")])

    assert {candidate["rule"]["result"] for candidate in listed(root).values()} == {"exclude"}


def test_harmless_lookalikes_are_kept(root):  # noqa: F811
    lookalikes = ["cucumber", "peacock", "canal", "grapes", "sextant", "assassin", "document"]
    write_sources(root, [tag(name) for name in lookalikes])

    assert {key: candidate["rule"] for key, candidate in listed(root).items()} == dict.fromkeys(sorted(lookalikes))


def copy_style_inputs(root):  # noqa: F811
    for name in ("style-terms", "mappings", "wikidata", "wikipedia"):
        shutil.copy(INPUTS / f"{name}.jsonl", root / "inputs")


def test_style_terms_are_candidates(root):  # noqa: F811
    terms = read_rows(INPUTS / "style-terms.jsonl")
    copy_style_inputs(root)
    write_sources(root, [(row["key"], 0, THRESHOLD - 1, "", "", "", "") for row in terms if "anime_tag" in row])

    candidates = listed(root)

    assert candidates.keys() == {row["key"] for row in terms}
    assert [key for key, row in candidates.items() if row["rule"] and row["rule"]["result"] == "exclude"] == []
    assert candidates["impasto"]["count"] < THRESHOLD
    assert {"value": "濕壁畫", "source": "wikidata"} in candidates["fresco"]["names"]["zh"]
    assert {"low-key_lighting", "shan_shui", "surrealism", "chiaroscuro", "craquelure"} <= candidates.keys()


def test_mappings_belong_to_style_terms_or_known_tags():
    terms = {row["key"] for row in read_rows(INPUTS / "style-terms.jsonl")}
    keys = [row["key"] for row in read_rows(INPUTS / "mappings.jsonl")]

    assert len(keys) == len(set(keys))
    assert not terms & set(MAPPED_TAGS)
    assert set(keys) - terms == set(MAPPED_TAGS)


def test_every_article_has_its_url_and_revision():
    articles = read_rows(INPUTS / "wikipedia.jsonl")

    assert {row["language"] for row in articles} == {"zh", "ja", "en"}
    for row in articles:
        assert row["article_url"].startswith(f"https://{row['language']}.wikipedia.org/wiki/")
        assert type(row["revision"]) is int and row["revision"] > 0
        assert row["text"].strip()


@pytest.mark.parametrize("missing", ["article_url", "revision"])
def test_article_without_url_or_revision_is_rejected(missing, root):  # noqa: F811
    article = {"language": "en", "title": "Fresco", "article_url": "https://en.wikipedia.org/wiki/Fresco", "revision": 1}
    write_rows(root / "inputs" / "mappings.jsonl", {"key": "fresco", "wikipedia": {"en": "Fresco"}})
    write_rows(root / "inputs" / "wikipedia.jsonl", {**article, "text": "A mural technique.", missing: None})

    with pytest.raises(SourceError, match=f"en article 'Fresco' has no {missing}"):
        listed(root)


def test_article_with_the_wrong_sense_is_not_mapped():
    mappings = {row["key"]: row for row in read_rows(INPUTS / "mappings.jsonl")}
    items = [row["wikidata"] for row in mappings.values() if "wikidata" in row]

    assert "wikidata" in mappings["halation"], "the right item of a term with a wrong one is still used"
    assert len(items) == len(set(items)), "one item cannot be the exact sense of two terms"
    for key, (item, article) in WRONG_SENSES.items():
        mapping = mappings.get(key, {})
        assert mapping.get("wikidata") != item
        assert mapping.get("wikipedia", {}).get("en") != article
