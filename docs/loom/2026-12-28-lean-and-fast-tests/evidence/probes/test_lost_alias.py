"""What the comparison with the snapshot of every entry has to notice."""
# concern: silent-data-loss - an entry loses a tag alias, so `check` no longer confirms it, and no kept test fails

import json
import sys
from dataclasses import replace
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parents[5] / "tests"))

import test_real_dataset as real  # noqa: E402 (only after the path above)


def test_snapshot_lostaliasspelledbysynonym_isnamed():
    """`braid` has "plait" as a tag alias and as an English synonym; only the alias lets `check plait` confirm it."""
    dataset = real.load(real.DATA)
    braid = dataset.entries["ek-000062"]
    aliases = [alias for alias in braid["tag_aliases"] if alias["value"] != "plait"]
    planted = replace(dataset, entries={**dataset.entries, braid["id"]: {**braid, "tag_aliases": aliases}})

    assert len(aliases) == len(braid["tag_aliases"]) - 1
    assert real.changed(json.loads(real.SNAPSHOT.read_text(encoding="utf-8")), planted) == [braid["id"]]
