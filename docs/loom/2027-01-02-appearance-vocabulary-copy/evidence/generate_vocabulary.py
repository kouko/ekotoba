#!/usr/bin/env python3
"""Copy appearance terms from the mother lexicon into appearance-design.

Reads plugin/skills/visual-lexicon/data/visual-basics-{face,hair}.jsonl
(never writes there) and emits references/vocabulary-face.md and
references/vocabulary-hair.md, classified by the appearance dimensions.
Classification tables below are the audit surface: every copied term is
mapped explicitly or by a stated rule; every exclusion is counted.
Re-running after a mother-lexicon update shows what changed; the skill
copy stays authoritative (see SKILL.md sync rule).
"""

import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[4]
DATA = ROOT / "plugin/skills/visual-lexicon/data"
OUT = ROOT / "plugin/skills/appearance-design/references"


def load(name):
    return [json.loads(line) for line in (DATA / name).open()]


def name(row, lang):
    value = row["names"].get(lang)
    return value["value"] if value else ""


def tag(row):
    value = row.get("danbooru_tag")
    return value["value"] if value and value.get("value") else ""


FACE = {r["id"]: r for r in load("visual-basics-face.jsonl")}
HAIR = {r["id"]: r for r in load("visual-basics-hair.jsonl")}


def cell(text):
    return text.replace("|", "\\|") if text else "—"


def term_row(row, mapping):
    return "| {} | {} | {} | {} | {} | {} |".format(
        cell(name(row, "en")), cell(name(row, "zh")), cell(name(row, "ja")),
        cell(tag(row)), row["id"], mapping)


HEADER = "| Term (en) | zh | ja | danbooru_tag | Lexicon id | Maps to |\n|---|---|---|---|---|---|\n"

# --- face classification: id -> mapping label. Ids absent here are
# expression/state vocabulary and are not copied (counted in output).
FACE_MAP = {
    # face_shape: seven forms, near variants, impression supplements
    "ek-015291": "face_shape: oval", "ek-015292": "face_shape: round",
    "ek-015293": "face_shape: square", "ek-015294": "face_shape: oblong",
    "ek-015295": "face_shape: heart", "ek-015296": "face_shape: diamond",
    "ek-015297": "face_shape: triangle",
    "ek-015298": "face_shape: heart (variant)",
    "ek-015299": "face_shape: square (variant)",
    "ek-015300": "face_shape: heart (variant)",
    "ek-015301": "face_shape: oblong (variant)",
    "ek-015302": "face_shape: oval (variant)",
    "ek-015303": "supplement (age impression)",
    "ek-015304": "supplement (age impression)",
    "ek-015305": "supplement (age impression)",
    "ek-015306": "supplement (impression type)",
    "ek-015307": "supplement (impression type)",
    "ek-015308": "supplement (impression type)",
    "ek-015309": "supplement (impression type)",
    "ek-015310": "supplement (impression type)",
    "ek-015311": "supplement (impression type)",
    "ek-015312": "supplement (impression type)",
    "ek-015313": "supplement (impression type)",
    "ek-015314": "supplement (impression type)",
    "ek-015315": "supplement (impression type)",
    # eye_shape: enum terms, variants, lid/tilt supplements
    "ek-015238": "eye_shape: almond",
    "ek-015244": "eye_shape: round",
    "ek-015241": "eye_shape: almond (variant)",
    "ek-015243": "eye_shape: narrow (variant)",
    "ek-015245": "eye_shape: narrow (variant)",
    "ek-015246": "eye_shape: narrow (variant)",
    "ek-015239": "supplement (eye form)",
    "ek-015240": "supplement (eye form)",
    "ek-015242": "supplement (eye form)",
    "ek-000746": "supplement (tilt: upturned)",
    "ek-000814": "supplement (tilt: downturned)",
    "ek-015233": "supplement (lid: monolid)",
    "ek-015234": "supplement (lid: double)",
    "ek-015235": "supplement (lid: inner double)",
    "ek-015236": "supplement (lid: parallel double)",
    "ek-015237": "supplement (lid: tapered double)",
    "ek-015249": "supplement (lid: hooded)",
    "ek-015250": "supplement (placement: deep-set)",
    "ek-001799": "supplement (sclera placement)",
    "ek-015247": "supplement (sclera placement)",
    "ek-015248": "supplement (sclera placement)",
    "ek-013331": "supplement (age impression)",
    "ek-004131": "supplement (under-eye form)",
    "ek-000223": "supplement (lashes)",
    "ek-002294": "supplement (lashes)",
    "ek-003837": "supplement (lashes)",
    "ek-011994": "supplement (lashes)",
    # brow: shape/weight enum, variants, form supplements
    "ek-015064": "brow shape: straight", "ek-015065": "brow shape: arched",
    "ek-015069": "brow weight: thin", "ek-000359": "brow weight: thick",
    "ek-015066": "brow shape: arched (variant)",
    "ek-015067": "brow shape: arched (variant)",
    "ek-015068": "brow shape: arched (variant)",
    "ek-015286": "brow shape: arched (variant)",
    "ek-015280": "brow shape: arched (variant)",
    "ek-015281": "brow shape: arched (variant)",
    "ek-015285": "brow shape: arched (variant)",
    "ek-015072": "brow shape: angled (variant)",
    "ek-015287": "brow shape: angled (variant)",
    "ek-015288": "brow shape: angled (variant)",
    "ek-015073": "brow shape: arched, thin (variant)",
    "ek-015283": "brow weight: thin (variant)",
    "ek-015284": "brow weight: thick (variant)",
    "ek-015076": "brow weight: thin (variant)",
    "ek-004866": "brow weight: thick (variant)",
    "ek-015070": "supplement (tilt: upturned)",
    "ek-015071": "supplement (tilt: drooping)",
    "ek-015277": "supplement (tilt: drooping)",
    "ek-015278": "supplement (tilt: drooping)",
    "ek-015279": "supplement (tail form)",
    "ek-015282": "supplement (standard form)",
    "ek-015289": "supplement (form)",
    "ek-015290": "supplement (natural form)",
    "ek-000992": "supplement (length: short)",
    "ek-013296": "supplement (length: long)",
    "ek-003789": "supplement (historical form)",
    "ek-015425": "supplement (historical form)",
    "ek-015074": "supplement (joined brows)",
    "ek-002533": "supplement (forked form)",
    "ek-003624": "supplement (cut mark)",
    "ek-003932": "supplement (texture)",
    "ek-004715": "supplement (absent brows)",
    "ek-005382": "supplement (asymmetry)",
    "ek-012012": "supplement (colour)",
    "ek-015075": "supplement (colour)",
    "ek-015077": "supplement (colour)",
    "ek-015078": "supplement (visibility through bangs)",
    "ek-011709": "supplement (generic term)",
    # nose: enum, variants, form supplements
    "ek-015369": "nose: button", "ek-015364": "nose: straight",
    "ek-015356": "nose: button (variant)",
    "ek-015368": "nose: button (variant)",
    "ek-015373": "nose: button (variant)",
    "ek-015374": "nose: button (variant)",
    "ek-015357": "nose: straight (variant)",
    "ek-015365": "nose: aquiline (variant)",
    "ek-015366": "nose: aquiline (variant)",
    "ek-015367": "nose: aquiline (variant)",
    "ek-015372": "nose: small (variant)",
    "ek-015358": "supplement (alignment)",
    "ek-015359": "supplement (tip form)",
    "ek-015360": "supplement (tip form)",
    "ek-015361": "supplement (tip form)",
    "ek-015362": "supplement (nostril form)",
    "ek-015363": "supplement (bridge height: low)",
    "ek-015370": "supplement (tip form)",
    "ek-015371": "supplement (fullness)",
    "ek-015375": "supplement (presence: minimal)",
    # lips: enum, variants, form supplements
    "ek-015376": "lips: thin", "ek-004622": "lips: full",
    "ek-015390": "lips: wide", "ek-015392": "lips: small",
    "ek-015386": "lips: small (variant)",
    "ek-015391": "lips: wide (variant)",
    "ek-015385": "lips: full (variant)",
    "ek-015382": "lips: full (variant)",
    "ek-015383": "lips: full (variant)",
    "ek-015384": "lips: full (variant)",
    "ek-015381": "supplement (corner form)",
    "ek-015380": "supplement (corner form)",
    "ek-015379": "supplement (corner form)",
    "ek-015387": "supplement (outline)",
    "ek-015388": "supplement (outline)",
    "ek-015389": "supplement (outline)",
    "ek-015393": "supplement (outline)",
    "ek-015377": "supplement (upper/lower balance)",
    "ek-015378": "supplement (upper/lower balance)",
    "ek-000263": "supplement (generic term)",
    "ek-015394": "supplement (jaw relation)",
}

# Skill-local additions: enum values with no mother-lexicon term in any
# language. No id, no tag; tag stays unconfirmed until lexicon lookup.
FACE_ADDED = {
    "eye_shape": [("narrow eyes", "eye_shape: narrow")],
    "brow": [("angled eyebrows", "brow shape: angled")],
    "nose": [("small nose", "nose: small")],
}

FACE_SECTIONS = [
    ("face_shape", "face/face-shape"),
    ("eye_shape", "face/eye-shape"),
    ("brow", "face/eyebrows"),
    ("nose", "face/nose"),
    ("lips", "face/mouth"),
]

# --- hair classification
# role: family (hairstyle name) / tie / mark / compound / other.
# defaults for family+compound: (usual_length, bangs, tie);
# usual_length landmark ear/chin/shoulder/chest/waist/hip,
# bangs straight/side/parted/none/any. Design convention, not lexicon fact.
TIE_TERMS = {
    "twintails", "braid", "ponytail", "hair_bun", "twin_braids",
    "side_ponytail", "two_side_up", "single_braid", "double_bun",
    "low_twintails", "one_side_up", "high_ponytail", "single_hair_bun",
    "short_twintails", "side_braid", "low_ponytail", "twin_drills",
    "short_ponytail", "single_side_bun", "side_braids", "low_twin_braids",
    "front_ponytail", "multi-tied_hair", "quad_tails", "tri_tails",
    "side_up_bun", "split_ponytail", "short_sidetail", "uneven_twintails",
    "high_side_ponytail", "wide_ponytail", "low_side_ponytail", "hair_knot",
    "folded_twintails", "braided_twintails", "tri_braids", "quad_braids",
    "short_braid", "side_up_ring", "low-tied_hair_rings",
}
MARK_TERMS = {
    "ahoge", "hair_intakes", "antenna_hair", "hair_flaps", "huge_ahoge",
    "heart_ahoge", "side_ahoge", "detached_ahoge", "cowlick",
    "hair_horns", "hair_ears", "lone_nape_hair", "widow's_peak",
    "receding_hairline", "lightning_ahoge", "wilted_ahoge", "star_ahoge",
    "halo_ahoge", "question_mark_ahoge", "hair_wings",
    "single_hair_intake", "crested_hair", "braided_base",
    "flower_in_braid",
}
COMPOUND_TERMS = {
    "braided_ponytail", "half_updo", "braided_bun", "half_up_braid",
    "low-tied_long_hair", "low-braided_long_hair", "folded_ponytail",
    "drill_ponytail", "bun_with_untied_hair", "half_up_folded_hair",
    "twintails_with_hair_base",
}
OTHER_TERMS = {
    "hair_over_shoulder", "asymmetrical_hair", "hair_down",
    "hair_behind_ear", "blunt_ends", "flipped_hair", "hair_up",
    "big_hair", "pointy_hair", "blunt_tresses", "hair_extensions",
    "ring_hair_extensions", "folded_hair", "curled_ends",
    "inward_flipped_hair", "shaved_mark", "tall_hair", "hair_cape",
    "animal_with_hair", "hair_between_breasts", "hairstyle_switch",
    "updo", "parted_hair", "hair_pulled_back", "hair_slicked_back",
    "side_part", "zig-zag_part", "hair_half_undone",
}
# Explicit defaults by tag; heuristic fallback below.
DEFAULTS = {
    "bob_cut": ("chin", "straight", "loose"),
    "inverted_bob": ("chin", "side", "loose"),
    "hime_cut": ("chest", "straight", "loose"),
    "jellyfish_cut": ("shoulder", "straight", "loose"),
    "wolf_cut": ("shoulder", "side", "loose"),
    "pixie_cut": ("ear", "side", "loose"),
    "buzz_cut": ("ear", "none", "loose"),
    "crew_cut": ("ear", "none", "loose"),
    "flattop": ("ear", "none", "loose"),
    "bowl_cut": ("ear", "straight", "loose"),
    "mohawk": ("ear", "none", "loose"),
    "afro": ("ear", "none", "loose"),
    "undercut": ("ear", "any", "loose"),
    "sidecut": ("ear", "any", "loose"),
    "pompadour": ("ear", "none", "loose"),
    "quiff": ("ear", "none", "loose"),
    "mullet": ("shoulder", "any", "loose"),
    "drill_hair": ("chest", "straight", "loose"),
    "ringlets": ("chest", "any", "loose"),
    "dreadlocks": ("shoulder", "none", "loose"),
    "cornrows": ("shoulder", "none", "braid"),
    "box_braids": ("chest", "none", "braid"),
    "spiked_hair": ("ear", "none", "loose"),
    "scene_cut": ("shoulder", "side", "loose"),
    "feathered_hair": ("shoulder", "parted", "loose"),
    "layered_hair": ("shoulder", "any", "loose"),
    "enpera": ("chest", "straight", "loose"),
    "short_hair_with_long_locks": ("chin", "any", "loose"),
    "crown_braid": ("shoulder", "any", "braid"),
    "half_crown_braid": ("shoulder", "any", "braid"),
    "french_braided_ponytail": ("chest", "any", "braid"),
    "dutch_braided_ponytail": ("chest", "any", "braid"),
    "rope_braid": ("chest", "any", "braid"),
    "ribbon_braid": ("chest", "any", "braid"),
    "front_braid": ("chest", "any", "braid"),
    "nape_braid": ("shoulder", "any", "braid"),
    "long_braid": ("waist", "any", "braid"),
    "multiple_braids": ("chest", "any", "braid"),
    "topknot": ("shoulder", "none", "bun"),
    "chonmage": ("shoulder", "none", "bun"),
    "chasenmage": ("shoulder", "none", "bun"),
    "katsuyamamage": ("shoulder", "none", "bun"),
    "marumage": ("shoulder", "none", "bun"),
    "nihongami": ("shoulder", "none", "bun"),
    "liangbatou": ("shoulder", "parted", "bun"),
    "shuangyaji": ("shoulder", "parted", "bun"),
    "danyaji": ("shoulder", "parted", "bun"),
    "double_luo_ji": ("shoulder", "parted", "bun"),
    "feixianji_(hairstyle)": ("shoulder", "parted", "bun"),
    "mizura": ("shoulder", "parted", "bun"),
    "beehive_hairdo": ("shoulder", "any", "bun"),
    "victory_rolls": ("shoulder", "parted", "loose"),
    "comb_over": ("ear", "side", "loose"),
    "fade_(haircut)": ("ear", "any", "loose"),
    "tonsure": ("ear", "none", "loose"),
    "rattail": ("shoulder", "any", "loose"),
    "kishimen_hair": ("chest", "straight", "loose"),
    "triangle-shaped_hair": ("shoulder", "any", "loose"),
    "hair_rings": ("chest", "any", "twintails"),
    "braided_hair_rings": ("chest", "any", "twintails"),
    "side_drill": ("chest", "any", "loose"),
    "low_drills": ("chest", "any", "twintails"),
    "multiple_drills": ("chest", "any", "loose"),
    "quad_drills": ("chest", "any", "loose"),
    "afro_puffs": ("ear", "none", "bun"),
    "low-tied_long_hair": ("waist", "any", "ponytail"),
    "braided_bun": ("shoulder", "any", "bun"),
    "bantu_knots": ("ear", "none", "bun"),
    "cone_hair_bun": ("shoulder", "any", "bun"),
    "doughnut_hair_bun": ("shoulder", "any", "bun"),
    "heart_hair_bun": ("shoulder", "any", "bun"),
    "star_hair_bun": ("shoulder", "any", "bun"),
    "triangle_hair_bun_with_corners_toward_head": ("shoulder", "any", "bun"),
    "very_low_bun": ("shoulder", "any", "bun"),
    "bow-shaped_hair": ("chest", "any", "loose"),
    "heart-shaped_hair": ("chest", "any", "loose"),
    "star-shaped_hair": ("chest", "any", "loose"),
    "flower-shaped_hair": ("chest", "any", "loose"),
    "peacock_hair": ("chest", "any", "loose"),
    "tail-shaped_hair": ("chest", "any", "ponytail"),
    "wrapped_hair": ("chest", "any", "loose"),
    "forked_hair": ("chest", "any", "loose"),
    "high-ended_braid": ("chest", "any", "braid"),
    "shouten_pegasus_mix_mori": ("shoulder", "any", "loose"),
}


KNOWN_FAMILY = {
    "afro",
    "afro_puffs",
    "bantu_knots",
    "beehive_hairdo",
    "bob_cut",
    "bow-shaped_hair",
    "bowl_cut",
    "box_braids",
    "braided_hair_rings",
    "buzz_cut",
    "chasenmage",
    "chonmage",
    "comb_over",
    "cone_hair_bun",
    "cornrows",
    "crew_cut",
    "crown_braid",
    "danyaji",
    "double_luo_ji",
    "doughnut_hair_bun",
    "dreadlocks",
    "drill_hair",
    "dutch_braided_ponytail",
    "enpera",
    "fade_(haircut)",
    "feathered_hair",
    "feixianji_(hairstyle)",
    "flattop",
    "flower-shaped_hair",
    "forked_hair",
    "french_braided_ponytail",
    "front_braid",
    "hair_rings",
    "half_crown_braid",
    "heart-shaped_hair",
    "heart_hair_bun",
    "high-ended_braid",
    "hime_cut",
    "inverted_bob",
    "jellyfish_cut",
    "katsuyamamage",
    "kishimen_hair",
    "layered_hair",
    "liangbatou",
    "long_braid",
    "low_drills",
    "marumage",
    "mizura",
    "mohawk",
    "mullet",
    "multiple_braids",
    "multiple_drills",
    "nape_braid",
    "nihongami",
    "peacock_hair",
    "pixie_cut",
    "pompadour",
    "quad_drills",
    "quiff",
    "rattail",
    "ribbon_braid",
    "ringlets",
    "rope_braid",
    "scene_cut",
    "short_hair_with_long_locks",
    "shouten_pegasus_mix_mori",
    "shuangyaji",
    "side_drill",
    "sidecut",
    "spiked_hair",
    "star-shaped_hair",
    "star_hair_bun",
    "tail-shaped_hair",
    "tonsure",
    "topknot",
    "triangle-shaped_hair",
    "triangle_hair_bun_with_corners_toward_head",
    "undercut",
    "very_low_bun",
    "victory_rolls",
    "wolf_cut",
    "wrapped_hair",
}


def hairstyle_role(row):
    t = tag(row)
    if t in TIE_TERMS:
        return "tie"
    if t in MARK_TERMS:
        return "mark"
    if t in COMPOUND_TERMS:
        return "compound"
    if t in OTHER_TERMS:
        return "other"
    if t in KNOWN_FAMILY:
        return "family"
    # New mother-lexicon term: never silently a name. Classify it in
    # the tables above, then re-run.
    print(f"UNCLASSIFIED hairstyle term: {t} ({row['id']})")
    return "other"


def hairstyle_defaults(row):
    t = tag(row)
    if t in DEFAULTS:
        return DEFAULTS[t]
    if "braid" in t:
        return ("chest", "any", "braid")
    if "bun" in t or "mage" in t:
        return ("shoulder", "any", "bun")
    if "ponytail" in t or "sidetail" in t:
        return ("chest", "any", "ponytail")
    if "twintail" in t or "tails" in t:
        return ("chest", "any", "twintails")
    if "short" in t:
        return ("chin", "any", "loose")
    if "long" in t:
        return ("waist", "any", "loose")
    return ("shoulder", "any", "loose")


BANGS_MAP = {}  # filled by rule below; explicit overrides first
BANGS_OVERRIDES = {
    "blunt_bangs": "bangs: straight", "arched_bangs": "bangs: straight",
    "short_bangs": "bangs: straight", "v-bangs": "bangs: straight",
    "center-flap_bangs": "bangs: straight",
    "pointed_bangs": "bangs: straight",
    "swept_bangs": "bangs: side", "diagonal_bangs": "bangs: side",
    "asymmetrical_bangs": "bangs: side",
    "parted_bangs": "bangs: parted", "curtained_hair": "bangs: parted",
    "double-parted_bangs": "bangs: parted",
    "wispy_bangs": "bangs: straight", "choppy_bangs": "bangs: straight",
    "cut_bangs": "bangs: straight", "fanged_bangs": "bangs: straight",
    "curly_bangs": "bangs: straight", "long_bangs": "bangs: straight",
    "hair_between_eyes": "bangs: straight",
    "feathered_bangs": "bangs: side",
}
BANGS_EN_OVERRIDES = {
    "Bardot bangs": "bangs: parted", "Birkin bangs": "bangs: straight",
    "French bangs": "bangs: straight", "Heavy bangs": "bangs: straight",
    "shaggy bangs": "bangs: straight", "Comma Hair": "bangs: side",
    "bottleneck bangs": "bangs: parted",
}


def bangs_mapping(row):
    t, en = tag(row), name(row, "en").lower()
    if t in BANGS_OVERRIDES:
        return BANGS_OVERRIDES[t]
    if name(row, "en") in BANGS_EN_OVERRIDES:
        return BANGS_EN_OVERRIDES[name(row, "en")]
    if en == "no bangs":
        return "bangs: none"
    if "sidelock" in t or "sidelocks" in t:
        return "supplement (sidelocks)"
    return "supplement (bangs form)"


LENGTH_MAP = {
    "very_short_hair": "landmark: ear (above)",
    "short_hair": "landmark: ear–chin",
    "medium_hair": "landmark: shoulder",
    "long_hair": "landmark: chest–waist",
    "very_long_hair": "landmark: waist–hip",
    "absurdly_long_hair": "landmark: below hip",
    "bald": "landmark: none (no hair)",
    "balding": "supplement (hair loss)",
}

COLOUR_GROUPS = [
    ("Pattern carriers", {
        "streaked_hair": "pattern: streak",
        "colored_inner_hair": "pattern: inner",
        "gradient_hair": "pattern: gradient",
        "split-color_hair": "pattern: split",
        "colored_tips": "pattern: tips",
        "striped_hair": "pattern: streak (variant)",
        "balayage": "pattern: gradient (variant)",
    }),
    ("Placement vocabulary", {
        "dyed_bangs": "placement: fringe",
        "colored_sidelocks": "placement: sidelocks",
        "single_hair_streak": "placement: single streak",
        "dyed_ahoge": "placement: ahoge",
    }),
    ("Umbrella terms", {
        "two-tone_hair": "umbrella (two colours, arrangement open)",
        "multicolored_hair": "umbrella (two or more colours)",
    }),
]


PLACEMENT_ADDED = [
    ("fringe", "placement: fringe"),
    ("nape", "placement: nape"),
    ("ear-side inner layer", "placement: ear-side inner layer"),
    ("face-framing streaks", "placement: face-framing streaks"),
    ("one side", "placement: one side (side stated in the segment)"),
    ("scattered", "placement: scattered through the hair"),
]


def colour_group(row):
    t, en = tag(row), name(row, "en")
    for group, mapping in COLOUR_GROUPS:
        if t in mapping:
            return group, mapping[t]
    if en in ("Highlights", "Lowlights", "babylights", "sombre", "balayage",
              "money piece") or name(row, "zh") == "耳圈染":
        label = {"Highlights": "pattern: streak (variant)",
                 "Lowlights": "pattern: streak (variant, darker)",
                 "babylights": "pattern: streak (variant, fine)",
                 "sombre": "pattern: gradient (variant)",
                 "balayage": "pattern: gradient (variant)",
                 "money piece": "placement: face-framing streaks"}.get(
                     en, "placement: ear-side inner layer")
        group = "Placement vocabulary" if "placement" in label \
            else "Pattern carriers"
        return group, label
    if t.endswith("_streaks"):
        return "Pattern carriers", "pattern: streak (fixed colour)"
    if t.endswith("_hair") and "patterned" not in t and "starry" not in t \
            and "iridescent" not in t and "rainbow" not in t \
            and "spotted" not in t:
        return "Base colours", "base colour"
    return "Other colour effects", "supplement (colour effect)"


def main():
    unused = [i for i in FACE_MAP if i not in FACE]
    assert not unused, f"FACE_MAP ids absent from mother lexicon: {unused}"
    counts = {}
    face_lines = [
        "# Face vocabulary",
        "",
        "Terms copied from the visual-lexicon mother lexicon and",
        "reorganized by the face dimensions in `face-hair-structure.md`.",
        "The copy in this skill is authoritative for appearance work;",
        "the mother lexicon keeps tag verification and cross-category",
        "lookup (sync rule in SKILL.md). A term maps to an enum value,",
        "a near variant of one, or supplement-only vocabulary for the",
        "prose supplement. Expression and state terms that share a",
        "lexicon subcategory are not copied; they belong to expression,",
        "not resting construction. Rows marked `added here` have no",
        "mother-lexicon term in any language: no id, and their tag is",
        "unconfirmed until lexicon lookup — never invent one.",
        "",
    ]
    for section, subcategory in FACE_SECTIONS:
        rows = [r for r in FACE.values()
                if r["subcategory"]["value"] == subcategory]
        copied = [r for r in rows if r["id"] in FACE_MAP]
        counts[subcategory] = (len(copied), len(rows))
        face_lines += [f"## {section}", "", HEADER.rstrip("\n")]
        for row in sorted(copied, key=lambda r: FACE_MAP[r["id"]]):
            face_lines.append(term_row(row, FACE_MAP[row["id"]]))
        for term, mapping in FACE_ADDED.get(section, []):
            face_lines.append(
                f"| {term} | — | — | — | added here | {mapping} |")
        face_lines.append("")
    (OUT / "vocabulary-face.md").write_text("\n".join(face_lines))

    hair_lines = [
        "# Hair vocabulary",
        "",
        "Terms copied from the visual-lexicon mother lexicon and",
        "reorganized for the hairstyle styling and colour groups in",
        "`face-hair-structure.md`. The copy in this skill is",
        "authoritative for appearance work; the mother lexicon keeps",
        "tag verification and cross-category lookup (sync rule in",
        "SKILL.md).",
        "",
        "Hairstyle role: `family` fixes a whole-head form and is a",
        "hairstyle name; `tie` is a pure tie form",
        "and must not be recorded as the name (it is recorded as the tie",
        "term); `mark` is recorded as a mark term; `compound` fixes",
        "name and tie together; `other` is state, placement or volume",
        "vocabulary for the supplement. Defaults give the name's usual",
        "form — usual_length landmark (ear/chin/shoulder/chest/waist/",
        "hip), usual bangs, usual tie — so length_delta and bangs keep",
        "have something to be relative to, and a variant contradicting",
        "the usual form is a visible conflict. Defaults are design",
        "convention recorded here (origin: manual), not lexicon facts;",
        "correct them in this file. Only tagged hairstyle terms are",
        "copied; untagged terms stay in the mother lexicon.",
        "",
        "## hairstyle",
        "",
        "| Term (en) | zh | ja | danbooru_tag | Lexicon id | Role | "
        "Usual length | Usual bangs | Usual tie |",
        "|---|---|---|---|---|---|---|---|---|",
    ]
    styles = [r for r in HAIR.values()
              if r["subcategory"]["value"] == "hair/hairstyle" and tag(r)]
    counts["hair/hairstyle (tagged)"] = (len(styles), 449)
    role_counts = {}
    for row in sorted(styles, key=lambda r: (hairstyle_role(r), tag(r))):
        role = hairstyle_role(row)
        role_counts[role] = role_counts.get(role, 0) + 1
        if role in ("family", "compound"):
            length, bangs, tie = hairstyle_defaults(row)
        else:
            length = bangs = tie = "—"
        hair_lines.append(
            "| {} | {} | {} | {} | {} | {} | {} | {} | {} |".format(
                cell(name(row, "en")), cell(name(row, "zh")),
                cell(name(row, "ja")), cell(tag(row)), row["id"], role,
                length, bangs, tie))
    hair_lines += ["", "## bangs", "",
                   "The bangs segment holds one of these terms (or keep/none):",
                   "selectable terms have an English term and a class or supplement",
                   "(bangs form) mapping. Sidelocks rows and rows with no English",
                   "term are supplement vocabulary. The Maps to class compares",
                   "against a name's usual bangs; it is not the field value.",
                   "", HEADER.rstrip("\n")]
    bangs = [r for r in HAIR.values()
             if r["subcategory"]["value"] == "hair/bangs"]
    counts["hair/bangs"] = (len(bangs), len(bangs))
    for row in sorted(bangs, key=lambda r: bangs_mapping(r)):
        hair_lines.append(term_row(row, bangs_mapping(row)))
    hair_lines += ["", "## length", "", HEADER.rstrip("\n")]
    lengths = [r for r in HAIR.values()
               if r["subcategory"]["value"] == "hair/length"]
    counts["hair/length"] = (len(lengths), len(lengths))
    for row in lengths:
        mapping = LENGTH_MAP.get(tag(row), "supplement (length form)")
        hair_lines.append(term_row(row, mapping))
    hair_lines += ["", "## color_pattern", ""]
    colours = [r for r in HAIR.values()
               if r["subcategory"]["value"] == "hair/colour"]
    counts["hair/colour"] = (len(colours), len(colours))
    grouped = {}
    for row in colours:
        group, label = colour_group(row)
        grouped.setdefault(group, []).append((row, label))
    for group in ("Pattern carriers", "Base colours",
                  "Placement vocabulary", "Umbrella terms",
                  "Other colour effects"):
        hair_lines += [f"### {group}", "", HEADER.rstrip("\n")]
        for row, label in sorted(grouped.get(group, []),
                                 key=lambda pair: pair[1]):
            hair_lines.append(term_row(row, label))
        if group == "Placement vocabulary":
            for term, label in PLACEMENT_ADDED:
                hair_lines.append(
                    f"| {term} | — | — | — | added here | {label} |")
        hair_lines.append("")
    (OUT / "vocabulary-hair.md").write_text("\n".join(hair_lines))

    for key, (copied, total) in counts.items():
        print(f"{key}: copied {copied} of {total}")
    print("hairstyle roles:", role_counts)


if __name__ == "__main__":
    main()
