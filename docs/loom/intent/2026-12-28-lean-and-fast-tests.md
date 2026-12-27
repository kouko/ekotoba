# 精簡正式資料的測試，並讓整套測試變快
originator: kouko
kind: engineering
needs-design: no — 只改測試檔和測試用的舊資料，查詢指令、輸出和資料集都不變
status: confirmed 2026-12-28
intent_confirmed_sha: 7ee5f93763ee346d0ceffa1bb8f8f3c1647d7860
publication: automatic — authorized 2026-12-28 by kouko

## Problem
完整測試每次要跑五分鐘（2026-12-28 實測 308 秒，1,015 項），每次改動都要等，常常還要等好幾次。檢查正式資料的 234 項測試裡，大多數只檢查個別詞，每輪擴充都會增加，卻很少刪除；同時每輪還多存一份舊資料來比對，現在有五份、約 5.1 萬行。受影響的是 kouko 和執行改動的 agent：等待時間變長，測試也越來越難維護。

## Proposed outcome
完整測試在兩分鐘內跑完，正式資料只由涵蓋全部詞條的通用檢查把關，之後新增詞條不必再加測試。

`tests/test_real_dataset.py` 裡的每項測試依下面的方式處理：

```mermaid
flowchart TD
  A[檢查正式資料的一項測試] --> B{只檢查個別詞嗎}
  B -- 否 --> C{是和舊資料比對嗎}
  C -- 是 --> D[五份合成一份，以目前的資料集重新產生]
  C -- 否 --> E[保留]
  B -- 是 --> F{檢查的是錯誤名稱不再出現嗎}
  F -- 是 --> G[併成一項通用檢查，涵蓋所有已記錄的錯誤名稱]
  F -- 否 --> H{有通用檢查能發現同樣的錯誤嗎}
  H -- 是 --> I[刪除]
  H -- 否 --> J[保留，寫明原因]
```

最慢的測試保留檢查內容，只改掉重複的讀取。

預計變動的檔案（依 repo 目前狀態估計）：

| 檔案 | 變動 |
|---|---|
| `tests/test_real_dataset.py` | 修改：刪除、合併和加速；檔案開頭寫明新增詞條時不加個別詞的測試 |
| `tests/test_inputs.py`、`tests/test_plugin.py` | 修改：只加速最慢的測試，檢查內容不變 |
| `tests/fixtures/` 的 `before-expansion.json`、`before-design.json`、`before-camera.json`、`before-hair.json`、`before-counts.json` | 刪除，由一份新的舊資料取代 |
| `tests/fixtures/` 的一份新檔案 | 新增：目前 13,987 個詞條的編號、標籤、名稱、說明和次數 |
| `docs/loom/` 內本次變更的紀錄 | 新增 |

## Acceptance
1. 完整測試在這台電腦上兩分鐘內跑完，而且全部通過。
2. 目前的 13,987 個詞條中，任何一個遺失，或編號、標籤、名稱、說明、次數被改掉，測試都會失敗。
3. 任何一個已記錄的錯誤名稱重新出現在它的詞條時，測試會失敗。
4. 用來比對的舊資料只剩一份。
5. 每一項被刪除的測試，都在紀錄中寫明哪一項保留的檢查會發現同樣的錯誤。
6. 測試檔寫明新增詞條時不為個別詞加測試。
7. 查詢指令和資料集的內容沒有任何變動。

## Constraints
- user-decided — 新增詞條時，不再為個別詞加測試。
- 檢查欄位格式、產生資料的程式、查詢程式和重建結果的測試都保留。
- 加速時不減少檢查的內容。

## Out of scope
- 資料集內容和查詢指令。
- 精簡 `tests/test_real_dataset.py` 以外的測試。
- 設定 GitHub 自動檢查。

## Open questions
- none
