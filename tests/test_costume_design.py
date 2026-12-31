"""The costume-design skill's files: standalone entry, 4-layer stacking, 3 cultural archetypes, and source citations."""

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


def test_four_layers_three_archetypes_and_per_part_callouts():
    text = (REFERENCES / "costume.md").read_text(encoding="utf-8")
    for layer in ("Layer 0", "Layer 1", "Layer 2", "Layer 3"):
        assert layer in text, f"missing {layer}"
    for archetype in ("立體剪裁", "平面剪裁", "無裁縫懸垂"):
        assert archetype in text, f"missing {archetype}"
    for zone in ("Base/Field", "Contrasting Material", "Trims, Fastenings"):
        assert zone in text, f"missing {zone}"
    assert "scale" in text.lower() or "尺度" in text
    assert "strap" in text.lower() or "背帶" in text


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
