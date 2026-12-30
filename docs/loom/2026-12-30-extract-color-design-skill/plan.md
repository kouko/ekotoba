# Plan: 2026-12-30-extract-color-design-skill

## Intent
`docs/loom/intent/2026-12-30-extract-color-design-skill.md` (`kind: product`, `needs-design: yes`).

## Spec
`docs/loom/2026-12-30-extract-color-design-skill/spec.md` (`confirmed-behavior: 2026-12-30`).

## Questions asked
- Decision point ① — what — Confirmed extracting `color-design` as a cross-cutting tool skill with Context-Lock delegation from `costume-design` and `character-design`, authorizing automatic Ready PR creation (merge pending Decision point ③).
- Decision point ② — behaviour — Confirmed 4-tier progressive input, 5-step operational workflow, book- and anime-grounded methodology (5 inspected books + anime `色彩設計`/`色指定`), SSOT delegation to `visual-lexicon`, and single-file `palettes/<name>.md` portability (compact inline HTML proportional colour + grayscale bar followed by pure-Markdown 4-section table; no companion `.svg` file saved).

## Waves

### Wave 1
- **W1-01**: Create `plugin/skills/color-design/` (`SKILL.md`, `references/theory.md`, `references/checks-and-fields.md`, `templates/palette-file.md`) and `tests/test_color_design.py` (TDD).
- **W1-02**: Update `plugin/skills/costume-design/` (`SKILL.md`, `references/outfit-styling.md`, `references/costume.md`) to fix the dangling `colour.md` reference and delegate to `color-design` by skill name; update `plugin/skills/character-design/` (`SKILL.md`, `references/colour.md`, `references/stage-04-refinement.md`) to retain character-specific rules and delegate colourway/value/accent exploration to `color-design` by skill name; update `tests/test_costume_design.py` and `tests/test_character_design.py`.
- **W1-03**: Register `"color-design"` in `plugin/.claude-plugin/plugin.json` and `README.md`, and add registration/encapsulation tests in `tests/test_motif_expansion.py`.

## Risks
- All sibling skills must delegate strictly by skill name with zero `../<sibling>/` cross-reading.
- Preserve plain-character and single-garment/colour local-edit exemptions inside `character-design`.
