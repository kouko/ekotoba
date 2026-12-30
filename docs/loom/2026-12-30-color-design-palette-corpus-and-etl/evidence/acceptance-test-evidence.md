# Acceptance Test Evidence: `2026-12-30-color-design-palette-corpus-and-etl`

- **Branch**: `feat/2026-12-30-color-design-palette-corpus-and-etl`
- **HEAD**: `cb7af41b05c7b6270e5e844f3a622fb885670d1d` (`cb7af41`)
- **Base**: `964f2d6734f1092bf8f0cb68961422f227599a71`
- **Result**: PASS (4/4 acceptance criteria)

## 1. Git state & data counts

```text
feat/2026-12-30-color-design-palette-corpus-and-etl
cb7af41
    1609 plugin/skills/color-design/data/palettes.jsonl
     372 plugin/skills/color-design/data/colors.jsonl
    1981 total
```

`git diff --name-status 964f2d6734f1092bf8f0cb68961422f227599a71..HEAD -- plugin/skills/visual-lexicon/data/` produced no output (unchanged).

## 2. Pytest suite

Command:
```sh
uv run pytest -q tests/test_palette_etl.py tests/test_color_design.py tests/test_costume_design.py tests/test_character_design.py tests/test_motif_expansion.py tests/test_plugin.py
```

Result:
```text
105 passed in 11.39s
```

## 3. Sources & schema inspection

`sources.json` (6 sources, all MIT or MIT/CC-BY-4.0 with GitHub URLs):
- `sanzo-wada` | MIT | 348 | `https://github.com/mattdesl/dictionary-of-colour-combinations`
- `chromotome` | MIT | 169 | `https://github.com/kgolid/chromotome`
- `nice-color-palettes` | MIT | 992 | `https://github.com/Experience-Monks/nice-color-palettes`
- `primitives` | MIT | 100 | `https://github.com/secondrealm/primitives`
- `nippon-colors` | MIT | 250 | `https://github.com/xiaohk/nippon-colors`
- `traditional-chinese-colors` | MIT (code) / CC-BY-4.0 (data) | 122 | `https://github.com/SelinLee/traditional-chinese-colors`

First record of `palettes.jsonl`:
- Top-level keys: `['computed_metrics', 'estimated_feel', 'id', 'name', 'source', 'source_tags', 'swatches']`
- `estimated_feel.basis`: `ou-luo-cielab-approx + spread-heuristic`
- `computed_metrics` keys: `['chromatic_count', 'cvd_safe', 'halation_risk', 'hue_strategy', 'key', 'max_chroma', 'max_luma', 'mean_chroma', 'min_luma', 'pbr_safe', 'swatch_count', 'temperature', 'value_span']`
- `source_tags` type: `list`

## 4. Offline CLI checks (`plugin/skills/color-design/bin/palette`)

- `bin/palette sources` -> exit 0 (listed all 6 sources)
- `bin/palette search --count 4 --sample 2 --json` -> exit 0 (`search --json sample count: 2`)
- `bin/palette show sanzo-001` -> exit 0
- `bin/palette color "#1A2B3C" --culture jp` -> exit 0 (nearest Japanese traditional colors sorted by CIELAB ΔE)
- `bin/palette show nonexistent-id-999` -> exit 1
- `bin/palette search --count abc` -> exit 2

## 5. Docs integration

- `plugin/skills/color-design/SKILL.md` lines 47–55 document `bin/palette` and graceful fallback to built-in 6-module strategies.
- `README.md` line 22 documents `color-design` offline palette corpus (1,609 palettes + 372 JP/ZH traditional colors), `bin/palette`, and `pipeline/palettes.py`.
