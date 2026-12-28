# 升級視覺詞庫查詢的字界比對、排序模式與子分類篩選
originator: kouko
kind: product
needs-design: yes — adds --sort and --subcategory CLI flags and changes search/find ranking.
status: confirmed 2026-12-28
intent_confirmed_sha: 18ab9bb5a84e021bbd55a3b01ba4e5e84af1a1bf
publication: automatic — authorized 2026-12-28 by kouko

## Problem
目前在視覺詞庫查詢物件、服裝、髮型或配色時，只要帶有動漫使用次數的詞條就會無條件排在沒有動漫標籤的具體設計款前面，讓具體款式常常被擠出前幾筆結果而看不到。同時，英文單詞會誤中其他無關詞彙的字內字母，也無法在查詢時限定只看某個子分類，導致從情境找具體款式時雜訊過多。

## Proposed outcome
為離線查詢指令的「搜尋」與「多想法查詢」加入三項改進，讓具體設計款與動漫標籤都能公平、精準地被召回，並保持原有不帶新參數的介面相容：

1. **字界比對**：英文與標籤查詢時，完整單詞命中排在字內子字串命中之前，避免無關詞彙插隊。
2. **排序模式（`--sort`）**：提供 `balanced`（預設）、`record`（研究紀錄／已查證優先）與 `tag`（沿用動漫使用次數排序）。預設的 `balanced` 不再讓沒有動漫次數但有研究紀錄的具體款式一律墊底。
3. **子分類過濾（`--subcategory`）**：支援依主要或次要子分類限定查詢範圍；輸入不存在的子分類時回傳錯誤並說明可用用法。

預期異動檔案：
- `plugin/skills/visual-lexicon/ekotoba/cli.py`
- `plugin/skills/visual-lexicon/SKILL.md`
- `README.md`
- `tests/test_cli_search.py`（及相關 CLI 測試）
- `docs/loom/intent/2026-12-28-lexicon-ranking-and-filters.md`
- `docs/loom/2026-12-28-lexicon-ranking-and-filters/spec.md`（及後續計畫與審查紀錄）

## Acceptance
1. 在 `search` 與 `find` 中，英文完整單詞命中永遠排在字內子字串命中之前（例如查 `chair` 時，真正含 `chair` 單詞的詞條排在 `pubic_hair` 之前）。
2. `search` 與 `find` 支援 `--sort balanced`（預設）、`--sort record` 與 `--sort tag`；在預設 `balanced` 下，沒有動漫使用次數但有研究紀錄的具體款式不會被無條件壓在所有動漫標籤之後；輸入無效的 `--sort` 值時回傳非零結束碼與清楚錯誤訊息。
3. `search` 與 `find` 支援 `--subcategory <id>`，僅回傳主要或次要子分類包含該代碼的詞條；輸入不存在的子分類時回傳非零結束碼與清楚錯誤訊息。
4. 不帶新參數的既有查詢指令與 JSON schema 維持相容（`schema_version: 3` 且既有欄位不變）。

## Constraints
- 不修改詞庫資料集檔案本身。
- 不影響既有 `pool`、`show`、`check`、`styles`、`design`、`sources` 指令行為。

## Out of scope
- 在 skill 層加入「合理款／符號款／反差混搭款」情境推演流程（留待變更 2）。
- 語意向量搜尋或連網查詢。

## Open questions
- none
