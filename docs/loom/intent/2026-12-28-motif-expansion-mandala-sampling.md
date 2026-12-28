# 在 motif-expansion 加入曼陀羅連想、機率標示與詞庫真隨機抽樣
originator: kouko
kind: product
needs-design: no — adds optional --sample/--seed flags to existing pool command and extends motif-expansion skill instructions; existing behavior unchanged.
status: confirmed 2026-12-28
intent_confirmed_sha: 40a20d6fad4fbee3b5c390eb470c7ad0e35b340e
publication: automatic — authorized 2026-12-28 by kouko

## Problem
目前在展開三方向備選清單時，反差混搭款（選項 ③）與詞庫查詢皆為完全確定性的流程：查詢工具固定依排序回傳前幾筆，AI 也傾向反覆挑選語料中最熟悉的少數款式（例如咖啡椅每次都出現前排那幾張），導致同一個題材多跑幾次就缺乏變化與驚喜。

## Proposed outcome
同時從「詞庫抽樣」與「發想規則」兩端打破前排慣性，維持不帶新參數時既有行為完全不變：

1. **詞庫真隨機抽樣（`pool --sample <N> [--seed <int>]`）**：讓子分類候選池支援真正的隨機抽樣，能把中後段的冷門設計款端到 AI 面前；選用的 `--seed` 供重現與測試。
2. **曼陀羅連想法（`マンダラート`）與機率標示法（`Verbalized Sampling`）**：在 `motif-expansion` 的名詞定義中補入這兩個術語（附日文原文），並規定在產生選項 ③（或使用者要求「換一批靈感」）時，先排除直覺慣性答案、以九宮格展開多方向、標示 rough `常見／少見` 後從 `少見` 端挑選最自然且具體的方向，搭配 `pool --sample` 的隨機款式碰撞發想。
3. **工作筆記預設隱藏**：九宮格草稿與機率估計值預設不顯示給使用者，保持輸出簡潔。

預期異動檔案：
- `plugin/skills/visual-lexicon/ekotoba/cli.py`
- `plugin/skills/visual-lexicon/SKILL.md`
- `plugin/skills/motif-expansion/SKILL.md`
- `tests/test_cli_search.py`
- `tests/test_motif_expansion.py`
- `docs/loom/intent/2026-12-28-motif-expansion-mandala-sampling.md`

## Acceptance
1. `ekotoba pool --subcategory <id> --sample <N> [--seed <int>]` 可回傳 `min(N, total)` 筆隨機抽樣詞條；相同 `--seed` 結果一致、不同 `--seed` 結果不同；`--sample < 1` 回傳結束碼 `2`。
2. 不帶 `--sample` 時，`pool` 行為與 JSON `schema_version: 3` 維持不變。
3. `motif-expansion/SKILL.md` 的名詞定義章節包含 `マンダラート` 與 `Verbalized Sampling`（`常見／少見`），流程章節包含選項 ③ 的九宮格發散、機率篩選、工作筆記預設隱藏與 `pool --sample` 隨機抽樣搭配。
4. 新增內容統一使用「Danbooru 標籤」，不使用「動漫標籤」，且保持嚴格封裝不跨讀其他 skill 內部檔。

## Constraints
- 不修改詞庫資料集本身。
- 不影響既有 `search`、`find`、`show`、`check`、`styles`、`design`、`sources` 指令行為。

## Out of scope
- 批次將全 repo 既有的「動漫標籤」改名為「Danbooru 標籤」（另開變更處理）。

## Open questions
- none
