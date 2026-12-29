# Split Body Marks and Fixed Accessories, and Reduce Scar Overuse — plan
intent: 2026-12-29-split-body-marks-and-fixed-accessories@a059758804ead419f7086e96c26355993d404478
spec: docs/loom/2026-12-29-split-body-marks-and-fixed-accessories/spec.md@963bc104a3b4d890ca8bd302b4d712bac377fda0
charter: 1.1

## Task DAG
One coherent wave updates the character-design template, definitions, method guides, and schema tests together so `fields.md` and `tests/test_character_design.py` are edited once.

**W0-01 Split body marks and fixed accessories, and add origin, anti-scar, horn, and legacy rules**  after: none  acceptance: 1, 2, 3, 4, 5, 6
- Files: plugin/skills/character-design/templates/character-file.md, plugin/skills/character-design/references/fields.md, plugin/skills/character-design/SKILL.md, plugin/skills/character-design/references/concept.md, plugin/skills/character-design/references/face-and-hair.md, tests/test_character_design.py
- Test: A1 positive: `tests/test_character_design.py::test_template_has_the_fields`; negative: `test_every_field_of_the_template_has_a_complete_definition`. A2 positive: `test_template_asks_for_the_details_of_a_mark_or_fixed_accessory`; boundary: `test_no_prepopulated_scar_or_mole_rows`. A3 positive: `test_body_marks_origin_and_trace_rules`; boundary: `test_user_specified_mark_exempt_from_backstory`. A4 positive: `test_anti_scar_and_face_only_rules`; negative: `test_every_section_of_a_method_file_has_a_source`. A5 positive: `test_horns_under_face_and_hair`; negative: `test_every_field_of_the_template_has_a_complete_definition`. A6 positive: `test_legacy_combined_section_preserved`; boundary: `test_instructions_name_every_method_and_template_and_only_files_that_exist`.
- Risk: Existing tests in `tests/test_character_design.py` pin section order, definitions, and method source citations; preserves and widens coverage per REQ-1 through REQ-6 (agent-decided).

## Simplicity check
- Collapse W0-01 and W1-01 into one task (`W0-01`) covering acceptance 1–6 — taken

## Questions asked
① — what — 這份內容符合你想要的嗎？回覆「好」我就開始進行。
② — behaviour — 以上這些行為和輸出結果對嗎？回覆「對／好」我就鎖定規格並進入實作。

## Risks
1. Splitting sections changes template headings tested by `tests/test_character_design.py`; keep `fields.md` section order synchronized 1-to-1 with `templates/character-file.md` (agent-decided).
2. Adding method guidance without `[own suggestion]` or book/URL citations breaks `test_every_section_of_a_method_file_has_a_source`; cite every new or edited method section (agent-decided).
3. skipped-by-instruction: package-tests 2026-12-29
