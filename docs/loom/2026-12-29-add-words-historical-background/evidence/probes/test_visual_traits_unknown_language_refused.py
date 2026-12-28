"""Store probe: add-words must refuse a visual_traits language outside zh/ja/en."""
# concern: validation-gap - add-words appends an out-of-vocabulary visual_traits language to inputs/records/research.jsonl, so every later rebuild fails with "unknown field 'visual_traits' with language 'ko'" until the row is removed by hand

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parents[5] / "tests"))

import test_add_words_adversarial as adv  # noqa: E402 (only after the path above)


def test_visual_traits_unknown_language_refused(tmp_path):
    """visual_traits carrying a language outside zh/ja/en must be refused before any write."""
    inputs = adv._make_inputs(tmp_path)
    before = adv._snapshot_inputs(inputs)
    batch = tmp_path / "ko_traits.jsonl"
    row = adv._valid_row(key="furniture:ko_traits", visual_traits={"zh": "白色乳霜", "ko": "크림 같은 질감"})
    adv._write_jsonl(batch, [row])
    assert adv._run(batch, inputs, tmp_path) == 1
    assert adv._snapshot_inputs(inputs) == before
