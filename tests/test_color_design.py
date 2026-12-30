"""Structural and contract checks for the 6-module plugin/skills/color-design."""

from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SKILL_DIR = ROOT / "plugin" / "skills" / "color-design"

MODULES = (
    "foundations.md",
    "hue-and-gamut.md",
    "layering-and-proportion.md",
    "optical-and-material.md",
    "anime-and-team.md",
    "checks-and-fields.md",
)


def test_color_design_six_modules_and_frontmatter():
    skill_md = SKILL_DIR / "SKILL.md"
    template_md = SKILL_DIR / "templates" / "palette-file.md"
    assert skill_md.is_file()
    assert template_md.is_file()
    for name in MODULES:
        assert (SKILL_DIR / "references" / name).is_file(), f"Missing module {name}"

    text = skill_md.read_text(encoding="utf-8")
    assert text.startswith("---\nname: color-design\n")
    assert "description:" in text.split("---", 2)[1]


def test_color_design_workflow_composable_stacking_and_anti_formulaic():
    text = (SKILL_DIR / "SKILL.md").read_text(encoding="utf-8")
    for marker in (
        "4-tier progressive input",
        "4-layer composable stacking",
        "1..N",
        "5-step operational workflow",
        "anti-cliché",
        "換一批",
        "motif-expansion",
        "visual-lexicon",
    ):
        assert marker in text, f"Missing SKILL.md marker: {marker}"


def test_color_design_modules_cover_professional_strategies():
    all_refs = "\n".join(
        (SKILL_DIR / "references" / name).read_text(encoding="utf-8") for name in MODULES
    )
    for marker in (
        "OKLCH",
        "Notan",
        "Judd's 4 harmony principles",
        "PCCS",
        "清濁",
        "Yellow Base",
        "Gamut Mask",
        "Zorn Palette",
        "襲色目",
        "四十八茶百鼠",
        "テトラード",
        "ヘクサード",
        "フォ・カマイユ",
        "トーン・オン・トーン",
        "群化配色",
        "リピティション",
        "領地配色",
        "Romantic",
        "Ethnic",
        "セパレーション配色",
        "同化",
        "面積効果",
        "色陰現象",
        "30–240 sRGB",
        "180–255 sRGB",
        "Fabrication Shift",
        "CVD-safe",
        "ノーマル色",
        "1影",
        "色トレス",
        "Core Neutrals",
    ):
        assert marker in all_refs, f"Missing professional strategy marker: {marker}"


def test_color_design_checks_and_single_file_template():
    skill = (SKILL_DIR / "SKILL.md").read_text(encoding="utf-8")
    checks = (SKILL_DIR / "references" / "checks-and-fields.md").read_text(encoding="utf-8")
    template = (SKILL_DIR / "templates" / "palette-file.md").read_text(encoding="utf-8")

    assert "palettes/<name>.md" in skill
    assert "no companion `.svg`" in skill.lower()
    assert "Do not overwrite" in skill
    assert "羽裏" in checks
    assert "誰決定的" in template
    assert "詞彙庫的詞：標籤（結果）" in template
    assert "display:flex" in template
    assert "動態 1～N 色" in template


def test_color_design_no_cross_reading_sibling_internals():
    for path in SKILL_DIR.rglob("*.md"):
        content = path.read_text(encoding="utf-8")
        assert "../costume-design/" not in content, path
        assert "../character-design/" not in content, path
        assert "../visual-lexicon/" not in content, path
        assert "../motif-expansion/" not in content, path


def test_color_design_integrates_offline_palette_cli():
    skill = (SKILL_DIR / "SKILL.md").read_text(encoding="utf-8")
    assert "bin/palette" in skill
    assert "--sample" in skill
    assert (SKILL_DIR / "bin" / "palette").is_file()
    assert (SKILL_DIR / "data" / "palettes.jsonl").is_file()
    assert (SKILL_DIR / "data" / "colors.jsonl").is_file()
    assert (SKILL_DIR / "data" / "sources.json").is_file()
