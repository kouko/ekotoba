# Plan: face and hair structure

## Questions asked
- none (dimensions, enum values, styling/colour split and rules fixed by Chang via parent task, after two research rounds)

## Wave 1 — skill text
- T1 appearance references/face-hair-structure.md definition tables; SKILL.md pointer; templates and fields.md in appearance + character (mirror rows exactly) acceptance: 1,3
  Files: plugin/skills/appearance-design/{SKILL.md,templates,references}, plugin/skills/character-design/{templates,references}
  Test: test_appearance_design.py, test_character_design.py
  Risk: template row mismatch breaks compatibility test; new reference file must be named in SKILL.md (test_local_paths_exist).
- T2 prompt-compile IR anchors + natural mapping sentences + danbooru lookup rule + open-dimension rule acceptance: 1,2
  Files: plugin/skills/prompt-compile/SKILL.md, references/
  Test: test_prompt_compile.py structure checks
  Risk: danbooru carriers for face dimensions may not exist in lexicon; claim none as confirmed, lookup decides, never invent.
## Wave 2 — evidence and review
- T3 trial compiles (multi-colour hair, name+variants, name/variant conflict, old prose file) + acceptance report + independent review acceptance: 1,2,3,4
  Files: docs/loom/2027-01-02-face-hair-structure/evidence/
  Test: mapping sentences present both dialects; open dimensions listed; full pytest
  Risk: trial files authored for the test, not saved user characters.
## Wave 3 — ship
- T4 research notes into docs/research, one batched push, one PR, no merge acceptance: 4
  Files: docs/research/2027-01-02-face-costume-structure-research.md, docs/research/2027-01-02-hairstyle-structure-research.md, PR body
  Test: PR exists, head matches pushed commit
  Risk: none.

## Risks
- agent-decided — row names Nose Shape / Lips added to templates (Nose was definition-only); row value formats for Hairstyle and Hair Colour fixed as semicolon segments so a compiler can parse them.
- agent-decided — no danbooru carrier claimed confirmed for face dimensions; stricter than body axes, lookup at compile time decides.
