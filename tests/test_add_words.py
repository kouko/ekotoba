"""Tests for `pipeline.maintain add-words` and the cross-host enrich-lexicon dev skill."""

import json
import os
from pathlib import Path

from pipeline import maintain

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
