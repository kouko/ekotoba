# Spec: costume vocabulary copy

intent: 2027-01-02-costume-vocabulary-copy
pre-build-review: not-required — additive reference tables in one skill; lexicon data and CLI untouched; no existing costume file changes meaning; costume.md untouched to avoid PR #73 overlap

## Requirements
REQ-1 — Costume vocabulary by part
  WHEN costume-design selects a category entry, its own vocabulary
  references shall list the copied clothing terms split by garment-family
  group (head, torso, whole outfit, lower, accessories,
  details-material), with the Part column stating the matrix part, each with lexicon id, zh/ja/en names,
  danbooru_tag, primary part (with spans where cross-part), usual
  layer L0–L3 and role (item / variant / detail / accessory /
  whole outfit / material-pattern). The copied set shall be exactly
  the tagged clothing terms minus wearing-state terms (subcategory and state-marked terms such as open_jacket) and minus
  colour variants whose base entry exists → Acceptance #1, #2
REQ-2 — Variants are entries, state and colour are not
  Shape variants (fit, length, sleeve type, collar type) that exist
  as tagged terms shall stand as their own rows marked variant;
  no Cartesian product shall be generated. Wearing-state terms shall
  not be copied (state stays prose, toggle owns switching), and
  colour variants with an existing base entry shall not be copied
  (colour belongs to color-design; the base entry is copied)
  → Acceptance #2
REQ-3 — Usual layer is convention
  Each row's usual layer shall be marked in the table preamble as
  design convention (origin: manual), a default for the matrix, not
  a lexicon fact: layer is assigned by purpose in the outfit and a
  row's usual layer never overrides that assignment → Acceptance #1
REQ-4 — Mother lexicon untouched, sync rule stated
  No file under visual-lexicon shall change. The costume skill shall
  state the sync rule: the skill-local copy is authoritative for
  costume work; mother-lexicon updates do not flow in automatically;
  re-copying compares by lexicon id and the skill copy wins conflicts,
  recorded at copy time; corrections to part/layer/role go into the
  generator's classification tables and the tables are regenerated;
  a mother term with no classification yet is reported by the
  generator; visual-lexicon still owns tag verification and
  cross-category lookup → Acceptance #3
REQ-5 — Lookup order
  WHEN costume-design needs vocabulary, it shall consult its own
  tables first for category entries and variants, and invoke
  visual-lexicon for tag verification and terms outside the tables;
  a term absent from both stays unconfirmed, never invented
  → Acceptance #1, #3

## Design decision
Copy-and-reorganize over facet-tagging the mother lexicon (Chang
2027-01-02, appearance precedent #70/#72). Consumers use disjoint
term categories, so each skill holding its own category, classified
by its own dimensions, beats a shared facet layer. Scope is the
tagged terms: untagged terms cannot pass compile-time lookup anyway.
Two exclusions keep the tables aligned with the four axes instead of
recreating the mismatch: wearing-state terms are state, not entries
(costume.md: state stays prose); colour variants duplicate a base
entry along an axis costume does not own (colour boundary:
color-design). Both exclusions are counted in the research note.
Part and usual layer are the matrix coordinates a row needs at
selection time; usual layer is convention because layer is assigned
by purpose per outfit. Role separates entries that stand in the
matrix (item, variant, whole outfit, accessory) from vocabulary
that fills other rows (detail for trims/fastenings, material-pattern
for the material axis). Classification is rule-based in the
generator with explicit override tables as the audit surface;
unclassified new mother terms are reported, never silently items.

## Alternatives considered
- Facets on mother-lexicon entries: superseded by Chang (appearance
  intent); consumers' categories are disjoint.
- Copy all 4,324 clothing terms: rejected — 1,025 untagged terms
  fail compile lookup regardless; revisit after the tagged set
  proves the part/layer/role scheme.
- Copy colour variants too: rejected — 816 rows duplicate base
  entries along the colour axis costume explicitly does not own;
  the base entry plus color-design covers them.
- Copy wearing-state as a state table: rejected — state is prose
  plus toggle by the four-axes decision; a state table would invite
  field-ifying it.
- One vocabulary file: rejected — 2,234 rows in one file forces
  reading the whole set for one part; split by part group mirrors
  the matrix and the appearance face/hair split.

## Current state evidence
- Forward: costume.md defines category as vocabulary entries with
  variants as entries, but the skill holds no terms; every lookup
  goes to visual-lexicon clothing subcategories whose grain mixes
  items, colour variants (816 with base present) and wearing states
  (249 tagged including state-marked terms outside the subcategory) with no part or layer marking.
- Reverse: prompt-compile danbooru lookup and costume files
  reference lexicon words/tags; copied tables keep id and tag so
  those references still resolve.
- Error: picking white_shirt as the category entry smuggles a colour
  decision into costume; picking open_jacket as the entry freezes a
  wearing state that toggle should own — both are subcategory
  neighbours of real entries today.
- Data: clothing 4,324 terms, 3,299 tagged; wearing-state 249
  tagged (102 in the subcategory, 147 state-marked elsewhere);
  colour variants with base present 816; copied set 2,234
  across details 275, tops 225, headwear 191, bottoms-dresses 188,
  hair-ornaments 186, footwear-hosiery 164, jewellery 157, outfits
  148, pattern-fabric 118, neckwear-gloves 112, glasses-masks 82,
  traditional 82, swimwear 79, school-uniform 87, uniforms 75,
  armour 66.
- Boundary: appearance, motif, color-design, prompt-compile and
  references/costume.md unchanged (PR #73 overlap avoided).
