# 修復 main 分支 6 項既有測試失敗並重構脆弱資料集測試
originator: kouko
kind: engineering
needs-design: no — internal test suite and dataset invariant alignment only; no user-facing CLI, TUI, API, or output contract changes.
status: confirmed 2026-12-28
intent_confirmed_sha: b28db2b30fa50cf33816371165c3a0c42e1022ec
publication: automatic — authorized 2026-12-28 by kouko

## Problem
`main` 分支（`78912ef`）目前有 6 項既有測試失敗，導致所有功能分支（包括 `2026-12-28-concept-design-skill`）在執行完整測試時都被阻擋，無法進入最後審查與開 PR。其中多數失敗來自測試將真實資料集的變動數字、歷史詞條特例或全文雜湊寫死，使合法的詞庫擴充每次都破壞不相干分支的測試。

## Proposed outcome
從 `origin/main`（`78912ef`）另開修復分支 `fix/2026-12-28-fix-main-suite-failures`，逐項修復並重構 6 項失敗測試為較穩健的不變量／屬性測試：

1. `tests/test_selection.py::test_recorded_output_builds_and_loads`：改由現行分類定義動態計算域／分類／子分類數，不再寫死 `108`。
2. `tests/test_inputs.py::test_priority_camera_word_with_unsupported_text_stays_unverified`：移除過時的 `neon_palette` 歷史特例，改測一般性質（未查證詞條不得顯示為「已查證」，有文字時顯示「未查證」）。
3. `tests/test_inputs.py::test_supported_synonym_finds_its_word`：改測搜尋「藍調時刻」的結果包含 `["ek-006545", "藍色時刻"]`，不再寫死只能回傳 1 筆。
4. `tests/test_real_dataset.py::test_no_entry_lost_or_changed_what_the_snapshot_holds`：改為防誤刪不變量（既有快照中的詞條 ID 不可消失），允許合法補齊內容；保留既有 `changed()` 輔助函式供其他測試使用。
5. `tests/test_inputs.py::test_each_page_behind_a_verified_text_has_a_quote_or_a_reason`：依選項 A，放寬強制每筆新引用都要寫入 `records/source-quotes` 的要求，改為驗證既有 `records/source-quotes` 紀錄的欄位完整性與引用 ID 合法性。
6. `tests/test_inputs.py::test_every_candidate_has_one_decision`：排查 `inputs/*.jsonl` 與 `record(inputs, cache, [], partial=True)` 產生結果在位元組 362572 的差異並對齊。

預期異動檔案：
- `tests/test_selection.py`
- `tests/test_inputs.py`
- `tests/test_real_dataset.py`
- `inputs/*.jsonl`（視第 6 項排查結果決定是否更新）
- `docs/loom/intent/2026-12-28-fix-main-suite-failures.md`

## Acceptance
1. 上述 6 項在 `main` 失敗的測試全部通過。
2. 既有已通過的測試（883 項）無新增失敗。
3. 不以略過測試（`skip` / `xfail`）的方式通過，也不修改 `2026-12-28-concept-design-skill` 分支的任何內容。

## Constraints
- 保留管線確定性檢查（`test_every_candidate_has_one_decision`）與 `records/source-quotes` 的格式檢查。
- 依使用者選擇（選項 A），不補齊缺漏的 2,181 筆 `source-quotes`。
- 不動未追蹤的 `docs/loom/research/` 檔案。

## Out of scope
- 補齊 2,181 筆 `source-quotes` 歷史紀錄。
- 修復或變更 `2026-12-28-concept-design-skill` 分支。

## Open questions
- none
