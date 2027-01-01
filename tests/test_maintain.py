"""The maintenance command, on the invented snapshots of test_sources."""

import hashlib
import json
import os
import subprocess
import sys
from pathlib import Path
from urllib.error import URLError

import pytest

from ekotoba.dataset import load
from pipeline.maintain import _record_values, main
from test_build import contents
from test_records import banned_page, book, check, page, research, source_paraphrase, source_quote
from test_sources import cache, edit_rows, inputs, rows_in, write  # noqa: F401 (cache and inputs are fixtures)

# sha256 of the UTF-8 texts ["水彩", null] and ["水彩画", null], made with shasum
WATERCOLOUR_ZH_HASH = "09f1ece9d8ab98857539a04459f30addfd620e98e3262dc7f9b29f254ab65e6f"
WATERCOLOUR_JA_HASH = "536bc0f254faa0fb7ff0f78ebcc68fdb143b96889e33569088314f77d87b414a"

# sha256 of the UTF-8 texts, made with shasum
WATERCOLOUR_TEXT_HASH = "22c08846bafeba5432626cd4014471948b8f0d2520393daa38875a84afa4bdc4"  # 水彩
ANIMAL_EARS_TEXT_HASH = "a3186d2705e1120494ced07bf81b96061b41caf960045312a526218e59e86fff"  # 兽耳
OTHER_TEXT_HASH = "a22a70b565d9f738e76cb010c2cc09c902bb518ea04d21cc4635ccd340455ae1"  # 猫娘耳, which no source says


def add_rows(path, *rows):
    write(path, *rows_in(path), *rows)


def edit_snapshot(inputs, cache, file, old, new):
    """Change a snapshot and its pinned checksum, as a source update does."""
    path = cache / file
    before = path.read_bytes()
    assert before.count(old.encode()) == 1
    path.write_bytes(before.replace(old.encode(), new.encode()))
    register = (inputs / "sources.json").read_text(encoding="utf-8")
    digests = [hashlib.sha256(content).hexdigest() for content in (before, path.read_bytes())]
    assert register.count(digests[0]) == 1
    (inputs / "sources.json").write_text(register.replace(*digests), encoding="utf-8")


def shown_hash(text):
    [line] = [line for line in text.splitlines() if "--hash" in line]
    return line.split()[-1]


@pytest.fixture
def out(tmp_path):
    return tmp_path / "built" / "data"


@pytest.fixture
def run(inputs, cache, out, tmp_path, capsys):
    """Run a command on inputs with four entries, of which only amenorira names "glassy"; return the code and output."""
    row = "^_^,0,,眯眼笑,640,"
    edit_snapshot(inputs, cache, "amenorira-general.csv", row, f"{row}\nglassy,0,,玻璃感,500,")
    subcategories = [{"id": "any/thing", "name": {}}, {"id": "any/other", "name": {}}]
    categories = [
        {"id": "any", "name": {}, "holds": "", "subcategories": subcategories},
        {"id": "style", "name": {}, "holds": "", "subcategories": [{"id": "style/medium", "group": "technique", "name": {}}]},
    ]
    write(inputs / "categories.json", {"domains": [{"id": "visual-basics", "name": {}, "categories": categories}]})
    for entry_id, key, status in (
        ("ek-000003", "^_^", "selected"), ("ek-000004", "old tag", "retired"), ("ek-000005", "glassy", "selected"),
    ):
        add_rows(
            inputs / "selection.jsonl", {"id": entry_id, "key": key, "status": status, "reason": None, "core": False}
        )
        add_rows(inputs / "decisions.jsonl", {
            "key": key, "domain": "visual-basics", "category": "any", "subcategory": "any/thing",
            "source": "ekotoba", "origin": "ai", "derived_from": [],
        })
    write(inputs / "exclusions.jsonl", {"tag": "adult_tag", "reason": "成人內容"})

    def run(*argv, download=None):
        code = main(list(argv), inputs, cache, out, tmp_path / ".local" / "wiki.jsonl", download)
        return code, capsys.readouterr().out

    return run


def dropped_claim(key, field, source, digest, language="zh", reason="wrong"):
    return {"key": key, "field": field, "language": language, "source": source, "hash": digest, "reason": reason}


def make_watercolour_core(inputs):
    edit_rows(inputs / "selection.jsonl", "id", "ek-000002", core=True)


def add_candidate_for_review(inputs):
    row = {"id": None, "key": "odd tag", "status": "review", "reason": "x", "core": False}
    add_rows(inputs / "selection.jsonl", row)


def test_correct_shows_old_and_new(run, inputs, out):
    assert run("rebuild")[0] == 0
    before = contents(out)

    code, text = run("correct", "cat ears", "names", "--language", "zh", "--set", "獸耳", "--by", "user")

    assert code == 0
    assert "舊：貓耳（wangjue520，原文：猫耳）" in text and "新：獸耳（人工修正）" in text
    assert contents(out) == before

    text = run("correct", "ek-000001", "names", "--language", "zh", "--set", "貓耳朵", "--by", "user")[1]
    assert "舊：獸耳（人工修正）" in text
    assert rows_in(inputs / "corrections.jsonl") == [
        {"id": "ek-000001", "field": "names", "language": "zh", "by": "user", "value": "貓耳朵"}
    ]
    assert run("rebuild")[0] == 0
    assert load(out).entries["ek-000001"]["names"]["zh"] == {
        "value": "貓耳朵", "source": "ekotoba", "origin": "manual", "confirmed_by": "user",
    }


def test_correction_of_a_list_and_its_withdrawal(run, inputs):
    synonyms = ("correct", "ek-000001", "synonyms", "--language", "zh", "--by", "user")
    ears, animal_ears = "貓耳朵（amenorira，原文：猫耳朵）", "獸耳（wangjue520，原文：兽耳）"
    assert f"新：{ears}、{animal_ears}、貓娘耳（人工修正）" in run(*synonyms, "--add", "貓娘耳")[1]
    assert f"新：{animal_ears}、貓娘耳（人工修正）" in run(*synonyms, "--remove", "貓耳朵")[1]
    assert "新：（無資料）" in run(*synonyms, "--empty")[1]
    assert rows_in(inputs / "corrections.jsonl") == [
        {"id": "ek-000001", "field": "synonyms", "language": "zh", "by": "user", "value": None}
    ]

    assert f"新：{ears}、{animal_ears}\n" in run(*synonyms, "--undo")[1]
    assert rows_in(inputs / "corrections.jsonl") == []


@pytest.mark.parametrize(
    ("arguments", "named"),
    [
        (["ek-000099", "names", "--language", "zh", "--set", "新"], "ek-000099"),
        (["no_such_tag", "names", "--language", "zh", "--set", "新"], "no_such_tag"),
        (["ek-000001", "colour", "--set", "新"], "colour"),
        (["ek-000001", "names", "--set", "新"], "names"),
        (["ek-000001", "names", "--language", "en", "--set", "adult tag"], "adult tag"),
        (["ek-000001", "category", "--set", "style"], "ek-000001"),
        (["ek-000001", "usage_count", "--set", "many"], "many"),
        (["ek-000001", "synonyms", "--language", "zh", "--remove", "狗耳"], "狗耳"),
    ],
    ids=["unknown-id", "unknown-tag", "unknown-field", "no-language", "excluded-name", "category-without-subcategory",
         "count-not-a-number", "item-not-in-list"],
)
def test_correction_of_unknown_id_refused(run, inputs, arguments, named):
    """And every other correction that cannot be applied."""
    before = contents(inputs)

    code, text = run("correct", *arguments, "--by", "user")

    assert code == 1 and named in text
    assert contents(inputs) == before


def test_ai_cannot_change_what_the_user_corrected(run, inputs, tmp_path):
    name = ("correct", "ek-000001", "names", "--language", "zh")
    item = ("correct", "ek-000001", "synonyms", "--language", "zh")
    run(*name, "--set", "獸耳", "--by", "user")
    run(*item, "--add", "貓娘耳", "--by", "user")
    # A value that the user confirmed, given by a source or by the AI, counts like a correction.
    run("confirm", *item[1:], "--value", "貓耳朵", "--by", "user")
    run(*name[:4], "ja", "--set", "ねこみみ", "--by", "ai")
    run("confirm", *name[1:4], "ja", "--value", "ねこみみ", "--by", "user")
    batch, confirmed = tmp_path / "batch.jsonl", tmp_path / "confirmed.jsonl"
    write(batch, {"id": "ek-000001", "field": "names", "language": "zh", "value": "貓耳朵"})
    write(confirmed, {"id": "ek-000001", "field": "synonyms", "language": "zh", "remove": "貓耳朵"})
    before = contents(inputs)

    for command in (
        [*name, "--set", "貓耳朵"], [*name, "--undo"], [*item, "--remove", "貓娘耳"], [*item, "--empty"],
        ["correct", "--file", str(batch)], [*item, "--remove", "貓耳朵"], [*name[:4], "ja", "--set", "猫耳"],
        [*name[:4], "ja", "--undo"], ["correct", "--file", str(confirmed)],
    ):
        code, text = run(*command, "--by", "ai")
        assert code == 1 and "使用者" in text and "ek-000001" in text
        assert contents(inputs) == before

    # The user may replace what the AI did, and another item of the list is free.
    assert run(*item, "--add", "貓咪耳", "--by", "ai")[0] == 0
    assert run(*item, "--remove", "貓咪耳", "--by", "user")[0] == 0


def test_batch_of_ai_corrections(run, inputs, out, tmp_path):
    """It can name an entry that has no name yet, which fails every build until then."""
    add_rows(
        inputs / "selection.jsonl",
        {"id": "ek-000006", "key": "new term", "status": "selected", "reason": None, "core": False},
    )
    add_rows(inputs / "decisions.jsonl", {
        "key": "new term", "domain": "visual-basics", "category": "any", "subcategory": "any/thing",
        "source": "ekotoba", "origin": "ai", "derived_from": [],
    })
    batch = tmp_path / "batch.jsonl"
    rows = [
        {"id": "ek-000001", "field": "synonyms", "language": "zh", "remove": "獸耳"},
        {"id": "ek-000006", "field": "names", "language": "zh", "value": "新詞"},
    ]
    write(batch, *({**row, "note": "ignored"} for row in rows))

    code, text = run("correct", "--file", str(batch), "--by", "ai")

    assert code == 0 and "已儲存 2 項修正（AI）" in text
    stored = rows_in(inputs / "corrections.jsonl")
    assert sorted(stored, key=lambda row: row["id"]) == [{**row, "by": "ai"} for row in rows]
    assert "已儲存 0 項" in run("correct", "--file", str(batch), "--by", "ai")[1]
    assert run("rebuild")[0] == 0
    entries = load(out).entries
    assert entries["ek-000006"]["names"]["zh"] == {
        "value": "新詞", "source": "ekotoba", "origin": "ai", "confirmed_by": None,
    }
    assert [item["value"] for item in entries["ek-000001"]["synonyms"]["zh"]] == ["貓耳朵"]


@pytest.mark.parametrize(
    ("row", "named"),
    [
        ({"id": "ek-000099", "value": "新"}, "ek-000099"),
        ({"field": "synonyms", "remove": "狗耳"}, "狗耳"),
        ({"by": "user", "value": "新"}, "ek-000001"),
        ({"value": " "}, "ek-000001"),
    ],
    ids=["unknown-id", "item-not-in-list", "made-by-another", "blank"],
)
def test_batch_with_one_wrong_row_stores_nothing(run, inputs, tmp_path, row, named):
    batch = tmp_path / "batch.jsonl"
    good = {"id": "ek-000002", "field": "names", "language": "zh", "value": "透明水彩"}
    write(batch, good, {"id": "ek-000001", "field": "names", "language": "zh", **row})
    before = contents(inputs)

    code, text = run("correct", "--file", str(batch), "--by", "ai")

    assert code == 1 and named in text
    assert contents(inputs) == before


def test_dropped_claims_are_stored_and_withdrawn(run, inputs, out, tmp_path):
    make_watercolour_core(inputs)
    batch = tmp_path / "batch.jsonl"
    name = dropped_claim("watercolor_(medium)", "names", "wangjue520", WATERCOLOUR_TEXT_HASH)
    synonym = dropped_claim("cat ears", "synonyms", "wangjue520", ANIMAL_EARS_TEXT_HASH)
    write(batch, {**name, "note": "ignored"}, synonym)

    code, text = run("drop", "--file", str(batch))

    assert code == 0 and "2 項" in text
    path = inputs / "dropped-claims.jsonl"
    assert sorted(rows_in(path), key=lambda row: row["key"]) == [synonym, name]
    items = json.loads(run("review", "--kind", "core", "--json")[1])["items"]
    [shown] = [item for item in items if (item["field"], item["language"]) == ("names", "zh")]
    # The next source fills the field, and the dropped text is not offered again.
    assert (shown["value"]["value"], shown["candidates"]) == ("水彩畫", [])

    assert run("drop", "--file", str(batch), "--undo")[0] == 0
    assert rows_in(path) == []


def test_drop_of_a_text_that_no_source_has_is_refused(run, inputs, tmp_path):
    batch = tmp_path / "batch.jsonl"
    good = dropped_claim("cat_ears", "synonyms", "wangjue520", ANIMAL_EARS_TEXT_HASH)
    write(batch, good, dropped_claim("glassy", "names", "wangjue520", OTHER_TEXT_HASH))
    before = contents(inputs)

    code, text = run("drop", "--file", str(batch))
    assert code == 1 and "glassy" in text
    assert run("drop", "--file", str(batch), "--undo")[0] == 1
    write(batch, {**good, "reason": "minor"})  # a reason the build no longer knows
    code, text = run("drop", "--file", str(batch))
    assert code == 1 and "reasons" in text
    assert contents(inputs) == before


def test_dropped_claim_outlives_its_source(run, inputs, tmp_path):
    batch = tmp_path / "batch.jsonl"
    write(batch, dropped_claim("cat_ears", "synonyms", "wangjue520", ANIMAL_EARS_TEXT_HASH))
    assert run("drop", "--file", str(batch))[0] == 0

    assert run("remove-source", "wangjue520", "--apply")[0] == 0

    assert run("review", "--kind", "dropped") == (0, "沒有需要你決定的項目\n")


def test_moving_an_entry_out_of_the_core_drops_its_ai_confirmations(run, inputs):
    edit_rows(inputs / "decisions.jsonl", "key", "watercolor_(medium)", category="style", subcategory="style/medium")
    name = {"field": "names", "language": "zh", "hash": WATERCOLOUR_ZH_HASH}
    kept = {"id": "ek-000001", **name, "confirmed_by": "user"}
    write(inputs / "confirmations.jsonl", kept, {"id": "ek-000002", **name, "confirmed_by": "ai"})

    code, text = run("correct", "ek-000002", "subcategory", "--set", "any/other", "--by", "user")

    assert code == 0 and "移除 1 項" in text
    assert rows_in(inputs / "confirmations.jsonl") == [kept]
    # A subcategory brings its main category with it.
    assert [(row["field"], row["value"]) for row in rows_in(inputs / "corrections.jsonl")] == [
        ("category", "any"), ("subcategory", "any/other"),
    ]


def test_rebuild_summary(run, inputs, out):
    add_candidate_for_review(inputs)
    (inputs / "references.jsonl").unlink()  # nobody has made such a decision yet

    code, text = run("rebuild")
    assert code == 0
    assert "新增 4 筆、變更 0 筆、移除 0 筆" in text and "需要你決定：1 項" in text

    edit_rows(inputs / "selection.jsonl", "id", "ek-000003", status="retired")
    run("correct", "ek-000001", "names", "--language", "ja", "--set", "ねこみみ", "--by", "user")
    code, text = run("rebuild")
    assert code == 0 and "新增 0 筆、變更 1 筆、移除 1 筆" in text
    assert text.index("步驟：") < text.index("新增")

    (out / "manifest.json").write_text("damaged", encoding="utf-8")
    code, text = run("rebuild")
    assert code == 0 and "manifest.json" in text
    assert list(load(out).entries) == ["ek-000001", "ek-000002", "ek-000005"]


def test_failed_check_is_named_and_keeps_dataset(run, inputs, out):
    run("rebuild")
    before = contents(out)

    make_watercolour_core(inputs)
    code, text = run("rebuild")
    # Two categories, names and synonyms in three languages, two descriptions, tag, aliases and count.
    assert code == 1 and "未確認的重點內容：13 個欄位" in text and "review --kind core" in text

    edit_rows(inputs / "decisions.jsonl", "key", "cat_ears", subcategory="any/unknown")
    code, text = run("rebuild")
    assert code == 1 and "ek-000001" in text and "資料集沒有變更" in text

    (inputs / "decisions.jsonl").unlink()
    code, text = run("rebuild")
    assert code == 1 and str(inputs / "decisions.jsonl") in text
    assert contents(out) == before


def test_review_before_the_first_build(run, inputs, out):
    make_watercolour_core(inputs)
    add_candidate_for_review(inputs)
    write(inputs / "held.jsonl", {"tag": "held_tag"})
    orphan = {"id": "ek-000004", "field": "names", "language": "zh", "by": "user", "value": "舊"}
    write(inputs / "corrections.jsonl", orphan)
    dropped = dropped_claim("watercolor_(medium)", "synonyms", "wangjue520", OTHER_TEXT_HASH)
    write(inputs / "dropped-claims.jsonl", dropped)

    code, text = run("review", "--json")

    report = json.loads(text)
    assert code == 0 and report["schema_version"] == 1
    # The 13 fields of the core entry; its English synonyms and its aliases are two values each.
    assert report["counts"] == {
        "core": 15, "record": 0, "category": 0, "correction": 1, "dropped": 1, "quote": 0, "paraphrase": 0, "held": 1,
        "candidate": 1,
    }
    assert report["total"] == len(report["items"]) == 19
    [name] = [item for item in report["items"] if (item.get("field"), item.get("language")) == ("names", "zh")]
    assert name == {
        "kind": "core",
        "id": "ek-000002",
        "name": "水彩",
        "field": "names",
        "language": "zh",
        "value": {"value": "水彩", "source": "wangjue520", "origin": "source", "confirmed_by": None},
        "hash": WATERCOLOUR_ZH_HASH,
        "candidates": [{"value": "水彩画", "source": "amenorira"}],
    }
    assert report["items"][-4:] == [
        {"kind": "correction", "id": "ek-000004", "key": "old tag", "correction": orphan},
        {"kind": "dropped", **dropped},
        {"kind": "held", "tag": "held_tag"},
        {"kind": "candidate", "key": "odd tag", "id": None, "reason": "x"},
    ]
    held = run("review", "--kind", "held")[1]
    assert "held_tag" in held and "水彩" not in held
    assert "其他來源：水彩画（amenorira）" in run("review")[1]
    assert not out.exists()


def test_changed_value_is_not_confirmed(run, inputs, cache, tmp_path):
    make_watercolour_core(inputs)
    name = ["confirm", "ek-000002", "names", "--language", "zh", "--by", "ai"]
    assert WATERCOLOUR_ZH_HASH in run(*name)[1]
    entry_hash = shown_hash(run("confirm", "ek-000002", "--by", "ai")[1])
    batch = tmp_path / "batch.jsonl"
    write(
        batch,
        {"id": "ek-000002", "field": "names", "language": "ja", "hash": WATERCOLOUR_JA_HASH},
        {"id": "ek-000002", "field": "names", "language": "zh", "hash": WATERCOLOUR_ZH_HASH},
    )
    edit_snapshot(inputs, cache, "wangjue520.csv", "元标签,750,水彩,", "元标签,750,透明水彩,")

    for command in (
        [*name, "--hash", WATERCOLOUR_ZH_HASH],
        [*name, "--value", "水彩"],
        ["confirm", "ek-000002", "--by", "ai", "--hash", entry_hash],
        ["confirm", "--file", str(batch), "--by", "ai"],
    ):
        code, text = run(*command)
        assert code == 1 and "已改變" in text
        assert rows_in(inputs / "confirmations.jsonl") == []

    assert run(*name, "--value", "透明水彩")[0] == 0
    [row] = rows_in(inputs / "confirmations.jsonl")
    assert row["confirmed_by"] == "ai" and "水彩" not in json.dumps(row, ensure_ascii=False)


def test_confirmed_core_is_published(run, inputs, cache, out, tmp_path):
    make_watercolour_core(inputs)
    batch = tmp_path / "batch.jsonl"
    write(batch, *json.loads(run("review", "--kind", "core", "--json")[1])["items"])
    assert run("confirm", "--file", str(batch), "--by", "ai")[0] == 0
    assert run("rebuild")[0] == 0

    edit_snapshot(inputs, cache, "tagcomplete.csv", "5,700,", "5,701,")
    code, text = run("confirm", "--usage-counts", "--by", "ai")
    assert code == 0 and "700 → 701" in text
    assert run("rebuild")[0] == 1
    assert run("confirm", "--usage-counts", "--by", "ai", "--hash", shown_hash(text))[0] == 0
    assert run("rebuild")[0] == 0
    assert load(out).entries["ek-000002"]["usage_count"]["confirmed_by"] == "ai"


def test_ai_cannot_confirm_outside_the_core(run, inputs):
    name = ["confirm", "ek-000001", "names", "--language", "zh", "--value", "貓耳"]
    code, text = run(*name, "--by", "ai")
    assert code == 1 and "ek-000001" in text
    assert rows_in(inputs / "confirmations.jsonl") == []

    assert run(*name, "--by", "user")[0] == 0
    assert [row["confirmed_by"] for row in rows_in(inputs / "confirmations.jsonl")] == ["user"]


def test_removal_preview_counts(run, inputs):
    edit_rows(inputs / "decisions.jsonl", "key", "^_^", derived_from=["amenorira"])

    code, text = run("remove-source", "amenorira")

    assert code == 0
    # The description of cat_ears; a synonym and the description of watercolor; the name and both
    # categories of ^_^; the name and both categories of glassy.
    assert "消失的內容：9 項" in text
    assert "消失的詞彙：1 筆" in text
    assert "失去分類的詞彙：1 筆" in text
    assert "由它衍生、仍會保留的來源：wangjue520" in text
    assert "回答「是」" in text


def test_preview_changes_nothing(run, inputs, out):
    assert "correct" in run("remove-source", "tagcomplete")[1]  # the way to a category without the count source
    run("rebuild")
    before = contents(inputs), contents(out)

    assert run("remove-source", "amenorira")[0] == 0

    assert (contents(inputs), contents(out)) == before


def test_applied_removal(run, inputs, cache, out):
    run("rebuild")

    assert run("remove-source", "amenorira", "--apply")[0] == 0

    data = load(out)
    assert list(data.entries) == ["ek-000001", "ek-000002", "ek-000003"]
    assert data.retired == {"ek-000004", "ek-000005"}
    assert "amenorira" not in data.sources
    assert b"amenorira" not in b"".join(content for path, content in contents(out).items() if path != "sources.json")
    assert [row["status"] for row in rows_in(inputs / "selection.jsonl") if row["id"] == "ek-000005"] == ["retired"]
    # Not even the files of the removed source are needed any more.
    (cache / "amenorira-general.csv").unlink()
    code, text = run("rebuild")
    assert code == 0 and "新增 0 筆、變更 0 筆、移除 0 筆" in text
    assert run("remove-source", "amenorira")[0] == 1


def test_tag_falls_back_to_the_highest_count_that_is_left(run, inputs, cache, out):
    edit_snapshot(inputs, cache, "amenorira-general.csv", "glassy,0,,", "two_people,0,,,2000,\nglassy,0,,")
    edit_snapshot(inputs, cache, "tagdb-general-ja.csv", "bantu knots,", "two people,0,1500,,\nbantu knots,")
    edit_rows(inputs / "selection.jsonl", "key", "glassy", key="two_people")
    edit_rows(inputs / "decisions.jsonl", "key", "glassy", key="two_people")
    run("rebuild")
    before = load(out).entries["ek-000005"]

    assert "消失的詞彙：0 筆" in run("remove-source", "amenorira", "--apply")[1]

    after = load(out).entries["ek-000005"]
    values = [(entry["names"]["en"], entry["danbooru_tag"], entry["usage_count"]) for entry in (before, after)]
    assert [[(value["value"], value["source"]) for value in row] for row in values] == [
        [("two people", "amenorira"), ("two_people", "amenorira"), (2000, "amenorira")],
        [("two people", "tagdb-updater"), ("two_people", "tagdb-updater"), (1500, "tagdb-updater")],
    ]
    assert "新增 0 筆、變更 0 筆、移除 0 筆" in run("rebuild")[1]


def test_applied_removal_waits_for_decisions(run, inputs, out):
    run("rebuild")
    before = contents(out)
    edit_rows(inputs / "decisions.jsonl", "key", "^_^", derived_from=["amenorira"])

    code, text = run("remove-source", "amenorira", "--apply")

    assert code == 0 and "資料集尚未更新" in text and "review --kind category" in text
    assert contents(out) == before
    [item] = json.loads(run("review", "--json")[1])["items"]
    assert (item["kind"], item["id"]) == ("category", "ek-000003")


def test_failed_removal_restores_inputs(run, inputs, out):
    out.parent.write_text("a file in the place of the folder", encoding="utf-8")
    before = contents(inputs)

    code, text = run("remove-source", "amenorira", "--apply")

    assert code == 1 and "沒有變更" in text
    assert contents(inputs) == before


def test_removing_the_wiki_source_removes_its_local_file(run, out, tmp_path):
    assert run("fetch")[0] == 0
    wiki = tmp_path / ".local" / "wiki.jsonl"
    assert "invented wiki text" in wiki.read_text(encoding="utf-8")

    assert run("remove-source", "danbooru-wiki", "--apply")[0] == 0

    assert not wiki.exists()
    assert run("fetch")[0] == 0
    assert load(out, wiki).entries["ek-000003"]["descriptions"]["en"] is None


CATS, WATERCOLOUR, PERSON = "ek-000001", "ek-000002", "ek-000006"
STYLE = {
    ("families", None): ["drawing-painting"],
    ("visual_traits", "zh"): "顏色輕而透明。",
    ("visual_traits", "ja"): "色が淡く透ける。",
    ("visual_traits", "en"): "Light, transparent colour.",
    ("conditions", "zh"): ["看得見紙紋"],
    ("conditions", "ja"): ["紙の目が見える"],
    ("conditions", "en"): ["visible paper grain"],
}


@pytest.fixture
def recorded(run, inputs, tmp_path):
    """`run` with the sources of records, one creator, and a way to confirm every entry value of the core."""
    register = json.loads((inputs / "sources.json").read_text(encoding="utf-8"))
    for name in ("ekotoba-research", "comfyui-stylebook"):
        register["sources"].setdefault(name, {**register["sources"]["ekotoba"], "name": name})
    (inputs / "sources.json").write_text(json.dumps(register), encoding="utf-8")
    categories = json.loads((inputs / "categories.json").read_text(encoding="utf-8"))
    place = {"id": "creator", "name": {}, "holds": "", "subcategories": [{"id": "creator/film", "name": {}}]}
    categories["domains"].append({"id": "visual-creators", "name": {}, "categories": [place]})
    write(inputs / "categories.json", categories)
    row = {"id": PERSON, "key": "aoi example", "status": "selected", "reason": None, "core": False}
    add_rows(inputs / "selection.jsonl", row)
    add_rows(inputs / "decisions.jsonl", {
        "key": "aoi example", "domain": "visual-creators", "category": "creator", "subcategory": "creator/film",
        "source": "ekotoba", "origin": "ai", "derived_from": [],
    })
    name = {"id": PERSON, "field": "names", "language": "en", "by": "user", "value": "Aoi Example"}
    add_rows(inputs / "corrections.jsonl", name)
    (inputs / "records").mkdir()

    def confirm_core():
        batch = tmp_path / "core.jsonl"
        write(batch, *json.loads(run("review", "--kind", "core", "--json")[1])["items"])
        assert run("confirm", "--file", str(batch), "--by", "ai")[0] == 0

    return confirm_core


def place_watercolour_in_style(inputs):
    edit_rows(inputs / "decisions.jsonl", "key", "watercolor_(medium)", category="style", subcategory="style/medium")


def style_rows(entry_id=WATERCOLOUR):
    return [{"id": entry_id, "field": field, "language": language, "value": value} for (field, language), value in STYLE.items()]


def test_user_trait_correction_is_user_verified(run, recorded, inputs, out):
    run("rebuild")
    before = contents(out)
    zh, ja, en = (research(CATS, "visual_traits", language, f"trait {language}") for language in ("zh", "ja", "en"))
    write(inputs / "records" / "research.jsonl", zh, ja, en)
    write(inputs / "records" / "checks.jsonl", check(ja))
    write(inputs / "records" / "required.jsonl", {"id": CATS, "kind": "term"})
    recorded()

    code, text = run("rebuild")
    assert code == 1 and "未查證的必要紀錄內容：2 個欄位" in text and "review --kind record" in text
    assert contents(out) == before

    trait = ("correct", "cat ears", "visual_traits", "--by", "user", "--language")
    code, text = run(*trait, "zh", "--set", "頭上有貓耳。")
    assert code == 0 and "舊：trait zh（未查證）" in text and "新：頭上有貓耳。（人工修正）" in text
    assert run(*trait, "en", "--set", "trait en")[0] == 0  # accepting a text as it stands is a decision too
    assert "先前已經儲存" in run(*trait, "en", "--set", "trait en")[1]
    assert run("rebuild")[0] == 0
    traits = load(out).records[CATS]["visual_traits"]
    assert {language: (value["value"], value["verified_by"]) for language, value in traits.items()} == {
        "zh": ("頭上有貓耳。", "user"), "ja": ("trait ja", "ai"), "en": ("trait en", "user"),
    }

    code, text = run(*trait, "zh", "--set", "貓耳立著。")
    assert code == 0 and "變更 0 筆、移除 0 筆；紀錄新增 0 筆、變更 1 筆、移除 0 筆" in run("rebuild")[1]
    assert run(*trait, "zh", "--set", "頭上有貓耳。")[0] == 0

    assert "新：trait en（未查證）" in run(*trait, "en", "--undo")[1]
    assert rows_in(inputs / "records" / "corrections.jsonl") == [
        {"id": CATS, "field": "visual_traits", "language": "zh", "value": "頭上有貓耳。"}
    ]


def test_correction_of_background_and_original_name(run, recorded, inputs, out, tmp_path):
    batch = tmp_path / "batch.jsonl"
    texts = [(field, language) for field in ("visual_traits", "historical_background") for language in ("zh", "ja", "en")]
    write(batch, *(
        {"id": CATS, "field": field, "language": language, "value": f"{field} {language}"} for field, language in texts
    ))
    assert run("correct", "--file", str(batch), "--by", "user")[0] == 0
    name = ("correct", "cat ears", "original_name", "--by", "user", "--language")
    assert "新：가상 귀（人工修正）" in run(*name, "ko", "--set", "가상 귀")[1]
    code, text = run(*name, "fr", "--set", "Oreilles inventées")  # an entry has one original name
    assert code == 0 and "舊：가상 귀（人工修正）" in text
    write(batch, {"id": CATS, "field": "original_name", "language": "fr", "value": "Oreilles"})
    assert run("correct", "--file", str(batch), "--by", "user")[0] == 0
    assert run("rebuild")[0] == 0

    record = load(out).records[CATS]
    assert record["historical_background"]["ja"]["value"] == "historical_background ja"
    assert (record["original_name"]["value"], record["original_name"]["language"]) == ("Oreilles", "fr")

    assert "新：（無資料）" in run(*name, "fr", "--undo")[1]
    assert run("rebuild")[0] == 0 and load(out).records[CATS]["original_name"] is None


def test_quote_leaves_with_its_reference(run, recorded, inputs, out):
    rows = [research(CATS, "visual_traits", language, f"trait {language}") for language in ("zh", "ja")]
    write(inputs / "records" / "research.jsonl", *rows)
    write(inputs / "records" / "checks.jsonl", *map(check, rows))
    quote = source_quote(CATS)
    write(inputs / "records" / "source-quotes.jsonl", quote)
    trait = ("correct", "cat ears", "visual_traits", "--by", "user", "--language")

    assert run(*trait, "zh", "--set", "頭上有貓耳。")[0] == 0
    assert run("rebuild")[0] == 0
    # The Japanese text still cites the page.
    assert [item["quote"] for item in load(out).records[CATS]["source_quotes"]] == ["髪が明るく光る。"]
    assert run("review", "--kind", "quote") == (0, "沒有需要你決定的項目\n")

    assert run(*trait, "ja", "--set", "頭に猫の耳がある。")[0] == 0
    code, text = run("rebuild")
    assert code == 0 and "需要你決定：1 項" in text
    assert load(out).records[CATS]["source_quotes"] == []
    report = json.loads(run("review", "--kind", "quote", "--json")[1])
    assert report["items"] == [{"kind": "quote", "id": CATS, "name": "貓耳", "quote": quote}]
    text = run("review", "--kind", "quote")[1]
    assert "ek-000001 貓耳 visual_traits https://ja.example.org/page：髪が明るく光る。" in text


def test_paraphrase_left_out_is_named_with_its_reason(run, recorded, inputs, out):
    row = research(CATS, "visual_traits", "ja", "trait ja")
    write(inputs / "records" / "research.jsonl", row)
    write(inputs / "records" / "checks.jsonl", check(row))
    write(inputs / "records" / "source-quotes.jsonl", banned_page(CATS))
    path = inputs / "records" / "source-paraphrases.jsonl"

    def left_out():
        assert run("rebuild")[0] == 0
        assert load(out).records[CATS]["source_paraphrase"] == []
        [item] = json.loads(run("review", "--kind", "paraphrase", "--json")[1])["items"]
        return item

    unchecked = source_paraphrase(CATS, check=None)
    write(path, unchecked)
    assert left_out() == {
        "kind": "paraphrase", "id": CATS, "name": "貓耳", "reason": "還沒有檢查", "paraphrase": unchecked,
    }
    text = run("review", "--kind", "paraphrase")[1]
    assert "ek-000001 貓耳 visual_traits https://ja.example.org/page：光を受けた髪は明るい。\n    原因：還沒有檢查" in text

    write(path, source_paraphrase(CATS))
    assert run("rebuild")[0] == 0 and len(load(out).records[CATS]["source_paraphrase"]) == 1
    trait = ("correct", "cat ears", "visual_traits", "--by", "user", "--language", "ja")
    assert run(*trait, "--set", "頭に猫の耳がある。")[0] == 0  # the text of the user cites no page
    assert left_out()["reason"] == "欄位中已查證的內容沒有引用這個頁面"


def test_ai_cannot_replace_user_trait(run, recorded, inputs, out, tmp_path):
    trait = (CATS, "visual_traits", "--language", "zh")
    assert run("correct", *trait, "--set", "頭上有貓耳。", "--by", "user")[0] == 0
    batch = tmp_path / "batch.jsonl"
    write(batch, {"id": CATS, "field": "visual_traits", "language": "zh", "value": "AI"})
    before = contents(inputs)

    for command in (
        ["correct", *trait, "--set", "AI"], ["correct", *trait, "--undo"], ["correct", "--file", str(batch)],
        ["confirm", *trait, "--value", "頭上有貓耳。"],
    ):
        code, text = run(*command, "--by", "ai")
        assert code == 1 and "visual_traits" in text and "紀錄" in text
        assert contents(inputs) == before

    row = research(CATS, "visual_traits", "zh", "AI")
    write(inputs / "records" / "research.jsonl", row)
    write(inputs / "records" / "checks.jsonl", check(row))
    assert run("rebuild")[0] == 0
    trait = load(out).records[CATS]["visual_traits"]["zh"]
    assert (trait["value"], trait["verified_by"]) == ("頭上有貓耳。", "user")


def test_review_tells_why_a_required_value_is_unverified(run, recorded, inputs):
    place_watercolour_in_style(inputs)
    assert run("correct", CATS, "secondary_categories", "--add", "style/medium", "--by", "user")[0] == 0
    unchecked, stale, failed, one_host = (
        research(WATERCOLOUR, "visual_traits", "zh", "未檢查"),
        research(WATERCOLOUR, "visual_traits", "ja", "変更後"),
        research(WATERCOLOUR, "visual_traits", "en", "Unsupported."),
        research(WATERCOLOUR, "conditions", "en", ["visible grain"], references=[page("ja")]),
    )
    link = research(WATERCOLOUR, "creators", None, PERSON)
    name = research(WATERCOLOUR, "original_name", "ko", "가상 수채", origin_language="ko")
    write(inputs / "records" / "research.jsonl", unchecked, stale, failed, one_host, link, name)
    write(
        inputs / "records" / "checks.jsonl", check({**stale, "value": "変更前"}),
        check(failed, result="unsupported", reason="No page says so."), check(one_host), check(link),
        check(name),
    )
    write(inputs / "stylebook.jsonl", {"key": "wash", "kind": "style", "name": "wash", "traits": "Washes."})
    write(inputs / "records" / "stylebook-decisions.jsonl", {
        "key": "wash", "id": WATERCOLOUR, "families": ["drawing-painting"],
        "conditions": {"zh": ["紙紋"], "ja": ["紙の目"], "en": ["paper grain"]}, "derived_from": ["comfyui-stylebook"],
        "techniques": [CATS],
    })
    write(inputs / "records" / "required.jsonl", {"id": WATERCOLOUR, "kind": "style"})

    report = json.loads(run("review", "--kind", "record", "--json")[1])

    assert report["counts"]["record"] == report["total"] == 15  # twelve of the style, three of its creator
    items = {(item["id"], item["field"], item["language"]): item for item in report["items"]}
    assert items[WATERCOLOUR, "visual_traits", "en"] == {
        "kind": "record", "id": WATERCOLOUR, "name": "水彩", "field": "visual_traits", "language": "en",
        "value": "Unsupported.", "source": "ekotoba-research",
        "reason": "檢查結果是 unsupported：No page says so.",
    }
    for slot, reason in {
        ("families", None): "由 AI 判斷", ("conditions", "en"): "獨立來源不足", ("visual_traits", "zh"): "還沒有對照來源檢查",
        ("visual_traits", "ja"): "檢查後已改變", ("conditions", "zh"): "由 AI 判斷",
        ("techniques", None): "由 AI 判斷",
        ("original_name", "ko"): "沒有以該語言寫成的頁面", ("historical_background", "ja"): "沒有這項內容",
    }.items():
        assert reason in items[WATERCOLOUR, *slot]["reason"]
    assert items[PERSON, "visual_traits", "ja"]["value"] is None

    text = run("review", "--kind", "record")[1]
    assert "ek-000002 水彩 visual_traits en：Unsupported.（未查證）\n    原因：檢查結果是 unsupported" in text


def test_correction_of_a_whole_style_and_its_lists(run, recorded, inputs, out, tmp_path):
    batch = tmp_path / "batch.jsonl"
    name = {"id": CATS, "field": "names", "language": "ja", "value": "ねこみみ"}
    write(batch, name, *({**row, "note": "ignored"} for row in style_rows()))

    code, text = run("correct", "--file", str(batch), "--by", "user")

    assert code == 0 and "已儲存 8 項修正（使用者）" in text
    assert "已儲存 0 項" in run("correct", "--file", str(batch), "--by", "user")[1]
    families = ("correct", WATERCOLOUR, "families", "--by", "user")
    assert "新：photography、drawing-painting（人工修正）" in run(*families, "--add", "photography")[1]
    assert "新：photography（人工修正）" in run(*families, "--remove", "drawing-painting")[1]
    grain = ("correct", WATERCOLOUR, "conditions", "--language", "zh", "--by", "user")
    assert "新：看得見紙紋、水痕（人工修正）" in run(*grain, "--add", "水痕")[1]
    write(batch, *({**row, "value": []} for row in style_rows() if row["field"] == "conditions"))
    assert run("correct", "--file", str(batch), "--by", "user")[0] == 0
    assert "先前已經儲存" in run(*grain, "--empty")[1]
    assert run("correct", WATERCOLOUR, "creators", "--add", PERSON, "--by", "user")[0] == 0
    techniques = ("correct", WATERCOLOUR, "techniques", "--by", "user")
    code, text = run(*techniques, "--add", CATS)
    assert code == 1 and f"{CATS} is no technique" in text
    assert run("correct", CATS, "secondary_categories", "--add", "style/medium", "--by", "user")[0] == 0
    assert f"新：{CATS}（人工修正）" in run(*techniques, "--add", CATS)[1]
    creations = ("correct", PERSON, "created", "--by", "user")
    batch_rows = [("role", ["inventor"]), ("created", [CATS])]
    write(batch, *({"id": PERSON, "field": field, "language": None, "value": value} for field, value in batch_rows))
    assert run("correct", "--file", str(batch), "--by", "user")[0] == 0
    assert run(*creations, "--add", WATERCOLOUR)[0] == 0
    assert run("rebuild")[0] == 0
    data = load(out)
    assert [link["value"] for link in data.records[PERSON]["created"]] == sorted([CATS, WATERCOLOUR])
    record = data.records[WATERCOLOUR]
    assert record["families"]["value"] == ["photography"] and record["conditions"]["zh"]["value"] == []
    assert [link["value"] for link in record["creators"]] == [PERSON]
    assert [link["value"] for link in record["techniques"]] == [CATS]
    assert "新：（無資料）" in run(*techniques, "--empty")[1]
    region = run("correct", "ek-000003", "regional_form_of", "--add", "ek-000005", "--by", "user")
    assert "新：ek-000005（人工修正）" in region[1]
    assert data.entries[CATS]["names"]["ja"]["value"] == "ねこみみ"


COMBO = "ek-000007"
PERIOD = {"name": "平安", "from": 794, "to": 1185, "region": "japan", "kind": "in-use", "years_from": "period-table"}
MEMBER = [{"colour": None, "wording": "蘇芳", "role": None}]


@pytest.fixture
def colour(run, inputs):
    """`run` with one colour combination whose period, region, readings and set are researched; the period unchecked."""
    register = json.loads((inputs / "sources.json").read_text(encoding="utf-8"))
    register["sources"]["ekotoba-research"] = {**register["sources"]["ekotoba"], "name": "ekotoba-research"}
    (inputs / "sources.json").write_text(json.dumps(register), encoding="utf-8")
    categories = json.loads((inputs / "categories.json").read_text(encoding="utf-8"))
    cultures = ("chinese", "japanese", "korean", "european", "cross-cultural")
    categories["domains"][0]["categories"].append({
        "id": "colour-combination", "name": {}, "holds": "colours",
        "subcategories": [{"id": f"colour-combination/{culture}", "name": {}} for culture in cultures],
    })
    write(inputs / "categories.json", categories)
    write(inputs / "colour-tables.json", {
        "regions": [
            {"id": "japan", "name": {"zh": "日本", "en": "Japan"}, "within": None},
            {"id": "korea", "name": {"zh": "韓國", "en": "Korea"}, "within": None},
        ],
        "periods": [{
            "id": "japan-heian", "name": {"zh": "平安"}, "region": "japan", "from": 794, "to": 1185,
            "source": "https://ja.example.org/heian",
        }],
    })
    add_rows(inputs / "selection.jsonl", {"id": COMBO, "key": "red over sappan", "status": "selected", "reason": None, "core": False})
    add_rows(inputs / "decisions.jsonl", {
        "key": "red over sappan", "domain": "visual-basics", "category": "colour-combination",
        "subcategory": "colour-combination/japanese", "source": "ekotoba", "origin": "ai", "derived_from": [],
    })
    name = {"id": COMBO, "field": "names", "language": "en", "by": "user", "value": "red over sappan"}
    add_rows(inputs / "corrections.jsonl", name)
    (inputs / "records").mkdir()
    period, region, ja, zh, account = (
        research(COMBO, "periods", None, PERIOD),
        research(COMBO, "regions", None, "japan"),
        research(COMBO, "readings", "ja", "すいさい"),
        research(COMBO, "readings", "zh", "水彩"),
        research(COMBO, "colour_sets", None, MEMBER),
    )
    write(inputs / "records" / "research.jsonl", period, region, ja, zh, account)
    write(inputs / "records" / "checks.jsonl", check(region), check(ja), check(zh), check(account))


@pytest.mark.parametrize(
    ("field", "action"),
    [
        ("periods", "--add"), ("periods", "--set"), ("periods", "--remove"),
        ("colour_sets", "--add"), ("colour_sets", "--set"), ("colour_sets", "--remove"),
    ],
)
def test_structured_colour_list_refuses_item_changes(run, colour, inputs, field, action):
    before = contents(inputs)

    code, text = run("correct", COMBO, field, action, "x", "--by", "user")

    assert code == 1
    assert f"{field} 的項目有好幾個部分，指令只能用 --empty；其他修正要寫入 records/corrections.jsonl" in text
    assert contents(inputs) == before


def test_structured_colour_list_empties_only_by_the_user(run, colour, inputs, out):
    before = contents(inputs)
    code, text = run("correct", COMBO, "periods", "--empty", "--by", "ai")
    assert code == 1 and "periods 是紀錄的內容，只有使用者能修正或撤回" in text
    assert contents(inputs) == before

    code, text = run("correct", COMBO, "periods", "--empty", "--by", "user")
    assert code == 0
    assert f"舊：{json.dumps(PERIOD, ensure_ascii=False)}（未查證）" in text and "新：（無資料）" in text
    code, text = run("correct", COMBO, "colour_sets", "--empty", "--by", "user")
    assert code == 0
    assert f"舊：{json.dumps(MEMBER[0], ensure_ascii=False)}（已查證，AI 依來源核對）" in text
    assert "新：（無資料）" in text
    assert rows_in(inputs / "records" / "corrections.jsonl") == [
        {"id": COMBO, "field": "colour_sets", "language": None, "value": []},
        {"id": COMBO, "field": "periods", "language": None, "value": []},
    ]
    assert run("rebuild")[0] == 0
    record = load(out).records[COMBO]
    assert record["periods"] == [] and record["colour_sets"] == []


def test_region_list_correction_of_a_colour(run, colour, inputs, out):
    regions = ("correct", COMBO, "regions", "--by", "user")
    code, text = run(*regions, "--add", "korea")
    assert code == 0 and "舊：japan（已查證，AI 依來源核對）" in text
    assert "新：japan（人工修正）、korea（人工修正）" in text
    code, text = run(*regions, "--remove", "korea")
    assert code == 0 and "舊：japan（人工修正）、korea（人工修正）" in text and "新：japan（人工修正）" in text
    code, text = run(*regions, "--remove", "france")
    assert code == 1 and "清單中沒有這個項目：france" in text
    assert run("rebuild")[0] == 0
    record = load(out).records[COMBO]
    assert [(region["value"], region["verified_by"]) for region in record["regions"]] == [("japan", "user")]


def test_reading_correction_touches_its_language_only(run, colour, inputs, out):
    readings = ("correct", COMBO, "readings", "--by", "user", "--language")
    code, text = run(*readings, "ja", "--add", "あか")
    assert code == 0 and "舊：すいさい（已查證，AI 依來源核對）" in text
    assert "新：あか（人工修正）、すいさい（人工修正）" in text
    assert run("rebuild")[0] == 0
    record = load(out).records[COMBO]
    assert [(reading["language"], reading["value"], reading["verified_by"]) for reading in record["readings"]] == [
        ("zh", "水彩", "ai"), ("ja", "あか", "user"), ("ja", "すいさい", "user"),
    ]
    assert [reading["value"] for reading in _record_values(record, "readings", "ja")] == ["あか", "すいさい"]
    assert _record_values(record, "readings", "ko") == []


def test_reading_correction_in_korean_is_accepted(run, colour, inputs, out):
    """A ko reading can be corrected on the command line: ko is one of the readings languages (READING_LANGUAGES)."""
    code, text = run("correct", COMBO, "readings", "--by", "user", "--language", "ko", "--add", "ppalkan-saek")
    assert code == 0, text
    assert run("rebuild")[0] == 0
    record = load(out).records[COMBO]
    assert [reading["value"] for reading in _record_values(record, "readings", "ko")] == ["ppalkan-saek"]


def test_readings_correction_in_an_unknown_language_names_the_valid_ones(run, colour, tmp_path):
    """A readings correction in a language outside the readings languages names them instead of asking for --language."""
    batch = tmp_path / "batch.jsonl"
    write(batch, {"id": COMBO, "field": "readings", "language": "en", "value": "watercolour"})
    code, text = run("correct", "--file", str(batch), "--by", "user")
    assert code == 1 and "readings 的語言代碼只能是：zh、ja、ko" in text


@pytest.mark.parametrize(
    ("arguments", "named"),
    [
        ([WATERCOLOUR, "visual_traits", "--set", "x"], "--language"),
        ([WATERCOLOUR, "original_name", "--set", "x"], "--language"),
        ([WATERCOLOUR, "original_name", "--language", "ja", "--set", "x"], "--language"),
        ([CATS, "historical_background", "--language", "zh", "--set", "x"], "historical_background ja"),
        ([WATERCOLOUR, "families", "--language", "zh", "--add", "photography"], "--language"),
        ([WATERCOLOUR, "era", "--set", "both"], "era"),
        ([WATERCOLOUR, "visual_traits", "--language", "zh", "--empty"], "visual_traits"),
        ([WATERCOLOUR, "families", "--set", "photography"], "--add"),
        ([WATERCOLOUR, "families", "--remove", "photography"], "photography"),
        ([WATERCOLOUR, "creators", "--add", CATS], CATS),
        ([WATERCOLOUR, "creators", "--undo"], WATERCOLOUR),
        (["ek-000099", "families", "--add", "photography"], "ek-000099"),
        ([CATS, "families", "--add", "photography"], CATS),
    ],
    ids=["no-language", "original-name-without-language", "original-name-in-japanese", "half-a-background",
         "needless-language", "unknown-field", "text-emptied", "list-set", "item-not-in-list",
         "creator-is-none", "nothing-to-undo", "unknown-id", "half-a-style"],
)
def test_record_correction_that_cannot_be_applied_is_refused(run, recorded, inputs, arguments, named):
    write(inputs / "records" / "corrections.jsonl", *style_rows())
    before = contents(inputs)

    code, text = run("correct", *arguments, "--by", "user")

    assert code == 1 and named in text
    assert contents(inputs) == before


def test_removed_source_takes_its_record_values(run, recorded, inputs, out):
    place_watercolour_in_style(inputs)
    write(inputs / "stylebook.jsonl", {"key": "wash", "kind": "style", "name": "wash", "traits": "Washes."})
    write(inputs / "records" / "stylebook-decisions.jsonl", {
        "key": "wash", "id": WATERCOLOUR, "families": ["drawing-painting"], "conditions": None,
        "derived_from": ["comfyui-stylebook"],
    })
    write(
        inputs / "records" / "research.jsonl",
        research(CATS, "visual_traits", "en", "Derived.", derived_from=["comfyui-stylebook"]),
        research(CATS, "visual_traits", "zh", "保留"),
    )
    recorded()
    assert run("rebuild")[0] == 0
    before = contents(inputs), contents(out)

    code, text = run("remove-source", "comfyui-stylebook")
    # Families and the trait of the style; one trait of the term.
    assert code == 0 and "消失的紀錄內容：3 項" in text and "消失的紀錄：1 筆" in text
    assert (contents(inputs), contents(out)) == before

    assert run("remove-source", "comfyui-stylebook", "--apply")[0] == 0
    assert not (inputs / "stylebook.jsonl").exists()
    records = load(out).records
    assert records.keys() == {CATS} and records[CATS]["visual_traits"]["en"] is None
    assert run("rebuild")[0] == 0


def test_removed_book_leaves_the_texts_that_cite_it(run, recorded, inputs, out):
    source, isbn = "book-onnanoko-no-kamigata", "9784758012270"
    cited = book(isbn=isbn)
    name = {"value": "ねこみみ髪", "source": source, "url": cited["url"]}
    add_rows(inputs / "design-words.jsonl", {"key": "cat ears", "synonyms": {"ja": [name]}})
    row = research(CATS, "visual_traits", "en", "Ears of a cat.", references=[cited, page("en")])
    write(inputs / "records" / "research.jsonl", row)
    write(inputs / "records" / "checks.jsonl", check(row))
    assert run("rebuild")[0] == 0
    before = contents(inputs), contents(out)
    trait = load(out).records[CATS]["visual_traits"]["en"]
    assert trait["verified_by"] == "ai" and cited in trait["references"]

    code, text = run("remove-source", source)
    assert code == 0 and "消失的內容：1 項" in text and "消失的紀錄內容" not in text
    assert (contents(inputs), contents(out)) == before

    assert run("remove-source", source, "--apply")[0] == 0
    assert run("rebuild")[0] == 0
    assert load(out).records[CATS]["visual_traits"]["en"] == trait
    for other in (book(), book(isbn=isbn, language="zh")):
        write(inputs / "records" / "research.jsonl", {**row, "references": [other]})
        assert run("rebuild")[0] == 1


def test_failed_removal_restores_the_stylebook(run, recorded, inputs, out):
    write(inputs / "stylebook.jsonl", {"key": "wash", "kind": "style", "name": "wash", "traits": "Washes."})
    write(inputs / "records" / "stylebook-decisions.jsonl", {"key": "wash", "omitted": "a technique"})
    out.parent.write_text("a file in the place of the folder", encoding="utf-8")
    before = contents(inputs)

    assert run("remove-source", "comfyui-stylebook", "--apply")[0] == 1
    assert contents(inputs) == before


def test_failed_download_keeps_dataset(run, cache, out):
    run("rebuild")
    before = contents(out)
    good = (cache / "boorutan.csv").read_bytes()
    (cache / "boorutan.csv").write_text("damaged", encoding="utf-8")

    def unreachable(url):
        raise URLError("unreachable")

    code, text = run("fetch", download=unreachable)
    assert code == 1
    assert "boorutan" in text and "沒有變更" in text and "重試" in text
    assert contents(out) == before

    assert run("fetch", download=lambda url: good)[0] == 0
    assert (cache / "boorutan.csv").read_bytes() == good


@pytest.mark.parametrize(
    "argv",
    [
        [],
        ["publish"],
        ["remove-source"],
        ["correct", "ek-000001", "names", "--by", "user"],
        ["correct", "ek-000001", "names", "--language", "zh", "--set", "x"],
        ["correct", "--file", "x", "--set", "x", "--by", "ai"],
        ["drop"],
        ["review", "--kind", "other"],
        ["confirm", "ek-000001"],
        ["confirm", "--by", "ai"],
        ["confirm", "--by", "ai", "--file", "x", "--usage-counts"],
    ],
    ids=" ".join,
)
def test_incomplete_command_shows_usage(run, argv):
    code, text = run(*argv)
    assert code == 2 and text.startswith("用法：")


def test_command_starts_outside_the_test_setup():
    """And writes UTF-8 where another encoding is usual."""
    environment = {name: content for name, content in os.environ.items() if name != "PYTHONPATH"}
    result = subprocess.run(
        [sys.executable, "-m", "pipeline.maintain"],
        cwd=Path(__file__).parents[1], env={**environment, "PYTHONIOENCODING": "cp950"}, capture_output=True, encoding="utf-8",
    )
    assert result.returncode == 2 and result.stdout.startswith("用法：")
