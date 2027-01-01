# Plan: prompt-compile skill

## Questions asked
- none (scope fixed by Chang via parent task: two dialects, Illustrious/NoobAI family, no image-generate)

## Wave 1 — skill text
- T1 SKILL.md + references + template acceptance: 1,2,3,4,5
  Files: plugin/skills/prompt-compile/
  Test: structure test + trial compile cases (positive: both dialects; negative: Pony tag/BREAK absence, unverified marking)
  Risk: dialect rules drift from research notes; cite them in references.
## Wave 2 — evidence and review
- T2 trial compile + acceptance report + independent review acceptance: 1,2,3,4,5
  Files: docs/loom/2027-01-01-prompt-compile-skill/evidence/
  Test: coverage count 5/5 both dialects; loss rows present
  Risk: sample character is authored for trial, not a saved user character.
## Wave 3 — ship
- T3 push branch, open PR, no merge acceptance: 5
  Files: PR body
  Test: PR exists, branch head matches pushed commit
  Risk: none.

## Risks
- agent-decided — two-dialect limit per research; other families declined explicitly.
