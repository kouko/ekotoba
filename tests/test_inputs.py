"""The committed inputs themselves: categories, exclusion rules and judging guide.

The candidates are written here, so no downloaded snapshot is needed.
"""

import json
import re

import pytest

from pipeline.selection import SelectionError
from test_selection import INPUTS, listed, root, save, select, write_sources  # noqa: F401 (root is a fixture)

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
