"""The pages that the texts of the hair words rest on, in the committed inputs."""
# concern: a text rests on a site that the project may not read automatically

import sys
from pathlib import Path
from urllib.parse import urlsplit

sys.path.insert(0, str(Path(__file__).resolve().parents[5] / "tests"))

from test_inputs import BARRED_SITES, described_hair_words, stored  # noqa: E402


def test_hairtexts_barredsite_uncited():
    """No text of a hair word cites a site that forbids automated reading."""
    hair = {entry_id: key for key, entry_id in described_hair_words().items()}
    cited = {
        (hair[row["id"]], urlsplit(page["url"]).hostname or "")
        for row in stored("records/research") if row["id"] in hair for page in row["references"]
    }

    assert cited
    assert {(key, host) for key, host in cited for site in BARRED_SITES if f".{host}".endswith(f".{site}")} == set()
