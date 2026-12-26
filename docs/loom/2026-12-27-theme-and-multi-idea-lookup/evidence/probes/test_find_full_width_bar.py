"""An idea typed with a Chinese or Japanese input method, asked of the dataset as it ships (Acceptance 6 and 7)."""
# concern: a word that the dataset holds is reported as absent

import json

from ekotoba.cli import main


def test_find_full_width_bar_separates_phrasings(capsys):
    """The full-width bar separates the phrasings of an idea just as | does."""
    found = []
    for query in ("椅子|chair", "椅子｜chair"):
        main(["find", query, "--json"])
        [result] = json.loads(capsys.readouterr().out)["results"]
        found.append([(word["id"], word["matched_query"]) for word in result["candidates"]])

    assert found[0] and found[1] == found[0]
