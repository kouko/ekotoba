# Spec: overskirt-family vocabulary in both skills

intent: 2027-01-02-overskirt-vocabulary
pre-build-review: not-required — additive vocabulary rows in both
skills; the only rule change is a named, enumerated exception to the
PR #74 copy rule, stated in SKILL.md and the generator

## Requirements
REQ-1 — Family present in both skills, ids aligned
  WHEN a P0/P1/P2 overskirt-family term is looked up, visual-lexicon
  shall hold an entry for it and costume-design shall hold a table
  row carrying the same lexicon id, names, part, usual layer and
  role → Acceptance #1
REQ-2 — No invented tags
  A costume row's tag cell shall equal the mother lexicon's
  danbooru_tag, or read `unconfirmed` where the mother holds none;
  new mother entries shall not gain a tag from this change
  → Acceptance #2
REQ-3 — Levels marked, cautions stated
  The family guide shall mark each term construction / operation /
  whole gown / inner structure with a selection caution; operation
  terms (swagged, looped-up, tucked-up) shall be marked as wearing
  operations over a base skirt, whole-gown terms as bringing their
  bodice, inner-structure terms as silhouette only → Acceptance #3
REQ-4 — Exception is enumerated and reproducible
  The generator shall list the exception ids explicitly; re-running
  it after the mother update shall reproduce the tables byte for
  byte; a family term missing from the mother data shall fail the
  generator, never silently drop → Acceptance #4
REQ-5 — Do-not-collect stays out
  Period labels, surjupe, jupon/jupe (French senses), 裾 and 겉치마
  shall have no entry in either skill from this change
  → Acceptance #1

## Design decision
Exception copy over relaxing the copy rule: PR #74's tagged-only rule
keeps 1,025 untagged terms out for a stated reason (compile lookup),
and this family is the first case where Chang judged the construction
names worth holding anyway. Enumerating the exception ids in the
generator keeps the rule auditable and the re-copy reproducible.
Integrating rows into the six garment-family files (instead of a
seventh overskirt file) keeps one row per id and the matrix
coordinates where selection reads them; the level/caution guide sits
in vocabulary-lower.md because the family is waist/legs-anchored,
and points at rows in other files by term name. Mother entries enter
through add-words (the dataset's own gate: cited references, visual
traits, rebuild), not by editing data files; that path cannot set a
danbooru_tag, which is exactly the no-invented-tag guarantee.

## Alternatives considered
- Seventh vocabulary-overskirt.md file: rejected — duplicates ids
  already copied (showgirl skirt, pelvic curtain, kusazuri, sarong,
  surcoat) or splits the family across two homes.
- Relax copy rule to all untagged clothing terms: rejected — undoes
  PR #74's counted exclusion for one family's sake.
- Costume-only rows without mother entries: rejected by Chang —
  both skills collect the family; ids must align.
- Writing danbooru_tag for kilt/tassets from research reports:
  rejected — tag claims enter the dataset through its tag sources,
  not by hand; rows read `unconfirmed` until then.

## Current state evidence
- Forward: costume tables hold part words only for this family;
  mother lexicon lacks kilt, tassets, pteruges, side-tie skirt and
  the P1 construction names; polonaise exists untagged and was
  excluded by the copy rule.
- Reverse: prompt-compile lookup resolves by tag/id; exception rows
  keep ids, and unconfirmed tags stop compile honestly instead of
  passing a guessed tag.
- Error: picking front slit for an open-front overskirt, or
  polonaise for a tucked-up overskirt, misstates the construction;
  the guide's level marks are the guard.
- Data: research list P0 13 names (5 already copied), P1 10 names
  (4 in mother untagged), P2 12 names (6 in mother); new mother
  entries needed for the rest.
- Boundary: PR #74 branch is the base; appearance, motif, color and
  prompt-compile unchanged.
