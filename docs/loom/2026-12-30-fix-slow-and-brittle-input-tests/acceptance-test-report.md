# 修正 tests/test_inputs.py 的重複讀檔逾時並清理歷史批次脆弱測試 — 驗收測試結果

Tried on fix/2026-12-30-fix-slow-and-brittle-input-tests at bd1d458. 每一項的測試方式與回傳結果：`docs/loom/2026-12-30-fix-slow-and-brittle-input-tests/evidence/acceptance-test-evidence.md`。

## 你要求的項目，逐條檢查

| # | 你要求的項目 | Verdict | 實際發生了什麼 | Re-run |
|---|---|---|---|---|
| 1 | `tests/test_inputs.py` 中對 `built[1]` 的重複 `main(["show", ...])` 呼叫皆重用已載入詞庫，且全套測試（`uv run pytest`）能在 `package-tests` 的 600 秒時限內完整通過。 | works | 唯讀 CLI 入口已加上快取重用已載入的詞庫，且不影響直接讀檔並修改資料的測試；全套測試於 `bd1d458` 在 1 分 11 秒內通過（遠低於 600 秒上限）。 | carried over — 修正提交僅刪除第 2 類 6 條測試，快取機制未變動，全套測試於 1 分 11 秒通過。 |
| 2 | 第 2 類的 6 條一次性歷史文件字句測試及其專用常數已從 `tests/test_inputs.py` 移除。 | works | 重新搜尋這 6 條測試名稱已無任何殘留，修正提交從 `tests/test_inputs.py` 移除了 70 行內容。 | re-tested |
| 3 | 第 3 類歷史批次測試不再寫死精確總筆數（`== 178`、`== 809`、`== 5`、`== 19`）、特定詞未查證狀態或長段中文敘述逐字比對，同時保留既有資料結構與完整性不變量檢查。 | works | 精確總筆數等號、特定未查證詞彙檢查與長段中文逐字比對皆已移除，並保留非空、唯一 ID、連結已查證與顯示必要區塊等結構檢查。 | carried over — 修正提交未更動第 3 類測試，精確筆數等號仍為無殘留。 |
| 4 | 不修改任何正式程式碼與詞庫資料（`plugin/`、`pipeline/`、`inputs/` 均無變動）。 | works | 與基準版本比較，正式程式碼與詞庫資料夾完全沒有任何變動，只修改了測試檔。 | carried over — 正式程式碼與詞庫資料夾仍為零變動。 |

## 對你既有的資料做了什麼

Nothing — it only touched files this change created. 這次只修改測試檔與流程紀錄，沒有讀寫或修改任何詞庫資料或你既有的檔案。

## I decided for you

Nothing — every choice was either yours or forced.

## Problems that were there before this change

Nothing — no older problem was found.

## Changed code that no test runs

Nothing — an automated test runs every program that changed.

## Steps you told me to skip

Nothing — no step was skipped.

## Things I am not sure you want

Nothing.
