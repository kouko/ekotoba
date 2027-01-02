# Plan: costume vocabulary copy

## Questions asked
- none (direction fixed by Chang via parent task: keep mother lexicon,
  copy costume terms, variants as independent entries only where a tag
  or conventional name exists, reorganize by layer/part/category,
  state stays prose, skill copy authoritative, one batched PR, no merge)

## Wave 1 — extraction and classification
- T1 generator script in evidence/: read visual-lexicon clothing data,
  apply the copy rule (tagged, minus wearing-state, minus colour
  variants with base present), classify part / usual layer / role by
  stated rules plus explicit override tables, emit six
  references/vocabulary-*.md files split by part group; print counts
  and every exclusion for review acceptance: 1, 2
  Files: docs/loom/2027-01-02-costume-vocabulary-copy/evidence/,
  plugin/skills/costume-design/references/vocabulary-*.md
  Test: counts reconcile with subcategory totals; copied set equals
  the rule applied to mother data
  Risk: rule heuristics misclassify part/layer/role; mitigate with
  override tables in the generator, a sampled read-through of each
  emitted file, and independent review before ship.
## Wave 2 — skill wiring
- T2 SKILL.md workflow references + lookup order + sync rule;
  costume.md untouched (PR #73 overlap) acceptance: 3
  Files: plugin/skills/costume-design/SKILL.md
  Test: test_instructions_name_every_reference_and_template
  Risk: prose drift from lexicon-lookup rules; keep tag verification
  with visual-lexicon verbatim in effect.
- T3 tests: copied-set equality, id/tag/name byte-identity with
  mother lexicon, part/layer/role validity, no wearing-state or
  colour-variant rows, sync-rule text acceptance: 1, 2, 3, 4
  Files: tests/test_costume_design.py
  Test: pytest tests/test_costume_design.py
  Risk: table parsing fragility; parse rows by lexicon id column.
## Wave 3 — evidence and ship
- T4 research note into docs/research, trial lookups (variant entry
  selection, colour-variant rejection, state rejection, matrix
  placement), independent review, full pytest, one batched push,
  one PR, no merge acceptance: 4
  Files: docs/research/2027-01-02-costume-vocabulary-copy.md,
  evidence/, PR body
  Test: PR exists, head matches pushed commit; git diff shows no
  visual-lexicon path
  Risk: PR #73 touches costume-design silhouette prose; this change
  avoids costume.md, residual overlap is SKILL.md only if #73 edits
  it — check at push time and note in PR body.

## Risks
- agent-decided — colour variants with base present excluded (816, including multicolored / two-tone / gradient prefixes);
  colour is color-design's axis and the base entry is copied, so no
  entry is lost; recorded with counts in the research note.
- agent-decided — wearing-state excluded (249 tagged including state-marked terms outside the subcategory); state stays
  prose plus toggle per the four-axes decision.
- agent-decided — usual layer defaults are convention (origin:
  manual) stated in each table preamble; layer assignment by purpose
  in the outfit always wins.
- agent-decided — six files split by garment-family group (~290–490 rows each)
  so selection reads one group, not the whole set; the Part column
  states the matrix part where a group spans parts.
