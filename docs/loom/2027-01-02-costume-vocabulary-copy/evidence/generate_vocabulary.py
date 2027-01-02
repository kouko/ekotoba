#!/usr/bin/env python3
"""Copy costume terms from the mother lexicon into costume-design.

Reads plugin/skills/visual-lexicon/data/visual-basics-clothing.jsonl
(never writes there) and emits references/vocabulary-*.md split by
matrix part group, classified by part / usual layer / role.

Copy rule: tagged clothing terms, minus wearing-state terms wherever
they sit (the wearing-state subcategory and state-marked terms such
as open_jacket or torn_skirt; state stays prose, toggle owns
switching), minus colour variants whose base
entry exists (colour belongs to color-design; the base entry is
copied). Untagged terms stay in the mother lexicon.

Classification tables and keyword rules below are the audit surface.
Usual layer is design convention (origin: manual): layer is assigned
by purpose in the outfit, and the usual value is only a default.
Re-running after a mother-lexicon update shows what changed; the
skill copy stays authoritative (see SKILL.md sync rule). A term in a
subcategory with no file mapping is reported, never silently copied.
"""

import json
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parents[4]
DATA = ROOT / "plugin/skills/visual-lexicon/data"
OUT = ROOT / "plugin/skills/costume-design/references"

# Wearing-state markers: state variants of an entry, wherever the
# mother lexicon filed them. State stays prose; toggle owns switching.
STATE_MARKERS = (
    "open_", "partially_open", "torn_", "wet_", "unbuttoned",
    "unzipped", "rolled_up", "hood_down", "hood_up", "ripped_",
    "unworn_", "_aside", "partially_removed", "untied_", "undone_",
    "pushed_up", "tucked", "_under_", "_over_",
)
# Absence markers: no_gloves and kin record that an item is not worn.
ABSENCE_PREFIX = "no_"

COLOURS = (
    "black white red blue green pink yellow purple brown grey gray orange "
    "silver gold aqua teal beige navy lavender mint turquoise blonde cream "
    "ivory maroon burgundy multicolored two-tone gradient"
).split()

# subcategory -> (file, section heading)
FILES = {
    "clothing/headwear": ("vocabulary-head.md", "Headwear"),
    "clothing/hair-ornaments": ("vocabulary-head.md", "Hair ornaments"),
    "clothing/glasses-masks": ("vocabulary-head.md", "Glasses and masks"),
    "clothing/tops": ("vocabulary-torso.md", "Tops"),
    "clothing/traditional": ("vocabulary-torso.md", "Traditional garments"),
    "clothing/armour": ("vocabulary-torso.md", "Armour"),
    "clothing/outfits": ("vocabulary-whole-outfit.md", "Outfits"),
    "clothing/uniforms": ("vocabulary-whole-outfit.md", "Uniforms"),
    "clothing/school-uniform": ("vocabulary-whole-outfit.md", "School uniforms"),
    "clothing/swimwear": ("vocabulary-whole-outfit.md", "Swimwear"),
    "clothing/bottoms-dresses": ("vocabulary-lower.md", "Bottoms and dresses"),
    "clothing/footwear-hosiery": ("vocabulary-lower.md", "Footwear and hosiery"),
    "clothing/jewellery": ("vocabulary-accessories.md", "Jewellery"),
    "clothing/neckwear-gloves": ("vocabulary-accessories.md", "Neckwear and gloves"),
    "clothing/details": ("vocabulary-details-material.md", "Details"),
    "clothing/pattern-fabric": ("vocabulary-details-material.md", "Pattern and fabric"),
}

FILE_TITLES = {
    "vocabulary-head.md": ("Head vocabulary",
                           "head-part rows of the layer matrix: headwear, "
                           "hair ornaments, glasses and masks"),
    "vocabulary-torso.md": ("Torso vocabulary",
                            "torso-part rows: tops, traditional garments "
                            "and armour"),
    "vocabulary-whole-outfit.md": ("Whole-outfit vocabulary",
                                   "entries that stand for a whole outfit "
                                   "or uniform, plus swimwear"),
    "vocabulary-lower.md": ("Lower-body vocabulary",
                            "waist, legs and feet rows: bottoms, dresses, "
                            "footwear and hosiery"),
    "vocabulary-accessories.md": ("Accessory vocabulary",
                                  "jewellery, neckwear and gloves"),
    "vocabulary-details-material.md": ("Detail and material vocabulary",
                                       "detail entries for trims, "
                                       "fastenings and construction parts, "
                                       "and material-pattern entries for "
                                       "the material axis"),
}

# Shape-variant modifiers: a term carrying one is a variant entry of
# its own (fit / length / sleeve / collar / exposure), never composed.
VARIANT_MARKERS = (
    "cropped", "oversized", "baggy", "tight", "loose", "sleeveless",
    "strapless", "backless", "halter", "off-shoulder", "high-waist",
    "low-rise", "mini", "micro", "wide", "puffy", "detached",
    "asymmetrical", "see-through", "sheer", "short_", "long_",
    "knee-length", "thigh-length", "floor-length", "ankle-length",
    "elbow_gloves", "elbow_sleeves", "fingerless",
    "striped_", "plaid_", "checkered_", "polka_dot_", "_print_", "single_", "one-piece", "side-tie",
    "highleg", "lowleg", "turtleneck", "v-neck", "crew_neck",
    "scoop", "plunging", "deep_v", "open_", "closed_", "hooded",
    "fur-trimmed", "frilled", "lace-trimmed", "ribbon-trimmed",
    "high_collar", "wide_sleeve", "bell_sleeve", "leg_o'_mutton",
)

# Explicit overrides: tag -> (part, usual layer, role); None keeps rule.
OVERRIDES = {
    "apron": ("torso (spans legs)", "L3", "item"),
    "waist_apron": ("waist", "L3", "item"),
    "maid_apron": ("torso (spans legs)", "L3", "item"),
    "frilled_apron": ("torso (spans legs)", "L3", "variant"),
    "obi": ("waist", "L1", "item"),
    "obijime": ("waist", "L1", "detail"),
    "obiage": ("waist", "L1", "detail"),
    "tasuki": ("torso", "L3", "detail"),
    "fundoshi": ("legs", "L0", "item"),
    "loincloth": ("legs", "L0", "item"),
    "sarong": ("legs", "L1", "item"),
    "hakama": ("legs", "L1", "item"),
    "hakama_skirt": ("legs", "L1", "item"),
    "belt": ("waist", "L1", "detail"),
    "sash": ("waist", "L3", "detail"),
    "shield": ("back", "L2", "item"),
    "cape": ("back (spans torso)", "L3", "item"),
    "cloak": ("back (spans torso)", "L3", "item"),
    "scarf": ("neck", "L3", "accessory"),
    "shawl": ("back (spans torso)", "L3", "item"),
    "hood": ("head", "L2", "detail"),
    "barefoot": ("feet", "L0", "detail"),
    "bikini_armor": ("torso (spans legs)", "L2", "item"),
    "underwear": (None, None, "item"),
    "leg_warmers": ("legs", None, None),
    "head_chain": ("head", None, None),
    "detached_hood": ("head", "L2", "detail"),
}

# Overskirt family (Chang 2027-01-02): P0+P1+P2 of the overskirt
# variants research, copied as a named exception to the tagged-only
# rule. id -> (level, part, usual layer, role, caution). Levels:
# construction / operation / whole gown / inner structure. Rows
# already copied by the tagged rule keep their rule classification;
# the guide in vocabulary-lower.md lists every family term.
FAMILY = {
    # P0
    "ek-018015": ("construction", "legs", "L1", "item",
                  "kilt: flat front aprons over side/back pleats; "
                  "women's plaid skirts are often filed separately, "
                  "so name the pleats and straps"),
    "ek-002057": ("construction", "legs", "L3", "item",
                  "showgirl skirt: sides and back only, front fully "
                  "open over a leotard-like bottom; mutually exclusive "
                  "with overskirt over a separate skirt"),
    "ek-000636": ("construction", "waist", "L3", "item",
                  "pelvic curtain (maedare): front/back rectangular "
                  "hanging panels; the front-panel word of the family"),
    "ek-004458": ("construction", "legs", "L2", "item",
                  "kusazuri: segmented hanging armour skirt; panel "
                  "count is a design parameter"),
    "ek-018016": ("construction", "legs", "L2", "item",
                  "tassets: separate thigh plates under the faulds"),
    "ek-018017": ("construction", "legs", "L2", "item",
                  "pteruges: strip skirt of a classical cuirass; "
                  "teaching-level sources, mark confidence low"),
    "ek-014210": ("construction", "legs", "L1", "item",
                  "wrap skirt: one panel wraps and ties; tagging "
                  "practice is conservative, corpus may understate it"),
    "ek-001570": ("construction", "legs", "L1", "item",
                  "sarong: unshaped rectangle tied at the hip, "
                  "unlike the cut wrap skirt"),
    "ek-018018": ("construction", "legs", "L1", "variant",
                  "side-tie skirt: wrap closure tied at one side"),
    "ek-014068": ("inner structure", "legs", "L0", "detail",
                  "crinoline: full cage under the skirt; gives "
                  "silhouette only, not an overskirt part"),
    "ek-014075": ("inner structure", "legs", "L0", "detail",
                  "bustle: rear pad or half-cage; the visible pouf "
                  "and front apron are separate drapery, name both"),
    # P1 (no tag in the mother lexicon; rows read unconfirmed)
    "ek-014044": ("whole gown", "torso (spans legs)", "L1",
                  "whole outfit",
                  "robe à la polonaise: one-piece bodice plus "
                  "swagged overskirt; for the skirt effect alone use "
                  "swagged overskirt"),
    "ek-018019": ("operation", "legs", "L3", "variant",
                  "swagged overskirt: cords draw the skirt into "
                  "three swags over the underskirt"),
    "ek-018020": ("operation", "legs", "L3", "variant",
                  "looped-up overskirt (retroussée): lifted by "
                  "loops; an operation over a base skirt, not a cut"),
    "ek-018021": ("construction", "legs", "L3", "variant",
                  "open-front overskirt: whole front open over the "
                  "underskirt panel; never front slit, which is a line"),
    "ek-014517": ("construction", "waist", "L3", "detail",
                  "peplum: short flared waist panel to the upper "
                  "thigh; longer than mid-thigh it is an overskirt, "
                  "and it pulls a modern top with it"),
    "ek-014049": ("inner structure", "legs", "L0", "detail",
                  "pannier: side hip cages, flat front and back; "
                  "silhouette only (the Japanese name covers any "
                  "skirt support, wider than this)"),
    "ek-014221": ("construction", "legs", "L3", "item",
                  "apron skirt: front-only overskirt panel; the "
                  "phrase has a recorded generation failure (the top "
                  "turned into an apron), prefer tablier wording"),
    "ek-018022": ("construction", "legs", "L3", "detail",
                  "tablier front panel: apron panel sewn into the "
                  "waistband, overskirt draping to sides and back"),
    "ek-018023": ("construction", "legs", "L3", "variant",
                  "panelled overskirt: sewn gore panels shape the "
                  "volume; panels do not swing separately"),
    "ek-018024": ("construction", "legs", "L3", "variant",
                  "separate hanging panels: waist-fixed panels "
                  "swinging independently, the cloth war-skirt form"),
    "ek-018025": ("operation", "legs", "L3", "variant",
                  "tucked-up overskirt: hem tucked into the "
                  "waistband; an operation with no historical name, "
                  "never call it polonaise"),
    # P2 (whole gown / obscure historical; bodice comes with them)
    "ek-018026": ("whole gown", "torso (spans legs)", "L1",
                  "whole outfit",
                  "sacque: sack-back pleats to the ground over "
                  "panniers; same gown as robe à la française — "
                  "pick one name, never both"),
    "ek-014043": ("whole gown", "torso (spans legs)", "L1",
                  "whole outfit",
                  "robe à la française: open front over stomacher "
                  "and petticoat, Watteau back pleats, pannier width"),
    "ek-014045": ("whole gown", "torso (spans legs)", "L1",
                  "whole outfit",
                  "robe à l'anglaise: fitted-back open robe over a "
                  "decorated petticoat"),
    "ek-014047": ("whole gown", "torso (spans legs)", "L1",
                  "whole outfit",
                  "mantua: one-piece gown, front edges drawn back "
                  "into drapery at the waist"),
    "ek-018027": ("whole gown", "torso (spans legs)", "L2", "item",
                  "casaquin: hip-length fitted jacket with back "
                  "pleats and flared skirt over a separate petticoat"),
    "ek-018028": ("whole gown", "torso (spans legs)", "L2", "item",
                  "pet-en-l'air: short sack-back jacket over a "
                  "separate petticoat"),
    "ek-014109": ("whole gown", "torso (spans legs)", "L2", "item",
                  "caraco: fitted jacket flaring below the waist "
                  "over a separate petticoat; casaquin group"),
    "ek-014054": ("whole gown", "torso (spans arms, legs)", "L2",
                  "whole outfit",
                  "redingote: coat logic, lapels and buttons, front "
                  "fully open over the inner skirt"),
    "ek-006139": ("construction", "torso (spans legs)", "L3", "item",
                  "surcoat: shoulder-anchored front/back panels, "
                  "sides open; brings the torso with it"),
    "ek-018029": ("construction", "torso (spans legs)", "L3",
                  "variant",
                  "sideless surcoat: armholes open shoulder to hip "
                  "over the gown beneath"),
    "ek-018030": ("construction", "legs", "L3", "item",
                  "safeguard: wrap-around riding overskirt over "
                  "skirt or breeches"),
    "ek-018031": ("construction", "legs", "L3", "item",
                  "tunic skirt: tunic-cut outer layer shorter than "
                  "the underskirt"),
}


def load():
    return [json.loads(line)
            for line in (DATA / "visual-basics-clothing.jsonl").open()]


def name(row, lang):
    value = row["names"].get(lang)
    return value["value"] if value else ""


def tag(row):
    value = row.get("danbooru_tag")
    return value["value"] if value and value.get("value") else ""


def cell(text):
    return text.replace("|", "\\|") if text else "—"


def has(t, *words):
    return any(w in t for w in words)


def part_of(row):
    t, sub = tag(row), row["subcategory"]["value"]
    if sub in ("clothing/headwear", "clothing/hair-ornaments",
               "clothing/glasses-masks"):
        return "head"
    if sub == "clothing/tops":
        if has(t, "dress_shirt"):
            return "torso"
        return "torso (spans arms)" if has(
            t, "sleeve", "coat", "jacket", "sweater", "hoodie", "parka",
            "blazer", "cardigan") \
            else "torso"
    if sub == "clothing/traditional":
        if has(t, "hakama", "sarong", "fundoshi", "loincloth"):
            return "legs"
        if has(t, "obi", "sash"):
            return "waist"
        if has(t, "kimono", "yukata", "hanfu", "cheongsam", "china_dress",
               "ao_dai", "sari", "clothes", "dress", "robe", "gown"):
            return "torso (spans arms, legs)"
        return "torso"
    if sub == "clothing/armour":
        if has(t, "gauntlet", "bracer", "vambrace", "wrist", "kote"):
            return "hands (spans arms)"
        if has(t, "pauldron", "sode", "shoulder", "arm_"):
            return "arms"
        if has(t, "greave", "shin", "leg_", "knee", "fauld", "kusazuri",
               "crotch"):
            return "legs"
        if has(t, "helmet", "helm", "gorget"):
            return "head (spans neck)" if "gorget" in t else "head"
        if has(t, "shield"):
            return "back"
        return "torso"
    if sub in ("clothing/outfits", "clothing/uniforms",
               "clothing/school-uniform"):
        if has(t, "apron"):
            return "waist" if "waist" in t else "torso (spans legs)"
        if has(t, "shorts", "skirt", "pants"):
            return "legs"
        if has(t, "shirt", "jersey", "coat"):
            return "torso (spans arms)"
        return "torso (spans legs)"
    if sub == "clothing/swimwear":
        if has(t, "bottom", "bikini_bottom"):
            return "legs"
        if has(t, "top", "bra"):
            return "torso"
        return "torso (spans legs)"
    if sub == "clothing/bottoms-dresses":
        if has(t, "dress", "gown", "jumpsuit", "romper", "overalls"):
            return "torso (spans legs)"
        if has(t, "belt", "waistband"):
            return "waist"
        return "legs"
    if sub == "clothing/footwear-hosiery":
        if has(t, "thighhigh", "pantyhose", "stocking", "tights",
               "kneehigh", "leggings", "legwear", "tabi_socks"):
            return "legs (spans feet)"
        return "feet"
    if sub == "clothing/jewellery":
        if has(t, "armlet"):
            return "arms"
        if has(t, "thighlet"):
            return "legs"
        if has(t, "belly_chain", "waist_chain"):
            return "waist"
        if has(t, "nipple"):
            return "torso"
        if has(t, "barefoot_sandals", "anklet", "toe_ring"):
            return "feet"
        if has(t, "earring", "ear_", "earclip", "piercing", "hair",
               "tiara", "crown", "diadem", "forehead", "jewel_under_eye",
               "head"):
            return "head"
        if has(t, "necklace", "choker", "pendant", "locket", "torc"):
            return "neck"
        if has(t, "bracelet", "ring", "bangle", "wrist", "cuff_links"):
            return "hands"
        if has(t, "anklet"):
            return "feet"
        if has(t, "brooch", "pin", "badge", "medal"):
            return "torso"
        return "neck"
    if sub == "clothing/neckwear-gloves":
        if has(t, "glove", "mitten", "gauntlet", "arm_warmer", "hand"):
            return "hands (spans arms)" if has(t, "elbow", "arm") else "hands"
        return "neck"
    if sub == "clothing/details":
        if has(t, "sleeve", "cuff", "armband", "shoulder"):
            return "arms"
        if has(t, "collar", "neckline", "choker", "hood"):
            return "neck"
        if has(t, "arm_belt"):
            return "arms"
        if has(t, "hat_belt", "hat_tassel"):
            return "head"
        if has(t, "leg_belt", "thigh_belt", "thigh_strap", "crotch"):
            return "legs"
        if has(t, "belt", "sash", "waist", "buckle", "pelvic"):
            return "waist"
        if has(t, "strap", "harness", "suspender"):
            return "torso (spans back)"
        if has(t, "thigh", "leg", "hem", "slit"):
            return "legs"
        if has(t, "pocket", "button", "zipper", "frill", "lace", "trim",
               "ribbon", "tassel", "epaulette", "cutout", "back"):
            return "torso"
        return "torso"
    if sub == "clothing/pattern-fabric":
        return "any"
    raise SystemExit(f"UNCLASSIFIED subcategory: {sub} ({row['id']})")


def layer_of(row):
    t, sub = tag(row), row["subcategory"]["value"]
    if sub == "clothing/pattern-fabric":
        return "—"
    if sub in ("clothing/jewellery", "clothing/hair-ornaments",
               "clothing/glasses-masks"):
        return "L3"
    if has(t, "socks", "thighhigh", "pantyhose", "stocking", "tights",
           "kneehigh", "underwear", "_bra", "panties", "camisole",
           "undershirt", "fundoshi", "loincloth", "tabi", "legwear",
           "no_shoes", "barefoot", "bikini", "swimsuit", "leotard",
           "bodysuit"):
        # swim/leotard base layer unless worn over other clothes
        if has(t, "over_clothes"):
            return "L3"
        return "L0"
    if has(t, "apron", "cape", "cloak", "scarf", "shawl", "harness",
           "crossbody", "sash", "tasuki", "stole", "mantle"):
        return "L3"
    if sub == "clothing/armour" or has(
            t, "parka", "windbreaker", "raincoat", "poncho", "overcoat",
            "trench_coat", "gauntlet", "helmet", "shield", "bulletproof"):
        return "L2"
    if has(t, "coat") and sub == "clothing/tops":
        return "L2"
    return "L1"


def role_of(row):
    t, sub = tag(row), row["subcategory"]["value"]
    if sub == "clothing/details":
        return "detail"
    if sub == "clothing/pattern-fabric":
        return "material-pattern"
    if sub in ("clothing/jewellery", "clothing/hair-ornaments",
               "clothing/glasses-masks"):
        return "accessory"
    if sub == "clothing/neckwear-gloves":
        return "item" if has(t, "glove", "mitten") else "accessory"
    if has(t, "_uniform", "_costume", "_clothes", "_fashion", "_outfit",
           "serafuku", "gakuran") or t in ("suit", "business_suit") or (
               t.endswith("_suit") and not has(t, "swimsuit", "bodysuit",
                                                "bathing_suit")):
        return "whole outfit"
    if sub in ("clothing/outfits", "clothing/uniforms",
               "clothing/school-uniform") and not has(
                   t, "apron", "shirt", "shorts", "jersey", "coat", "skirt"):
        return "whole outfit"
    if any(m in t for m in VARIANT_MARKERS):
        return "variant"
    return "item"


def classify(row):
    if row["id"] in FAMILY:
        _, part, layer, role, _ = FAMILY[row["id"]]
        return part, layer, role
    part, layer, role = part_of(row), layer_of(row), role_of(row)
    override = OVERRIDES.get(tag(row))
    if override:
        part = override[0] or part
        layer = override[1] or layer
        role = override[2] or role
    return part, layer, role


HEADER = ("| Term (en) | zh | ja | danbooru_tag | Lexicon id | Part | "
          "Usual layer | Role |\n|---|---|---|---|---|---|---|---|\n")

PREAMBLE = """# {title}

Terms copied from the visual-lexicon mother lexicon and reorganized
for {scope}. The copy in this skill is authoritative for costume
work; the mother lexicon keeps tag verification and cross-category
lookup (sync rule in SKILL.md).

Copy rule: tagged clothing terms only, plus the enumerated
overskirt-family exception in the family guide (vocabulary-lower.md):
those construction, operation, whole-gown and inner-structure
names are held even where the mother lexicon has
no tag, and their tag cell reads `unconfirmed` — no tag is invented.
Wearing-state terms are not copied,
wherever the mother lexicon filed them (state stays prose;
`toggle` owns switching), and colour
variants whose base entry exists are not copied (colour belongs to
color-design; the base entry stands here). Other untagged terms stay
in the mother lexicon.

Part is the item's primary matrix part, with `spans` for secondary
parts a cross-part item covers; never split or duplicate the item to
fill cells. Usual layer is the layer the item most often takes
(L0 base / L1 mid / L2 shell / L3 over) — design convention
recorded here (origin: manual), not a lexicon fact. Layer is
assigned by purpose in the outfit, and the usual value never
overrides that assignment: a shirt alone is L1, under a sweater it
works as L0. Role: `item` stands in the matrix; `variant` is a shape
variant entry of its own (fit, length, sleeve, collar) — selecting
the entry selects the variant, and variants are never composed into
a Cartesian product; `whole outfit` stands for a complete outfit or
uniform; `accessory` is an outfit-specific accessory (always-worn
accessories belong to appearance-design); `detail` fills trims,
fastenings and construction parts; `material-pattern` fills the
material axis (pattern kind and scale; pattern colours belong to
color-design).
"""


def main():
    rows = load()
    tagged = [r for r in rows if tag(r)]
    tags = {tag(r) for r in tagged}

    def colour_variant(row):
        t = tag(row)
        return any(t.startswith(c + "_") and t[len(c) + 1:] in tags
                   for c in COLOURS)

    state = [r for r in tagged
             if r["subcategory"]["value"] == "clothing/wearing-state"
             or any(m in tag(r) for m in STATE_MARKERS)
             or tag(r).startswith(ABSENCE_PREFIX)]
    colour = [r for r in tagged if colour_variant(r)]
    keep = [r for r in tagged if r not in state and not colour_variant(r)]
    by_id = {r["id"]: r for r in rows}
    missing = [i for i in FAMILY if i not in by_id]
    if missing:
        raise SystemExit(f"FAMILY ids missing from mother lexicon: "
                         f"{missing}; collect them there first")
    exception = [by_id[i] for i in FAMILY if by_id[i] not in keep]
    keep = keep + exception

    by_file = {}
    for row in keep:
        sub = row["subcategory"]["value"]
        if sub not in FILES:
            raise SystemExit(
                f"UNCLASSIFIED subcategory: {sub} ({row['id']}); "
                "classify it in FILES before re-copying")
        filename, section = FILES[sub]
        by_file.setdefault(filename, {}).setdefault(section, []).append(row)

    for filename, (title, scope) in FILE_TITLES.items():
        lines = [PREAMBLE.format(title=title, scope=scope)]
        sections = by_file.get(filename, {})
        ordered = [s for f, s in FILES.values() if f == filename]
        for section in ordered:
            section_rows = sections.get(section, [])
            lines += [f"## {section}", "", HEADER.rstrip("\n")]
            for row in sorted(section_rows,
                              key=lambda r: (classify(r)[2], tag(r) or name(r, "en"))):
                part, layer, role = classify(row)
                lines.append("| {} | {} | {} | {} | {} | {} | {} | {} |".format(
                    cell(name(row, "en")), cell(name(row, "zh")),
                    cell(name(row, "ja")),
                    cell(tag(row)) if tag(row) else "unconfirmed",
                    row["id"],
                    part, layer, role))
            lines.append("")
        if filename == "vocabulary-lower.md":
            lines += ["## Overskirt family guide", "",
                      "The overskirt family spans four levels; mixing "
                      "them unmarked pollutes selection. Construction "
                      "terms name a cut. Operation terms name what is "
                      "done to a base skirt (swagged, looped-up, "
                      "tucked-up) and need that base skirt named too. "
                      "Whole-gown terms bring their bodice with them; "
                      "for the skirt effect alone, use the operation "
                      "or construction term. Inner-structure terms "
                      "sit under the skirt and give silhouette only. "
                      "Rows stand in the garment-family files named in the "
                      "guide; "
                      "a tag cell reading `unconfirmed` means the "
                      "mother lexicon holds no tag and none is "
                      "invented.", "",
                      "| Term (en) | Lexicon id | Row file | Level | "
                      "Selection caution |",
                      "|---|---|---|---|---|"]
            for lexicon_id, (level, _p, _l, _r, caution) in \
                    FAMILY.items():
                row_file = FILES[by_id[lexicon_id]
                                 ["subcategory"]["value"]][0]
                lines.append("| {} | {} | {} | {} | {} |".format(
                    cell(name(by_id[lexicon_id], "en")), lexicon_id,
                    row_file, level, caution))
            lines.append("")
        (OUT / filename).write_text("\n".join(lines))

    print(f"clothing terms: {len(rows)}; tagged: {len(tagged)}; "
          f"untagged: {len(rows) - len(tagged)}")
    print(f"wearing-state excluded: {len(state)}; "
          f"colour variants with base excluded: {len(colour)}; "
          f"overskirt-family exception rows: {len(exception)}; "
          f"copied: {len(keep)}")
    for sub in sorted(FILES):
        total = sum(1 for r in tagged if r["subcategory"]["value"] == sub)
        copied = sum(1 for r in keep if r["subcategory"]["value"] == sub)
        print(f"{sub}: copied {copied} of {total} tagged")
    print("roles:", dict(Counter(classify(r)[2] for r in keep)))
    print("usual layers:", dict(Counter(classify(r)[1] for r in keep)))
    print("parts:", dict(Counter(classify(r)[0].split(" (")[0]
                                  for r in keep)))


if __name__ == "__main__":
    main()
