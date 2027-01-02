# Intent: rename concept-design to picture-design and add misreading guard + color-design delegation

originator: kouko
kind: refactor
status: confirmed 2027-01-02
needs-design: no — naming alignment and bounded field/delegation additions backed by existing 2026-12-28 research notes

## Problem
`plugin/skills/concept-design` is named like full industry Concept Design / Concept Art (worldbuilding, environment/prop blueprints, multi-shot visual development), whereas its actual scope and 2026-12-28 research base (`docs/loom/research/2026-12-28-concept-design-practice/`) cover media-neutral single-picture planning (`templates/picture-setting.md`, covering illustration, staged photography, and film-still framing). Calling it `scene-design` risks confusion with Environment Design (background spaces only) in Chinese, while `illustration-design` excludes realistic photography. In addition, two high-value practices documented in those research notes — explicit "X, but not Y" misreading guards and value-first / `color-design` delegation — plus bottom-up character promotion handoff were missing from the skill.

## Proposed outcome
Rename `concept-design` to `picture-design` across active skills, manifest, READMEs, and tests; add an optional `避免誤讀` field to `templates/picture-setting.md` (with complete `fields.md` definition and `prompt-compile` input alignment); wire value-hierarchy checks plus `color-design` delegation (Mode 4 Context Lock, no cross-reading) into `references/light-and-colour.md`; and document bottom-up character promotion to `character-design`.

## Acceptance
1. `plugin/skills/picture-design/` replaces `plugin/skills/concept-design/` with zero remaining `concept-design` or `scene-design` references in `plugin/`, `tests/`, and the three READMEs (historical `docs/loom/` records preserved untouched).
2. `templates/picture-setting.md` includes `避免誤讀（可省略）` under `這張圖`, `references/fields.md` defines all 4 required columns for it, and `references/association.md` remains free of template field names.
3. `references/light-and-colour.md` specifies grayscale value-hierarchy checking and delegates deeper palette work to `color-design` by skill name without cross-reading (`../color-design/` absent).
4. `prompt-compile/SKILL.md` lists `scenes/<title>.md` in its input contract, and `picture-design/SKILL.md` notes bottom-up character promotion to `character-design`.
5. Structural and delegation tests (`test_picture_design.py`, `test_motif_expansion.py`, `test_color_design.py`, `test_design_flow.py`, `test_prompt_compile.py`) pass.

## Constraints
- Preserve git history with `git mv`; work on a dedicated branch (`refactor/2027-01-02-rename-concept-to-picture-design`) without touching `main`.
- Do not modify `inputs/`, `pipeline/`, `visual-lexicon`, or historical `docs/loom/2026-12-28-*` files.
- Do not introduce new skills (`illustration-design`, `environment-design`, or a full-pipeline wrapper) before real usage friction warrants them.

## Out of scope
- Illustration-specialized `illustration-design`, reusable `environment-design`, or multi-shot `storyboard-design`.
- Syncing or uninstalling externally installed host skills.

## Open questions
- none
