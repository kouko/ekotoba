"""Two adversarial cases against the fix round 361fed6: the readings --language boundary and the Names rule's enforcement."""
# concern: (1) `correct <id> readings --language ko` is refused at parse ("unknown language") although
# the guide's row format (readings language is zh, ja or ko), READING_LANGUAGES, the shipped data and
# confirm all accept ko, and the corrections.jsonl route applies the same change; the fix round tested
# only ja. (2) test_no_colour_stands_twice_in_one_culture, the test the guide's Names rule names as its
# enforcement, pools only the name values: two colour names of one culture can answer to the same word
# through an original (converted) form — search and placement treat the original as a name (names_in,
# cli._searched_texts) — and no suite test fails.

import sys
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[5]

sys.path.insert(0, str(ROOT / "tests"))
sys.path.insert(0, str(ROOT / "plugin" / "skills" / "visual-lexicon"))

from test_maintain import (  # noqa: E402
    COMBO,
    cache,  # noqa: F401 (fixtures the colour fixture builds on)
    colour,  # noqa: F401
    inputs,  # noqa: F401
    out,  # noqa: F401
    run,  # noqa: F401
    _record_values,
    load,
)
import test_real_dataset as real_dataset  # noqa: E402
from dataclasses import replace  # noqa: E402
from ekotoba.cli import DATA  # noqa: E402


def test_reading_correction_in_korean_is_accepted(run, colour, inputs, out):
    """`correct readings --language ko` works: ko is a readings language (guide's row format, READING_LANGUAGES)."""
    code, text = run("correct", COMBO, "readings", "--by", "user", "--language", "ko", "--add", "ppalkan-saek")
    assert code == 0, text
    assert run("rebuild")[0] == 0
    record = load(out).records[COMBO]
    assert [reading["value"] for reading in _record_values(record, "readings", "ko")] == ["ppalkan-saek"]


def test_no_colour_original_form_stands_twice_in_one_culture():
    """The original (converted) form of a name is a name too: search and placement find it (names_in)."""
    dataset = real_dataset.load(DATA)
    source = dataset.entries["ek-017079"]  # zh 硃砂 with original 朱砂
    planted = replace(dataset, entries={**dataset.entries, "ek-999002": {
        **source, "id": "ek-999002",
        "names": {**source["names"], "zh": {**source["names"]["zh"], "value": source["names"]["zh"]["original"]}},
    }})
    assert {key for ids in real_dataset.names_given_twice(planted).values() for key in ids} == {"ek-017079", "ek-999002"}
