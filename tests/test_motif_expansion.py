"""Structure and delegation checks for the motif-expansion skill."""

import json
from pathlib import Path

ROOT = Path(__file__).parents[1]
MOTIF = ROOT / "plugin" / "skills" / "motif-expansion" / "SKILL.md"
CHARACTER = ROOT / "plugin" / "skills" / "character-design" / "SKILL.md"
CONCEPT = ROOT / "plugin" / "skills" / "concept-design" / "SKILL.md"
PLUGIN_JSON = ROOT / "plugin" / ".claude-plugin" / "plugin.json"
README = ROOT / "README.md"


def test_motif_expansion_defines_terms_before_workflow():
    text = MOTIF.read_text(encoding="utf-8")
    defs_pos = text.index("## 1. Terminology Definitions")
    flow_pos = text.index("## 3. Four-Step Workflow")
    assert defs_pos < flow_pos

    for term in ("記号化", "掛け合わせ／ギャップ", "ケレン味・嘘", "リアリティ vs リアリズム", "引き算"):
        assert term in text, term


def test_motif_expansion_covers_sources_visual_non_visual_and_guardrails():
    text = MOTIF.read_text(encoding="utf-8")
    assert "visual-lexicon" in text
    assert "--subcategory" in text
    assert "--sort record" in text
    assert "--sort balanced" in text
    assert "non-visual" in text.lower()
    assert "Danbooru 標籤" in text
    assert "動漫標籤" not in text
    assert "Single-axis break" in text
    assert "No forced anti-stereotype" in text


def test_callers_delegate_to_motif_expansion_without_cross_reading():
    character_text = CHARACTER.read_text(encoding="utf-8")
    concept_text = CONCEPT.read_text(encoding="utf-8")
    assert "motif-expansion" in character_text
    assert "Stream A" in character_text
    assert "../motif-expansion/" not in character_text

    assert "motif-expansion" in concept_text
    assert "Stream B" in concept_text
    assert "../motif-expansion/" not in concept_text


def test_plugin_json_and_readme_list_motif_expansion():
    plugin = json.loads(PLUGIN_JSON.read_text(encoding="utf-8"))
    assert "motif-expansion" in plugin["keywords"]
    assert "motif-expansion" in README.read_text(encoding="utf-8")


def test_motif_expansion_includes_mandala_and_random_sampling():
    text = MOTIF.read_text(encoding="utf-8")
    assert "マンダラート" in text
    assert "Verbalized Sampling" in text
    assert "常見" in text and "少見" in text
    assert "--sample" in text
    assert "working notes" in text.lower()
    assert "詞庫未收；標籤未確認" in text
    assert "動漫標籤" not in text
