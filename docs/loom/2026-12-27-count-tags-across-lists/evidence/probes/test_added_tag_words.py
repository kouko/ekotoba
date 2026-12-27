"""What the tags that newer lists count bring into the dataset, as it ships."""
# concern: one thing gets two entries, or a text stands in the wrong language

import json

from ekotoba.cli import DATA, main
from ekotoba.dataset import load


def test_check_renamedtag_findsolderentry(capsys):
    """amenorira and wangjue520 name `baseball` as the older tag of `baseball_(sport)`."""
    found = []
    for query in ("baseball", "baseball (sport)"):
        main(["check", query, "--json"])
        [result] = json.loads(capsys.readouterr().out)["results"]
        found.append(result["entry_id"])

    assert found == ["ek-003759", "ek-003759"]


def test_japanesename_fromtaglist_isnotchinese():
    """A character that the Japanese character set CP932 lacks marks a Simplified Chinese name."""
    names = [
        (entry["id"], name["value"]) for entry in load(DATA).entries.values()
        for name in [entry["names"]["ja"], *entry["synonyms"]["ja"]] if name and name["source"] == "tagdb-updater"
    ]

    assert names
    assert [entry_id for entry_id, name in names if len(name.encode("cp932", "ignore").decode("cp932")) < len(name)] == []
