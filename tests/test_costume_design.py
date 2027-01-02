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


VOCABULARY_FILES = [
    "vocabulary-head.md", "vocabulary-torso.md",
    "vocabulary-whole-outfit.md", "vocabulary-lower.md",
    "vocabulary-accessories.md", "vocabulary-details-material.md",
]
COLOURS = (
    "black white red blue green pink yellow purple brown grey gray orange "
    "silver gold aqua teal beige navy lavender mint turquoise blonde cream "
    "ivory maroon burgundy multicolored two-tone gradient"
).split()


def vocabulary_rows():
    rows = {}
    for name in VOCABULARY_FILES:
        text = (REFERENCES / name).read_text(encoding="utf-8")
        for line in text.splitlines():
            cells = [c.strip() for c in line.strip().strip("|").split("|")]
            if len(cells) == 8 and cells[4].startswith("ek-"):
                assert cells[4] not in rows, f"duplicate id {cells[4]}"
                rows[cells[4]] = cells
    return rows


def mother_clothing():
    import json
    path = (SKILL.parent / "visual-lexicon" / "data"
            / "visual-basics-clothing.jsonl")
    return [json.loads(line) for line in path.open(encoding="utf-8")]


def mother_tag(row):
    value = row.get("danbooru_tag")
    return value["value"] if value and value.get("value") else ""


def test_vocabulary_copy_set_matches_rule():
    mother = mother_clothing()
    tagged = [r for r in mother if mother_tag(r)]
    tags = {mother_tag(r) for r in tagged}

    def colour_variant(row):
        t = mother_tag(row)
        return any(t.startswith(c + "_") and t[len(c) + 1:] in tags
                   for c in COLOURS)

    state_markers = ("open_", "partially_open", "torn_", "wet_",
                     "unbuttoned", "unzipped", "rolled_up", "hood_down",
                     "hood_up", "ripped_", "unworn_", "_aside",
                     "partially_removed", "untied_", "undone_",
                     "pushed_up", "tucked", "_under_", "_over_")
    expected = {r["id"] for r in tagged
                if r["subcategory"]["value"] != "clothing/wearing-state"
                and not any(m in mother_tag(r) for m in state_markers)
                and not mother_tag(r).startswith("no_")
                and not colour_variant(r)}
    rows = vocabulary_rows()
    # Overskirt-family exception (Chang 2027-01-02): enumerated ids
    # copied even where the mother lexicon holds no tag.
    exception = {i for i in OVERSKIRT_FAMILY if i not in expected}
    assert set(rows) == expected | exception
    assert len(rows) == 2234 + len(exception)


def test_vocabulary_rows_match_mother_lexicon():
    mother = {r["id"]: r for r in mother_clothing()}
    for lexicon_id, cells in vocabulary_rows().items():
        row = mother[lexicon_id]
        for cell, lang in zip(cells[:3], ("en", "zh", "ja")):
            value = row["names"].get(lang)
            expected = value["value"] if value else "—"
            assert cell == expected.replace("|", "\\|"), lexicon_id
        tag = mother_tag(row)
        assert cells[3] == (tag.replace("|", "\\|") if tag
                            else "unconfirmed"), lexicon_id


def test_vocabulary_classification_values():
    parts = {"head", "neck", "torso", "arms", "hands", "waist", "legs",
             "feet", "back", "any"}
    layers = {"L0", "L1", "L2", "L3", "—"}
    roles = {"item", "variant", "whole outfit", "accessory", "detail",
             "material-pattern"}
    for lexicon_id, cells in vocabulary_rows().items():
        assert cells[5].split(" (")[0] in parts, lexicon_id
        assert cells[6] in layers, lexicon_id
        assert cells[7] in roles, lexicon_id
        if cells[7] == "material-pattern":
            assert cells[5] == "any" and cells[6] == "—", lexicon_id


def test_vocabulary_excludes_state_and_colour_variants():
    tags = {cells[3] for cells in vocabulary_rows().values()}
    # Independently maintained examples: state and colour variants are
    # absent, their base entries stand, shape variants are entries.
    for absent in ("open_clothes", "open_jacket", "torn_skirt",
                   "hood_down", "hood_up", "sleeves_rolled_up",
                   "unworn_shirt", "panties_aside",
                   "jacket_partially_removed", "shirt_tucked_in",
                   "no_gloves", "no_shoes", "shirt_under_sweater",
                   "white_shirt", "black_gloves", "multicolored_shirt",
                   "two-tone_dress", "gradient_clothes"):
        assert absent not in tags, absent
    for present in ("jacket", "skirt", "shirt", "gloves", "dress",
                    "cropped_jacket", "oversized_shirt", "striped_shirt"):
        assert present in tags, present


def test_vocabulary_sync_rule_and_lookup_order():
    text = INSTRUCTIONS.read_text(encoding="utf-8")
    assert "authoritative for costume classification" in text
    assert "do not flow in automatically" in text
    assert "consult this skill's own tables first" in text
    for name in VOCABULARY_FILES:
        assert f"references/{name}" in text
        preamble = (REFERENCES / name).read_text(encoding="utf-8")
        assert "origin: manual" in preamble
        assert "Wearing-state terms are not" in preamble


def test_vocabulary_spot_classification_and_files():
    by_tag = {}
    for name in VOCABULARY_FILES:
        text = (REFERENCES / name).read_text(encoding="utf-8")
        for line in text.splitlines():
            cells = [c.strip() for c in line.strip().strip("|").split("|")]
            if len(cells) == 8 and cells[4].startswith("ek-"):
                by_tag[cells[3]] = (name, cells[5], cells[6], cells[7])
    assert by_tag["cropped_jacket"] == (
        "vocabulary-torso.md", "torso (spans arms)", "L1", "variant")
    assert by_tag["thighhighs"] == (
        "vocabulary-lower.md", "legs (spans feet)", "L0", "item")
    assert by_tag["apron"] == (
        "vocabulary-whole-outfit.md", "torso (spans legs)", "L3", "item")
    assert by_tag["gauntlets"] == (
        "vocabulary-torso.md", "hands (spans arms)", "L2", "item")
    assert by_tag["serafuku"][3] == "whole outfit"
    assert by_tag["plaid_clothes"] == (
        "vocabulary-details-material.md", "any", "—", "material-pattern")
    assert by_tag["earrings"][1] == "head"


# P0+P1+P2 of the 2027-01-02 overskirt-variants research, by lexicon
# id; independently maintained here so a generator edit cannot quietly
# drop a family term.
OVERSKIRT_FAMILY = {
    "ek-018015", "ek-002057", "ek-000636", "ek-004458", "ek-018016",
    "ek-018017", "ek-014210", "ek-001570", "ek-018018", "ek-014068",
    "ek-014075", "ek-014044", "ek-018019", "ek-018020", "ek-018021",
    "ek-014517", "ek-014049", "ek-014221", "ek-018022", "ek-018023",
    "ek-018024", "ek-018025", "ek-018026", "ek-014043", "ek-014045",
    "ek-014047", "ek-018027", "ek-018028", "ek-014109", "ek-014054",
    "ek-006139", "ek-018029", "ek-018030", "ek-018031",
}


def test_overskirt_family_in_both_skills_with_aligned_ids():
    mother = {r["id"]: r for r in mother_clothing()}
    rows = vocabulary_rows()
    for lexicon_id in OVERSKIRT_FAMILY:
        assert lexicon_id in mother, lexicon_id
        assert lexicon_id in rows, lexicon_id
        # No invented tags: unconfirmed exactly where mother has none.
        if not mother_tag(mother[lexicon_id]):
            assert rows[lexicon_id][3] == "unconfirmed", lexicon_id


def test_overskirt_family_guide_levels_and_cautions():
    text = (REFERENCES / "vocabulary-lower.md").read_text(encoding="utf-8")
    guide = text.split("## Overskirt family guide", 1)[1]
    for level in ("construction", "operation", "whole gown",
                  "inner structure"):
        assert level in guide, level
    for caution in ("never front slit", "never call it polonaise",
                    "silhouette only", "bring their bodice",
                    "mutually exclusive"):
        assert caution in guide, caution
    # Every family term is named in the guide.
    mother = {r["id"]: r for r in mother_clothing()}
    for lexicon_id in OVERSKIRT_FAMILY:
        en = mother[lexicon_id]["names"]["en"]["value"]
        assert f"| {en} |" in guide, en


def test_overskirt_do_not_collect_absent():
    mother = mother_clothing()
    en_names = {(r["names"].get("en") or {}).get("value", "").lower()
                for r in mother}
    for absent in ("surjupe", "jupon", "jupe", "robe ouverte",
                   "irish polonaise", "french polonaise",
                   "italian polonaise", "turkish polonaise",
                   "piedmont gown", "milkmaid skirt", "pentes"):
        assert absent not in en_names, absent
    rows = vocabulary_rows()
    terms = {cells[0].lower() for cells in rows.values()}
    for absent in ("surjupe", "jupon", "jupe", "robe ouverte",
                   "irish polonaise", "milkmaid skirt", "pentes"):
        assert absent not in terms, absent
    ja_names = {(r["names"].get("ja") or {}).get("value", "")
                for r in mother}
    assert "裾" not in ja_names
    ko_names = {(r["names"].get("ko") or {}).get("value", "")
                for r in mother}
    assert "겉치마" not in ko_names


def test_overskirt_family_levels_and_classification_pinned():
    # Level per term and classification per row, independently
    # maintained: a generator edit cannot silently re-level or
    # re-classify a family term (classification is the skill copy's,
    # and survives the mother gaining a tag).
    guide = (REFERENCES / "vocabulary-lower.md").read_text(
        encoding="utf-8").split("## Overskirt family guide", 1)[1]
    levels = {}
    for line in guide.splitlines():
        cells = [c.strip() for c in line.strip().strip("|").split("|")]
        if len(cells) == 5 and cells[1].startswith("ek-"):
            levels[cells[1]] = cells[3]
    assert set(levels) == OVERSKIRT_FAMILY
    for lexicon_id in ("ek-018019", "ek-018020", "ek-018025"):
        assert levels[lexicon_id] == "operation", lexicon_id
    for lexicon_id in ("ek-014049", "ek-014068", "ek-014075"):
        assert levels[lexicon_id] == "inner structure", lexicon_id
    for lexicon_id in ("ek-014044", "ek-018026", "ek-014054"):
        assert levels[lexicon_id] == "whole gown", lexicon_id
    rows = vocabulary_rows()
    assert rows["ek-006139"][5:] == ["torso (spans legs)", "L3", "item"]
    assert rows["ek-000636"][5:] == ["waist", "L3", "item"]
    assert rows["ek-002057"][6] == "L3"
    assert rows["ek-014517"][5:] == ["waist", "L3", "detail"]
    assert rows["ek-018021"][5:] == ["legs", "L3", "variant"]
