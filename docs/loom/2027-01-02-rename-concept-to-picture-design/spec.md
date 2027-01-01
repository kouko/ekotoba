# Spec: rename concept-design to picture-design

intent: 2027-01-02-rename-concept-to-picture-design
pre-build-review: not-required — skill rename and bounded text-contract additions; no dataset, pipeline, or security surface changed

## Requirements
REQ-1 — Naming alignment
  `plugin/skills/concept-design` shall be renamed to `plugin/skills/picture-design` (and `tests/test_concept_design.py` to `tests/test_picture_design.py`), and all active cross-references in `plugin/`, `tests/`, `plugin/.claude-plugin/plugin.json`, and `README*.md` shall use `picture-design` → Acceptance #1
REQ-2 — Misreading guard (`避免誤讀`)
  `templates/picture-setting.md` shall add `避免誤讀（可省略）` under `這張圖`; `references/fields.md` shall define its `What it is for`, `Holds`, `Does not hold`, and `How to write`; `SKILL.md` Step 1 shall record unwanted readings ("X, but not Y"); and `references/association.md` shall not name the field → Acceptance #2
REQ-3 — Value hierarchy and `color-design` delegation
  `references/light-and-colour.md` shall state a grayscale value-hierarchy check before hue selection and delegate multi-direction palette work, contrast checks, or cultural/period colour lookups to `color-design` by skill name (Mode 4 Context Lock) without cross-reading sibling files → Acceptance #3
REQ-4 — Downstream and bottom-up handoffs
  `plugin/skills/prompt-compile/SKILL.md` shall list `scenes/<title>.md` in its Input contract, and `picture-design/SKILL.md` shall state how a one-off person from a picture can later be promoted into `characters/<name>.md` via `character-design` → Acceptance #4
REQ-5 — Verification
  All skill structural and delegation tests shall pass, and no `concept-design` or `scene-design` references shall remain under `plugin/` or `tests/` → Acceptance #5

## Design decision
- Choose `picture-design` over `scene-design` and `illustration-design` — media-neutral (covers illustration, realistic photography, and film stills, matching `templates/picture-setting.md` and `What stays out`), avoids Chinese confusion with pure background Environment Design, and reserves `environment-design` / `illustration-design` / `storyboard-design` for future specialized skills if real usage warrants them (confirmed by kouko 2027-01-02).
- Keep `avoid misreading` (`避免誤讀（可省略）`) inside `這張圖` rather than a new top-level section — mirrors `用途` and `想要的感受` as a guides-only picture-level boundary.
- Keep value hierarchy as a step in `light-and-colour.md` rather than a separate template row — minimizes template bloat while aligning with `games.md` / `animation.md` research notes.
- Preserve `docs/loom/2026-12-28-concept-design-skill/` and `docs/loom/research/2026-12-28-concept-design-practice/` as historical records.

## Alternatives considered
- `scene-design` — rejected because in Chinese 「場景設計」 defaults to pure Environment Design (background space without character staging).
- `illustration-design` — deferred; binds to drawn/painted media and excludes realistic photography, which `ekotoba` and `prompt-compile` also support. Re-trigger: if illustration-specific workflows diverge from general single-picture planning.
- Split into separate "full-pipeline picture skill" and "quick picture skill" — rejected via `critique` (mode: complexity) to avoid duplicating composition/light/template rules; `design-flow` + reusable asset skills already handle full-pipeline work while `picture-design` supports both quick/slow iteration and bottom-up character promotion.

## Current state evidence
- Forward: `main` at `4b982d7`; `plugin/skills/concept-design/` exists alongside `character-design`, `appearance-design`, `costume-design`, `color-design`, `motif-expansion`, `design-flow`, `prompt-compile`, `visual-lexicon`.
- Reverse: `motif-expansion/SKILL.md`, `design-flow/SKILL.md`, `color-design/SKILL.md`, `plugin/.claude-plugin/plugin.json`, `README*.md`, `tests/test_concept_design.py`, `tests/test_motif_expansion.py` reference `concept-design`.
- Error: `tests/test_concept_design.py` enforces 1:1 section/row parity between `picture-setting.md` and `fields.md`, source citations in method files, and zero field-name leakage in `association.md`.
- Data: no dataset or ETL files touched.
- Boundary: active skill/test/doc files only; external host skill sync is out of scope.

## UI flows
N/A — skill text contract and templates only.
