# 頭部造型與角色檔語言 — 實際驗收結果

Tried on 2027-01-02, in a clean copy of the project at 0f0d9de.

逐項證據：`docs/loom/2027-01-01-basic-expressions-and-representative-poses/evidence/acceptance-test-evidence.md`。兩位獨立驗收者執行來源指令、實際存檔與來源核對，並核對後續僅測試資料修正的差異。

## 你要求的結果，逐項核對

| # | 你要求的結果 | 結果 | 實際發生什麼 | 再驗證 |
|---|---|---|---|---|
| 1 | 外觀方案能協調描述臉部、五官與完整髮型的具體關係及其預期可見差異，不只是列出名稱；定性內容抽查三組完整候選，已定特徵則逐項全數核對。 | works | 三組完整方案全數核對；12 項已定值及標記在四個轉折完整保留。 | carried over — 驗收者核對差異，產品、來源及模板均未變。 |
| 2 | 所有新增或改寫的方法均標明來源或自訂建議、適用條件與限制；程式檢查全部本地來源連結，方法內容與來源對應抽查三份，涵蓋臉部、髮型與妝容，不宣稱未驗證的數值是業界規則。 | works | 25/25 本地來源連結有效；臉、髮、妝三份方法與原來源相符。 | carried over — 驗收者核對差異，產品、來源及模板均未變。 |
| 3 | 使用者能依需求決定、調整或跳過基本表情與代表姿態；內容是可見外觀，不要求或杜撰故事，不強制固定數量或新增印記。 | works | 已實際選擇、調整、跳過與暫停，沒有強制數量或故事。 | carried over — 驗收者核對差異，產品、來源及模板均未變。 |
| 4 | 所有使用者已定值及其決定標記在細修、停止、先存與接續角色設計時逐項保留；不重複要求選擇，不未經同意覆寫既有檔案。 | works | 12/12 已定值與標記逐字保留；重名拒絕後位元組不變。 | carried over — 驗收者核對差異，產品、來源及模板均未變。 |
| 5 | 普通角色設定檔能保存已選表情與代表姿態，未決項如實保留，既有角色檔仍可使用；變化狀態不被誤當成每張圖都必須出現。 | works | 實際保存三種語言檔案；表情變化與平常狀態分開，舊檔不變。 | carried over — 驗收者核對差異，產品、來源及模板均未變。 |
| 6 | 外觀設計保持頭部與完整髮型優先的文字素體定位，不擴充到背景故事、服裝設計、情境演出、連續動作、圖片生成或醫療器材規格，也不宣稱文字檢查證明了圖像辨識效果。 | works | 實際輸出維持頭部優先的文字素體定位。 | carried over — 驗收者核對差異，產品、來源及模板均未變。 |
| 7 | 印象→特徵對照存在獨立的半查表方法檔中：同一印象至少收錄來源互不相同的兩組以上可成立組合，每筆標明出處、適用條件與反例；本輪恢復的研究（locs、年齡與臉部多樣性、髮質案例）至少各有一筆新條目或明確標記為查證後仍無來源支持。 | works | 柔和印象兩組獨立來源全部核對；缺項時明說限制。 | carried over — 驗收者核對差異，產品、來源及模板均未變。 |
| 8 | 研究輪次結束時，每個主題（locs 建構、年齡與臉部多樣性、髮質案例）各產生一個新的查表條目，或明確標記為查證後仍無來源支持可用規則 → Acceptance #8 | works | locs 兩筆、年齡多樣性兩筆、髮質一筆全部回查來源。 | carried over — 驗收者核對差異，產品、來源及模板均未變。 |
| 9 | skill 指令與基準模板採英文，專有名詞與 know-how 概念保留英／日文；角色檔跟隨對話語言，必要日文原詞與資料庫標籤原樣保存並明確區分（沿用現有詞彙欄即可），既有資料不自動翻譯，完整欄位與有效測試情境保留。 | works | 三種語言實體檔符合對話語言，保留日文原詞與原始標籤。 | carried over — 驗收者核對差異，產品、來源及模板均未變。 |
| UI-1 | asks appearance-design for looks (with or without a stated impression) → about three whole looks, each showing face-feature-hair relations with the visible consequence of choices (what the fringe leaves visible, how side hair frames the jaw), trade-offs, and the source status of any atypical method claim. | works | 有印象、無印象、全部已定三類輸入均已執行。 | carried over — 驗收者核對差異，產品、來源及模板均未變。 |
| UI-2 | picks, mixes or adjusts → one integrated revision showing what was retained vs changed, marks kept; generic assent asks which; reject-all brings new looks from feedback. | works | 泛稱同意不代選；混搭與拒絕後重提案保留已定內容。 | carried over — 驗收者核對差異，產品、來源及模板均未變。 |
| UI-3 | asks for basic expressions or a representative pose → offered in the same conversation: visible brow/eye/mouth descriptions per expression; pose as weight/shoulder/silhouette; counts not forced; skipping leaves requested rows undecided in the file language. | works | 表情與姿態可在同一對話內調整、跳過。 | carried over — 驗收者核對差異，產品、來源及模板均未變。 |
| UI-4 | asks to pause → proposals and lookup stop; current settings shown with open items honestly marked. | works | 暫停後停止提案及查詞，保留未決項。 | carried over — 驗收者核對差異，產品、來源及模板均未變。 |
| UI-5 | asks to save now or agrees to save → ordinary character file written with chosen expressions and pose rows; no overwrite of an existing file without agreement; name requested if missing. | works | 三份實際存檔；缺名先問，重名拒絕且原檔不變。 | carried over — 驗收者核對差異，產品、來源及模板均未變。 |
| UI-6 | continues into character-design → settled appearance rows (incl. expressions and pose) carried word for word with marks; outfit design starts after; no re-asking of settled choices; expressions/pose not recorded as required-every-picture. | works | 接續角色設計保留全部既定內容與標記。 | carried over — 驗收者核對差異，產品、來源及模板均未變。 |
| UI-7 | a text check runs (face alone / same white shirt / leading line) → report names the carrier feature or the unmet point with a concrete suggestion; text result never claimed as image-proof. | works | 只檢查時指出具體不足，不自行查詞、修補或存檔。 | carried over — 驗收者核對差異，產品、來源及模板均未變。 |
| UI-8 | an impression-based look is proposed (e.g. 清冷) → the AI consults the impression catalogue: entries for that impression come from distinct sources with their conditions; the returned looks are run-time compositions showing how they differ structurally, not catalogue rows copied out; if the catalogue holds no usable entry for an impression, the AI says so and composes from relational methods with source status marked. | works | 柔和條目用於重新組合；清冷缺合格條目時明說。 | carried over — 驗收者核對差異，產品、來源及模板均未變。 |
| UI-9 | a Traditional Chinese conversation produces Traditional Chinese headings/descriptions with necessary Japanese terms retained and original tag bytes unchanged; Japanese and English conversations use their own file language. Source instructions/templates remain English. Continuing an older localized file preserves its existing rows and marks without migration. Missing or partial term matches retain their honest lookup status. | works | 三種語言存檔及舊日文檔接續符合語言、原詞及標籤規則。 | carried over — 驗收者核對差異，產品、來源及模板均未變。 |

## 對你既有的資料做了什麼

沒有修改你的既有角色檔。存檔及接續測試只使用乾淨副本內新建立的測試資料；重名拒絕和舊檔接續前後的內容完全相同，不需要還原備份。

## 我代你決定的事項

- 以具來源支持的有限條目起步，目前只有柔和印象具兩組獨立來源；其他情況明說缺口再組合。符合已確認範圍，擴充需要追加研究。
- 新角色檔使用一致的語言對應欄位與標記，舊檔保留原標記，未新增儲存欄數。
- 使用合成案例與臨時副本執行存檔驗收，避免觸及真實角色資料。
- 概念設計的中文測試資料由該測試自己保存，避免借用英文角色模板的顯示字串；概念設計本身未改。

## 這次修改之前就有的問題

沒有獨立驗收確認的既有缺陷。完整套件原有色彩研究覆蓋警告仍存在：1967 個色彩中有 789 個尚待研究，不代表本次功能失敗。

## 沒有測試執行的變更程式

沒有。變更程式檔僅三個測試檔，完整套件已執行。文字指令另經獨立來源執行與存檔驗收；未宣稱安裝後自動觸發、跨模型可靠度或圖像辨識效果已驗證。

## 你要求跳過的步驟

沒有，未跳過任何步驟。驗收者之間的分工不算跳過。

## 還不確定你是否想要的事

沒有。既有資料未遷移，已安裝的 plugin cache 未更新。
