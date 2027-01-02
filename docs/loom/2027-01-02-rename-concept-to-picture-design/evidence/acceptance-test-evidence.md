# rename concept-design to picture-design — acceptance test evidence

Tried on 2027-01-02, in a clean copy of the project at cf0a15d.

## 1. `plugin/skills/picture-design/` replaces `plugin/skills/concept-design/` with zero remaining `concept-design` or `scene-design` references in `plugin/`, `tests/`, and the three READMEs (historical `docs/loom/` records preserved untouched).
- How I tried it: Ran `git diff --name-status -M main...HEAD` and case-insensitive grep for `concept-design` and `scene-design` across `plugin/`, `tests/`, `README.md`, `README.zh-TW.md`, `README.ja.md`.
- What came back: 0 matches across all active skill, test, and README files; `git mv` preserved 94–100% rename similarity; `docs/loom/2026-12-28-*` untouched.
- Evidence: `test_picture_design.py::test_plugin_manifest_and_readme_mention_the_skill`, `test_motif_expansion.py::test_callers_delegate_to_motif_expansion_without_cross_reading`.

## 2. `templates/picture-setting.md` includes `避免誤讀（可省略）` under `這張圖`, `references/fields.md` defines all 4 required columns for it, and `references/association.md` remains free of template field names.
- How I tried it: Ran `pytest tests/test_picture_design.py -v`.
- What came back: All field-parity, 4-column definition, and `association.md` isolation tests passed.
- Evidence: `test_picture_design.py::test_template_has_the_fields`, `test_every_field_of_the_template_has_a_complete_definition`, `test_the_association_method_names_no_field_and_no_other_file_of_the_skill`.

## 3. `references/light-and-colour.md` specifies grayscale value-hierarchy checking and delegates deeper palette work to `color-design` by skill name without cross-reading (`../color-design/` absent).
- How I tried it: Ran `pytest tests/test_picture_design.py tests/test_motif_expansion.py -v` and inspected `plugin/skills/picture-design/references/light-and-colour.md`.
- What came back: Value-hierarchy check with citations (`gurney p.194`, `theasc.com`) and `color-design` Mode 4 Context Lock delegation verified; `../color-design/` absent.
- Evidence: `test_picture_design.py::test_every_section_of_a_method_file_has_a_source[light-and-colour.md]`, `test_motif_expansion.py::test_color_design_delegation_without_cross_reading`.

## 4. `prompt-compile/SKILL.md` lists `scenes/<title>.md` in its input contract, and `picture-design/SKILL.md` notes bottom-up character promotion to `character-design`.
- How I tried it: Inspected `plugin/skills/prompt-compile/SKILL.md` and `plugin/skills/picture-design/SKILL.md`, and executed an end-to-end dogfood run (late-night Taipei laundromat scene -> `picture-design` -> `prompt-compile` natural dialect -> image generation).
- What came back: `scenes/<title>.md` listed in Input contract, principle-based `Guides only` and `Forbidden drift` alignment verified, bottom-up promotion documented under `A character with a name`, dogfood prompt compiled with 3/3 anchor coverage and passed Forbidden-drift check.
- Evidence: `plugin/skills/prompt-compile/SKILL.md:15-21`, `plugin/skills/picture-design/SKILL.md:141-143`.

## 5. Structural and delegation tests (`test_picture_design.py`, `test_motif_expansion.py`, `test_color_design.py`, `test_design_flow.py`, `test_prompt_compile.py`) pass.
- How I tried it: Ran `uv run pytest -q` on host macOS and targeted skill suite `pytest tests/test_picture_design.py tests/test_motif_expansion.py tests/test_color_design.py tests/test_design_flow.py tests/test_prompt_compile.py -q`.
- What came back: Targeted skill suite 55 passed in 0.65s; full suite 1265 passed, 1 pre-existing warning in 71.02s.
- Evidence: Host `uv run pytest -q` output (`1265 passed, 1 warning in 71.02s`).
