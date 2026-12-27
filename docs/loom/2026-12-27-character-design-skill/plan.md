# Reusable character settings through conversation — plan
intent: 2026-12-27-character-design-skill@4a07a73
spec: docs/loom/2026-12-27-character-design-skill/spec.md@88e9f34
charter: 1.1

## Task DAG

All paths are under `plugin/skills/character-design/` unless they start with `tests/`, `plugin/` or are `README.md`.
The method files are reworked from the v7 draft with the v8 change list; both are in the user's Downloads folder and are never edited.

### Wave 0 — the character file and the methods

**W0-01 Character file template and the folder test**  after: none  acceptance: 2, 5, 6, 17, 18
- Files: plugin/skills/character-design/templates/character-file.md, tests/test_character_design.py
- Test: A2 positive: marks; negative: old-status. A5 positive: habit-fields; negative: field-missing. A6 positive: colour-mark-fields; boundary: none-stated. A17 positive: state-field; negative: missing. A18 positive: upper-lower; boundary: one-piece.
- Risk: REQ-2, REQ-5, REQ-6, REQ-17, REQ-18. Entry is the template that SKILL.md names. The test names the seven method files and wants a source or own-suggestion mark per section, so W0-02 to W0-04 start red (agent-decided).

**W0-02 Methods for concept, body, face and hair**  after: W0-01  acceptance: 4, 12
- Files: plugin/skills/character-design/references/concept.md, plugin/skills/character-design/references/body.md, plugin/skills/character-design/references/face-and-hair.md
- Test: A4 positive: impression-with-feature; negative: impression-alone. A12 positive: sections-sourced; negative: unsourced.
- Risk: REQ-4, REQ-12. v8 A5, A6, B4, C4, C5, D apply. Claims without support are marked as own suggestions, never given a page.

**W0-03 Methods for clothes and colour**  after: W0-01  acceptance: 12
- Files: plugin/skills/character-design/references/costume.md, plugin/skills/character-design/references/colour.md
- Test: A12 positive: every-section-sourced; negative: unsourced-section.
- Risk: REQ-12. v8 A1, A2, A3, A10, C1, C2 apply; scene light is left out for `concept-design`.

**W0-04 Methods for expression and pose, and the sheet on request**  after: W0-01  acceptance: 8, 12, 13
- Files: plugin/skills/character-design/references/expression-and-pose.md, plugin/skills/character-design/references/artist-sheet.md, plugin/skills/character-design/templates/artist-sheet.md
- Test: A8 positive: mixed-emotions; negative: unintended-mismatch. A12 positive: sections-sourced; negative: unsourced. A13 positive: sheet-asked; negative: sheet-unasked.
- Risk: REQ-8, REQ-13. v8 A4, A7, A11, B0 to B3, C6 apply. Sheet methods and form are read only on request.

### Wave 1 — the instructions

**W1-01 Discussion, lookup and checks in SKILL.md**  after: W0-01, W0-02, W0-03, W0-04  acceptance: 1, 3, 4, 7, 9, 15, 16, 19
- Files: plugin/skills/character-design/SKILL.md, tests/test_character_design.py
- Test: A1 positive: one-sentence; boundary: no-idea. A3 positive: one-question; boundary: unknown. A4 positive: feature-written; negative: bare-impression. A7 positive: excluded; negative: habitual. A9 positive: looked-up; negative: unavailable. A15 positive: asked; negative: inferable. A16 positive: distinct; negative: generic. A19 positive: told; negative: unmentioned.
- Risk: REQ-1, REQ-3, REQ-7, REQ-9, REQ-15, REQ-16, REQ-19. Also carries the state of features (REQ-17).

**W1-02 Saving, editing and the picture, and the plugin's description**  after: W1-01  acceptance: 2, 8, 10, 11, 13, 14, 20, 21
- Files: plugin/skills/character-design/SKILL.md, plugin/.claude-plugin/plugin.json, README.md, tests/test_character_design.py
- Test: A2 positive: marked; negative: unmarked. A8 positive: accepted; negative: accidental. A10 positive: one-change; boundary: contradiction. A11 positive: outfit-added; negative: overwrite. A13 positive: asked; negative: unasked. A14 positive: existing-tests; negative: missing-tag. A20 positive: approved; negative: unasked. A21 positive: description; negative: tool-error.
- Risk: REQ-10, REQ-11, REQ-14, REQ-20, REQ-21. `tests/test_plugin.py` stays as it is and proves the lookup skill unchanged. Cold agents try the conversations once, on the complete file (agent-decided).

### Wave 2 — corrections after trial conversations

**W2-01 Distinct examples, possible poses and outfits shown first**  after: W1-02  acceptance: 4, 11, 16
- Files: plugin/skills/character-design/SKILL.md, plugin/skills/character-design/references/concept.md, plugin/skills/character-design/references/costume.md, plugin/skills/character-design/templates/character-file.md
- Test: A4 positive: derived-features; negative: example-copied. A11 positive: agreed-then-written; negative: written-unasked. A16 positive: kept-in-every-outfit; negative: outfit-only-feature.
- Risk: REQ-4, REQ-11, REQ-16. Wording only, so fresh agents try it; no permanent test, since a word check would tie to phrasing (agent-decided).

**W2-02 Short background**  after: W2-01  acceptance: 1, 22
- Files: plugin/skills/character-design/SKILL.md, plugin/skills/character-design/templates/character-file.md, plugin/skills/character-design/references/concept.md, tests/test_character_design.py
- Test: A1 positive: quick-complete; boundary: look-first. A22 positive: background-fields; negative: story-in-picture-text.
- Risk: REQ-1, REQ-22. The existing field test gains one row, which fails first; what is written there is tried by fresh agents (agent-decided).

**W2-03 Method examples that cannot be copied as answers**  after: W2-01  acceptance: 4, 17
- Files: plugin/skills/character-design/references/expression-and-pose.md, plugin/skills/character-design/references/face-and-hair.md, plugin/skills/character-design/references/body.md, plugin/skills/character-design/references/colour.md
- Test: A4 positive: derived-face; negative: sample-face-copied. A17 positive: own-state; negative: sample-scar-copied.
- Risk: REQ-4, REQ-17. Second fix of the W2-01 cause, which missed these files; stays at wording level because the cause is the sample text itself. No permanent test (agent-decided).

**W2-04 One picture view that wins over the pose**  after: W2-03  acceptance: 20, 21
- Files: plugin/skills/character-design/SKILL.md, plugin/skills/character-design/references/artist-sheet.md, plugin/skills/character-design/templates/artist-sheet.md, plugin/skills/character-design/templates/character-file.md, plugin/skills/character-design/references/concept.md, .claude-plugin/marketplace.json, tests/test_character_design.py, tests/test_plugin.py
- Test: A20 positive: front-view; negative: turned-body. A21 positive: description; negative: turned-body.
- Risk: REQ-20, REQ-21. Done in c05fe90; found when the user asked for a full example.

**W2-05 Format of the character file**  after: W2-04  acceptance: 12, 23, 24
- Files: plugin/skills/character-design/SKILL.md, plugin/skills/character-design/templates/character-file.md, plugin/skills/character-design/references/*.md, tests/test_character_design.py
- Test: A12 positive: patterns-sourced; negative: own-rule-unmarked. A23 positive: outfit-shares; boundary: near-colours. A24 positive: short-name; negative: content-twice.
- Risk: REQ-12, REQ-23, REQ-24. Existing column and field tests change first and keep what they cover: materials stay demanded, now in one column. No test for prose (agent-decided).

**W2-06 Colour that identifies, character colour and field definitions**  after: W2-05  acceptance: 16, 23, 25, 26
- Files: plugin/skills/character-design/references/fields.md, plugin/skills/character-design/SKILL.md, plugin/skills/character-design/templates/*.md, plugin/skills/character-design/references/*.md, tests/test_character_design.py
- Test: A16 positive: identifying-colour; negative: colour-forced. A23 positive: visible-in-outfit; boundary: hidden-with-reason. A25 positive: asked-colour; negative: unasked-colour. A26 positive: every-field-defined; negative: undefined-field.
- Risk: REQ-16, REQ-23, REQ-25, REQ-26. Definitions move out of template comments into one file, so none stands twice. The field test drops 代表色, which the user removed, and keeps every other case.

**W2-07 What each field is for**  after: W2-06  acceptance: 26
- Files: plugin/skills/character-design/references/fields.md, tests/test_character_design.py
- Test: A26 positive: purpose-given; negative: purpose-missing.
- Risk: REQ-26. The definition test gains the purpose and keeps every other check. Purposes that claim an effect on a viewer without a source are worded as intent, not as proven fact (agent-decided).

## Simplicity check
- One task for all method files — declined: three writers in parallel are faster, and the shared test and packet keep the marks alike
- One task for SKILL.md and the description — declined: its Test line would pass the word limit
- One implementer and one round of trials for both SKILL.md tasks — taken

## Questions asked
① — what — 這樣是你要的嗎？
① — what — 要把這 5 點和參考圖欄位加進草稿，並照這個版本開始嗎？
① — what — 要採用 B，連同上次的 5 點和參考圖欄位一起加進草稿，然後開始嗎？
② — behaviour — 這樣對嗎？
② — behaviour — 要把「先想，再用詞彙庫補強」加進規格，其他照上一則的內容開始製作嗎？
② — behaviour — 存檔要改成 B 嗎？
② — behaviour — 要先修這 3 項再合併嗎？如果要，新增服裝也請選一種（A 先給你看，你同意才寫入；B 維持直接寫入）
② — behaviour — 要照這個版本加進 PR #8 嗎？
② — behaviour — 第 4 項加上這兩點後，可以定案嗎？
② — behaviour — 要改成這個結構嗎？
② — behaviour — 照這個設計修改嗎？

## Risks
1. Conversations depend on the AI model, so answers differ between runs; the trials check the obligations, not fixed wording.
2. A platform with an image tool may be missing during the trials; the acceptance report then says which part was not tried with a real tool.
3. Method text comes from books that forbid copying; reviewers check that it is in own words.
4. New requirements REQ-23 and REQ-24 (2026-12-27) change the file format, so a new review episode starts. Earlier results still hold for the lookup skill (14); every row about the file, the conversation or the picture is tried again.
5. REQ-25, REQ-26 and the dropped 代表色 field (2026-12-27) belong to the same new review episode as risk 4, which has had no review round yet.
