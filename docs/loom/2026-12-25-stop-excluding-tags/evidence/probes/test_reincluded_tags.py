"""The 17 re-included tags as a user meets them: check and show under either
delimiter spelling of a tag, and the harmless words whose results must not grow."""
# concern: a re-included tag must stay findable under either delimiter spelling, and its entry must not enter a harmless word's results.

import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[5] / "tests"))

from test_real_dataset import FORMERLY_EXCLUDED, LANGUAGES, lookup  # noqa: E402, F401 (lookup is a fixture)


@pytest.mark.parametrize("tag", [*FORMERLY_EXCLUDED, *(t.translate({ord("_"): "-", ord("-"): "_"}) for t in FORMERLY_EXCLUDED)])
def test_formerly_excluded_tag_is_a_full_entry(lookup, tag):
    """The 17 tags the dataset excluded until 2026-12-25 are entries now — under either delimiter spelling of the tag — so check shows one, not 「已排除」."""
    shown, checked = lookup("show", tag), lookup("check", tag)

    assert [report["status"] for _, report in (shown, checked)] == ["found", "in_dataset"], tag
    entry = shown[1]["entry"]
    assert all(entry["names"][language]["source"] for language in LANGUAGES), tag
    assert entry["category"]["name"] and entry["subcategory"]["name"], tag
    assert entry["id"] == checked[1]["entry_id"], tag


def test_harmless_word_search_after_reinclusion_gains_no_entry(lookup):
    """Acceptance 8: the harmless-list words 蘿莉塔 and 萝莉塔 keep the results they had before the 17 re-entered."""
    for word in ("蘿莉塔", "萝莉塔"):
        found = {result["id"] for result in lookup("search", word, "--all")[1]["results"]}
        assert "ek-010987" not in found, word