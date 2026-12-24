"""Reading comfyui-stylebook without running it. The fixture copies its layout; the content is invented."""

import json
from collections import Counter
from pathlib import Path

import pytest

from pipeline.stylebook import StylebookError, extract, main
from test_sources import rows_in

STYLES = '''"""Painting styles."""

PAINTING_STYLES: dict[str, dict] = {
    # --- invented ---
    "ren_sample": {
        "id": "ren_sample", "label": "Ren Sample Style", "category": "painting", "aliases": ["fog look"],
        "tags": "soft grey shapes, "
                "no outlines", "prose": "Painted in fog.", "negative": "sharp lines", "blocks": [],
    },
}

EXPORT_STYLES = PAINTING_STYLES
'''
ARTISTS = '''"""Artist records."""
from __future__ import annotations

ARTISTS: dict[str, dict] = {
    "ren_sample": {"label": "Ren Sample", "category": "film", "aliases": [], "descriptor": "long static shots"},
    "aki_sample": {"label": "Aki Sämple", "category": "comics", "aliases": ["ink"], "descriptor": ""},
}

from .user_data import apply_user_artists  # noqa: E402

apply_user_artists(ARTISTS)
'''


@pytest.fixture
def checkout(tmp_path):
    root = tmp_path / "checkout"
    (root / "data" / "styles").mkdir(parents=True)
    (root / "data" / "styles" / "__init__.py").write_text("from .painting import EXPORT_STYLES\n", encoding="utf-8")
    (root / "data" / "styles" / "painting.py").write_text(STYLES, encoding="utf-8")
    (root / "data" / "artists.py").write_text(ARTISTS, encoding="utf-8")
    return root


def test_every_style_and_author_is_extracted(checkout):
    assert extract(checkout) == [
        {
            "key": "author:aki_sample", "kind": "author", "name": "Aki Sämple", "aliases": ["ink"],
            "category": "comics", "traits": None,
        },
        {
            "key": "author:ren_sample", "kind": "author", "name": "Ren Sample", "aliases": [],
            "category": "film", "traits": "long static shots",
        },
        {
            "key": "style:ren_sample", "kind": "style", "name": "Ren Sample Style", "aliases": ["fog look"],
            "category": "painting", "traits": "soft grey shapes, no outlines",
        },
    ]


@pytest.mark.parametrize("file", ["data/styles/painting.py", "data/artists.py"])
@pytest.mark.parametrize(
    "old, new",
    [
        ('"category": "', '"category": open({marker!r}, "w").name + "'),
        ('"ren_sample": {', '**dict(x=open({marker!r}, "w")), "ren_sample": {'),
        ('"ren_sample": {', '"ren_sample": {}, "ren_sample": {'),
        ("dict] = {", "dict] = {{{{"),
    ],
    ids=["call", "spread", "repeated-key", "broken"],
)
def test_executable_or_ambiguous_content_is_refused_and_never_runs(checkout, tmp_path, file, old, new):
    marker = tmp_path / "ran"
    path = checkout / file
    before = path.read_text(encoding="utf-8")
    assert old in before
    path.write_text(before.replace(old, new.replace("{marker!r}", repr(str(marker))), 1), encoding="utf-8")

    with pytest.raises(StylebookError, match=file):
        extract(checkout)
    assert not marker.exists()


def test_statement_that_could_change_the_styles_is_refused(checkout):
    path = checkout / "data" / "styles" / "painting.py"
    path.write_text(STYLES + "PAINTING_STYLES.update(more)\n", encoding="utf-8")

    with pytest.raises(StylebookError, match="painting.py"):
        extract(checkout)


def test_author_without_traits_is_named(checkout, tmp_path, capsys):
    out = tmp_path / "stylebook.jsonl"

    main([str(checkout), str(out)])

    assert rows_in(out) == extract(checkout)
    assert capsys.readouterr().out.splitlines() == ["1 styles, 2 authors", "without a trait text: Aki Sämple (author)"]


def test_stored_extract_holds_the_whole_pinned_version():
    rows = rows_in(Path(__file__).parents[1] / "inputs" / "stylebook.jsonl")

    # The counts were taken from the files of commit d7dad2ca with a separate script.
    assert Counter(row["kind"] for row in rows) == {"style": 814, "author": 1212}
    assert len({row["key"] for row in rows}) == len(rows)
    # The texts of two authors sexualise minors, so nothing but their names is kept.
    emptied = [row for row in rows if row["traits"] is None]
    assert [(row["key"], row["aliases"]) for row in emptied] == [("author:jock_sturges", []), ("author:larry_clark", [])]
    assert all(row["name"].strip() and (row in emptied or row["traits"].strip()) for row in rows)
    assert not any("negative" in json.dumps(list(row)) for row in rows)
