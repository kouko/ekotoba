# Spec: 2026-12-30-color-design-palette-corpus-and-etl
intent: 2026-12-30-color-design-palette-corpus-and-etl@6546432
pre-build-review: not-required — additive offline palette dataset, deterministic Python stdlib ETL, and read-only CLI without irreversible user data or security/privacy changes
confirmed-behavior: 2026-12-30

## Requirements

REQ-1 — Reproducible Python stdlib ETL and licensed corpus
  WHEN `pipeline/palettes.py` is run (fetching to `.cache/palettes/` or reading cached snapshots), it shall normalize the 4 verified open-licensed palette sources (`mattdesl/dictionary-of-colour-combinations` MIT, `kgolid/chromotome` MIT, `Experience-Monks/nice-color-palettes` MIT, `secondrealm/primitives` MIT) and 2 cultural colour-name sources (`xiaohk/nippon-colors` MIT, `SelinLee/traditional-chinese-colors` MIT/CC-BY-4.0) into `plugin/skills/color-design/data/palettes.jsonl`, `colors.jsonl`, and `sources.json` (each source recording `id`, `name`, `url`, `license`, `retrieved_at`, and `count`, with zero unlicensed sources) → Acceptance #1

REQ-2 — Deterministic 3-column mathematical tagging
  WHEN ETL emits each palette record, it shall use Python stdlib only (zero numpy/scipy/ML) to compute strictly separated fields: `computed_metrics` (`swatch_count`, `chromatic_count` excluding achromatics, `key` `high-key`/`mid-key`/`low-key`, `min_luma`, `max_luma`, `value_span` `high`/`medium`/`low`, `mean_chroma`, `max_chroma`, `hue_strategy` `monochromatic`/`analogous`/`complementary`/`split-complementary`/`triadic`/`tetradic`/`multi-hue`/`achromatic-plus-accent`, `temperature` `warm`/`cool`/`warm-cool-contrast`/`neutral`, `pbr_safe` in 30–240 sRGB, `halation_risk`, and `cvd_safe` under Viénot deuteranopia/protanopia simulation), `estimated_feel` (marked `basis: "ou-luo-cielab-approx + spread-heuristic"` with `warm_cool`, `heavy_light`, `active_passive`, `tension`, and coarse 8-quadrant `quadrant`), and verbatim `source_tags`; re-running ETL on the same cached inputs shall produce byte-identical JSONL output → Acceptance #2

REQ-3 — Zero-dependency offline CLI (`plugin/skills/color-design/bin/palette`)
  WHEN a user or skill invokes `plugin/skills/color-design/bin/palette` (single-file executable Python 3.9+ stdlib script; no nested package folders or `__pycache__` inside `plugin/skills/color-design/`), it shall support `search` (filtering by `--source`, `--count`/`--min-count`/`--max-count`, `--key`, `--strategy`, `--temperature`, `--quadrant`, `--pbr-safe`, `--cvd-safe`, `--no-halation`, `--tag`, plus `--sample N [--seed INT]`, `--limit N`, `--json`), `show <id> [--json]`, `color <query-or-hex> [--culture jp|zh] [--limit N] [--json]` (name search or nearest traditional colour by CIELAB ΔE for `#HEX`), and `sources [--json]`, exiting 0 when found, 1 when nothing matches, and 2 on usage/data error → Acceptance #3

REQ-4 — `color-design` integration and zero regression
  WHEN `color-design` runs open colour exploration or cultural colour-name lookup, it shall use `bin/palette` (falling back gracefully to its built-in 6-module strategies if unavailable) without modifying `plugin/skills/visual-lexicon/data/` or breaking existing skill tests, and `README.md` shall document the offline palette corpus and `palette` CLI → Acceptance #4

## Design decision

- Keep palette records separate from `visual-lexicon` (`plugin/skills/color-design/data/`), because modern palettes lack canonical names or Danbooru tags. (`user-decided`)
- Strictly separate `computed_metrics` (exact math), `estimated_feel` (Ou & Luo CIELAB approx + spread heuristic), and `source_tags` (verbatim source semantics) so heuristic estimates never masquerade as ground truth. (`agent-decided`)
- Place the CLI directly as a single executable file `plugin/skills/color-design/bin/palette` (Python 3.9+ stdlib) to satisfy `tests/test_plugin.py::test_skill_folder_has_one_level_of_folders` and guarantee zero `__pycache__` pollution inside the skill directory. (`agent-decided`)
- Cache fetched raw datasets under `.cache/palettes/` (gitignored) so ETL rebuilds deterministically offline. (`agent-decided`)

## Alternatives considered

- Storing palettes inside `visual-lexicon/data/`: rejected because most modern palettes have no fixed name or tag and would pollute `visual-lexicon`'s one-word-one-entry schema.
- Bundling `boltuix/color-pedia` (50k rows): rejected for Batch 1 to keep corpus quality high and random sampling crisp; future curated adapters can plug into `pipeline/palettes.py`.

## Current state evidence

- Forward: `plugin/skills/color-design/SKILL.md` currently has zero offline palette corpus or `--sample` tool; all HEX values are invented from scratch.
- Reverse: `plugin/skills/color-design/SKILL.md` delegates term/tag verification to `visual-lexicon`.
- Error: Without a curated corpus or mechanical sampling, repeated open-ended colour exploration risks repeating familiar hues.
- Data: `plugin/skills/visual-lexicon/data/` contains verified terms/tags/schemes; `plugin/skills/color-design/` currently has no `data/` or `bin/` folder.
- Boundary: This change stops at `pipeline/palettes.py`, `plugin/skills/color-design/data/`, `plugin/skills/color-design/bin/palette`, `plugin/skills/color-design/SKILL.md`, `README.md`, and tests; `visual-lexicon/data/` and other skills are untouched.

## UI flows

### 1. Filter and randomly sample classic palettes
- You run: `bin/palette search --count 3 --temperature warm-cool-contrast --pbr-safe --sample 3`
- You see: 3 randomly sampled palettes from the corpus with their ID, source, HEX swatches, Rec. 709 `L%`, `computed_metrics` (key/strategy/temperature/CVD), `estimated_feel` quadrant, and any `source_tags`.
- Empty/error case: exit code 1 with `找不到相符的色票` when no palette matches; exit code 2 with actionable message if data files are missing.

### 2. Inspect one palette in full
- You run: `bin/palette show <id>` (optionally `--json`)
- You see: all swatches (HEX, RGB, OKLCH/CIELAB, Rec. 709 `L%`, colour name if provided by source), role/background/stroke if present (`chromotome`), full `computed_metrics`, `estimated_feel` with explicit `basis`, `source_tags`, and source/license citation.

### 3. Look up traditional colour names or nearest match for a `#HEX`
- You run: `bin/palette color 朱` or `bin/palette color '#AB3B3A' --culture jp`
- You see: matching Japanese (`nippon-colors`) / Chinese (`traditional-chinese-colors`) traditional colours (or nearest matches ranked by CIELAB ΔE for a `#HEX`), with name, reading/pinyin, HEX, and source.

### 4. View licensed sources
- You run: `bin/palette sources`
- You see: all 6 datasets with ID, name, URL, license, retrieved date, and record count.
