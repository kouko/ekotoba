"""The entry ids that this change gives out must not already name another word on the trunk."""
# concern: id-collision - this change hands an entry id to a word that the trunk already gives to a different word, so after the trunk merge one id opens two entries and no suite test fails

import json
import subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parents[5]
SELECTION = "inputs/selection.jsonl"
TRUNK = "main"


def _keys(text):
    """Return {entry id: selection key} of the rows of selection.jsonl."""
    rows = [json.loads(line) for line in text.splitlines() if line.strip()]
    return {row["id"]: row["key"] for row in rows if "id" in row}


def test_selection_ids_taken_on_trunk_name_the_same_word():
    """An id that the trunk holds opens the same word in this tree (REQ-5 after the merge)."""
    trunk = subprocess.run(
        ["git", "show", f"{TRUNK}:{SELECTION}"], cwd=ROOT, capture_output=True, text=True, check=True,
    ).stdout
    ours, theirs = _keys((ROOT / SELECTION).read_text(encoding="utf-8")), _keys(trunk)
    clashes = sorted(entry_id for entry_id in ours.keys() & theirs.keys() if ours[entry_id] != theirs[entry_id])
    assert not clashes, f"{len(clashes)} ids name two words, from {clashes[0]} to {clashes[-1]}"
