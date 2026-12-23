"""Loading a dataset folder. The fixture's descriptions, counts and revisions are invented."""

import hashlib
import json
import shutil
import socket
from pathlib import Path

import pytest

from ekotoba.dataset import DatasetError, load, normalise

FIXTURE = Path(__file__).parent / "fixtures" / "dataset"
FACE = "visual-basics/face.jsonl"
STYLE = "visual-basics/style.jsonl"
WIKIPEDIA = "descriptions/wikipedia.jsonl"


@pytest.fixture
def dataset(tmp_path):
    return Path(shutil.copytree(FIXTURE, tmp_path / "dataset"))


def replace_once(root, file, old, new, update_checksum=True):
    path = root / file
    text = path.read_text(encoding="utf-8")
    assert text.count(old) == 1
    path.write_text(text.replace(old, new), encoding="utf-8")
    if update_checksum:
        manifest = json.loads((root / "manifest.json").read_text(encoding="utf-8"))
        manifest["files"][file] = hashlib.sha256(path.read_bytes()).hexdigest()
        (root / "manifest.json").write_text(json.dumps(manifest), encoding="utf-8")


def test_load_entry_without_tag():
    entry = load(FIXTURE).entries["ek-000006"]

    assert entry["names"]["zh"]["value"] == "濕畫法"
    assert entry["anime_tag"] is None
    assert entry["usage_count"] is None


def test_reject_entry_without_any_name(dataset):
    value = '{"value": "%s", "source": "wikidata", "origin": "source", "confirmed_by": null}'
    names = '"names": {"zh": %s, "ja": null, "en": %s}' % (value % "濕畫法", value % "wet-on-wet")
    replace_once(dataset, STYLE, names, '"names": {"zh": null, "ja": null, "en": null}')

    with pytest.raises(DatasetError) as caught:
        load(dataset)

    assert caught.value.file == STYLE
    assert "ek-000006" in str(caught.value)


def test_load_with_network_blocked(monkeypatch):
    def blocked(*args, **kwargs):
        raise AssertionError("network used")

    for name in ("socket", "create_connection", "getaddrinfo"):
        monkeypatch.setattr(socket, name, blocked)

    data = load(FIXTURE)

    assert list(data.entries) == [f"ek-00000{n}" for n in range(1, 7)]
    assert data.entries["ek-000001"]["names"]["ja"]["value"] == "ジト目"
    assert data.entries["ek-000001"]["names"]["zh"]["original"] == "鄙视眼"
    assert data.entries["ek-000003"]["descriptions"]["en"] == {
        "value": "Painting with pigments suspended in water.",
        "source": "wikipedia",
        "origin": "source",
        "confirmed_by": None,
        "article_url": "https://en.wikipedia.org/wiki/Watercolor_painting",
        "revision": 1000000001,
    }
    assert data.domain_entries == {
        "visual-basics": {f"ek-00000{n}" for n in range(1, 7)},
        "storyboard": {"ek-000004"},
    }
    assert data.sources["wikipedia"]["licence"] == "CC BY-SA 4.0"
    assert data.excluded == {"inseki": "成人內容"}
    assert data.held == {"wet clothes"}
    assert data.retired == {"ek-000007"}


@pytest.mark.parametrize("file", ["manifest.json", FACE])
def test_missing_file_is_named(dataset, file):
    (dataset / file).unlink()

    with pytest.raises(DatasetError) as caught:
        load(dataset)

    assert caught.value.file == file


def test_checksum_mismatch_is_named(dataset):
    replace_once(dataset, FACE, "20000", "20001", update_checksum=False)

    with pytest.raises(DatasetError) as caught:
        load(dataset)

    assert caught.value.file == FACE


@pytest.mark.parametrize(
    ("file", "old", "new"),
    [
        pytest.param(FACE, '{"id": "ek-000002"', '{"id" "ek-000002"', id="unreadable-json"),
        pytest.param("catalogue.json", FACE, "visual-basics/gone.jsonl", id="file-not-in-manifest"),
        pytest.param(FACE, '"id": "ek-000002"', '"id": "ek-000001"', id="duplicate-id"),
        pytest.param(FACE, '"id": "ek-000002", ', "", id="missing-field"),
        pytest.param(FACE, '"ジト目"', '" "', id="blank-value"),
        pytest.param(FACE, "20000", '"20000"', id="count-not-a-number"),
        pytest.param(FACE, '"scornful_eyes", "source": "tagcomplete"', '"scornful_eyes", "source": "nowhere"', id="unknown-source"),
        pytest.param(FACE, '20000, "source": "tagcomplete", "origin": "source"',
                     '20000, "source": "tagcomplete", "origin": "guess"', id="unknown-origin"),
        pytest.param(FACE, '"search_forms": ["微笑"]', '"search_forms": "微笑"', id="list-expected"),
        pytest.param(FACE, '"face/look"', '"face/unknown"', id="unknown-subcategory"),
        pytest.param(FACE, '"ek-000002", "domain": "visual-basics", "category": {"value": "face"',
                     '"ek-000002", "domain": "visual-basics", "category": {"value": "style"', id="wrong-category-file"),
        pytest.param(FACE, '"ek-000002", "domain": "visual-basics"', '"ek-000002", "domain": "storyboard"', id="wrong-domain"),
        pytest.param(FACE, '"face/look", "source": "ekotoba", "origin": "ai", "confirmed_by": null}, "secondary_categories": []',
                     '"face/look", "source": "ekotoba", "origin": "ai", "confirmed_by": null}, "secondary_categories": '
                     '[{"value": "face/unknown", "source": "ekotoba", "origin": "ai", "confirmed_by": null}]',
                     id="unknown-secondary-category"),
        pytest.param("sources.json", '"licence": "CC0-1.0",', "", id="source-without-licence"),
        pytest.param("sources.json", '"name": "wikidata"', '"name": ""', id="source-without-name"),
        pytest.param("sources.json", '"version": "1"', '"version": null', id="source-without-version-or-date"),
        pytest.param("storyboard/references.jsonl", "ek-000004", "ek-000099", id="reference-to-unknown-entry"),
        pytest.param("storyboard/references.jsonl", "visual-basics", "storyboard", id="reference-with-wrong-home"),
        pytest.param(WIKIPEDIA, "ek-000003", "ek-000099", id="description-of-unknown-entry"),
        pytest.param(WIKIPEDIA, '"confirmed_by": null', '"confirmed_by": "nobody"', id="description-confirmed-by-unknown"),
        pytest.param(WIKIPEDIA, '"ek-000003", "language": "en"', '"ek-000001", "language": "zh"', id="second-description"),
    ],
)
def test_damaged_file_is_named(dataset, file, old, new):
    replace_once(dataset, file, old, new)

    with pytest.raises(DatasetError) as caught:
        load(dataset)

    assert caught.value.file == file


def test_unsupported_schema_version_is_refused(dataset):
    replace_once(dataset, "manifest.json", '"schema_version": 1', '"schema_version": 2', update_checksum=False)

    with pytest.raises(DatasetError) as caught:
        load(dataset)

    assert caught.value.file == "manifest.json"


def test_local_wiki_fills_only_empty_english_descriptions(tmp_path):
    wiki = tmp_path / "wiki.jsonl"
    assert load(FIXTURE, wiki).entries["ek-000001"]["descriptions"]["en"] is None

    text = {"value": "Invented local text.", "source": "danbooru-wiki", "origin": "source", "confirmed_by": None}
    tags = ("jitome", "watercolor_(medium)", "not_collected")
    wiki.write_text("".join(json.dumps({"tag": tag, **text}) + "\n" for tag in tags), encoding="utf-8")
    entries = load(FIXTURE, wiki).entries
    assert entries["ek-000001"]["descriptions"]["en"] == {**text, "local_only": True}
    assert entries["ek-000003"]["descriptions"]["en"]["source"] == "wikipedia"

    for damaged in ("not json\n", json.dumps({"tag": "jitome", **text, "source": "nowhere"}) + "\n"):
        wiki.write_text(damaged, encoding="utf-8")
        with pytest.raises(DatasetError) as caught:
            load(FIXTURE, wiki)
        assert caught.value.file == str(wiki)


def test_normalise_treats_spellings_alike():
    assert normalise("  Watercolor_ \u3000(Ｍｅｄｉｕｍ) ") == "watercolor (medium)"
    assert normalise("ｼﾞﾄ目") == "ジト目"
