"""Stored corrections and confirmations, on the fixture of test_build."""

import hashlib
import json

import pytest

from ekotoba.dataset import load
from pipeline.build import BuildError, build
from test_build import CLAIMS, claim, contents, inputs, out, value  # noqa: F401 (inputs and out are fixtures)
from test_sources import edit_rows, rows_in, write

# sha256 of the UTF-8 text ["鄙視眼", "鄙视眼"], made with shasum
JITOME_ZH_HASH = "b5f17f459714c4f86003dae7990c478367c0331efefa0f24a5f613e0246cdb46"

# sha256 of the UTF-8 texts, made with shasum
JITOME_JA_TEXT_HASH = "411d00762894390d72152c5f782f515bce1d845c38c11100ef18c517e201a821"  # ジト目
SCORNFUL_EYES_TEXT_HASH = "63f90c38da90bd4e1ff4dfb55db8b1af33eed79c2ffb7db5a18a6c57073800e5"  # scornful_eyes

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
    ("danbooru_tag", None, "jitome", None),
    ("tag_aliases", None, "scornful_eyes", None),
    ("usage_count", None, 20000, None),
]


def add_rows(inputs, file, *rows):
    with (inputs / file).open("a", encoding="utf-8") as stream:
        stream.writelines(json.dumps(row, ensure_ascii=False) + "\n" for row in rows)


def correction(field, language=None, entry_id="ek-000001", by="user", **change):
    return {"id": entry_id, "field": field, "language": language, "by": by, **change}


def dropped(field, language, source, digest, **changes):
    return {
        "key": "Jitome", "field": field, "language": language, "source": source, "hash": digest, "reason": "wrong",
        **changes,
    }


def confirmation(field, language, digest, confirmed_by="ai"):
    return {"id": "ek-000001", "field": field, "language": language, "hash": digest, "confirmed_by": confirmed_by}


def confirm_jitome(inputs):
    for field, language, text, original in JITOME_VALUES:
        content = json.dumps([text, original], ensure_ascii=False).encode("utf-8")
        add_rows(inputs, "confirmations.jsonl", confirmation(field, language, hashlib.sha256(content).hexdigest()))


def make_jitome_core(inputs):
    edit_rows(inputs / "selection.jsonl", "key", "jitome", core=True)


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
    single = [jitome[name] for name in ("category", "subcategory", "danbooru_tag", "usage_count")]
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


@pytest.mark.parametrize(
    ("entry_id", "common", "core"),
    [("ek-007517", False, True), ("ek-007518", False, False), ("ek-007518", True, True)],
    ids=["held-before-records", "new", "new-and-common"],
)
def test_new_style_is_core_only_as_a_common_style(inputs, out, entry_id, common, core):
    """The core flag of a new entry does not count either. An older one stays core wherever it is in the category."""
    edit_rows(inputs / "selection.jsonl", "key", "wet-on-wet", id=entry_id)
    (inputs / "confirmations.jsonl").write_text("", encoding="utf-8")
    if common:
        (inputs / "records").mkdir()
        add_rows(inputs, "records/required.jsonl", {"id": entry_id, "kind": "style"})

    result = build(inputs, CLAIMS, out)

    assert (entry_id in result.core) == core
    assert bool(result.unconfirmed_core) == core


def test_unsettled_synonym_is_kept_unconfirmed(inputs, out):
    make_jitome_core(inputs)
    confirm_jitome(inputs)
    add_rows(
        inputs, "corrections.jsonl",
        correction("synonyms", "en", by="ai", add="glower"), correction("synonyms", "en", by="ai", add="scowl"),
    )
    (inputs / "records").mkdir()
    evidence = {"id": "ek-000001", "references": []}
    add_rows(
        inputs, "records/synonym-evidence.jsonl",
        {**evidence, "language": "en", "value": "Glower", "verdict": "unsettled"},
        {**evidence, "language": "zh", "value": "三白眼", "verdict": "unsettled"},
    )

    # The other synonym still blocks.
    unconfirmed = [{"id": "ek-000001", "field": "synonyms", "language": "en"}]
    assert build(inputs, CLAIMS, out).unconfirmed_core == unconfirmed

    rows = [row for row in rows_in(inputs / "corrections.jsonl") if row["add"] != "scowl"]
    write(inputs / "corrections.jsonl", *rows)
    assert build(inputs, CLAIMS, out).unconfirmed_core == []
    synonyms = load(out).entries["ek-000001"]["synonyms"]
    assert synonyms["en"] == [value("glower", "ekotoba", "ai")]
    # An older confirmation by the AI does not settle it.
    assert [item["confirmed_by"] for item in synonyms["zh"]] == ["ai", None]


def test_unsettled_tag_is_kept_unconfirmed(inputs, out):
    make_jitome_core(inputs)
    confirm_jitome(inputs)
    (inputs / "records").mkdir()
    row = {"id": "ek-000001", "language": None, "value": "Jitome", "verdict": "unsettled", "references": []}
    add_rows(inputs, "records/synonym-evidence.jsonl", row)

    assert build(inputs, CLAIMS, out).unconfirmed_core == []
    entry = load(out).entries["ek-000001"]
    assert (entry["danbooru_tag"]["value"], entry["danbooru_tag"]["confirmed_by"]) == ("jitome", None)
    assert entry["usage_count"]["confirmed_by"] == "ai"


def test_supported_verdict_confirms_that_name_outside_the_core(inputs, out):
    (inputs / "records").mkdir()
    page = {"title": "Invented page", "url": "https://example.org/a", "language": "zh", "retrieved": "2026-12-24"}
    evidence = {"id": "ek-000001", "language": "zh", "references": [page]}
    add_rows(
        inputs, "records/synonym-evidence.jsonl",
        {**evidence, "value": "鄙視眼", "verdict": "supported"}, {**evidence, "value": "三白眼", "verdict": "refuted"},
    )

    build(inputs, CLAIMS, out)

    entry = load(out).entries["ek-000001"]
    assert entry["names"]["zh"]["confirmed_by"] == "ai"
    others = [entry["names"]["ja"], *entry["synonyms"]["zh"], entry["category"], entry["danbooru_tag"]]
    assert len(others) > 3 and {item["confirmed_by"] for item in others} == {None}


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
        ("corrections.jsonl", [correction("names", "en", value=" ")], "ek-000001"),
        ("corrections.jsonl", [correction("names", "en", by=None, value="glower")], "ek-000001"),
        ("corrections.jsonl", [correction("names", "en", value="glower"),
                               correction("names", "en", by="ai", value="scowl")], "ek-000001"),
        ("corrections.jsonl", [correction("synonyms", "en", value=None),
                               correction("synonyms", "en", by="ai", add="glower")], "ek-000001"),
    ],
    ids=["ai-confirms-outside-core", "excluded-name", "added-and-removed", "emptied-category", "text-for-a-list",
         "blank", "nobody-made-it", "ai-against-user", "ai-adds-to-a-list-the-user-emptied"],
)
def test_invalid_decision_is_named(inputs, out, file, rows, named):
    add_rows(inputs, file, *rows)

    with pytest.raises(BuildError, match=named):
        build(inputs, CLAIMS, out)

    assert not out.exists()


def test_ai_correction_is_not_user_confirmed(inputs, out):
    make_jitome_core(inputs)
    confirm_jitome(inputs)
    add_rows(
        inputs, "corrections.jsonl",
        correction("names", "ja", by="ai", value="蔑み目"),
        correction("synonyms", "en", by="ai", add="glower"),
        correction("descriptions", "zh", by="ai", value=None),
    )

    result = build(inputs, CLAIMS, out)

    jitome = result.entries[0]
    assert jitome["names"]["ja"] == value("蔑み目", "ekotoba", "ai")
    assert jitome["synonyms"]["en"] == [value("glower", "ekotoba", "ai")]
    assert jitome["descriptions"]["zh"] is None
    assert result.unconfirmed_core == [
        {"id": "ek-000001", "field": "names", "language": "ja"},
        {"id": "ek-000001", "field": "synonyms", "language": "en"},
    ]


def test_dropped_claim_lets_next_source_win(inputs, out):
    add_rows(
        inputs, "dropped-claims.jsonl",
        dropped("names", "ja", "boorutan", JITOME_JA_TEXT_HASH),
        dropped("tag_aliases", None, "tagcomplete", SCORNFUL_EYES_TEXT_HASH),
    )

    assert build(inputs, CLAIMS, out).unmatched_drops == []

    jitome = load(out).entries["ek-000001"]
    assert jitome["names"]["ja"] == value("半目", "jp-assist")
    assert jitome["synonyms"]["ja"] == []
    assert jitome["tag_aliases"] == []


def test_unmatched_dropped_claim_is_reported(inputs, out):
    """After a source update the changed text is back, and unconfirmed."""
    make_jitome_core(inputs)
    confirm_jitome(inputs)
    row = dropped("names", "ja", "boorutan", JITOME_JA_TEXT_HASH)
    add_rows(inputs, "dropped-claims.jsonl", row)

    result = build(inputs, with_claim_value("ジト目", "じと目"), out)

    assert result.unmatched_drops == [row]
    assert result.entries[0]["names"]["ja"] == value("じと目", "boorutan")
    assert {"id": "ek-000001", "field": "names", "language": "ja"} in result.unconfirmed_core


@pytest.mark.parametrize(
    "changes",
    [
        {"hash": "placeholder text"},
        {"reason": "placeholder text"},
        {"value": "placeholder text"},
        {"source": "unregistered"},
        {"field": "usage_count", "language": None},
        {"language": None},
    ],
    ids=["text-as-hash", "text-as-reason", "text-in-its-own-field", "unknown-source", "not-a-text", "no-language"],
)
def test_dropped_text_is_stored_as_hash_only(inputs, out, changes):
    """A row that holds a text is malformed like any other, and the message does not repeat the text."""
    row = dropped("names", "ja", "boorutan", JITOME_JA_TEXT_HASH)
    add_rows(inputs, "dropped-claims.jsonl", {**row, **changes})

    with pytest.raises(BuildError, match="Jitome") as error:
        build(inputs, CLAIMS, out)

    assert "placeholder" not in str(error.value)
    assert not out.exists()


def test_alias_of_an_excluded_tag_cannot_be_dropped_from_the_list(inputs, out):
    digest = hashlib.sha256(b"best_alias").hexdigest()
    add_rows(inputs, "exclusions.jsonl", {"tag": "masterpiece", "reason": "x"})
    add_rows(
        inputs, "dropped-claims.jsonl", dropped("tag_aliases", None, "tagcomplete", digest, key="masterpiece")
    )

    with pytest.raises(BuildError, match="best_alias"):
        build(inputs, [*CLAIMS, claim("masterpiece", "tag_aliases", "best_alias", "tagcomplete")], out)
