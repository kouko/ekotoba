from pathlib import Path

SKILL = Path(__file__).parent.parent / "plugin/skills/prompt-compile/SKILL.md"

def test_skill_declares_coverage_gate_and_dialects():
    text = SKILL.read_text(encoding="utf-8")
    assert "100%" in text
    assert "natural" in text and "danbooru-tag" in text
    assert "score_*" in text  # named as forbidden, not emitted
    assert "not in lexicon; tag unconfirmed" in text

def test_skill_does_not_generate():
    text = SKILL.read_text(encoding="utf-8")
    assert "never generates images" in text

def test_lexicon_lookup_rules():
    text = SKILL.read_text(encoding="utf-8")
    assert "Quality tags are exempt" in text
    assert "Batch the check" in text
    assert "Second round for candidates" in text
    assert "Compound tags split or downgrade" in text
    assert "Alias meaning check" in text
