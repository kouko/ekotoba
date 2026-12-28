# 讓 maintain add-words 支援 historical_background 欄位，並補齊眉型批次的背景敘述
originator: kouko
kind: engineering
needs-design: no — internal developer import command and project-local dev skill outside plugin/; no user-facing plugin surface changes.
status: confirmed 2026-12-29
intent_confirmed_sha: abbb6f9b729de16114ddbc47b0f0b0b9ee71281d
publication: automatic — authorized 2026-12-29 by kouko

## Problem
`uv run python -m pipeline.maintain add-words` 只接受 `names` 與 `visual_traits`（`pipeline/maintain.py:366-389`），寫入的 research 紀錄也只有 `field: "visual_traits"`。但資料集本身早已支援 `historical_background`（`inputs/records/research.jsonl` 現有 4,308 筆該欄位紀錄，`pipeline/records.py:515` 也輸出它）。

結果：用 enrich-lexicon 批次補的詞條只能有形狀描述。本分支第一批與第二批共新增 15 筆、補外形 7 筆眉型詞條，全部缺文化背景敘述；整個 `face/eyebrows` 32 筆中沒有任何一筆有背景。若改為手動編輯 `inputs/records/research.jsonl`，就回到 add-words 原本要解決的手工同步與驗證缺口。

## Proposed outcome
`add-words` 的每行輸入可選填 `historical_background`（與 `visual_traits` 相同格式：語言代碼 → 非空字串；但有填時必須 zh、ja、en 三語皆為非空字串，缺一語即整批拒絕——資料集規則為一有背景即需三語齊全，`pipeline/records.py:496-498`）。處理規則：

| 情境 | 結果 |
|---|---|
| 新 key + 提供 background | 照現行寫 5 個檔案，另為每個有值語言追加 `field: "historical_background"` 的 research 紀錄 |
| 既有 key + 某語言缺背景 | 僅追加該語言的 background 紀錄；`visual_traits` 的補齊邏輯不變 |
| 既有 key + 該語言已有背景 | 不覆蓋，計入 skipped |
| 未提供 background（現有批次格式） | 行為與現在完全相同 |

開發用 skill `.agents/skills/enrich-lexicon/SKILL.md` 更新 schema 與兩種模式：說明可選的 `historical_background`，要求 worker 只在有可引用來源時填寫，並重申禁用來源（donmai.us、pixiv.net）。

本分支眉型批次觸及的 22 個 key，以 fresh worker 查可靠來源：凡查得到可靠來源的，補上 zh／ja／en 三語齊全的背景（內容可為歷史典故，或該眉型在角色形象上的典型描述），經新的 `add-words` 匯入；查不到可靠來源的留空，並在報告逐筆列出。

預期異動檔案（估計，依 repo 現況）：
- `pipeline/maintain.py`（add-words 解析與寫入）
- `tests/test_add_words.py`、`tests/test_add_words_adversarial.py`
- `.agents/skills/enrich-lexicon/SKILL.md`（經 symlink，`plugin/skills/` 不動）
- `inputs/records/research.jsonl` 等 5 個 inputs 檔與 rebuild 產物（透過指令寫入）
- `docs/loom/intent/2026-12-29-add-words-historical-background.md`、`docs/loom/2026-12-29-add-words-historical-background/*`

## Acceptance
1. `add-words` 接受可選 `historical_background`：新 key 的該欄位寫進 `inputs/records/research.jsonl`，重建後在 `records-terms.jsonl` 可見；有填但非 zh／ja／en 三語齊全時，在寫檔前拒絕整批。 
2. 對既有、缺該語言背景的 key，只追加缺少的 background 紀錄、不覆蓋既有值；已補齊的 key 計入 skipped；未提供該欄位的批次行為與現在相同。
3. 本分支眉型批次觸及的 22 個 key 中，凡查得到可靠來源的，各有一組 zh／ja／en 三語齊全、附引用來源的 `historical_background`（內容可為歷史典故或該眉型的典型角色形象），來源不含 donmai.us 與 pixiv.net；查不到可靠來源的 key 留空，且在驗收報告逐筆列出「有補（來源）／無來源」。
4. 新增測試與 `uv run pytest` 全數通過，README 計數測試維持綠。
5. `.agents/skills/enrich-lexicon/SKILL.md` 的 schema 與兩種模式記載可選欄位、來源限制與「缺可靠來源則不寫」規則。

## Constraints
- 不改動對外 `plugin/skills/` 內容（rebuild 產物除外）。
- 不覆蓋任何既有的 `historical_background` 值。
- 批次來源禁用清單沿用 `pipeline/records.py` 的 donmai.us / pixiv.net。
- 本次資料補齊範圍限本分支批次觸及的 22 個眉型 key。

## Out of scope
- 其他眉型詞條與其他子分類的背景補齊。
- `add-words` 的假原子性問題（禁止來源網址在寫入後才被 rebuild 擋下），除經使用者確認納入。
- 新增 CLI 參數或改變既有輸出格式。

## Open questions
- none
