# Plan: 2026-12-30-color-design-palette-corpus-and-etl

## Intent
`docs/loom/intent/2026-12-30-color-design-palette-corpus-and-etl.md` (`kind: product`, `needs-design: yes`).

## Spec
`docs/loom/2026-12-30-color-design-palette-corpus-and-etl/spec.md` (`confirmed-behavior: 2026-12-30`).

## Questions asked
- Decision point ① — what — Confirmed creating the offline open-licensed palette corpus, deterministic mathematical tagging ETL, and zero-dependency `bin/palette` CLI, authorizing automatic Ready PR creation (merge pending Decision point ③).
- Decision point ② — behaviour — Confirmed the visible CLI behaviour (`search`, `show`, `color`, `sources`), 3-column tag separation (`computed_metrics`, `estimated_feel`, `source_tags`), and graceful `color-design` fallback.

## Waves

### Wave 1
- **W1-01**: Write `pipeline/palettes.py` (pure Python stdlib: fetch/cache 6 verified MIT/CC-BY-4.0 datasets into `.cache/palettes/`, parse & normalize, compute deterministic `computed_metrics` + `estimated_feel` + `source_tags`, write byte-identical `plugin/skills/color-design/data/palettes.jsonl`, `colors.jsonl`, and `sources.json`), run it to generate the committed offline corpus.
- **W1-02**: Write single-file executable `plugin/skills/color-design/bin/palette` (Python 3.9+ stdlib, zero nested folders under `plugin/skills/color-design/`, exit codes 0/1/2) and `tests/test_palette_etl.py` covering math metrics, determinism, license manifest, and all CLI subcommands.
- **W1-03**: Update `plugin/skills/color-design/SKILL.md`, `README.md`, and `tests/test_color_design.py` to integrate `bin/palette` with graceful fallback and document the corpus.

## Risks
- `tests/test_plugin.py::test_skill_folder_has_one_level_of_folders` forbids nested folders inside `plugin/skills/color-design/` — keep `bin/palette` as a single executable file and create no Python package subfolder there.
- Fetching raw datasets relies on GitHub raw URLs; cache them under `.cache/palettes/` (gitignored) so ETL rebuilds offline and deterministically.
