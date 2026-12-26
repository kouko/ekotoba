# 讓查詞 skill 可以單獨使用，並一次檢查多個標籤
originator: kouko
kind: product
needs-design: yes — 使用者與其他 skill 會輸入多個標籤並讀取分級結果，目前的文件沒有定義這種輸入與結果
status: confirmed 2026-12-26
intent_confirmed_sha: 76d9a576d0c16624b477756b04ec8dd6a061d84f
publication: automatic — authorized 2026-12-26 by kouko

## Problem
查詞 skill 的說明、詞彙資料和查詢程式分散在不同地方，只拿走這個 skill 時無法查詢。檢查標籤一次只能查一個，寫一段提示詞要重複查很多次。查不到時只會得到「不在資料集中」，不會提供相近的詞，使用者和 AI 必須另外搜尋；AI 若省略這一步，就可能憑記憶寫出沒有確認過的標籤。

## Proposed outcome
查詞 skill 自己就帶有完整的詞彙資料和查詢功能，其他 skill 都透過它查詞。使用者與其他 skill 可以一次檢查多個標籤，並分清楚哪些已確認、哪些只是候選、哪些找不到。

## Acceptance
1. 只複製查詞 skill 的資料夾到別的位置，不帶其他檔案，也能離線使用所有查詢功能。
2. 搬移前後，詞彙內容完全相同，原有查詢的結果也相同。
3. 可以一次檢查多個標籤，每個標籤都有自己的結果。
4. 每個結果是「確認」「候選」「找不到」其中一種。
5. 標籤或它的別名在資料集中時，結果是「確認」，並給出資料集中的標籤寫法。
6. 標籤不在資料集中，但有相近的詞時，結果是「候選」，會列出這些詞並標明它們未獲確認。
7. 沒有相近的詞時，結果是「找不到」，並說明這只代表資料集中沒有，不代表標籤不存在。
8. 只檢查一個標籤仍然可以使用。
9. 不能執行程式的 AI 環境，仍可照 skill 的說明直接讀檔查詞。
10. 照說明文件操作時，查詢和重新產生資料都能在新位置正常完成。

## Constraints
- user-decided — 查詞 skill 由 `visual-vocabulary` 改名為 `visual-lexicon`；查詢指令維持 `ekotoba`。
- user-decided — 其他 skill 一律透過 `visual-lexicon` 查詞，不各自寫查詢方法。
- user-decided — 詞彙資料、查詢程式和指令一起放進 `visual-lexicon` 的資料夾。
- 所有 skill 共用同一份詞彙資料集，不另存副本。
- 色彩文化那一輪在這次修改合併前不更動詞彙資料，之後以新位置繼續。

## Value case
- 受益者：kouko 本人，以及之後要查詞的 `image-prompt` 與 `concept-design`。
- 時機：相機那一輪已合併，色彩文化那一輪還沒更動詞彙資料；`image-prompt` 會用到批次檢查。
- 現有替代：逐一檢查，查不到再另外搜尋。
- 代價：`image-prompt` 的草稿和色彩文化那一輪的詞彙資料要等這次完成。
- GO：完成後 `image-prompt` 才能可靠地檢查整段提示詞的標籤。

## Out of scope
- 關聯詞推薦，包括依場景或時代推薦配套詞彙
- 新增、刪除或修改詞彙
- 角色、作品與畫師名單
- `image-prompt` 與 `concept-design` 的製作
- 上傳到網頁版 AI 的打包與相容性

## Open questions
- none
