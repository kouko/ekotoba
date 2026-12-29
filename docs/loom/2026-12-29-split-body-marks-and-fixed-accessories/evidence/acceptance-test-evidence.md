# Split Body Marks and Fixed Accessories, and Reduce Scar Overuse — acceptance test evidence

Tried on 2026-12-29, in a clean copy of the project at afd84b15e21b2aa980243e1b5f8a78107cd31496.

Setup check:
- Command: `git worktree add /tmp/ekotoba-accept-afd84b1 afd84b15e21b2aa980243e1b5f8a78107cd31496`
- Result: `HEAD is now at afd84b1 docs(loom): record skipped package-tests for 2026-12-29-split-body-marks-and-fixed-accessories`
- Focused test run: `cd /tmp/ekotoba-accept-afd84b1 && uv run pytest tests/test_character_design.py tests/test_concept_design.py tests/test_plugin.py -v`
- Result: `89 passed in 8.37s` (environment: CPython 3.14.11, pytest 9.2.0, clean `.venv` created by `uv run`).
- Skipped step: `package-tests` (and therefore `finalize-review`) was skipped by user instruction (2026-12-29).

## 1. 新產生的角色設定檔包含「身體印記」與「固定配件」兩個獨立段落，不再將兩者合併在同一張表。
- How I tried it: Ran `uv run pytest tests/test_character_design.py tests/test_concept_design.py tests/test_plugin.py -v` in the clean worktree and checked `plugin/skills/character-design/templates/character-file.md` lines 78–88.
- What came back:
  - `test_template_has_the_fields[身體印記-fields7]` PASSED
  - `test_template_has_the_fields[固定配件-fields8]` PASSED
  - `test_every_field_of_the_template_has_a_complete_definition` PASSED
  - Template has separate `## 身體印記` and `## 固定配件` sections, each with its own 8-column table.
- Evidence: `plugin/skills/character-design/templates/character-file.md:78-88`; focused suite `89 passed in 8.37s`.

## 2. 範本與新產生的角色設定檔不再預填「痣」與「傷疤」空白列；角色沒有身體印記或固定配件時，仍保留該段落與單一中性列，並在「看得見的特徵」寫「沒有」、中間四欄填 `—`。
- How I tried it: Ran the focused test suite in the clean worktree (shared run from row 1) and checked `plugin/skills/character-design/templates/character-file.md` lines 78–88.
- What came back:
  - `test_template_asks_for_the_details_of_a_mark_or_fixed_accessory` PASSED
  - `test_no_prepopulated_scar_or_mole_rows` PASSED
  - Both sections contain a single neutral row: `| 身體印記 | 沒有 | — | — | — | — | 還沒決定 | — |` and `| 固定配件 | 沒有 | — | — | — | — | 還沒決定 | — |`.
- Evidence: `plugin/skills/character-design/templates/character-file.md:78-88`; focused suite `89 passed in 8.37s` (shared run in row 1).

## 3. 「身體印記」的「目前狀態」規則以可見外觀為主，成因未指定時不強制推測先天或後天；僅在 AI 主動新增後天印記時要求對應生活、往事或身分，使用者指定或既有設定的印記不強制補寫背景。
- How I tried it: Ran the focused test suite in the clean worktree (shared run from row 1).
- What came back:
  - `test_body_marks_origin_and_trace_rules` PASSED
  - `test_user_specified_mark_exempt_from_backstory` PASSED
- Evidence: focused suite `89 passed in 8.37s` (shared run in row 1).

## 4. 外觀設計階段明確規定不可只為通過辨識檢查而新增傷疤，且「單看臉檢驗」不將眼鏡單獨視為合格臉部特徵。
- How I tried it: Ran the focused test suite in the clean worktree (shared run from row 1).
- What came back:
  - `test_anti_scar_and_face_only_rules` PASSED
  - `test_every_section_of_a_method_file_has_a_source[concept.md]` PASSED
  - `test_every_section_of_a_method_file_has_a_source[face-and-hair.md]` PASSED
- Evidence: focused suite `89 passed in 8.37s` (shared run in row 1).

## 5. 先天的「角」歸入「臉與頭髮」按需新增項目，穿戴式角飾歸入固定配件或服裝配件。
- How I tried it: Ran the focused test suite in the clean worktree (shared run from row 1).
- What came back:
  - `test_horns_under_face_and_hair` PASSED
  - `test_every_field_of_the_template_has_a_complete_definition` PASSED
- Evidence: focused suite `89 passed in 8.37s` (shared run in row 1).

## 6. 既有使用「痣、傷疤與固定配件」合併段落的舊角色設定檔仍可正常讀取與修改，未經要求不主動轉換格式。
- How I tried it: Ran the focused test suite in the clean worktree (shared run from row 1).
- What came back:
  - `test_legacy_combined_section_preserved` PASSED
  - `test_instructions_name_every_method_and_template_and_only_files_that_exist` PASSED
- Evidence: focused suite `89 passed in 8.37s` (shared run in row 1).
