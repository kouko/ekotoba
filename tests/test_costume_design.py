"""The costume-design skill's files: standalone entry, four axes, hybrid decision order, and source citations."""

import re
from pathlib import Path

import pytest

SKILL = Path(__file__).resolve().parent.parent / "plugin" / "skills" / "costume-design"
INSTRUCTIONS = SKILL / "SKILL.md"
TEMPLATE = SKILL / "templates" / "costume-file.md"
REFERENCES = SKILL / "references"
SOURCE = re.compile(
    r"(?:双木樹|カリマリカ|360°|ポーズの定理|めめんち|松岡|配色アイデア帳|鷹氏シミ|いずっち|香川・馬越|くるみつ|もくり|佐倉おりこ|紅木春|えびも|tia|miya|現代ファッション|メンズ萌え|Burnham 1973) p\.\d+|Burnham 1973|Marvelous Designer|GarmentCode|https?://[^\s)>]+|\[own suggestion\]"
)


def sections(text):
    """Return the text under each `## ` heading, by heading."""
    return dict(re.findall(r"^## (.+)\n((?:(?!## ).*(?:\n|\Z))*)", text, re.MULTILINE))


def unsourced(text):
    """Return the headings of the sections that give no source, or say that there is no section."""
    return [heading for heading, body in sections(text).items() if not SOURCE.search(body)] if sections(text) else ["(no section)"]


def named_paths(text):
    """Return the files that `text` names in backticks or links, as written from the skill's folder."""
    return set(re.findall(r"[`(]((?:\.\./|references/|templates/)[\w./-]+)[`)]", text))


def test_costume_design_header_and_standalone_save():
    text = INSTRUCTIONS.read_text(encoding="utf-8")
    header = text.split("---")[1]

    assert re.search(r"^name: (.+)$", header, re.MULTILINE).group(1) == SKILL.name
    assert re.search(r"^description: \S", header, re.MULTILINE)
    assert "character-linked" in text.lower() or "角色" in text
    assert "uniform" in text.lower() or "制服" in text
    assert "single garment" in text.lower() or "單品" in text
    assert "costumes/<name>.md" in text or "costumes/<名稱>.md" in text
    assert "overwrite" in text.lower() or "覆蓋" in text


def test_costume_design_no_cross_reading():
    files = [INSTRUCTIONS, *REFERENCES.glob("*.md"), TEMPLATE]
    for path in files:
        text = path.read_text(encoding="utf-8")
        assert "../character-design/" not in text, f"{path.name} cross-reads character-design"
        assert "../motif-expansion/" not in text, f"{path.name} cross-reads motif-expansion"


def test_four_axes_and_decision_order():
    text = (REFERENCES / "costume.md").read_text(encoding="utf-8")
    for layer in ("L0 base", "L1 mid", "L2 shell", "L3 over"):
        assert layer in text, f"missing {layer}"
    for part in ("head", "neck", "torso", "arms", "hands", "waist", "legs", "feet", "back"):
        assert part in text, f"missing part {part}"
    for field in ("silhouette_shape", "balance", "volume_distribution", "spans", "underneath"):
        assert field in text, f"missing {field}"
    for zone in ("Base/Field", "Contrasting Callouts", "Trims, Fastenings"):
        assert zone in text, f"missing {zone}"
    for check in ("Interface compatibility", "Column scan", "deletion test", "reason gate"):
        assert check.lower() in text.lower(), f"missing {check}"
    for term in ("identity line", "overall line", "carried_props", "separate_part", "physics", "toggle"):
        assert term in text, f"missing {term}"
    # archetype is guidance prose only, never a per-item field
    assert "製作原型" not in text
    assert "scale" in text.lower()
    assert "strap" in text.lower()


def test_template_carries_silhouette_and_matrix_rows():
    text = TEMPLATE.read_text(encoding="utf-8")
    for row in ("剪影形狀", "左右平衡", "體積分布", "剪影地標", "整體線", "掃欄檢查", "介面相容檢查"):
        assert row in text, f"template missing {row}"
    assert "製作原型" not in text


@pytest.mark.parametrize("name", ["outfit-styling.md", "costume.md", "fields.md"])
def test_every_costume_reference_has_source(name):
    path = REFERENCES / name
    assert path.is_file(), f"{name} does not exist"
    assert unsourced(path.read_text(encoding="utf-8")) == [], f"sections of {name} without a source"


def test_instructions_name_every_reference_and_template():
    named = named_paths(INSTRUCTIONS.read_text(encoding="utf-8"))
    held = {str(path.relative_to(SKILL)) for folder in ("references", "templates") for path in (SKILL / folder).glob("*.md")}

    assert held - named == set()
    assert [path for path in sorted(named) if not (SKILL / path).exists()] == []
