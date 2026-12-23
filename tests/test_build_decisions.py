"""Stored corrections and confirmations, on the fixture of test_build."""

import hashlib
import json

import pytest

from ekotoba.dataset import load
from pipeline.build import BuildError, build
from test_build import CLAIMS, contents, inputs, out, value  # noqa: F401 (inputs and out are fixtures)

# sha256 of the UTF-8 text ["鄙視眼", "鄙视眼"], made with shasum
JITOME_ZH_HASH = "b5f17f459714c4f86003dae7990c478367c0331efefa0f24a5f613e0246cdb46"

JITOME_VALUES = [
    ("category", None, "face", None),
    ("subcategory", None, "face/look", None),
    ("secondary_categories", None, "face/expression", None),
    ("names", "zh", "鄙視眼", "鄙视眼"),
    ("names", "ja", "ジト目", None),
    ("names", "en", "jitome", None),
    ("synonyms", "zh", "鄙夷的眼神", None),
    ("synonyms", "zh", "三白眼", None),
    ("synonyms", "ja", "半目", None),
    ("descriptions", "zh", "半閉著眼。", "半闭着眼。"),
    ("anime_tag", None, "jitome", None),
    ("tag_aliases", None, "scornful_eyes", None),
    ("usage_count", None, 20000, None),
]


def add_rows(inputs, file, *rows):
    with (inputs / file).open("a", encoding="utf-8") as stream:
        stream.writelines(json.dumps(row, ensure_ascii=False) + "\n" for row in rows)


def correction(field, language=None, entry_id="ek-000001", **change):
    return {"id": entry_id, "field": field, "language": language, **change}


def confirmation(field, language, digest, confirmed_by="ai"):
    return {"id": "ek-000001", "field": field, "language": language, "hash": digest, "confirmed_by": confirmed_by}


def confirm_jitome(inputs):
    for field, language, text, original in JITOME_VALUES:
        content = json.dumps([text, original], ensure_ascii=False).encode("utf-8")
        add_rows(inputs, "confirmations.jsonl", confirmation(field, language, hashlib.sha256(content).hexdigest()))


def make_jitome_core(inputs):
    path = inputs / "selection.jsonl"
    rows = [json.loads(line) for line in path.read_text(encoding="utf-8").splitlines()]
    path.write_text("", encoding="utf-8")
    add_rows(inputs, "selection.jsonl", *({**row, "core": row["core"] or row["key"] == "jitome"} for row in rows))


def with_claim_value(old, new):
    changed = [{**c, "value": new} if c["value"] == old else c for c in CLAIMS]
    assert changed != CLAIMS
    return changed


def manual(text):
    return {"value": text, "source": "ekotoba", "origin": "manual", "confirmed_by": "user"}


def test_correction_survives_rebuild(inputs, out):
    add_rows(
        inputs, "corrections.jsonl",
        correction("names", "zh", value="三白眼"),
        correction("descriptions", "zh", value=None),
        correction("synonyms", "zh", remove="鄙夷的眼神"),
        correction("synonyms", "zh", add="輕蔑眼"),
        correction("synonyms", "ja", value=None),
        correction("tag_aliases", add="scornful eyes"),
        correction("secondary_categories", remove="face/expression"),
        correction("descriptions", "en", "ek-000002", value="Painting on wet paper."),
    )
    build(inputs, CLAIMS, out)
    build(inputs, with_claim_value("鄙视眼", "蔑视眼"), out)

    entries = load(out).entries
    jitome = entries["ek-000001"]
    assert jitome["names"]["zh"] == manual("三白眼")
    assert jitome["descriptions"]["zh"] is None
    # The changed source no longer names the entry 鄙視眼, so its synonym of that text now shows.
    assert jitome["synonyms"] == {"zh": [value("鄙視眼", "wangjue520"), manual("輕蔑眼")], "ja": [], "en": []}
    assert jitome["tag_aliases"] == [manual("scornful eyes")]
    assert jitome["secondary_categories"] == []
    assert jitome["search_forms"] == ["三白眼", "鄙視眼", "鄙视眼", "輕蔑眼", "轻蔑眼"]
    assert entries["ek-000002"]["descriptions"]["en"] == manual("Painting on wet paper.")


def test_orphan_correction_listed(inputs, out):
    orphan = correction("names", "zh", "ek-000005", value="舊標籤")
    add_rows(inputs, "corrections.jsonl", orphan)

    assert build(inputs, CLAIMS, out).orphaned_corrections == [orphan]
    assert "ek-000005" not in load(out).entries


def test_core_confirmed(inputs, out):
    make_jitome_core(inputs)
    confirm_jitome(inputs)

    assert build(inputs, CLAIMS, out).unconfirmed_core == []

    jitome = load(out).entries["ek-000001"]
    single = [jitome[name] for name in ("category", "subcategory", "anime_tag", "usage_count")]
    single += [jitome["descriptions"]["zh"], *jitome["names"].values()]
    listed = jitome["secondary_categories"] + jitome["tag_aliases"] + jitome["synonyms"]["zh"] + jitome["synonyms"]["ja"]
    assert [item["confirmed_by"] for item in single + listed] == ["ai"] * 13


def test_unconfirmed_core_blocks_publish_but_is_reviewable(inputs, out):
    build(inputs, CLAIMS, out)
    before = contents(out)
    (inputs / "confirmations.jsonl").write_text("", encoding="utf-8")

    result = build(inputs, CLAIMS, out)

    assert result.unconfirmed_core == [
        {"id": "ek-000002", "field": "category", "language": None},
        {"id": "ek-000002", "field": "subcategory", "language": None},
        {"id": "ek-000002", "field": "names", "language": "zh"},
        {"id": "ek-000002", "field": "names", "language": "en"},
        {"id": "ek-000002", "field": "descriptions", "language": "en"},
    ]
    assert [entry["id"] for entry in result.entries] == ["ek-000001", "ek-000002", "ek-000007"]
    assert result.entries[1]["descriptions"]["en"]["value"] == "A painting technique."
    assert contents(out) == before
    assert list(out.parent.iterdir()) == [out]


def test_changed_value_becomes_unconfirmed(inputs, out):
    add_rows(inputs, "confirmations.jsonl", confirmation("names", "zh", JITOME_ZH_HASH, "user"))
    build(inputs, CLAIMS, out)
    assert load(out).entries["ek-000001"]["names"]["zh"]["confirmed_by"] == "user"

    build(inputs, with_claim_value("鄙视眼", "蔑视眼"), out)
    assert load(out).entries["ek-000001"]["names"]["zh"]["confirmed_by"] is None

    make_jitome_core(inputs)
    confirm_jitome(inputs)
    result = build(inputs, with_claim_value(20000, 20001), out)
    assert result.unconfirmed_core == [{"id": "ek-000001", "field": "usage_count", "language": None}]


@pytest.mark.parametrize(
    ("file", "rows", "named"),
    [
        ("confirmations.jsonl", [confirmation("names", "zh", JITOME_ZH_HASH)], "ek-000001"),
        ("corrections.jsonl", [correction("names", "en", value="Inseki")], "Inseki"),
        ("corrections.jsonl", [correction("synonyms", "en", add="glower"),
                               correction("synonyms", "en", remove="Glower")], "ek-000001"),
        ("corrections.jsonl", [correction("category", value=None)], "category"),
        ("corrections.jsonl", [correction("synonyms", "en", value="glower")], "synonyms"),
    ],
    ids=["ai-confirms-outside-core", "excluded-name", "added-and-removed", "emptied-category", "text-for-a-list"],
)
def test_invalid_decision_is_named(inputs, out, file, rows, named):
    add_rows(inputs, file, *rows)

    with pytest.raises(BuildError, match=named):
        build(inputs, CLAIMS, out)

    assert not out.exists()
