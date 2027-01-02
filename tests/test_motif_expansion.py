"""Structure and delegation checks for the motif-expansion skill."""

import json
from pathlib import Path

ROOT = Path(__file__).parents[1]
MOTIF = ROOT / "plugin" / "skills" / "motif-expansion" / "SKILL.md"
CHARACTER = ROOT / "plugin" / "skills" / "character-design" / "SKILL.md"
APPEARANCE = ROOT / "plugin" / "skills" / "appearance-design" / "SKILL.md"
COSTUME = ROOT / "plugin" / "skills" / "costume-design" / "SKILL.md"
PICTURE = ROOT / "plugin" / "skills" / "picture-design" / "SKILL.md"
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
    assert "動漫標籤" not in text
    assert "Danbooru 標籤" in text
    assert "Coherent breaks" in text
    assert "No forced anti-stereotype" in text


def test_callers_delegate_to_motif_expansion_without_cross_reading():
    character_text = CHARACTER.read_text(encoding="utf-8")
    appearance_text = APPEARANCE.read_text(encoding="utf-8")
    picture_text = PICTURE.read_text(encoding="utf-8")
    assert "motif-expansion" in character_text
    assert "appearance-design" in character_text
    assert "../motif-expansion/" not in character_text

    assert "motif-expansion" in appearance_text
    assert "Stream A" in appearance_text
    assert "../motif-expansion/" not in appearance_text

    assert "motif-expansion" in picture_text
    assert "Stream B" in picture_text
    assert "../motif-expansion/" not in picture_text


def test_plugin_json_and_readme_list_motif_expansion():
    plugin = json.loads(PLUGIN_JSON.read_text(encoding="utf-8"))
    assert "motif-expansion" in plugin["keywords"]
    assert "motif-expansion" in README.read_text(encoding="utf-8")


def test_plugin_json_and_readme_list_costume_design():
    plugin = json.loads(PLUGIN_JSON.read_text(encoding="utf-8"))
    assert "costume-design" in plugin["keywords"]
    assert "costume-design" in README.read_text(encoding="utf-8")


def test_costume_design_no_cross_reading_motif():
    costume_text = COSTUME.read_text(encoding="utf-8")
    assert "motif-expansion" in costume_text
    assert "../motif-expansion/" not in costume_text


def test_plugin_json_and_readme_list_color_design():
    plugin = json.loads(PLUGIN_JSON.read_text(encoding="utf-8"))
    assert "color-design" in plugin["keywords"]
    assert "color-design" in README.read_text(encoding="utf-8")


def test_color_design_delegation_without_cross_reading():
    costume_text = COSTUME.read_text(encoding="utf-8")
    assert "color-design" in costume_text
    assert "../color-design/" not in costume_text
    outfit_styling = (ROOT / "plugin" / "skills" / "costume-design" / "references" / "outfit-styling.md").read_text(encoding="utf-8")
    assert "follow in `colour.md`" not in outfit_styling
    assert "color-design" in outfit_styling
    char_colour = (ROOT / "plugin" / "skills" / "character-design" / "references" / "colour.md").read_text(encoding="utf-8")
    assert "color-design" in char_colour
    assert "../color-design/" not in char_colour
    picture_colour = (ROOT / "plugin" / "skills" / "picture-design" / "references" / "light-and-colour.md").read_text(encoding="utf-8")
    assert "color-design" in picture_colour
    assert "../color-design/" not in picture_colour


def test_motif_expansion_includes_mandala_and_random_sampling():
    text = MOTIF.read_text(encoding="utf-8")
    assert "マンダラート" in text
    assert "Verbalized Sampling" in text
    assert "常見" in text and "少見" in text
    assert "--sample" in text
    assert "working notes" in text.lower()
    assert "詞庫未收；標籤未確認" in text
    assert "動漫標籤" not in text


def test_integrated_contract_and_self_check_are_shared_sections():
    text = MOTIF.read_text(encoding="utf-8")
    shared = text.index("### Shared integrated proposal contract")
    loop = text.index("### Proposal-local SELF-check")
    whole = text.index("### Integrated whole-character proposals")
    assert shared < loop < whole
    table = text[shared:loop]
    assert [line.split("|")[1].strip() for line in table.splitlines()
            if line.startswith("| ")] == [
                "Quality", "Grounding consistency", "Recognition", "Expressive emphasis"
            ]


def test_repair_links_to_diagnostic_selection_inside_shared_loop():
    text = MOTIF.read_text(encoding="utf-8")
    loop = text.index("### Proposal-local SELF-check")
    diagnosis = text.index("#### Diagnostic repair selection")
    whole = text.index("### Integrated whole-character proposals")
    assert loop < diagnosis < whole
    repair = text[text.index("2. **Repair**", loop):text.index("3. **Recheck**", loop)]
    assert "[Diagnostic repair selection](#diagnostic-repair-selection)" in repair


def test_retired_exclusive_lanes_are_absent_from_entry_and_callers():
    text = MOTIF.read_text(encoding="utf-8")
    description = text.split("description: ", 1)[1].splitlines()[0]
    assert len(description) <= 150
    assert "3-lane" not in text
    assert "option ③" not in text
    assert "合理款／符號款／反差混搭款" not in README.read_text(encoding="utf-8")
    assert "grounded, symbolic, or contrast candidates" not in COSTUME.read_text(encoding="utf-8")


def _whole_character_section(text: str) -> str:
    start = text.index("### Integrated whole-character proposals")
    end = text.index("### Default category workflow")
    return text[start:end]


def test_whole_character_requires_sampling_and_archetype_variation():
    section = _whole_character_section(MOTIF.read_text(encoding="utf-8"))
    assert "--sort record" in section
    assert "--sample" in section
    assert "open visual exploration" in section.lower()
    assert "archetype" in section.lower() or "era/role" in section.lower()
    assert "retrieve vocabulary only when useful" not in section.lower()
    assert "deferred" in section.lower() or "defer" in section.lower()


def test_whole_character_keeps_contrast_optional():
    section = _whole_character_section(MOTIF.read_text(encoding="utf-8"))
    assert "optional contrast" in section.lower()
    assert "do not force a contrast" in section.lower()
    assert "chimera" in section.lower() or "part-by-part" in section.lower()


def test_whole_character_unavailable_fallback():
    section = _whole_character_section(MOTIF.read_text(encoding="utf-8"))
    assert "unavailable" in section.lower()
    assert "did not run" in section.lower()
    assert "unconfirmed" in section.lower()
    assert "archetype-varied" in section.lower() or "vary from" in section.lower()


def test_no_fabricated_tags():
    section = _whole_character_section(MOTIF.read_text(encoding="utf-8"))
    assert "distinct" in section.lower() or "separate" in section.lower() or "distinguish" in section.lower()
    assert "fabricat" in section.lower() or "invent" in section.lower()


def test_selective_transformation_effect_first_and_restraint():
    text = MOTIF.read_text(encoding="utf-8")
    assert "Selective transformation: effect first" in text
    assert "Semantic fit" in text and "Reading distance" in text
    assert "no natural" in text and "anchor" in text
    assert "Uniform scaling is allowed only as a deliberate" in text
    assert "Change its salient size" not in text


def test_carrier_depth_tiers_and_dimension_reference():
    text = MOTIF.read_text(encoding="utf-8")
    for tier in ("Flat marking", "Flat construction or layering",
                 "Volumetric construction", "depth budget"):
        assert tier in text, tier
    ref = (ROOT / "plugin" / "skills" / "motif-expansion" / "references"
           / "dimension-semantics.md")
    ref_text = ref.read_text(encoding="utf-8")
    assert "own suggestion" in ref_text
    assert "not a per-item" in ref_text
    assert "references/dimension-semantics.md" in text
