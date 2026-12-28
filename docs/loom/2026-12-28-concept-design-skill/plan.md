# Concept design of one picture — plan
intent: 2026-12-28-concept-design-skill@312b495
spec: docs/loom/2026-12-28-concept-design-skill/spec.md@748ca10
charter: 1.1

## Task DAG

Method files rest on `docs/loom/research/2026-12-28-concept-design-practice.md` and its seven reports. Trials by fresh agents check meaning; tests check fields, sources and named files.

### Wave 0 — the format and the methods

**W0-01 Template, field definitions and the folder test**  after: none  acceptance: 2, 11, 17
- Files: plugin/skills/concept-design/templates/picture-setting.md, plugin/skills/concept-design/references/fields.md, tests/test_concept_design.py
- Test: A2 positive: marks; negative: unmarked-row. A11 positive: composition-light-fields; negative: field-missing. A17 positive: every-field-defined; negative: section-unsourced.
- Risk: REQ-2, REQ-11, REQ-17. Entry is the template that SKILL.md names. The test imports the helpers of tests/test_character_design.py, unchanged. It covers every method file, so W0-02 and W0-03 start red (agent-decided).

**W0-02 Association method, story, feeling and details**  after: W0-01  acceptance: 3, 4, 5, 8
- Files: plugin/skills/concept-design/references/association.md, plugin/skills/concept-design/references/story-and-feeling.md
- Test: A3 positive: two-common-two-rare; negative: same-event. A4 positive: story-bound-thing; negative: fits-any-story. A5 positive: visible-feeling; negative: only-weather. A8 positive: kept; negative: replaced.
- Risk: REQ-3, REQ-4, REQ-5, REQ-8. The association file names no field or other file of this skill, so another skill can use it later.

**W0-03 Composition, light and colour**  after: W0-01  acceptance: 11, 12
- Files: plugin/skills/concept-design/references/composition.md, plugin/skills/concept-design/references/light-and-colour.md
- Test: A11 positive: reasons; negative: bare-choice. A12 positive: agreeing-sources; negative: unexplained-contradiction.
- Risk: REQ-11, REQ-12. No table of fixed meanings for colours, angles or lenses, since the research contradicts one.

### Wave 1 — the instructions

**W1-01 Conversation, lookup, saving and the plugin's description**  after: W0-01, W0-02, W0-03  acceptance: 1, 6, 7, 9, 10, 13, 14, 15, 16, 18
- Files: plugin/skills/concept-design/SKILL.md, plugin/.claude-plugin/plugin.json, .claude-plugin/marketplace.json, README.md, tests/test_concept_design.py
- Test: A1 positive:one-sentence; negative:no-idea. A6 positive:switched; negative:lost-words. A7 positive:options; negative:whole-redo. A9 positive:given; negative:unwanted. A10 positive:pointed; negative:changed-file. A13 positive:one-question; negative:unknown. A14 positive:looked-up; negative:unavailable. A15 positive:told; negative:written. A16 positive:asked; negative:unasked. A18 positive:existing-tests; negative:changed-skill.
- Risk: REQ-1, REQ-6, REQ-7, REQ-9, REQ-10, REQ-13 to REQ-16, REQ-18. One writer keeps one voice. Existing tests stay unchanged and prove the other skills.

### Wave 2 — distance from reality, added on 2026-12-28

**W2-01 Unusual, exaggerated or impossible, and worlds with other rules**  after: W1-01  acceptance: 19, 20
- Files: plugin/skills/concept-design/SKILL.md, plugin/skills/concept-design/references/story-and-feeling.md, plugin/skills/concept-design/references/fields.md, plugin/skills/concept-design/references/light-and-colour.md, plugin/skills/concept-design/templates/picture-setting.md, tests/test_concept_design.py, docs/loom/research/2026-12-28-concept-design-practice.md
- Test: A19 positive: unusual-thing; negative: realism-asked. A20 positive: differs-field-defined; negative: premise-as-exception.
- Risk: REQ-19, REQ-20. New obligation from the user after trial 5, which showed the user's own premise listed as unreasonable. Earlier trial results stay valid only for lines whose rules do not change.

## Simplicity check
- the new test imports the table, section and path helpers of `tests/test_character_design.py` instead of copying them — taken

## Questions asked
① — what — 這個流程，以及「曼陀羅＋機率只用在故事」，你同意嗎？
① — what — 要照這個範圍寫進需求草稿嗎？
① — what — 這樣是你要的嗎？
① — what — 這個分工符合你的想法嗎？
① — what — 這樣分工可以嗎？
② — behaviour — 這些行為對嗎？
② — behaviour — `concept-design` 照這 5 點修改，可以嗎？
② — behaviour — 這些行為可以嗎？（F 值的五項行為）
② — behaviour — 你同意用這個寫法更新規格，先完成 `concept-design`，下一輪再補生活用品詞彙嗎？

## Risks
1. Conversations depend on the AI model, so answers differ between runs; trials check the obligations, not fixed wording.
2. Blandness is judged from text. No picture is made in this change, and the reply to the user says so.
3. Method text comes from books that forbid copying; reviewers check that it is in own words.
4. Ordinary objects often have no entry yet; such rows are 找不到 and described in words until the later vocabulary round.
5. REQ-10 meets REQ-2 when the user states another outfit, hair or colour for one picture: the user's words win there, the character file stays unchanged (agent-decided, adversary finding).
