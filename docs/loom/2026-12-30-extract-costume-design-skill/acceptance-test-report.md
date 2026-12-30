# 拆分獨立服裝與單品設計技能並建立跨技能交接契約 — 驗收報告

Tried on feat/2026-12-30-extract-costume-design-skill at 0c00c36.
每項如何實測與輸出紀錄：`/Users/kouko/.gemini/antigravity-cli/brain/94f561ed-495f-48b9-a34a-62bf7c9531e0/scratch/acceptance-test-evidence.md`。

## 你要求的每一條

| # | 你要求的內容 | Verdict | 發生了什麼 | Re-run |
|---|---|---|---|---|
| 1 | 新增獨立的 `costume-design` 技能，可不經 `character-design` 直接獨立完成「整套服裝／制服」或「單一件服裝單品」設計，並可存為 `costumes/<名稱>.md`。 | works | 獨立技能已登記於外掛與說明文件，支援三種入口（角色連動、獨立整套／制服、獨立單品）與確認後存為 `costumes/<name>.md`，且不覆寫既有異物檔案；相關測試全部通過。 | — |
| 2 | `costume-design` 依「4 層疊穿」與「3 種跨文化製作原型（立體剪裁／平面剪裁／無裁縫懸垂）× 3 條視覺分區原則」運作，不預先替各單品寫死模板，能替單品內不同結構部位各自標註材質、顏色與紋樣（含尺度），並檢查斜背帶與配件是否切壞主要圖案。 | works | 參考方法與存檔模板皆已完整包含 4 層疊穿、3 種製作原型、3 條視覺分區（含尺度），無寫死各單品欄位表，並內建斜背帶／配件壓線檢查；相關測試全部通過。 | — |
| 3 | `character-design` 在設計新角色服裝、替既有角色新增另一套服裝或重設計整套服裝時，以技能名稱呼叫 `costume-design`（不跨讀其內部檔案），並傳遞 4 條業界交接護欄。 | works | 角色設計已改以技能名稱呼叫服裝設計並禁止跨讀內部檔案，兩端皆明確對齊 4 條交接護欄（密度預算、世界觀／寫實度／體格配色對齊、頸肩領口邊界、回傳後由角色設計做雙向整合總檢）；相關測試全部通過。 | — |
| 4 | 檔案相容與彈性引用：角色專屬服裝維持寫入 `characters/<角色名>.md` 且不破壞既有角色檔；角色檔亦支援連結引用獨立的 `costumes/<名稱>.md` 並只覆寫該角色專屬穿法與磨損。 | works | 角色專屬服裝維持內嵌於 `characters/<name>.md`，並於欄位規範與主檔寫明可連結獨立的 `costumes/<name>.md` 且只補寫該角色專屬穿法與磨損；相關測試全部通過。 | — |
| 5 | 刻意普通角色與既有角色僅改單一衣物或顏色的局部修改仍走 `character-design` 既有簡化／局部路徑，不強制啟動完整 `costume-design` 流程；既有的 `visual-lexicon`、`motif-expansion` 與 `concept-design` 呼叫契約維持通過。 | works | 普通角色與單一衣物／顏色局部修改明確豁免完整服裝委派流程；4 個相關測試檔共 94 項測試全數通過（10.35s）。 | — |

## 對你既有的資料做了什麼 (what this did to data you already had)

沒有修改或刪除你既有的任何角色檔案；這次只新增獨立的 `costume-design` 技能、調整 `character-design` 的服裝委派與欄位說明，並更新外掛設定與說明文件。既有的 `characters/*.md` 維持 100% 相容，需要時才可選擇連結新的 `costumes/<名稱>.md`。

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
