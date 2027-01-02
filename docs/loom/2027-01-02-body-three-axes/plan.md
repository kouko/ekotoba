# Plan: body three axes

## Questions asked
- none (axes, enum values, scope and rules fixed by Chang via parent task)

## Wave 1 — skill text
- T1 appearance + character templates/fields, appearance references/body-axes.md enum tables plus body.md pointer acceptance: 1,3
  Files: plugin/skills/appearance-design/{templates,references}, plugin/skills/character-design/{templates,references}
  Test: test_appearance_design.py, test_character_design.py
  Risk: template row mismatch breaks compatibility test; mirror rows exactly.
- T2 prompt-compile IR anchors + dialect mapping sentences + open-axis rule acceptance: 1,2
  Files: plugin/skills/prompt-compile/SKILL.md, references/
  Test: test_prompt_compile.py structure checks
  Risk: danbooru tags for axes may not exist in lexicon; mark unverified, never invent.
## Wave 2 — evidence and review
- T3 trial compiles (short adult, tall teen, chibi, missing-axes file) + acceptance report + independent review acceptance: 1,2,3,4
  Files: docs/loom/2027-01-02-body-three-axes/evidence/
  Test: mapping sentences present both dialects; open axes listed; full pytest
  Risk: trial files authored for the test, not saved user characters.
## Wave 3 — ship
- T4 one batched push, one PR, no merge acceptance: 4
  Files: PR body
  Test: PR exists, head matches pushed commit
  Risk: none.

## Risks
- agent-decided — proportion bands as anchors with exact-ratio refinement, because the agreed bands leave gaps (5–6.5 heads) that real characters occupy.
