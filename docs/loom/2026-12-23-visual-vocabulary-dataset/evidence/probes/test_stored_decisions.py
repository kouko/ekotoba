# concern: silent-data-loss - a stored decision is lost or relabelled while the command reports success
"""Maintenance commands must keep every stored decision, on the fixtures of tests/test_maintain.py."""

import json
import os
import sys
import threading
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[5] / "tests"))

from test_maintain import (  # noqa: E402, F401 (cache, inputs, out and run are fixtures)
    ANIMAL_EARS_TEXT_HASH, WATERCOLOUR_ZH_HASH, add_rows, cache, dropped_claim, edit_rows, inputs, out, rows_in, run,
    write,
)

ZH_NAME = {"field": "names", "language": "zh"}


def test_correctfile_itemstored_keepsitem(run, inputs, tmp_path):  # noqa: F811
    """A file that empties a list and adds an item that is already stored keeps that item."""
    slot = {"id": "ek-000001", "field": "synonyms", "language": "zh"}
    assert run("correct", "ek-000001", "synonyms", "--language", "zh", "--add", "貓娘耳", "--by", "user")[0] == 0
    batch = tmp_path / "batch.jsonl"
    write(batch, {**slot, "value": None}, {**slot, "add": "貓娘耳"})

    assert run("correct", "--file", str(batch), "--by", "user")[0] == 0

    assert "貓娘耳" in [row.get("add") for row in rows_in(inputs / "corrections.jsonl")]


def test_correct_twoatonce_losesnothing(run, inputs, tmp_path):  # noqa: F811
    """The second command runs while the first reads a named pipe; it may store, wait or be refused."""
    codes, pipe = [], tmp_path / "pipe"
    os.mkfifo(pipe)
    commands = (["--file", str(pipe)], ["ek-000001", "names", "--language", "zh", "--set", "獸耳"])
    first, second = (
        threading.Thread(target=lambda argv: codes.append(run("correct", *argv, "--by", "user")[0]), args=[argv])
        for argv in commands
    )
    first.start()
    with open(pipe, "w", encoding="utf-8") as file:  # opens once the first command has begun to read
        second.start()
        second.join(timeout=5)
        file.write(json.dumps({"id": "ek-000002", **ZH_NAME, "value": "透明水彩"}))
    first.join()
    second.join()

    assert len(rows_in(inputs / "corrections.jsonl")) == codes.count(0) > 0


def test_drop_reasonminor_keepsreason(run, inputs, tmp_path):  # noqa: F811
    """A text stored as "minor" does not silently become "wrong"."""
    batch = tmp_path / "batch.jsonl"
    minor = dropped_claim("cat ears", "synonyms", "wangjue520", ANIMAL_EARS_TEXT_HASH, reason="minor")
    write(batch, minor)
    assert run("drop", "--file", str(batch))[0] == 0
    write(batch, {**minor, "reason": "wrong"})

    run("drop", "--file", str(batch))

    assert rows_in(inputs / "dropped-claims.jsonl") == [minor]


def test_correct_corefullycorrected_keepsconfirmation(run, inputs):  # noqa: F811
    """A core entry the user corrected in every field is still core when another entry has left it."""
    edit_rows(inputs / "decisions.jsonl", "key", "glassy", category="style", subcategory="style/medium")
    glassy = {"id": "ek-000005", "language": None, "by": "user"}
    add_rows(
        inputs / "corrections.jsonl", {**glassy, **ZH_NAME, "value": "玻璃質"},
        {**glassy, "field": "category", "value": "style"}, {**glassy, "field": "subcategory", "value": "style/medium"},
    )
    confirmed = {**ZH_NAME, "hash": WATERCOLOUR_ZH_HASH, "confirmed_by": "ai"}
    in_core, outside = {"id": "ek-000005", **confirmed}, {"id": "ek-000001", **confirmed}
    write(inputs / "confirmations.jsonl", in_core, outside)

    assert run("correct", "ek-000003", "names", "--language", "zh", "--set", "瞇眼笑", "--by", "user")[0] == 0

    assert rows_in(inputs / "confirmations.jsonl") == [in_core]
