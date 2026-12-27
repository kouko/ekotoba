# Person and large shape before details — plan
intent: 2026-12-27-character-core-and-large-shape@4f72b14
spec: docs/loom/2026-12-27-character-core-and-large-shape/spec.md@a6d91a1
charter: 1.1

## Task DAG

### Wave 0 — the fields

**W0-01 Fields of the core and of the whole outline**  after: —  acceptance: 1, 5, 6
- Files: plugin/skills/character-design/templates/character-file.md, plugin/skills/character-design/references/fields.md, tests/test_character_design.py
- Test: A1 positive: core-fields; negative: want-in-background. A5 positive: outfit-outline; negative: undefined-field. A6 positive: first-feature-defined; boundary: small-object-later.
- Risk: REQ-1, REQ-5, REQ-6. The field test in tests/test_character_design.py changes first and widens; every other case stays. The definition test then covers the new rows by itself (agent-decided).

### Wave 1 — the conversation

**W1-01 Order, directions and checks**  after: W0-01  acceptance: 1, 4, 5, 6, 7, 8, 14
- Files: plugin/skills/character-design/SKILL.md, plugin/skills/character-design/references/concept.md, plugin/skills/character-design/references/costume.md
- Test: A1 positive: core-first; negative: look-first. A4 positive: shapes-differ; negative: colour-only. A5 positive: outline; negative: vague. A6 positive: visible-small; negative: hairclip-first. A7 positive: white-shirt; negative: clothes-only. A8 positive: face-alone; negative: expression-only. A14 positive: sourced; negative: unsourced.
- Risk: REQ-1, REQ-4 to REQ-8, REQ-14. Examples were copied as answers before, so none is ready to use. The old check "distinct without the clothes" is replaced. Meaning is tried by fresh agents (agent-decided).

**W1-02 Choosing, saving, plain characters and pictures**  after: W1-01  acceptance: 2, 3, 9, 10, 11, 12, 13
- Files: plugin/skills/character-design/SKILL.md
- Test: A2 positive: quick-three; boundary: switch. A3 positive: detailed-choice; boundary: mix. A9 positive: kept; negative: check-fails. A10 positive: plain; negative: forced-feature. A11 positive: chosen-saved; negative: others-saved. A12 positive: shape-first; negative: core-in-picture. A13 positive: old-file; negative: added-fields.
- Risk: REQ-2, REQ-3, REQ-9 to REQ-13. Same implementer, dispatch and commit as W1-01; two entries only keep the Test lines short. No test for prose (agent-decided).

## Simplicity check
- Edit only concept.md, and one line of costume.md, among the method files — taken
- One writer for the methods and the conversation — taken
- One task for everything — declined: the fields are checked by tests and must stand before the conversation refers to them

## Questions asked
① — what — 這樣可以嗎？
① — what — 這是你要的嗎？
② — behaviour — 這樣對嗎？
② — behaviour — 如果這個流程和上一則列的行為都符合你的想法，回覆「確認」，我就開始製作。

## Risks
1. The AI judges its own text, so the checks can pass although a picture would not; the skill says what they show and the acceptance report repeats it.
2. Conversations differ between runs; the trials check the obligations, not fixed wording.
3. The known smaller faults of the skill that this change does not need stay open; only the white-shirt wording is corrected here.
4. The spec cites the Jump Rookie interview for clear "eye and brow" shapes; the page names lids and lashes, not brows. The confirmed spec stays as it is, and `concept.md` marks brows as the plugin's own suggestion.
