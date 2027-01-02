# Costume vocabulary copy: inventory and exclusions

Date: 2027-01-02. Basis: `docs/research/2027-01-02-lexicon-alignment.md`
(consumers use disjoint term categories; Chang replaced the facets
proposal with gradual copy-and-reorganize, appearance first #70/#72)
and the costume four axes (#71: layer / silhouette / category /
material; category variants are entries, wearing state stays prose,
colour belongs to color-design).

## Inventory (mother lexicon, visual-basics-clothing.jsonl)

| Subcategory | Terms | Tagged | Copied |
|---|---:|---:|---:|
| clothing/tops | 703 | 463 | 225 |
| clothing/details | 451 | 331 | 275 |
| clothing/bottoms-dresses | 471 | 309 | 188 |
| clothing/headwear | 319 | 269 | 191 |
| clothing/hair-ornaments | 249 | 244 | 186 |
| clothing/footwear-hosiery | 346 | 242 | 164 |
| clothing/jewellery | 221 | 175 | 157 |
| clothing/outfits | 236 | 214 | 148 |
| clothing/neckwear-gloves | 268 | 230 | 112 |
| clothing/pattern-fabric | 306 | 120 | 118 |
| clothing/swimwear | 129 | 126 | 79 |
| clothing/glasses-masks | 104 | 94 | 82 |
| clothing/school-uniform | 96 | 94 | 87 |
| clothing/traditional | 148 | 124 | 82 |
| clothing/uniforms | 87 | 86 | 75 |
| clothing/armour | 80 | 76 | 65 |
| clothing/wearing-state | 110 | 102 | 0 |
| Total | 4,324 | 3,299 | 2,234 |

## Copy rule and exclusions

Copied: tagged terms minus two exclusion classes. Every exclusion is
counted; nothing is dropped silently.

- Untagged, 1,025: stay in the mother lexicon. They cannot pass
  compile-time tag lookup, the same scope rule as the hairstyle copy
  (185 tagged of 449).
- Wearing state, 249 tagged: the wearing-state subcategory (102)
  plus state-marked terms filed elsewhere (147: open_jacket,
  torn_skirt, wet_shirt, sleeves_rolled_up, hood_down, unworn_shirt,
  panties_aside, jacket_partially_removed, shirt_tucked_in,
  no_gloves, shirt_under_sweater, hat_over_eyes, ...). State
  stays prose and `toggle` owns switching (costume.md names open
  jacket, rolled sleeves and hood down explicitly). Copying them as
  entries would freeze a state into the category row.
- Colour variants with base present, 816: white_shirt where shirt
  stands, black_gloves where gloves stands, including multicolored,
  two-tone and gradient prefixes (multicolored_shirt, two-tone_dress).
  Pattern prefixes (striped, plaid, checkered, polka-dot, print) are
  deliberately kept and marked variant: pattern kind and scale belong
  to costume, unlike hue. Colour is not a costume
  axis; the base entry is copied and color-design fills the colour.
  Colour-first terms whose base does not exist as a tagged entry are
  copied (they are the only entry for that garment).

Result: 2,234 rows in six files split by garment-family group (head,
torso, whole outfit, lower, accessories, details-material), each row
with lexicon id, zh/ja/en names, danbooru_tag, primary part (spans
where cross-part), usual layer and role.

## Classification

Roles: item 763, accessory 506, whole outfit 311, detail 280,
variant 256, material-pattern 118. Usual layers: L1 1,311, L3 474,
L0 230, L2 101, material-pattern rows carry no layer (118). Parts:
torso 919, head 527, legs 230, neck 136, feet 108, arms 91, hands 73,
waist 29, back 3, any 118 (material-pattern). The file grouping is
by garment family, not strictly by part: earrings stand in the
accessories file with part head, dresses in the lower file with part
torso (spans legs). The Part column states the matrix part.

Classification is rule-based in the generator
(`docs/loom/2027-01-02-costume-vocabulary-copy/evidence/generate_vocabulary.py`)
with explicit override tables as the audit surface. Usual layer is
design convention (origin: manual): layer is assigned by purpose in
the outfit, so the table value is a default for matrix placement,
never a lexicon fact and never an override of the assignment.

Known limits, recorded rather than hidden:

- Rule classification will misjudge some rows' part or usual layer
  (a hat that is identity L3 in one outfit is L1 in another; that is
  the assignment rule working, not an error). Corrections go into
  the generator's override tables and the tables are regenerated;
  the skill copy is authoritative meanwhile.
- Variant detection is marker-based (cropped, oversized, sleeveless,
  ...). A variant with no marker reads as item; selecting it as the
  entry is still correct, only the role label is coarse.
- design/material (133 terms, 3 tagged) and design/fashion-style
  (173, 10 tagged) are not copied: general material names and style
  words are not costume category entries. Pattern and fabric terms
  inside clothing (120 tagged) are copied as material-pattern.
- Actual image-model obedience per entry is unverified; that belongs
  to a visual QA layer, not this copy.

## Sync rule

The skill copy is authoritative for costume classification and
selection. Mother-lexicon updates do not flow in automatically;
re-copying compares by lexicon id, names and tags follow the mother
lexicon, classification conflicts are won by the skill copy, and the
difference is recorded at copy time. The mother lexicon keeps tag verification and
cross-category lookup. This mirrors the appearance copy (#70/#72).
