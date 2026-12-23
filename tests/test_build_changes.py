"""Removing a source and adding a second domain, on the fixture of test_build. The "photo" domain is invented."""

import json

import pytest

from ekotoba.cli import main
from ekotoba.dataset import load
from pipeline.build import BuildError, build
from test_build import CLAIMS, INPUTS, claim, contents, inputs, out, value  # noqa: F401 (inputs and out are fixtures)
from test_build_decisions import JITOME_ZH_HASH, add_rows, confirmation, correction, manual

PHOTO = {
    "id": "photo",
    "name": {"zh": "攝影", "en": "Photography"},
    "categories": [
        {
            "id": "lens",
            "name": {"zh": "鏡頭", "en": "Lens"},
            "holds": "lens effects",
            "subcategories": [{"id": "lens/flare", "name": {"zh": "耀光", "en": "Flare"}}],
        }
    ],
}
PHOTO_CLAIMS = [
    claim("lens glare", "names", "glare", "tagcomplete", "en"),
    claim("lens glare", "names", "鄙視眼", "wangjue520", "zh"),
    claim("lens glare", "anime_tag", "lens_glare", "tagcomplete"),
    claim("lens glare", "usage_count", 900000, "tagcomplete"),
]


def edit_json(path, change):
    content = json.loads(path.read_text(encoding="utf-8"))
    change(content)
    path.write_text(json.dumps(content, ensure_ascii=False), encoding="utf-8")


def edit_rows(path, key, **changes):
    rows = [json.loads(line) for line in path.read_text(encoding="utf-8").splitlines()]
    assert [row["key"] for row in rows].count(key) == 1
    path.write_text("", encoding="utf-8")
    add_rows(path.parent, path.name, *({**row, **changes} if row["key"] == key else row for row in rows))


def add_photo_domain(inputs):
    edit_json(inputs / "categories.json", lambda content: content["domains"].append(PHOTO))
    add_rows(inputs, "selection.jsonl", {"id": "ek-000101", "key": "lens glare", "status": "selected", "core": False})
    add_rows(inputs, "decisions.jsonl", {
        "key": "lens glare", "domain": "photo", "category": "lens", "subcategory": "lens/flare",
        "source": "ekotoba", "origin": "ai",
    })


def remove_sources(inputs, *names):
    def change(register):
        for name in names:
            del register["sources"][name]
        register["priority"] = {
            slot: [source for source in ranked if source not in names] for slot, ranked in register["priority"].items()
        }
        register["removed"] = list(names)

    edit_json(inputs / "sources.json", change)


def search(capsys, root, word, *options):
    main(["search", word, "--all", "--json", *options], root=root, local_wiki=None)
    return json.loads(capsys.readouterr().out)


def ids(report):
    return [result["id"] for result in report["results"]]


def test_old_domain_results_unchanged(inputs, out, capsys):
    words = ("e", "眼", "glare", "lens")
    build(inputs, CLAIMS, out)
    before = [search(capsys, out, word, "--domain", "visual-basics") for word in words]
    assert [ids(report) for report in before] == [
        ["ek-000001", "ek-000002", "ek-000007"], ["ek-000001"], ["ek-000007"], [],
    ]

    add_photo_domain(inputs)
    add_rows(inputs, "references.jsonl", {"domain": "photo", "id": "ek-000001"})
    build(inputs, CLAIMS + PHOTO_CLAIMS, out)

    assert [search(capsys, out, word, "--domain", "visual-basics") for word in words] == before
    assert ids(search(capsys, out, "glare")) == ["ek-000101", "ek-000007"]
    assert ids(search(capsys, out, "鄙視眼", "--domain", "photo")) == ["ek-000101", "ek-000001"]


def test_tag_form_still_finds_a_name_shown_as_words(out, capsys):
    tag = "hard_glare_(style)"
    claims = [claim("glare", "anime_tag", tag, "tagcomplete"), claim("glare", "names", tag, "tagcomplete", "en")]
    build(INPUTS, [row for row in CLAIMS if row["key"] != "glare"] + claims, out)

    assert load(out).entries["ek-000007"]["anime_tag"]["value"] == tag
    assert ids(search(capsys, out, tag)) == ids(search(capsys, out, "hard glare")) == ["ek-000007"]


def test_referenced_home_domain_removal_fails(inputs, out):
    add_photo_domain(inputs)
    add_rows(inputs, "references.jsonl", {"domain": "photo", "id": "ek-000001"}, {"domain": "photo", "id": "ek-000007"})
    build(inputs, CLAIMS + PHOTO_CLAIMS, out)
    before = contents(out)
    edit_json(inputs / "categories.json", lambda content: content["domains"].pop(0))

    with pytest.raises(BuildError, match="photo.*ek-000001.*photo.*ek-000007"):
        build(inputs, CLAIMS + PHOTO_CLAIMS, out)

    assert contents(out) == before


@pytest.mark.parametrize(
    "row",
    [
        {"domain": "photo", "id": "ek-000005"},
        {"domain": "photo", "id": "ek-000101"},
        {"domain": "nowhere", "id": "ek-000001"},
    ],
    ids=["no-such-entry", "own-entry", "no-such-domain"],
)
def test_invalid_reference_is_named(inputs, out, row):
    add_photo_domain(inputs)
    add_rows(inputs, "references.jsonl", row)

    with pytest.raises(BuildError, match=f"{row['domain']}.*{row['id']}"):
        build(inputs, CLAIMS + PHOTO_CLAIMS, out)


def test_removed_source_has_no_values(inputs, out):
    build(inputs, CLAIMS, out)
    assert "半闭着眼" in (out / "descriptions" / "amenorira.jsonl").read_text(encoding="utf-8")
    remove_sources(inputs, "amenorira", "tagcomplete")

    result = build(inputs, CLAIMS, out)

    files = {path: content.decode("utf-8") for path, content in contents(out).items()}
    sources = json.loads(files.pop("sources.json"))
    assert set(sources) == {"wangjue520", "boorutan", "jp-assist", "wikidata", "wikipedia", "ekotoba"}
    text = "".join([*files, *files.values()])
    for gone in ("amenorira", "tagcomplete", "鄙夷的眼神", "半闭着眼", "半閉著眼", "jitome", "scornful", "20000", "glare"):
        assert gone not in text

    data = load(out)
    jitome = data.entries["ek-000001"]
    assert jitome["descriptions"]["zh"] == value("不屑的眼神。", "wangjue520")
    assert jitome["anime_tag"] is None and jitome["usage_count"] is None
    assert jitome["search_forms"] == ["鄙視眼", "鄙视眼", "三白眼"]
    # ek-000007 had its only name from tagcomplete.
    assert list(data.entries) == ["ek-000001", "ek-000002"]
    assert result.newly_retired == ["ek-000007"]
    assert data.retired == {"ek-000003", "ek-000005", "ek-000007"}


def test_shared_value_and_correction_remain(inputs, out):
    claims = [*CLAIMS, claim("jitome", "synonyms", "ジト目", "jp-assist", "ja")]
    add_rows(inputs, "corrections.jsonl", correction("names", "en", "ek-000007", value="glower"))
    add_rows(inputs, "confirmations.jsonl", confirmation("names", "zh", JITOME_ZH_HASH, "user"))
    build(inputs, claims, out)
    before = load(out).entries["ek-000001"]
    assert before["names"]["ja"] == value("ジト目", "boorutan")
    assert before["synonyms"]["ja"] == [value("半目", "jp-assist")]

    remove_sources(inputs, "boorutan", "tagcomplete")
    result = build(inputs, claims, out)

    entries = load(out).entries
    assert entries["ek-000001"]["names"]["ja"] == value("半目", "jp-assist")
    assert entries["ek-000001"]["synonyms"]["ja"] == [value("ジト目", "jp-assist")]
    assert entries["ek-000007"]["names"] == {"zh": None, "ja": None, "en": manual("glower")}
    assert result.newly_retired == []


def test_entry_without_category_waits_for_a_new_decision(inputs, out):
    # wet-on-wet is core only through its category, which goes; its AI confirmations stay stored.
    edit_rows(inputs / "selection.jsonl", "wet-on-wet", core=False)
    edit_rows(inputs / "decisions.jsonl", "wet-on-wet", derived_from=["wangjue520"])
    build(inputs, CLAIMS, out)
    before = contents(out)
    remove_sources(inputs, "wangjue520")

    result = build(inputs, CLAIMS, out)

    assert result.uncategorised == ["ek-000001", "ek-000002"]
    jitome = result.entries[0]
    assert (jitome["category"], jitome["subcategory"], jitome["secondary_categories"]) == (None, None, [])
    assert jitome["names"]["zh"] == value("鄙夷的眼神", "amenorira")
    assert contents(out) == before

    edit_rows(inputs / "decisions.jsonl", "wet-on-wet", derived_from=[])
    add_rows(
        inputs, "corrections.jsonl", correction("category", value="face"), correction("subcategory", value="face/look")
    )
    assert build(inputs, CLAIMS, out).uncategorised == []
    assert load(out).entries["ek-000001"]["category"] == manual("face")


def test_incomplete_removal_is_named(inputs, out):
    remove_sources(inputs, "tagcomplete")
    with pytest.raises(BuildError, match="glare"):
        build(inputs, [c for c in CLAIMS if c["source"] != "tagcomplete"], out)

    edit_json(inputs / "sources.json", lambda register: register["priority"]["names.en"].append("tagcomplete"))
    with pytest.raises(BuildError, match="tagcomplete"):
        build(inputs, CLAIMS, out)

    assert not out.exists()
