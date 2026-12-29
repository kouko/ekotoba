"""Tests for `pipeline.maintain add-words` and the cross-host enrich-lexicon dev skill."""

import json
import os
from pathlib import Path

import pytest

from ekotoba.dataset import load
from pipeline import maintain
from pipeline.selection import list_candidates
from test_build import contents
from test_build_changes import edit_json
from test_records import page
from test_sources import cache, edit_rows, inputs, rows_in, write  # noqa: F401 (cache and inputs are fixtures)
from test_type_records import STOCK, only_chinese, part

ROOT = Path(__file__).parents[1]
DEV_SKILL = ROOT / ".agents" / "skills" / "enrich-lexicon" / "SKILL.md"
CLAUDE_LINK = ROOT / ".claude" / "skills" / "enrich-lexicon"


def _make_inputs(tmp_path):
    inputs = tmp_path / "inputs"
    records = inputs / "records"
    records.mkdir(parents=True)
    (inputs / "categories.json").write_text(
        json.dumps(
            {
                "domains": [
                    {
                        "id": "visual-basics",
                        "categories": [
                            {
                                "id": "objects",
                                "subcategories": [{"id": "objects/furniture"}],
                            }
                        ],
                    }
                ]
            },
            ensure_ascii=False,
        ),
        encoding="utf-8",
    )
    (inputs / "style-terms.jsonl").write_text(
        json.dumps({"key": "existing_chair"}, ensure_ascii=False) + "\n",
        encoding="utf-8",
    )
    (inputs / "design-words.jsonl").write_text("", encoding="utf-8")
    (inputs / "selection.jsonl").write_text(
        json.dumps({"id": "ek-000010", "key": "existing_chair", "status": "selected", "reason": None, "core": False})
        + "\n",
        encoding="utf-8",
    )
    (inputs / "decisions.jsonl").write_text("", encoding="utf-8")
    (records / "research.jsonl").write_text("", encoding="utf-8")
    return inputs


def _write_jsonl(path, rows):
    path.write_text("\n".join(json.dumps(r, ensure_ascii=False) for r in rows) + "\n", encoding="utf-8")


def _read_jsonl(path):
    return [json.loads(line) for line in path.read_text(encoding="utf-8").splitlines() if line.strip()]


def test_add_words_adds_web_and_book_enriches_and_skips(tmp_path, capsys):
    inputs = _make_inputs(tmp_path)
    batch = tmp_path / "batch.jsonl"
    _write_jsonl(
        batch,
        [
            {
                "key": "furniture:karimoku_k_chair",
                "subcategory": "objects/furniture",
                "names": {"zh": "Karimoku K 椅", "ja": "カリモク60 Kチェア"},
                "visual_traits": {"zh": "細窄木質扶手配深綠莫凱特絨面拉釦靠背"},
                "references": [{"title": "Karimoku 60", "url": "https://www.karimoku60.com/", "language": "ja"}],
            },
            {
                "key": "furniture:book_chair",
                "subcategory": "objects/furniture",
                "source": "book-sample",
                "names": {"ja": "図鑑の椅子"},
                "visual_traits": {"ja": "背もたれが曲線状の木製椅子"},
                "references": [{"title": "Sample Book", "url": "urn:isbn:9784000000000#page=42", "language": "ja"}],
            },
            {
                "key": "existing_chair",
                "subcategory": "objects/furniture",
                "names": {"zh": "既有椅子"},
                "visual_traits": {"zh": "四腳木椅"},
                "references": [{"title": "Ref", "url": "https://example.com/chair", "language": "zh"}],
            },
        ],
    )

    code = maintain.main(["add-words", str(batch), "--no-rebuild"], inputs=inputs, cache=tmp_path, out=tmp_path / "out")
    assert code == 0
    out = capsys.readouterr().out
    assert "新增 2 筆" in out
    assert "補外形 1 筆" in out

    sel = _read_jsonl(inputs / "selection.jsonl")
    assert [r["id"] for r in sel] == ["ek-000010", "ek-000011", "ek-000012"]
    research = _read_jsonl(inputs / "records" / "research.jsonl")
    assert len(research) == 3

    # Re-running the same batch skips all 3 entries.
    code = maintain.main(["add-words", str(batch), "--no-rebuild"], inputs=inputs, cache=tmp_path, out=tmp_path / "out")
    assert code == 0
    out2 = capsys.readouterr().out
    assert "跳過 3 筆" in out2
    assert len(_read_jsonl(inputs / "selection.jsonl")) == 3


def test_add_words_rejects_invalid_batch_without_writing(tmp_path):
    inputs = _make_inputs(tmp_path)
    before_sel = (inputs / "selection.jsonl").read_text(encoding="utf-8")
    batch = tmp_path / "bad.jsonl"
    _write_jsonl(
        batch,
        [
            {
                "key": "furniture:good",
                "subcategory": "objects/furniture",
                "names": {"zh": "好詞"},
                "visual_traits": {"zh": "木頭椅"},
                "references": [{"url": "https://example.com/a", "language": "zh"}],
            },
            {
                "key": "furniture:bad_sub",
                "subcategory": "objects/nope",
                "names": {"zh": "壞子分類"},
                "visual_traits": {"zh": "木頭椅"},
                "references": [{"url": "https://example.com/b", "language": "zh"}],
            },
        ],
    )
    code = maintain.main(["add-words", str(batch), "--no-rebuild"], inputs=inputs, cache=tmp_path, out=tmp_path / "out")
    assert code != 0
    assert (inputs / "selection.jsonl").read_text(encoding="utf-8") == before_sel


def test_add_words_writes_historical_background_research_rows(tmp_path, capsys):
    inputs = _make_inputs(tmp_path)
    batch = tmp_path / "background.jsonl"
    _write_jsonl(
        batch,
        [
            {
                "key": "furniture:karimoku_k_chair",
                "subcategory": "objects/furniture",
                "names": {"zh": "Karimoku K 椅", "ja": "カリモク60 Kチェア"},
                "visual_traits": {"zh": "細窄木質扶手配深綠莫凱特絨面拉釦靠背"},
                "historical_background": {
                    "zh": "1960年代日本量產家具的代表作品。",
                    "ja": "1960年代の日本の量産家具を代表する一脚。",
                    "en": "A representative piece of 1960s Japanese mass-produced furniture.",
                },
                "references": [{"title": "Karimoku 60", "url": "https://www.karimoku60.com/", "language": "ja"}],
            },
        ],
    )

    code = maintain.main(["add-words", str(batch), "--no-rebuild"], inputs=inputs, cache=tmp_path, out=tmp_path / "out")
    assert code == 0
    assert "新增 1 筆" in capsys.readouterr().out

    research = _read_jsonl(inputs / "records" / "research.jsonl")
    assert [r["field"] for r in research].count("visual_traits") == 1
    background = [r for r in research if r["field"] == "historical_background"]
    assert [(r["id"], r["language"], r["value"]) for r in background] == [
        ("ek-000011", "zh", "1960年代日本量產家具的代表作品。"),
        ("ek-000011", "ja", "1960年代の日本の量産家具を代表する一脚。"),
        ("ek-000011", "en", "A representative piece of 1960s Japanese mass-produced furniture."),
    ]
    assert [r["origin_language"] for r in background] == ["zh", "ja", "en"]
    assert all(r["derived_from"] == [] and r["origin_language_note"] is None for r in background)
    assert all(r["references"][0]["url"] == "https://www.karimoku60.com/" for r in background)


def test_add_words_enriches_only_missing_background_for_existing_key(tmp_path, capsys):
    inputs = _make_inputs(tmp_path)
    research_path = inputs / "records" / "research.jsonl"
    _write_jsonl(
        research_path,
        [
            {
                "id": "ek-000010",
                "field": "visual_traits",
                "language": "zh",
                "value": "既有四腳木椅",
                "derived_from": [],
                "origin_language": "zh",
                "references": [
                    {"title": "既有來源", "url": "https://example.com/old", "language": "zh", "retrieved": "2026-01-01"}
                ],
                "origin_language_note": None,
            },
        ],
    )
    batch = tmp_path / "background.jsonl"
    _write_jsonl(
        batch,
        [
            {
                "key": "existing_chair",
                "subcategory": "objects/furniture",
                "names": {"zh": "既有椅子"},
                "visual_traits": {"zh": "不應覆蓋的新外形"},
                "historical_background": {
                    "zh": "木椅的歷史背景。",
                    "ja": "木椅子の歴史的背景。",
                    "en": "The chair's historical background.",
                },
                "references": [{"title": "Ref", "url": "https://example.com/chair", "language": "zh"}],
            },
        ],
    )

    code = maintain.main(["add-words", str(batch), "--no-rebuild"], inputs=inputs, cache=tmp_path, out=tmp_path / "out")
    assert code == 0
    assert "補外形 1 筆" in capsys.readouterr().out

    research = _read_jsonl(research_path)
    assert [(r["field"], r["language"], r["value"]) for r in research] == [
        ("visual_traits", "zh", "既有四腳木椅"),
        ("historical_background", "zh", "木椅的歷史背景。"),
        ("historical_background", "ja", "木椅子の歴史的背景。"),
        ("historical_background", "en", "The chair's historical background."),
    ]

    # A rerun with different background text skips the key and replaces nothing.
    _write_jsonl(
        batch,
        [
            {
                "key": "existing_chair",
                "subcategory": "objects/furniture",
                "names": {"zh": "既有椅子"},
                "visual_traits": {"zh": "不應覆蓋的新外形"},
                "historical_background": {
                    "zh": "不應覆蓋的背景。",
                    "ja": "上書きしない背景。",
                    "en": "Background that must not overwrite.",
                },
                "references": [{"title": "Ref", "url": "https://example.com/chair", "language": "zh"}],
            },
        ],
    )
    code = maintain.main(["add-words", str(batch), "--no-rebuild"], inputs=inputs, cache=tmp_path, out=tmp_path / "out")
    assert code == 0
    assert "跳過 1 筆" in capsys.readouterr().out
    assert _read_jsonl(research_path) == research


def test_enrich_lexicon_dev_skill_and_symlink():
    assert DEV_SKILL.is_file()
    assert CLAUDE_LINK.is_symlink()
    assert os.readlink(CLAUDE_LINK) == "../../.agents/skills/enrich-lexicon"
    assert CLAUDE_LINK.resolve() == DEV_SKILL.parent.resolve()

    text = DEV_SKILL.read_text(encoding="utf-8")
    assert "maintain add-words" in text
    assert "urn:isbn:" in text
    assert "subagent" in text.lower()
    assert "2 consecutive batches" in text
    assert "historical_background" in text
    assert "donmai.us" in text
    assert "pixiv.net" in text
    assert "Mode 1" in text
    assert "Mode 2" in text


# Types. All words, texts and pages here are invented.

CAT = "ek-000001"  # a word of another domain, whose Chinese and English names come from tag lists
EVIDENCE = {"language": "zh", "value": "type:bad", "verdict": "unsettled", "references": []}


def checked(value, *independent, **changes):
    """A part that a second AI compared with its pages; the importer adds the hash."""
    return part(value, check={"result": "supported", "independent": list(independent), "reason": None}, **changes)


def typed_row(key, type_changes=None, **changes):
    """A row with an origin and a type that has one text."""
    nothing = only_chinese(None)
    content = {
        "roles": [], "genres": [], "personality": only_chinese(part("沉著。")), "looks": [], "variations": nothing,
        "expectation": nothing, "broader": [], "similar": [], **(type_changes or {}),
    }
    row = {"key": key, "names": {"zh": key}, "references": [page("ja")], "origins": ["general"], "type": content}
    return {**row, **changes}


@pytest.fixture
def add(inputs, cache, tmp_path, capsys):  # noqa: F811
    """Import rows into inputs that have the domain of the types, and return the code and output."""
    edit_json(inputs / "categories.json", lambda content: content["domains"].append(STOCK))
    more = [{"id": f"any/{name}", "name": {}} for name in ("first", "second")]
    edit_json(inputs / "categories.json", lambda content: content["domains"][0]["categories"][0]["subcategories"].extend(more))
    edit_rows(inputs / "decisions.jsonl", "key", "cat_ears", secondary_categories=["any/first", "any/second"])
    places = {"inputs": inputs, "cache": cache, "out": tmp_path / "built" / "data", "local_wiki": tmp_path / "wiki.jsonl"}
    assert maintain.main(["rebuild"], **places) == 0

    def add(*rows, options=()):
        write(tmp_path / "batch.jsonl", *rows)
        capsys.readouterr()
        code = maintain.main(["add-words", str(tmp_path / "batch.jsonl"), *options], **places)
        return code, capsys.readouterr().out

    return add


def test_type_on_an_existing_word_keeps_its_id_names_and_home(add, inputs, tmp_path):  # noqa: F811
    out = tmp_path / "built" / "data"
    before = load(out).entries
    row = typed_row(
        "type:cat", id=CAT, origins=["wuxia-stage", "general"],
        names={"zh": "另一個名稱", "en": "Cat Ears"}, synonyms={"zh": ["貓耳人", before[CAT]["names"]["zh"]["value"]]},
    )

    code, text = add(row)

    assert code == 0 and "補角色典型 1 筆" in text
    assert "另一個名稱" in text  # the word has a Chinese name, so this one is only reported
    dataset = load(out)
    entry = dataset.entries[CAT]
    assert dataset.entries.keys() == before.keys() and dataset.types.keys() == {CAT}
    changed = {"secondary_categories", "synonyms", "search_forms"}
    assert {name: entry[name] for name in entry.keys() - changed} == {
        name: before[CAT][name] for name in entry.keys() - changed
    }
    added = [value["value"] for value in entry["synonyms"]["zh"] if value not in before[CAT]["synonyms"]["zh"]]
    assert added == ["貓耳人"]
    assert [value["value"] for value in entry["secondary_categories"]] == [
        "any/first", "any/second", "stock-character/general", "stock-character/wuxia-stage",
    ]

    stored = contents(inputs)
    code, text = add(row)
    assert code == 0 and "跳過 1 筆" in text
    assert contents(inputs) == stored


def test_new_types_keep_the_pages_and_check_of_each_value(add, inputs, tmp_path):  # noqa: F811
    ja, en = page("ja"), page("en")
    urls = ja["url"], en["url"]
    name = {"language": "zh", "value": "隱士", "verdict": "supported", "references": [ja, en]}
    look = {**checked("白眉。", *urls), "period": "1970 年代功夫片"}
    hermit = typed_row(
        "type:hermit", {
            "roles": [checked("ally", *urls)], "personality": only_chinese(part("寡言。", references=[en])),
            "looks": [only_chinese(look)], "broader": [checked("type:master", *urls)], "similar": [part(CAT)],
        },
        names={"zh": "隱士", "en": "hermit"}, references=[ja, en], origins=["wuxia-stage", "general"],
        name_evidence=[name],
    )

    code, text = add(hermit, typed_row("type:master"), typed_row("type:cat", id=CAT, names={}, references=[]))

    assert code == 0 and "新增 2 筆" in text and "補角色典型 1 筆" in text
    assert "角色典型新增 3 筆、變更 0 筆、移除 0 筆" in text
    dataset = load(tmp_path / "built" / "data")
    entry, record = dataset.entries["ek-000003"], dataset.types["ek-000003"]
    assert entry["subcategory"]["value"] == "stock-character/wuxia-stage"
    assert [value["value"] for value in entry["secondary_categories"]] == ["stock-character/general"]
    assert entry["names"]["zh"]["confirmed_by"] == "ai" and entry["names"]["en"]["confirmed_by"] is None
    assert entry["names"]["en"]["article_url"] == en["url"]  # the page in the language of the name

    def shown(value):
        return value["value"], value["verified_by"], value["references"]

    assert shown(record["roles"][0]) == ("ally", "ai", [ja, en])
    assert shown(record["personality"]["zh"]) == ("寡言。", None, [en])
    assert shown(record["looks"][0]["text"]["zh"]) == ("白眉。", "ai", [ja, en])
    assert record["looks"][0]["period"]["zh"] == "1970 年代功夫片"
    assert shown(record["broader"][0]) == ("ek-000004", "ai", [ja, en])
    assert shown(record["similar"][0]) == (CAT, None, [ja, en])

    stored = contents(inputs)
    code, text = add(typed_row("type:master", {"personality": only_chinese(part("暴躁。"))}), hermit)
    assert code == 0 and "跳過 2 筆" in text and "ek-000004" in text  # the changed text is reported, not stored
    assert contents(inputs) == stored


@pytest.mark.parametrize(
    ("changes", "reason"),
    [
        ({"origins": ["ja-stage"]}, "ja-stage"),
        ({"origins": []}, "origins"),
        ({"origins": ["general", "general"]}, "origins"),
        ({"type": None}, "type"),
        ({"id": "ek-999999"}, "ek-999999"),
        ({"names": {}}, "names"),
        ({"references": []}, "references"),
        ({"references": [{**page("ja"), "url": "https://dic.pixiv.net/a/x"}]}, "pixiv.net"),
        ({"visual_traits": {"zh": "白眉。"}}, "visual_traits"),
        ({"type_changes": {"roles": [part("villain")]}}, "villain"),
        ({"type_changes": {"genres": [part("western")]}}, "western"),
        ({"type_changes": {"personality": only_chinese(part("沉著。", references=[]))}}, "personality"),
        ({"type_changes": {"personality": {"zh": None, "ja": part("静か。"), "en": None}}}, "personality"),
        ({"type_changes": {"looks": [only_chinese(part("白眉。"))]}}, "period"),
        ({"type_changes": {"variations": only_chinese(
            part("年齡。", references=[{**page("ja"), "url": "https://danbooru.donmai.us/x"}]))}}, "donmai.us"),
        ({"type_changes": {"similar": [part("type:absent")]}}, "type:absent"),
        ({"type_changes": {"similar": [part(CAT)]}}, CAT),
        ({"type_changes": {"broader": [part("type:bad")]}}, "type:bad"),
        ({"type_changes": {"broader": [part("type:good")], "similar": [part("type:good")]}}, "type:good"),
        ({"type_changes": {"similar": [part("type:linked")]}}, "type:linked"),
        ({"synonyms": {"zh": "蛇蠍女"}}, "synonyms"),
        ({"type_changes": {"looks": {}}}, "looks"),
        ({"type_changes": {"roles": [part("ally"), part("ally")]}}, "roles"),
        ({"type_changes": {"genres": [part("wuxia"), part("wuxia")]}}, "genres"),
        ({"source": "unknown-site"}, "source"),
        ({"source": ["web-page"]}, "source"),
        ({"source": "ekotoba"}, "source"),  # a source of the register, but not one of Chinese names
        ({"name_evidence": [EVIDENCE, {**EVIDENCE, "references": [page("ja")], "verdict": "supported"}]}, "name_evidence"),
    ],
    ids=["unknown-origin", "no-origin", "origin-twice", "no-type", "unknown-id", "no-name", "name-without-page",
         "forbidden-name-page", "plain-field", "unknown-role", "unknown-genre", "text-without-page", "no-chinese",
         "look-without-period", "forbidden-text-page", "unresolved-link", "link-to-no-type", "link-to-itself",
         "two-relations", "pair-given-from-both-sides", "synonyms-no-list", "looks-no-list", "role-twice", "genre-twice",
         "unknown-source", "source-no-text", "source-without-such-names", "two-verdicts-on-a-name"],
)
def test_wrong_type_row_is_named_and_nothing_is_written(add, inputs, changes, reason):  # noqa: F811
    before = contents(inputs)
    linked = typed_row("type:linked", {"similar": [part("type:bad")]})

    code, text = add(typed_row("type:good"), linked, typed_row("type:bad", **changes), options=["--no-rebuild"])

    assert code == 1 and "（type:bad）" in text and reason in text
    assert contents(inputs) == before


def test_origin_needs_a_type(add, inputs):  # noqa: F811
    before = contents(inputs)
    plain = {
        "key": "hermit", "subcategory": "stock-character/general", "names": {"zh": "隱士"},
        "visual_traits": {"zh": "白眉。"}, "references": [page("ja")],
    }

    code, text = add(plain)

    assert code == 1 and "origins" in text
    assert contents(inputs) == before


@pytest.mark.parametrize("options", [(), ("--no-rebuild",)])
def test_rows_that_the_build_refuses_are_not_stored(add, inputs, tmp_path, options):  # noqa: F811
    before = contents(inputs), contents(tmp_path / "built")
    circle = [typed_row(f"type:{name}", {"broader": [part(f"type:{other}")]}) for name, other in ("ab", "bc", "ca")]

    code, text = add(*circle, options=options)

    assert code == 1 and "沒有儲存任何變更" in text and "type:a" in text
    assert (contents(inputs), contents(tmp_path / "built")) == before


@pytest.mark.parametrize(
    ("merged_into", "links"),
    [(CAT, {"broader": [part("type:c")]}), (None, {"similar": [part("type:a")]})],
    ids=["circle-by-a-merger", "link-to-a-retired-type"],
)
def test_links_are_checked_against_the_retired_types(add, inputs, merged_into, links):  # noqa: F811
    chain = [typed_row("type:b", {"broader": [part("type:a")]}), typed_row("type:c", {"broader": [part("type:b")]})]
    assert add(typed_row("type:a"), *chain, options=["--no-rebuild"])[0] == 0
    edit_rows(inputs / "selection.jsonl", "key", "type:a", status="retired", merged_into=merged_into)
    before = contents(inputs)

    code, text = add(typed_row("type:cat", links, id=CAT, names={}), options=["--no-rebuild"])

    assert code == 1 and "（type:cat）" in text and "type:" in text.partition("（type:cat）")[2]
    assert contents(inputs) == before


@pytest.mark.parametrize("has_type", [True, False])
def test_key_that_differs_only_in_its_spelling_is_refused(add, inputs, has_type):  # noqa: F811
    before = contents(inputs)
    plain = {
        "key": "Cat_Ears", "subcategory": "any/first", "names": {"zh": "貓耳"}, "visual_traits": {"zh": "貓耳。"},
        "references": [page("ja")],
    }

    code, text = add(typed_row("Cat_Ears") if has_type else plain, options=["--no-rebuild"])

    assert code == 1 and "Cat_Ears" in text
    assert contents(inputs) == before


KOREAN_PAGE = {"title": "Sample page", "url": "https://ko.example/hanbok", "language": "ko", "retrieved": "2026-12-30"}


def plain_row(key, names, **changes):
    row = {
        "key": key, "subcategory": "any/first", "names": names,
        "visual_traits": {"zh": "短上衣配高腰長裙"}, "references": [KOREAN_PAGE],
    }
    return {**row, **changes}


def test_add_korean_only_word(add, inputs, cache, tmp_path):  # noqa: F811
    out = tmp_path / "built" / "data"
    typed = typed_row(
        "type:dokkaebi", names={"ko": "도깨비"}, synonyms={"ko": ["도채비"]}, references=[KOREAN_PAGE],
        name_evidence=[{"language": "ko", "value": "도깨비", "verdict": "supported", "references": [KOREAN_PAGE]}],
    )

    code, text = add(plain_row("clothing:hanbok", {"ko": "한복"}), typed)

    assert code == 0 and "新增 2 筆" in text
    entries = load(out).entries
    assert entries["ek-000003"]["names"]["ko"]["value"] == "한복"
    assert entries["ek-000003"]["names"]["zh"] is None and "ko" not in entries["ek-000003"]["synonyms"]
    assert entries["ek-000004"]["names"]["ko"]["confirmed_by"] == "ai"
    assert [value["value"] for value in entries["ek-000004"]["synonyms"]["ko"]] == ["도채비"]
    assert "ko" not in entries[CAT]["names"]
    # The word can then be listed, corrected and confirmed like any other.
    assert list_candidates(inputs, cache)
    places = {"inputs": inputs, "cache": cache, "out": out, "local_wiki": tmp_path / "wiki.jsonl"}
    change = ["correct", "ek-000003", "synonyms", "--language", "ko", "--add", "조선옷", "--by", "user"]
    assert maintain.main(change, **places) == 0
    assert maintain.main(["confirm", "ek-000003", "names", "--language", "ko", "--value", "한복", "--by", "user"], **places) == 0
    assert maintain.main(["rebuild"], **places) == 0
    entry = load(out).entries["ek-000003"]
    assert entry["names"]["ko"]["confirmed_by"] == "user"
    assert [value["value"] for value in entry["synonyms"]["ko"]] == ["조선옷"]


def test_korean_long_text_is_rejected_and_nothing_is_written(add, inputs):  # noqa: F811
    stored = contents(inputs)

    code, text = add(plain_row("clothing:hanbok", {"ko": "한복"}, visual_traits={"ko": "짧은 저고리"}))

    assert code != 0 and "visual_traits 語言代碼不合法：ko" in text
    assert contents(inputs) == stored


def test_language_added_to_the_list_is_imported(add, tmp_path, monkeypatch):
    monkeypatch.setattr("ekotoba.dataset.NAME_LANGUAGES", ("zh", "ja", "en", "ko", "fr"))

    code, _ = add(plain_row("clothing:beret", {"fr": "béret"}))

    assert code == 0
    assert load(tmp_path / "built" / "data").entries["ek-000003"]["names"]["fr"]["value"] == "béret"


def test_unlisted_language_is_rejected_and_nothing_is_written(add, inputs):  # noqa: F811
    stored = contents(inputs)

    code, text = add(plain_row("clothing:beret", {"fr": "béret"}))

    assert code != 0 and "names 語言代碼不合法：fr" in text
    assert contents(inputs) == stored
