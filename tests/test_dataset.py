"""Loading a dataset folder. The fixture's descriptions, counts and revisions are invented."""

import hashlib
import json
import shutil
import socket
from pathlib import Path

import pytest

from ekotoba.dataset import DatasetError, load, normalise

FIXTURE = Path(__file__).parent / "fixtures" / "dataset"
FACE = "visual-basics-face.jsonl"
STYLE = "visual-basics-style.jsonl"
WIKIPEDIA = "descriptions-wikipedia.jsonl"
STYLES = "records-styles.jsonl"
TERMS = "records-terms.jsonl"
CREATORS = "records-creators.jsonl"

LINK = {"value": "sculptor", "source": "ekotoba", "origin": "ai", "verified_by": None, "references": [],
        "origin_language_note": None}


@pytest.fixture
def dataset(tmp_path):
    return Path(shutil.copytree(FIXTURE, tmp_path / "plugin" / "skills" / "visual-lexicon" / "data"))


def update_checksum(root, file):
    manifest = json.loads((root / "manifest.json").read_text(encoding="utf-8"))
    manifest["files"][file] = hashlib.sha256((root / file).read_bytes()).hexdigest()
    (root / "manifest.json").write_text(json.dumps(manifest), encoding="utf-8")


def replace_once(root, file, old, new):
    path = root / file
    text = path.read_text(encoding="utf-8")
    assert text.count(old) == 1
    path.write_text(text.replace(old, new), encoding="utf-8")
    if file != "manifest.json":
        update_checksum(root, file)


def edit_record(root, file, entry_id, path, content):
    """Set the field at `path`, a list of keys, in the record of `entry_id`."""
    rows = [json.loads(line) for line in (root / file).read_text(encoding="utf-8").splitlines()]
    target = next(row for row in rows if row["id"] == entry_id)
    for key in path[:-1]:
        target = target[key]
    assert target[path[-1]] != content
    target[path[-1]] = content
    (root / file).write_text("".join(json.dumps(row, ensure_ascii=False) + "\n" for row in rows), encoding="utf-8")
    update_checksum(root, file)


def test_load_entry_without_tag():
    entry = load(FIXTURE).entries["ek-000006"]

    assert entry["names"]["zh"]["value"] == "濕畫法"
    assert entry["danbooru_tag"] is None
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

    assert sorted(data.entries) == [*(f"ek-00000{n}" for n in range(1, 7)), *(f"ek-00010{n}" for n in range(1, 6))]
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
        "visual-basics": {*(f"ek-00000{n}" for n in range(1, 7)), *(f"ek-00010{n}" for n in range(1, 5))},
        "storyboard": {"ek-000004"},
        "visual-creators": {"ek-000105"},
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
    (dataset / FACE).write_bytes((dataset / FACE).read_bytes().replace(b"20000", b"20001"))

    with pytest.raises(DatasetError) as caught:
        load(dataset)

    assert caught.value.file == FACE


@pytest.mark.parametrize(
    ("file", "old", "new"),
    [
        pytest.param("manifest.json", '"schema_version": 3', '"schema_version": 4', id="unsupported-schema-version"),
        pytest.param("manifest.json", '"schema_version": 3', '"schema_version": 2', id="version-with-the-old-names"),
        pytest.param(FACE, '{"id": "ek-000002"', '{"id" "ek-000002"', id="unreadable-json"),
        pytest.param("catalogue.json", FACE, "visual-basics-gone.jsonl", id="file-not-in-manifest"),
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
        pytest.param("storyboard-references.jsonl", "ek-000004", "ek-000099", id="reference-to-unknown-entry"),
        pytest.param("storyboard-references.jsonl", "visual-basics", "storyboard", id="reference-with-wrong-home"),
        pytest.param("catalogue.json", '"group": "concept"', '"group": "theme"', id="unknown-group"),
        pytest.param("catalogue.json", '"group": "concept"', '"holds": "themes"', id="subcategory-without-group"),
        pytest.param("catalogue.json", '"terms": "records-terms.jsonl",', "", id="record-kind-missing"),
        pytest.param(TERMS, '"ja": {"value": "頭頂と', '"jp": {"value": "頭頂と', id="traits-without-japanese-field"),
        pytest.param(TERMS, '"original_name": null, ', "", id="record-without-original-name-field"),
        pytest.param(CREATORS, ', "source_quotes": []', "", id="record-without-source-quotes-field"),
        pytest.param(TERMS, "ek-000104", "ek-000099", id="record-of-unknown-entry"),
        pytest.param(TERMS, "ek-000104", "ek-000101", id="second-record"),
        pytest.param(TERMS, "ek-000104", "ek-000105", id="term-record-of-creator"),
        pytest.param(CREATORS, "ek-000105", "ek-000006", id="creator-record-of-word"),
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


def test_load_records():
    data = load(FIXTURE)
    camera = data.records["ek-000101"]

    assert set(data.records) == {f"ek-00010{n}" for n in range(1, 6)}
    assert data.families["photography"] == {"zh": "攝影", "en": "Photography"}
    assert list(data.families) == ["photography", "film-tv", "animation", "drawing-painting", "print-graphic", "3d-games"]
    assert camera["families"]["value"] == ["photography", "film-tv"]
    assert camera["conditions"]["en"]["value"] == ["frontal on-camera flash"]
    assert camera["visual_traits"]["ja"]["value"] == "手前が明るく飛び、背景は暗く沈む。色は暖かい。"
    assert camera["visual_traits"]["en"]["verified_by"] == "ai"
    assert camera["visual_traits"]["en"]["references"][0] == {
        "title": "Invented page on disposable-camera (ja)",
        "url": "https://example.org/ja/disposable-camera",
        "language": "ja",
        "retrieved": "2026-12-24",
    }


def test_load_historical_background_and_original_name():
    records = load(FIXTURE).records
    camera, cel = records["ek-000101"], records["ek-000103"]

    assert camera["historical_background"]["zh"]["value"] == "閃光燈緊貼鏡頭且只照亮近處，所以前景過亮。"
    assert (camera["original_name"]["value"], camera["original_name"]["language"]) == ("가상 필름 카메라", "ko")
    assert (cel["historical_background"], cel["original_name"]) == ({"zh": None, "ja": None, "en": None}, None)


def test_quote_for_a_page_cited_in_one_language_only(dataset):
    edit_record(dataset, STYLES, "ek-000101", ["visual_traits", "zh", "references"], [])
    edit_record(dataset, STYLES, "ek-000101", ["visual_traits", "zh", "verified_by"], None)
    edit_record(dataset, STYLES, "ek-000101", ["visual_traits", "ja"], None)
    edit_record(dataset, STYLES, "ek-000101", ["source_quotes", 0, "quote"], "あ" * 300)

    assert load(dataset).records["ek-000101"]["source_quotes"][0]["quote"] == "あ" * 300


def test_conditions_not_assessed_differ_from_none():
    records = load(FIXTURE).records

    assert records["ek-000102"]["conditions"] is None
    assert records["ek-000103"]["conditions"]["zh"]["value"] == []


@pytest.mark.parametrize(
    ("file", "entry_id", "path", "content"),
    [
        pytest.param(STYLES, "ek-000101", ["common"], None, id="common-not-a-boolean"),
        pytest.param(STYLES, "ek-000101", ["families", "value"], ["sculpture"], id="unknown-family"),
        pytest.param(STYLES, "ek-000102", ["families", "value"], [], id="no-family"),
        pytest.param(STYLES, "ek-000102", ["visual_traits", "en"], None, id="no-trait-text"),
        pytest.param(STYLES, "ek-000101", ["historical_background", "ja"], None, id="background-missing-in-one-language"),
        pytest.param(STYLES, "ek-000101", ["historical_background", "en", "value"], " ", id="blank-background"),
        pytest.param(STYLES, "ek-000101", ["original_name", "language"], "zh-TW", id="original-name-in-chinese"),
        pytest.param(STYLES, "ek-000101", ["original_name", "references"], [], id="ai-original-name-without-reference"),
        pytest.param(STYLES, "ek-000101", ["conditions", "en", "value"], [" "], id="blank-condition"),
        pytest.param(STYLES, "ek-000101", ["conditions", "ja", "value"], [], id="conditions-empty-in-one-language"),
        pytest.param(STYLES, "ek-000101", ["conditions", "en", "references"], [], id="ai-conditions-without-reference"),
        pytest.param(STYLES, "ek-000103", ["creators", 0, "value"], "ek-000101", id="creator-is-no-creator-entry"),
        pytest.param(STYLES, "ek-000103", ["techniques", 0, "value"], "ek-000101", id="technique-is-a-style"),
        pytest.param(STYLES, "ek-000103", ["techniques", 0, "value"], "ek-000099", id="technique-is-no-entry"),
        pytest.param(STYLES, "ek-000101", ["techniques"], None, id="techniques-not-a-list"),
        pytest.param(TERMS, "ek-000104", ["visual_traits", "en", "references"], [], id="ai-text-without-reference"),
        pytest.param(TERMS, "ek-000104", ["visual_traits", "en", "references", 0, "url"], "", id="reference-without-url"),
        pytest.param(TERMS, "ek-000104", ["visual_traits", "en", "source"], "nowhere", id="record-with-unknown-source"),
        pytest.param(TERMS, "ek-000104", ["visual_traits", "en", "origin_language_note"], "", id="blank-note"),
        pytest.param(CREATORS, "ek-000105", ["visual_traits", "zh", "verified_by"], "nobody", id="unknown-verified-by"),
        pytest.param(CREATORS, "ek-000105", ["role"], [LINK], id="unknown-role-rejected"),
        pytest.param(CREATORS, "ek-000105", ["created"], [{**LINK, "value": "ek-000099"}], id="link-to-missing-entry-rejected"),
        pytest.param(CREATORS, "ek-000105", ["created"], [{**LINK, "value": "ek-000105"}], id="creation-is-a-creator"),
        pytest.param(CREATORS, "ek-000105", ["visual_traits"], {"zh": None, "ja": None, "en": None},
                     id="creator-without-traits-or-role"),
        # The Korean page is cited by the original name only.
        pytest.param(STYLES, "ek-000101", ["source_quotes", 0, "url"], "https://example.org/ko/disposable-camera",
                     id="quote-for-an-uncited-page"),
        pytest.param(STYLES, "ek-000101", ["source_quotes", 0, "field"], "families", id="quote-for-another-field"),
        pytest.param(STYLES, "ek-000101", ["source_quotes", 0, "quote"], "あ" * 301, id="quote-over-300-characters"),
        pytest.param(STYLES, "ek-000101", ["source_quotes", 0, "quote"], None, id="neither-quote-nor-reason"),
        pytest.param(STYLES, "ek-000101", ["source_quotes", 0, "reason"], "Gone.", id="both-quote-and-reason"),
        pytest.param(STYLES, "ek-000101", ["source_quotes", 1, "reason"], " ", id="blank-reason"),
        pytest.param(STYLES, "ek-000101", ["source_quotes", 1, "language"], "", id="quote-without-language"),
        # The record quotes this page.
        pytest.param(STYLES, "ek-000101", ["source_paraphrase"],
                     [{"field": "visual_traits", "url": "https://example.org/ja/disposable-camera", "language": "ja",
                       "text": "手前が明るい。"}], id="paraphrase-beside-a-quote"),
    ],
)
def test_damaged_record_is_named(dataset, file, entry_id, path, content):
    edit_record(dataset, file, entry_id, path, content)

    with pytest.raises(DatasetError) as caught:
        load(dataset)

    assert caught.value.file == file


@pytest.mark.parametrize(
    ("role", "created", "is_accepted"),
    [("architect", [], True), (None, [], False), (None, ["ek-000104"], True)],
)
def test_traits_may_be_absent_only_with_a_role_or_a_creation(dataset, role, created, is_accepted):
    if role:
        edit_record(dataset, CREATORS, "ek-000105", ["role"], [{**LINK, "value": role}])
    if created:
        edit_record(dataset, CREATORS, "ek-000105", ["created"], [{**LINK, "value": entry_id} for entry_id in created])
    edit_record(dataset, CREATORS, "ek-000105", ["visual_traits"], {"zh": None, "ja": None, "en": None})

    if is_accepted:
        assert load(dataset).records["ek-000105"]["visual_traits"]["en"] is None
    else:
        with pytest.raises(DatasetError, match="ek-000105 has no trait text"):
            load(dataset)


@pytest.mark.parametrize("successor", ["ek-000007", "ek-000099"], ids=["retired", "missing"])
def test_merged_into_an_entry_that_is_not_held_is_named(dataset, successor):
    replace_once(dataset, "retired.jsonl", '"merged_into": null', f'"merged_into": "{successor}"')

    with pytest.raises(DatasetError) as caught:
        load(dataset)

    assert caught.value.file == "retired.jsonl"


def test_technique_by_secondary_place_but_never_the_style_itself(dataset):
    place = {"value": "style/medium", "source": "ekotoba", "origin": "ai", "confirmed_by": None}
    edit_record(dataset, STYLE, "ek-000103", ["secondary_categories"], [place])
    link = {"value": "ek-000103", "source": "ekotoba", "origin": "ai", "verified_by": None,
            "references": [], "origin_language_note": None}
    edit_record(dataset, STYLES, "ek-000102", ["techniques"], [link])
    assert load(dataset).records["ek-000102"]["techniques"] == [link]

    edit_record(dataset, STYLES, "ek-000103", ["techniques"], [link])
    with pytest.raises(DatasetError) as caught:
        load(dataset)
    assert caught.value.file == STYLES


@pytest.mark.parametrize("field", ["techniques", "source_paraphrase"])
def test_style_record_without_a_field_is_named(dataset, field):
    path = dataset / STYLES
    rows = [json.loads(line) for line in path.read_text(encoding="utf-8").splitlines()]
    for row in rows:
        del row[field]
    path.write_text("".join(json.dumps(row) + "\n" for row in rows), encoding="utf-8")
    update_checksum(dataset, STYLES)
    with pytest.raises(DatasetError) as caught:
        load(dataset)
    assert caught.value.file == STYLES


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
