# Plan: appearance vocabulary copy

## Questions asked
- none (direction fixed by Chang via parent task: keep mother lexicon,
  copy appearance terms first, reorganize by dimension, skill copy
  authoritative, one batched PR, no merge)

## Wave 1 — extraction and classification
- T1 generator script in evidence/: read visual-lexicon face/hair data,
  classify by dimension with explicit mapping tables, emit
  references/vocabulary-face.md and references/vocabulary-hair.md;
  print counts and every exclusion for review acceptance: 1,2,3
  Files: docs/loom/2027-01-02-appearance-vocabulary-copy/evidence/,
  plugin/skills/appearance-design/references/vocabulary-*.md
  Test: counts reconcile with subcategory totals; 185 hairstyle rows
  Risk: role/default heuristics misclassify; mitigate with explicit
  per-term override table in the generator and a full read-through of
  the emitted tables before ship.
- T2 added terms for missing enum values (almond/narrow eyes, angled
  eyebrows, small nose, small lips) as skill-local rows, no id, no tag
  acceptance: 1
  Files: generator mapping tables
  Test: enum-coverage test
  Risk: inventing vocabulary; terms are the enum values' plain names,
  marked added-here and unconfirmed for tag purposes.
## Wave 2 — skill wiring
- T3 SKILL.md methods table + lookup order + sync rule;
  face-hair-structure.md pointer to defaults/conflict use
  acceptance: 4
  Files: plugin/skills/appearance-design/SKILL.md,
  references/face-hair-structure.md
  Test: test_local_paths_exist (every reference file named in SKILL.md)
  Risk: prose drift from lexicon-lookup rules; keep tag verification
  with visual-lexicon verbatim in effect.
- T4 tests: enum coverage, hairstyle role/default presence, id
  uniqueness and existence in mother lexicon, colour groups,
  sync-rule text acceptance: 1,2,3,4,5
  Files: tests/test_appearance_design.py
  Test: pytest tests/test_appearance_design.py
  Risk: table parsing fragility; reuse existing tables() helper.
## Wave 3 — evidence and ship
- T5 research note into docs/research, trial lookups (bob cut defaults,
  tie-term-as-name rejection, multi-colour pattern carriers),
  independent review, full pytest, one batched push, one PR, no merge
  acceptance: 5
  Files: docs/research/2027-01-02-lexicon-alignment.md,
  evidence/, PR body
  Test: PR exists, head matches pushed commit; git diff shows no
  visual-lexicon path
  Risk: none.

## Risks
- agent-decided — usual_length landmark scale ear/chin/shoulder/chest/
  waist/hip (alignment research open question 4); landmarks map to the
  length vocabulary better than short/medium/long for delta conversion.
- agent-decided — expression/state terms in shared subcategories not
  copied; counts and examples recorded in the research note so the
  exclusion is auditable, not silent.
- agent-decided — defaults for family rows are convention, marked
  origin manual in the table preamble; wrong defaults are corrected in
  the skill copy, which the sync rule makes authoritative.
