# Plan: costume four axes

## Questions asked
- none (specification settled by Chang 2027-01-02 after research and three test rounds; implementation consent given the same day after a system execution-risk block)

## Wave 1 — skill text
- T1 costume-design: SKILL.md entry/workflow, references/costume.md four axes + decision order + checks, references/outfit-styling.md settle-first and shared steps, references/fields.md and templates/costume-file.md rows acceptance: 1
  Files: plugin/skills/costume-design/**
  Test: tests/test_costume_design.py
  Risk: every `## ` section needs a source or `[own suggestion]` (test_every_costume_reference_has_source); template labels stay Traditional Chinese as user-facing file format, runtime rules English.
- T2 appearance identity line: references/body.md Leading Line demoted to identity line input; costume owns the overall line acceptance: 1,3
  Files: plugin/skills/appearance-design/references/body.md
  Test: tests/test_appearance_design.py
  Risk: PR #70 overlaps appearance fields/templates — body.md is not in its file list; do not touch fields.md or templates here.
- T3 prompt-compile costume mapping: outfit segment carries silhouette fields, matrix items, interface `none`, material prose, carried-prop landmarks acceptance: 2
  Files: plugin/skills/prompt-compile/SKILL.md, references/intermediate-representation.md
  Test: tests/test_prompt_compile.py
  Risk: PR #70 also touches prompt-compile; keep the addition one self-contained section to ease rebase.
## Wave 2 — evidence and review
- T4 trial outfit worked through the new order (mountain observer) + acceptance report + independent review acceptance: 1,2,3
  Files: docs/loom/2027-01-02-costume-four-axes/evidence/
  Test: full pytest; known pre-existing 1 failed dataset test confirmed as the only failure
  Risk: trial authored for the test, not a saved user character.
## Wave 3 — ship
- T5 one batched push, one PR, no merge; PR body states deferred vocabulary copy acceptance: 4
  Files: PR body
  Test: PR exists, head matches pushed commit
  Risk: none.

## Risks
- agent-decided — new reference content folded into costume.md instead of a new file, keeping the reference set unchanged.
- agent-decided — character-design fields.md outfit rows untouched in this change (PR #70 overlap); character-linked outfits carry the new rows through costume-design's return until a follow-up aligns fields.
