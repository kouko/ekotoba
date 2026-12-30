"""Structural and contract checks for plugin/skills/color-design."""

from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SKILL_DIR = ROOT / "plugin" / "skills" / "color-design"


def test_color_design_files_exist_with_frontmatter():
    skill_md = SKILL_DIR / "SKILL.md"
    theory_md = SKILL_DIR / "references" / "theory.md"
    checks_md = SKILL_DIR / "references" / "checks-and-fields.md"
    template_md = SKILL_DIR / "templates" / "palette-file.md"

    for path in (skill_md, theory_md, checks_md, template_md):
        assert path.is_file(), f"Missing {path}"

    text = skill_md.read_text(encoding="utf-8")
    assert text.startswith("---\nname: color-design\n")
    assert "description:" in text.split("---", 2)[1]


def test_color_design_covers_four_tier_input_and_five_step_workflow():
    text = (SKILL_DIR / "SKILL.md").read_text(encoding="utf-8")
    assert "4-tier progressive input" in text
    assert "Mood / theme only" in text
    assert "Early-stage rough target" in text
    assert "Locked target colourways" in text
    assert "Context Lock" in text
    assert "5-step operational workflow" in text


def test_color_design_theory_cites_books_and_anime_practice():
    theory = (SKILL_DIR / "references" / "theory.md").read_text(encoding="utf-8")
    for marker in (
        "配色アイデア帳",
        "松岡伸治",
        "ダテナオト",
        "色の事典",
        "James Gurney",
        "Gamut Masking",
        "清濁",
        "Yellow Base",
        "セパレーション配色",
        "面積効果",
        "同化",
        "色量",
        "ノーマル色",
        "1影",
        "色トレス",
    ):
        assert marker in theory, f"Missing theory marker: {marker}"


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
    assert "色票與部位對應表" in template


def test_color_design_no_cross_reading_sibling_internals():
    for path in SKILL_DIR.rglob("*.md"):
        content = path.read_text(encoding="utf-8")
        assert "../costume-design/" not in content, path
        assert "../character-design/" not in content, path
        assert "../visual-lexicon/" not in content, path
        assert "../motif-expansion/" not in content, path
