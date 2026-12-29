# Leading line and outfit methods — plan
intent: 2026-12-28-style-and-coordinate-outfits@2e9f497
spec: docs/loom/2026-12-28-style-and-coordinate-outfits/spec.md@5f8d239
charter: 1.1

## Task DAG

### Wave 0 — the leading line

**W0-01 Leading line with the large shape**  after: —  acceptance: 1, 2
- Files: plugin/skills/character-design/templates/character-file.md, plugin/skills/character-design/references/fields.md, plugin/skills/character-design/references/body.md, plugin/skills/character-design/references/concept.md, plugin/skills/character-design/SKILL.md, tests/test_character_design.py
- Test: A1 positive: line-field; negative: undefined-line. A2 positive: realistic-low-key; negative: odd-outline.
- Risk: REQ-1, REQ-2. `tests/test_character_design.py` changes first and widens; every present case stays. The heading "Shape language" stays, so its pointer elsewhere holds. Source: research record 06; web claims are opened first (agent-decided).

### Wave 1 — the outfit

**W1-01 Outfit methods and shared steps**  after: W0-01  acceptance: 3, 5, 8, 9, 10, 11, 12
- Files: plugin/skills/character-design/references/outfit-styling.md, plugin/skills/character-design/references/costume.md, plugin/skills/character-design/SKILL.md, tests/test_character_design.py
- Test: A3 positive: style; negative: unexplained. A5 positive: uniform; negative: forced. A8 positive: steps; negative: generic. A9 positive: lead; negative: none. A10 positive: trace; negative: unaffordable. A11 positive: stowed; negative: blocked. A12 positive: kept; negative: broken.
- Risk: REQ-3, REQ-5, REQ-8 to REQ-12. One `##` section per method, so the present source test covers each. Source: research record 05; no ready-made examples, since they get copied (agent-decided).

**W1-02 Choice, order, questions and checks**  after: W1-01  acceptance: 4, 6, 7, 13, 14, 15, 16, 17
- Files: plugin/skills/character-design/references/outfit-styling.md, plugin/skills/character-design/references/costume.md, plugin/skills/character-design/SKILL.md, tests/test_character_design.py
- Test: A4 positive: kept; negative: replaced. A6 positive: drawn; negative: unsuited. A7 positive: different; negative: quick-asks. A13 positive: reason; negative: silent. A14 positive: told; negative: changed. A15 positive: neutral; negative: gendered. A16 positive: another; boundary: old-file. A17 positive: sourced; negative: unsourced.
- Risk: REQ-4, REQ-6, REQ-7, REQ-13 to REQ-17. Same implementer, dispatch and commit as W1-01; two entries keep the Test lines short. Step numbers named elsewhere in SKILL.md move with the order (agent-decided).

### Wave 2 — the comparison

**W2-01 Settings before and after**  after: W1-02  acceptance: 18
- Files: docs/loom/2026-12-28-style-and-coordinate-outfits/trials.md
- Test: A18 positive: same-briefs; boundary: repeated-brief.
- Risk: REQ-18. Fresh agents use the skill of origin/main and of this branch on the same briefs, in separate folders. Runs differ, so obligations are compared, not wording (agent-decided).

## Simplicity check
- Merge the outfit methods and the conversation into one task — taken
- Merge the field and the leading line into one task — taken
- Leave face-and-hair.md unchanged and keep the heading "Shape language" — taken
- Give the large-shape rule for outfits to the outfit task — taken

## Questions asked
① — what — 要把主要線條和先前的穿搭方向，一起寫進這次的需求草案嗎？
① — what — 這是你要的範圍嗎？
② — behaviour — 這樣呈現對嗎？
① — what — 刪掉「不照抄」，只留「你決定的，只有你能改；AI 有意見就說出來」和決定者的標記，照這個縮小版做，可以嗎？

## Risks
1. The AI judges its own text, so a check can pass although a picture would not show it; the skill says so and the acceptance report repeats it.
2. The tasks share SKILL.md and the test file, so they run one after the other.
3. The skill grows by one method file. The AI reads only the choice, the chosen method and the shared steps.
