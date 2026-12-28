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
