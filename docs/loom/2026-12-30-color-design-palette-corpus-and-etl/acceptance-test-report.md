# 驗收測試報告：`2026-12-30-color-design-palette-corpus-and-etl`

Tried on feat/2026-12-30-color-design-palette-corpus-and-etl at cb7af41

| # | 驗收條件 | 結果 | 證據 |
| --- | --- | --- | --- |
| 1 | 純 Python 標準庫 ETL（`pipeline/palettes.py`）將 4 個色票組合庫與 2 個傳統色名庫正規化至 `plugin/skills/color-design/data/`（`palettes.jsonl` 1,609 筆、`colors.jsonl` 372 筆、`sources.json` 6 筆皆為 MIT/CC-BY-4.0 並附 URL，無未授權來源） | works | `wc -l` 實測 `palettes.jsonl` 1,609 行、`colors.jsonl` 372 行；`sources.json` 共 6 筆（`sanzo-wada` 348、`chromotome` 169、`nice-color-palettes` 992、`primitives` 100、`nippon-colors` 250、`traditional-chinese-colors` 122），授權均為 MIT 或 MIT/CC-BY-4.0，皆含 GitHub URL；`tests/test_palette_etl.py` 通過。 |
| 2 | 每筆色票紀錄皆嚴格區隔 `computed_metrics`、`estimated_feel`（`basis: "ou-luo-cielab-approx + spread-heuristic"`）與 `source_tags`，重跑 ETL 輸出位元組完全一致 | works | 抽查 `palettes.jsonl` 首筆具備 `computed_metrics`（13 個欄位：含 `key`、`value_span`、`mean_chroma`、`max_chroma`、`hue_strategy`、`temperature`、`swatch_count`、`pbr_safe`、`halation_risk`、`cvd_safe` 等）、`estimated_feel`（`basis: "ou-luo-cielab-approx + spread-heuristic"`）與獨立 `source_tags`（list）；`tests/test_palette_etl.py` 確定性測試通過。 |
| 3 | 零依賴離線 CLI（`plugin/skills/color-design/bin/palette`）支援 `search`（篩選與 `--sample N`）、`show`、`color`（色名與最近 `#HEX`）及 `sources`，並回傳 exit 0 / 1 / 2 | works | 實測：`bin/palette sources`（exit 0，列出 6 來源）、`bin/palette search --count 4 --sample 2 --json`（exit 0，回傳 2 筆 JSON）、`bin/palette show sanzo-001`（exit 0）、`bin/palette color "#1A2B3C" --culture jp`（exit 0，依 ΔE 排序）、不存在 ID `show nonexistent-id-999`（exit 1）、無效參數 `search --count abc`（exit 2）。 |
| 4 | `color-design/SKILL.md` 整合 `bin/palette` 與優雅降級、`README.md` 已文件化、`plugin/skills/visual-lexicon/data/` 未變動，既有測試全部通過 | works | `plugin/skills/color-design/SKILL.md` 第 47–55 行整合 `bin/palette` 並記載不可用時降級回內建 6 模組；`README.md` 第 22 行已記錄；`git diff 964f2d6734f1092bf8f0cb68961422f227599a71..HEAD -- plugin/skills/visual-lexicon/data/` 無輸出；`uv run pytest` 指定 6 個測試檔共 **105 passed in 11.39s**。 |

## 總結

4 項驗收條件全部通過，未發現阻斷性問題。詳細命令輸出見 [acceptance-test-evidence.md](evidence/acceptance-test-evidence.md)。
