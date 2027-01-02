# Plan: selective exaggeration

## Questions asked
- none (six decisions and scope fixed by Chang via parent task; undecided proposals carried as own suggestion)

## Wave 1 — skill text
- T1 motif-expansion body: effect-first operation, carrier two questions, depth tiers, restraint rule; diagnostic size-first row rewritten acceptance: 1,2,3
  Files: plugin/skills/motif-expansion/SKILL.md
  Test: tests/test_motif_expansion.py structure checks
  Risk: breaking existing section-order tests; insert inside the shared SELF-check area without renaming sections.
- T2 dimension-semantics reference (form/pattern/secondary groups, own-suggestion marking, on-demand positioning) acceptance: 4
  Files: plugin/skills/motif-expansion/references/dimension-semantics.md
  Test: reference exists, marked own suggestion, linked from SKILL.md
  Risk: table read as checklist; positioning text first.
- T3 recording point lines in appearance-design and costume-design prose (landmark three-part, depth follows recording point) acceptance: 1,3
  Files: plugin/skills/appearance-design/SKILL.md, plugin/skills/costume-design/SKILL.md
  Test: existing appearance/costume structure tests still pass
  Risk: overlap with costume-four-axes branch and PR #70; keep edits to one short paragraph each.
## Wave 2 — evidence and review
- T4 dogfood comparison (bow, hat, rose depth tiers: old vs new wording proposals) + acceptance report + closing review acceptance: 1,2,3,4,5
  Files: docs/loom/2027-01-02-selective-exaggeration/evidence/, docs/research/2027-01-02-selective-exaggeration-notes.md
  Test: full pytest, per-check results recorded
  Risk: dogfood is text-level; image pilot already exists and is cited, not rerun.
## Wave 3 — ship
- T5 one batched push, one PR, no merge acceptance: 5
  Files: PR body
  Test: PR exists, head matches pushed commit
  Risk: none.

## Risks
- agent-decided — English tier names (flat marking / flat construction or layering / volumetric construction) chosen to match the settled depth wording; technique names stay examples, not class names.
