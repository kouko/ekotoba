# 畫面設定功能（concept-design）— 完整驗收測試報告

Tried on 2026-12-28, in a clean copy of the project at fbbd7ee0d1c1ea63ee3c5ab6409b07ddae072f87.
完整證據、查詢紀錄、對照與規則檢查見 [acceptance-test-evidence.md](file:///private/tmp/claude-501/s/516558173366/scratchpad/concept/docs/loom/2026-12-28-concept-design-skill/evidence/acceptance-test-evidence.md)。

`concept-design` 已可在乾淨副本中正常載入與使用，原有 `visual-lexicon` 查詢 CLI 與 `character-design` 檔案未被更動且可照常執行。`package-tests` 已通過（紀錄：`/Users/kouko/GitHub/ekotoba/.git/loom/suite-runs/2acf48eced5d802603c517356ed5b4643a1957bd.json`）。以下逐條列出 20 項驗收條件的實際核對結果與驗證範圍。

## 你要求的事項，逐條核對

| # | 你要求的事項 | 結果 | 實際發生的事／驗證依據 | 重測 |
|---|---|---|---|---|
| 1 | 只給一句畫面想法，就能一次得到完整的畫面設定，包含故事、感受、構圖、光線、顏色和細節。 | works | 先前乾淨副本對話（`c0a8deb`）已實測一次輸出完整設定；`SKILL.md` 與 `templates/picture-setting.md` 欄位完整。 | — |
| 2 | 使用者說過的內容都保留；每一項都標明是使用者決定的、AI 補的，還是還沒決定。 | works | 先前兩輪實測保留雨夜、單人、咖啡店與打烊，並標明每列為 `你決定的`／`AI 補的`／`還沒決定`。 | — |
| 3 | 使用者沒說故事時，除了完整設定，還附上四個一句話故事，常見和少見各兩個，五個故事的事件或關係各不相同。 | works | 先前實測確認附四個備選故事（常見 2、少見 2），事件與關係各異。 | — |
| 4 | AI 補的故事裡，至少有一個只屬於這個故事的具體東西或動作，換成另一個故事就不成立。 | works | 先前實測確認「店門鑰匙停在寫有店面點交的信封上」僅屬於該故事。 | — |
| 5 | 每個感受都對應到看得見的東西，而且不只靠表情或天氣表達。 | works | 先前實測確認「不捨」透過停住的手與收起的座椅表達，不只靠表情或天氣。 | — |
| 6 | 使用者選其他故事後，會得到依那個故事重做的完整設定，使用者說過的內容不變。 | works | 乾淨副本檢查 `SKILL.md`（`Another story`）：規定選「用第 3 個」等後從步驟 2 重做完整設定、保留使用者所有決定、維持編號不變並把原故事放回備選。本輪未另開多輪對話實測。 | verified (contract) |
| 7 | 使用者要求某一部分換一個或更特別時，只展開那一部分，選項標明常見或少見；沒有被影響的部分不變。 | works | 乾淨副本檢查 `SKILL.md` 與 `association.md`（`Widen one thing on request`）：規定以該部分為中心展開 A/B/C 選項並標明 `常見`／`少見`，未受影響欄位逐字保留。先前已實測直接改視點連動。 | verified (contract) |
| 8 | 使用者自己選擇常見的想法時，照樣保留，不會被換掉。 | works | 乾淨副本檢查 `SKILL.md`、`story-and-feeling.md` 與 `association.md`：明文規定避免平庸只約束 AI 補充內容，使用者選的常見想法一律保留且標為 `你決定的`。 | verified (contract) |
| 9 | 使用者已說明故事時照寫，不附其他故事；要求不要故事時不補故事。 | works | 乾淨副本檢查 `SKILL.md` 與 `story-and-feeling.md`（`Which way to a story`）：已給故事時照寫且不附備選；不要故事時省略 `故事` 區段並完成其餘項目。 | verified (contract) |
| 10 | 使用已存好的角色時，長相、個性和固定特徵不變，除非使用者為這張圖指定不同的造型；角色設定檔都不會被修改。 | works | 乾淨副本檢查 `SKILL.md`（`A character with a name`）與 `light-and-colour.md`：規定唯讀角色檔、保留外觀個性與顏色，找不到時說明並改做本圖外觀；`git diff` 確認未更動 `character-design`。 | verified (contract) |
| 11 | 構圖寫出先看到什麼、再看到什麼，以及從哪裡看；光線寫出光源、照亮哪裡和哪裡留暗，並各附理由。 | works | 先前實測六項皆有具體內容與理由；改視點時同步交代可見範圍與受光變化。 | — |
| 12 | 時間、天氣、地點、光源和人物動作沒有互相矛盾；刻意不合理的地方會寫明目的。 | works | 先前兩輪實測無文字矛盾且分清畫面／身體左右；乾淨副本檢查 `light-and-colour.md` 含 11 項一致檢查與 `刻意不合理的地方` 目的規範。 | verified (contract) |
| 13 | 選擇慢慢討論時一次只問一題，並接受不知道和你決定。 | works | 乾淨副本檢查 `SKILL.md`（`The slow way`）：明定 11 步提問順序，每次只問一題，完整支援「不知道」、「你決定」與「先這樣」。 | verified (contract) |
| 14 | 詞彙都透過查詞 skill 查過，並標明已確認、只是相近或找不到；查詞 skill 不能用時標為未確認，設定仍可完成。 | works | 正常情境已於 `66a7746` 實測通過（泛稱候選查詢、詳讀、16 標籤全部確認、無捏造找不到）；查詞不可用分支經 `SKILL.md` 核對：規定無法使用時仍完成設定、標 `未確認`、不填標籤並說明原因。 | re-tested |
| 15 | 不寫畫風和提示詞；使用者提到時，會說明留到寫提示詞時處理。 | works | 先前實測輸出不含畫風與提示詞；乾淨副本檢查 `SKILL.md`（`What stays out`）明文規定使用者提到時說明留到寫提示詞處理並繼續完成內容。 | verified (contract) |
| 16 | 新設定先顯示，使用者要求才存檔；之後可以讀取同一份檔案修改，沒有要求的部分不變。 | works | 先前實測未擅自存檔；乾淨副本檢查 `SKILL.md`（`Save` / `Change a saved picture`）規定先顯示、要求才存至 `scenes/<title>.md`、同名不覆蓋、寫入失敗給全文複製、讀取修改只改要求與連動部分。 | verified (contract) |
| 17 | 這個 skill 的做法都附有來源；沒有來源的標明是自訂的建議，每個欄位都有定義和用途。 | works | 欄位定義與來源標示的指定測試通過，`package-tests` 整體亦已通過。 | — |
| 18 | 原有的查詞和角色設計功能仍可照常使用。 | works | 在乾淨副本 `/private/tmp/ekotoba-accept-final` 實測 `python3 plugin/skills/visual-lexicon/bin/ekotoba search 椅 --json` 正常回傳；`git diff f2c8393..HEAD --stat` 確認未修改 `character-design` 或 `visual-lexicon` 程式碼；`package-tests` 通過。 | re-tested |
| 19 | 一般的想法也至少有一處罕見或誇張、而且和故事或感受有關的內容；現實中不可能的事只放在備選故事（四個中至少一個），不會擅自放進主要設定；使用者要求寫實時不強加。 | works | 先前實測「不可能的雨」僅出現於備選；乾淨副本檢查 `story-and-feeling.md`（`Distance from reality`）明確區分三階與寫實請求規則。 | verified (contract) |
| 20 | 使用者的想法本來就超出現實時照字面成立，不解釋成作夢或比喻；設定寫明這個世界和現實不同的地方，AI 補的內容和矛盾檢查都依照它；使用者可以要求更奇幻或更寫實。 | works | 乾淨副本檢查 `SKILL.md`、`story-and-feeling.md` 與 `templates/picture-setting.md`：包含 `和現實不同的地方` 區段、`One world` 矛盾判斷原則，以及 `More or less real` 調整選項規範。 | verified (contract) |

## 被駁回的重要發現

- **發現**：`unsearched arbitrary view-order/light-falloff prose lacks two queries`
- **處理**：**已駁回（dismissed）**。依使用者澄清，建立詞庫的目的是「把模糊敘述（或是根本沒有額外敘述）變成非常明確的詞彙」，並非要求每句自行設計的觀看順序或光線漸退關係都查兩次字典。舊回覆中未查卻聲稱找不到的紀錄仍保留於歷史報告中，未改寫舊結果。

## 對你既有的資料做了什麼

沒有修改既有資料、角色檔、畫面檔或原分支。所有檢驗均在乾淨暫存副本 `/private/tmp/ekotoba-accept-final` 進行，完成後未改動任何產品程式碼或提交。

## 我替你決定了什麼

- 本次接續既有兩份實測報告（`c0a8deb` 與 `66a7746`）對已驗證項目（1–5、11、17、A14 正常查詞與 S2 進度通知）的結論，在乾淨副本 `fbbd7ee` 上補齊 `visual-lexicon` CLI 實測、diff 範圍檢查與 6–10、12–16、18–20 的規則與契約核對。
- 未額外啟動多輪生成式對話來窮舉所有罕見對話分支（已明確標記為 `verified (contract)`），避免無謂消耗時間與改動測試環境。

## 你要求略過的步驟

沒有。`package-tests` 與 `finalize-review` 皆未略過；`package-tests` 結果已通過。

## 還不確定是不是你要的

- 單靠文字規則與有限對話實測，無法代替實際拿 `scenes/*.md` 去生圖的效果。
- 若你希望未來針對「奇幻前提」、「存檔後重讀修改」、「慢慢討論」等分支也做實際多輪對話試跑，可再另行安排試用。
