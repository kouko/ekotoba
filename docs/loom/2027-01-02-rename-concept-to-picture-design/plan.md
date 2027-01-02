# Plan: rename concept-design to picture-design

## Questions asked
- Evaluated industry terminology (Environment Design vs. Storyboard/Layout vs. Illustration vs. media-neutral Picture Design) and workflow architecture (`critique` proposal + complexity modes); confirmed `picture-design` as the media-neutral single-picture skill name on dedicated branch `refactor/2027-01-02-rename-concept-to-picture-design`.

## Wave 1 — rename and cross-reference updates
- T1 `git mv` `plugin/skills/concept-design` → `plugin/skills/picture-design` and `tests/test_concept_design.py` → `tests/test_picture_design.py` — acceptance: 1
  Files: skill folder, test file; Test: `git status`, `grep` for `concept-design` and `scene-design`.
- T2 Update references in `picture-design/SKILL.md`, `motif-expansion/SKILL.md`, `design-flow/SKILL.md`, `color-design/SKILL.md`, `plugin/.claude-plugin/plugin.json`, `README.md`, `README.zh-TW.md`, `README.ja.md` — acceptance: 1
  Files: 8 files; Test: `test_picture_design.py`, `test_motif_expansion.py`.

## Wave 2 — field, delegation, and handoff additions
- T3 Add `避免誤讀（可省略）` to `templates/picture-setting.md`, define in `references/fields.md`, wire into `SKILL.md` Step 1, list `scenes/<title>.md` in `prompt-compile/SKILL.md`, and add bottom-up character promotion handoff in `picture-design/SKILL.md` — acceptance: 2, 4
  Files: 4 files; Test: `test_picture_design.py`.
- T4 Add grayscale value-hierarchy check and `color-design` delegation (Mode 4 Context Lock, no cross-reading) to `references/light-and-colour.md` and `SKILL.md` Step 6, plus assertion in `tests/test_motif_expansion.py` — acceptance: 3
  Files: 3 files; Test: `test_picture_design.py`, `test_motif_expansion.py`.

## Wave 3 — verify and document
- T5 Run skill pytest suite and record Loom acceptance report — acceptance: 5
  Files: `docs/loom/intent/2027-01-02-rename-concept-to-picture-design.md`, `docs/loom/2027-01-02-rename-concept-to-picture-design/{spec,plan,acceptance-test-report}.md`.

## Risks
- Sandbox Python runtime is 3.13 while `.venv` holds Python 3.14 compiled wheels (`opencc`), so `test_plugin.py` / full `uv run pytest` must be run on the host shell before merging.
- Host environments with a previously installed `concept-design` skill need manual removal/re-sync to avoid duplicate triggers alongside `picture-design`.
