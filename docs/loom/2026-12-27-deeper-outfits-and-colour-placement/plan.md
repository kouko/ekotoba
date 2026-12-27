# Deeper outfits and colour placement — plan
intent: 2026-12-27-deeper-outfits-and-colour-placement@8f01c2b
spec: docs/loom/2026-12-27-deeper-outfits-and-colour-placement/spec.md@eda1636
charter: 1.1

## Task DAG

### Wave 0 — the fields

**W0-01 Fields for the standout part and the origin of a colour**  after: —  acceptance: 3, 6
- Files: plugin/skills/character-design/templates/character-file.md, plugin/skills/character-design/references/fields.md, tests/test_character_design.py
- Test: A3 positive: focus-field; negative: undefined-focus. A6 positive: origin-field; negative: undefined-origin.
- Risk: REQ-3, REQ-6. The field test changes first and widens, and the source pattern learns the new book names; every other case stays. Both rows are 可省略, since plain and earlier characters lack them (agent-decided).

### Wave 1 — methods and conversation

**W1-01 Outfit and colour methods**  after: W0-01  acceptance: 1, 2, 3, 4, 5, 7, 8, 15
- Files: plugin/skills/character-design/references/costume.md, plugin/skills/character-design/references/colour.md, plugin/skills/character-design/SKILL.md
- Test: A1 positive: medium; negative: plain-base. A2 positive: asked-density; negative: ignored. A3 positive: contrast; negative: everywhere. A4 positive: reason; negative: decoration. A5 positive: outline; negative: broken. A7 positive: conspicuous; negative: wrist. A8 positive: hidden; negative: accent. A15 positive: sourced; negative: unsourced.
- Risk: REQ-1 to REQ-5, REQ-7, REQ-8, REQ-15. Sources: docs/loom/research/2026-12-27-outfit-and-colour-sources.md. Examples get copied as answers, so none is ready to use. "Places to check" moves into the staged method. Fresh agents try the meaning (agent-decided).

**W1-02 Order, questions, checks and switching**  after: W1-01  acceptance: 6, 9, 10, 11, 12, 13, 14
- Files: plugin/skills/character-design/SKILL.md
- Test: A6 positive: reason; negative: invented-liking. A9 positive: visible; negative: outshines-face. A10 positive: kept; negative: moved. A11 positive: simple; negative: forced-focus. A12 positive: detailed-asks; negative: quick-asks. A13 positive: kept-colour; boundary: new-place. A14 positive: old-file; negative: added-fields.
- Risk: REQ-6, REQ-9 to REQ-14. Same implementer, dispatch and commit as W1-01; two entries keep the Test lines short. Step numbers named elsewhere in SKILL.md move with the order (agent-decided).

## Simplicity check
- Merge W1-02 into W1-01 — declined: the Test line cap; both are one dispatch and one commit already

## Questions asked
① — what — 沒有指定時，主要角色的服裝預設用哪一種？
① — what — 這樣是你要的嗎？
② — behaviour — 這樣對嗎？

## Risks
1. The AI judges its own text, so a check can pass although a picture would not show it; the skill says so and the acceptance report repeats it.
2. Conversations differ between runs; trials check the obligations, not fixed wording.
3. 双木樹 p.52 says a base outfit can be enough in a modern setting. The medium default is user-decided and is marked as the plugin's own.
