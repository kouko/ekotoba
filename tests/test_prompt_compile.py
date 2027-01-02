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

def test_body_axis_mapping():
    text = SKILL.read_text(encoding="utf-8")
    for token in ("Apparent Age", "Proportion", "Body Shape",
                  "never emit \"not chibi\"", "never infer one from another",
                  "listed as open and"):
        assert token in text
    ir = (SKILL.parent / "references/intermediate-representation.md").read_text(encoding="utf-8")
    assert "Body axes" in ir and "never inferred" in ir
    for token in ("young-adult","middle-aged","compact proportions","elongated proportions",
                  "trapezoid build","hourglass build","gate fails",
                  "Never substitute `petite`","guides only, never compiled"):
        assert token in text


def test_realistic_adult_phrase_matches_class_band():
    text = SKILL.read_text()
    assert "about six and a half to seven and a half heads tall" in text


def test_face_hair_mapping():
    text = SKILL.read_text(encoding="utf-8")
    for token in ("Face Shape", "Eye Shape", "Usual Brow Shape", "Nose Shape", "Lips",
                  "heart-shaped face", "almond-shaped eyes", "aquiline nose",
                  "inner layer dyed", "split-coloured hair", "hair worn off the forehead",
                  "a longer bob cut", "colour group before styling group",
                  "no enum value is invented", "the variant wins"):
        assert token in text
    ir = (SKILL.parent / "references/intermediate-representation.md").read_text(encoding="utf-8")
    assert "Face and hair structure" in ir and "never inferred" in ir
