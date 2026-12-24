"""Pages barred from quotation or from use as a source, in the build. All texts and pages are invented."""
# concern: a page that bans quoting, or a site no text may rest on, reaches the dataset as evidence

import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[5] / "tests"))

from pipeline.build import BuildError, build  # noqa: E402
from test_records import (  # noqa: E402, F401 (inputs, out and stored are fixtures)
    CAMERA, RECORD_CLAIMS, TERM, add_checked, add_rows, banned_page, camera_rows, inputs, out, page, research,
    source_quote, stored,
)


def test_quote_bannedpage_rejected(stored, out):  # noqa: F811
    """A page whose reuse is banned for one field must not be quoted for another field."""
    add_checked(stored, *camera_rows())
    add_rows(stored, "records/source-quotes.jsonl", banned_page(CAMERA), source_quote(CAMERA, field="conditions"))

    with pytest.raises(BuildError, match="source-quotes.jsonl"):
        build(stored, RECORD_CLAIMS, out)


def test_reference_forbiddenhost_rejected(stored, out):  # noqa: F811
    """A page of a site that no text may rest on must not count as an independent source."""
    pixiv = {**page("ja"), "url": "https://dic.pixiv.net/a/x"}
    add_checked(stored, research(TERM, "visual_traits", "en", "Bright hair.", references=[pixiv, page("en")]))

    with pytest.raises(BuildError, match="dic.pixiv.net"):
        build(stored, RECORD_CLAIMS, out)
