# 資料集完全不排除任何標籤
originator: kouko
kind: product
needs-design: yes — 查詢指令的輸出內容改變（原本不出現的標籤開始出現、「已排除」狀態消失），repo 沒有 DESIGN.md 或 ui-flows 文件定義查詢行為
evidence: [inputs/exclusion-rules.json, inputs/exclusions.jsonl, plugin/data/excluded.jsonl, inputs/judging-guide.md, PRINCIPLES.md, plugin/skills/visual-vocabulary/SKILL.md]
status: confirmed 2026-12-25
publication: automatic — authorized 2026-12-25 by kouko
intent_confirmed_sha: 0a88c9796c0c81b97786b0293cae59d371b7ec0d

## Problem
資料集有一條規則：把未成年人性化的標籤不收進去，共 17 個，例如 loli、shota、雌小鬼、training bra。使用者搜尋這些詞時沒有結果，查看單一詞時只顯示「已排除」，看不到名稱、翻譯、分類和使用次數。這些詞在來源資料裡真實存在，也圖像模型有在用；排除它們讓使用者少了一組可用的詞，意思要自己另外查。受影響的只有 kouko 本人。

## Proposed outcome
任何標籤都不被排除：目前排除的 17 個標籤進入資料集，搜尋和查看單詞時看得到；「性化未成年就排除」的規則退役，之後判斷新詞時也不會因為這個理由排除任何標籤。判斷標準、README、skill 說明和產品原則同步更新。

## Acceptance
1. 用中文、日文或英文搜尋原本被排除的 17 個標籤中的任何一个，都找得到該標籤，顯示的欄位與其他標籤相同。
2. 單獨查看這 17 個標籤中的任何一個，顯示完整條目（名稱、分類、來源、確認與查證狀態），不是「已排除」。
3. 資料集的排除清單是空的，重建檢查通過。
4. 收錄判斷標準裡沒有「性化未成年就排除」這條規則，新判斷的標籤不會因為這個理由被排除。
5. 產品原則、README 和 skill 說明不再寫「排除把未成年人性化的標籤」。
6. `image-prompt` 需求檔的「描述把未成年人性化時，不會產生提示詞，並會說明原因」验收条件与 Out of scope 的「把未成年人性化的內容」條目都被移除。
7. 品質詞（masterpiece 等）和網站、檔案資訊詞仍然不收錄，兩條規則不變。
8. 含「loli／蘿莉」但不性化未成年的字詞（例如 ゴスロリ、蘿莉塔）搜尋結果不變。
9. 17 個標籤的分類、名稱與譯名依現有收錄標準和來源資料決定；沒有來源內容的欄位留空，仍可用英文名稱查到。
10. 重建不再因「性化未成年」移除文字；此前因此移除的文字回到其條目中。

## Constraints
- user-decided — 直接在現有的 `adout-prompt` 分支上做，不另開分支或 worktree。
- user-decided — PRINCIPLES.md 的「Won't do：把未成年人性化的內容」條目刪掉。
- user-decided — `image-prompt` 需求檔的「描述把未成年人性化時，不會產生提示詞，並會說明原因」验收条件，和 Out of scope 的「把未成年人性化的內容」條目，一起刪掉。
- 資料集仍是單一共用詞彙，資料以可在 Git 中比對的文字格式保存（PRINCIPLES 的 fixed choices）。
- 「完全不排除」指性化未成年標籤的排除；品質詞與網站、檔案資訊的兩條收錄規則不變。
- 無害詞清單（例如 ゴスロリ、蘿莉塔）繼續適用。

## Value case
- 受益者：kouko 本人。
- 為什麼現在做：使用者 2026-12-25 明確要求，推翻 2026-12-23「排除把未成年人性化的標籤」的決定；`image-prompt` 還沒開工，現在改影響最小。
- 現有替代方案：維持現狀——這 17 個詞查不到、也看不到說明。
- 會因此延後的事：沒有特定的。
- GO：使用者本人提出，受益者與用途明確。

## Out of scope
- 品質詞與網站、檔案資訊的收錄規則。
- 創作者領域。
- 搜尋與查看單詞的輸出格式（只有內容改變）。

## Open questions
- none
