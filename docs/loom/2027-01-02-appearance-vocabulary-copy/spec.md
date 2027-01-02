# Spec: appearance vocabulary copy

intent: 2027-01-02-appearance-vocabulary-copy
pre-build-review: not-required — additive reference tables in one skill; lexicon data and CLI untouched; no existing character file changes meaning

## Requirements
REQ-1 — Face vocabulary by dimension
  WHEN appearance-design records a face dimension, its own vocabulary
  reference shall list, per dimension (face_shape / eye_shape / brow /
  nose / lips), the copied lexicon terms with lexicon id, zh/ja/en names
  and danbooru_tag where the mother lexicon has one, each term mapped to
  an enum value, a near variant of one, or supplement-only vocabulary.
  Every enum value shall have at least one term. Values with no
  mother-lexicon term in any language (narrow eyes, angled eyebrows,
  small nose) are added skill-local rows carrying no lexicon id and
  no invented tag; almond and small lips copy existing Japanese
  terms → Acceptance #1
REQ-2 — Hairstyle vocabulary with role and defaults
  The hairstyle table shall hold the 185 tagged hair/hairstyle terms,
  each with a role: family (a hairstyle name), tie (a tie form, not a
  name), mark (a marks-prose detail), compound (name plus tie in one
  term), or other (state, texture or non-name vocabulary). Family and
  compound rows shall carry defaults — usual_length landmark
  (ear/chin/shoulder/chest/waist/hip), usual bangs
  (straight/side/parted/none/any) and usual tie — marked as design
  convention. Bangs and length vocabulary shall be listed with their
  mapping to the bangs variant values and length landmarks
  → Acceptance #2
REQ-3 — Colour vocabulary by group
  The colour table shall group copied hair/colour terms as pattern
  carriers (streak/inner/gradient/split/tips), base colours, placement
  vocabulary, umbrella terms and other colour effects, each with id,
  names and tag where present → Acceptance #3
REQ-4 — Mother lexicon untouched, sync rule stated
  No file under visual-lexicon shall change. The appearance skill shall
  state the sync rule: the skill-local copy is authoritative for
  appearance work; mother-lexicon updates do not flow in automatically;
  re-copying compares by lexicon id and the skill copy wins conflicts,
  recorded at copy time; visual-lexicon still owns tag verification and
  cross-category lookup → Acceptance #4
REQ-5 — Lookup order
  WHEN appearance-design needs vocabulary, it shall consult its own
  tables first for dimension terms, hairstyle names with defaults and
  colour patterns, and invoke visual-lexicon for tag verification and
  terms outside the tables; a term absent from both stays unconfirmed,
  never invented → Acceptance #1, #4

## Design decision
Copy-and-reorganize over facet-tagging the mother lexicon (Chang
2027-01-02). Consumers use disjoint term categories, so each skill
holding its own category, classified by its own dimensions, beats a
shared facet layer every consumer must interpret. The mother lexicon
stays as the archive, tag-verification and cross-category query layer;
migration is gradual, appearance first. The known cost is two copies
drifting; the sync rule (skill copy authoritative, re-copy by id) is
the control. Hairstyle scope is the 185 tagged terms: untagged terms
cannot pass compile-time lookup anyway, and role/default judgement is
the expensive part, spent where terms are usable. Defaults are design
convention (origin: manual), stated as such, never presented as
lexicon facts. State/expression terms that share a lexicon subcategory
with a dimension (closed eyes, open mouth) are not copied: they belong
to expression, not resting construction; the exclusion is recorded
with counts in the research note.

## Alternatives considered
- Facets on mother-lexicon entries (alignment research proposal):
  superseded by Chang — consumers' categories are disjoint; a facet
  layer keeps classification away from the consuming skill.
- Move terms out of the lexicon entirely: rejected — tag verification,
  synonyms and cross-category search stay with the mother lexicon;
  other skills have not migrated yet.
- Copy all 449 hairstyle terms: rejected for this round — 264 untagged
  terms fail compile lookup regardless; revisit after the tagged set
  proves the role/default scheme.
- Copy whole subcategories including expression states: rejected —
  resting construction and expression are separate fields; mixing them
  recreates the classification mismatch this change removes.

## Current state evidence
- Forward: appearance references define enums (face-hair-structure.md)
  but hold no terms; every lookup goes to visual-lexicon subcategories
  whose grain mismatches the dimensions (eye-shape 107 entries, mostly
  states; round eyes and a Japanese almond term exist,
  narrow does not).
- Reverse: prompt-compile danbooru lookup and character files reference
  lexicon words/tags; copied tables keep id and tag so those references
  still resolve.
- Error: a hairstyle name with no defaults makes length_delta and
  bangs-keep unjudgeable; a tie term picked as the name collides with
  the tie variant — both seen in the alignment inventory.
- Data: mother lexicon 15,045 entries; relevant subcategories
  face-shape 25, eye-shape 107, eyebrows 47, nose 20, mouth 95,
  hairstyle 449 (185 tagged), bangs 71, colour 52, length 10.
- Boundary: costume, motif, color-design and prompt-compile unchanged;
  character-design templates unchanged.
