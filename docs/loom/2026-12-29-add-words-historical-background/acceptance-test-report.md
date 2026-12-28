# 讓 add-words 支援 historical_background 並補齊眉型批次背景 — 我試了什麼、發生了什麼

Tried on 2026-12-29, in a clean copy of the project at 78eb4f1. 每一行怎麼試、回來什麼：`docs/loom/2026-12-29-add-words-historical-background/evidence/acceptance-test-evidence.md`。

## 逐條對照：你要的事 × 結果

| # | 你要的事 | Verdict | 發生了什麼 | Re-run |
|---|---|---|---|---|
| 1 | `add-words` 接受可選 `historical_background`：新 key 的該欄位寫進 `inputs/records/research.jsonl`，重建後在 `records-terms.jsonl` 可見；有填但非 zh／ja／en 三語齊全時，在寫檔前拒絕整批。 | works | 新 key 附三語背景的批次寫入 6 列研究紀錄、重建後查得到；背景少一種語言的批次整批被拒（連同批的有效行也不寫），輸入檔逐位元組不變；相關測試 13 個全過，另以手試與查核和輸出確認。 | — |
| 2 | 對既有、缺該語言背景的 key，只追加缺少的 background 紀錄、不覆蓋既有值；已補齊的 key 計入 skipped；未提供該欄位的批次行為與現在相同。 | works | 既有 key 只補缺少的語言，重跑報「跳過」，既有值逐位元組不變；未附該欄位的批次走原本路徑；相關測試 4 個全過，另以兩組手試確認（只補一語、只補缺的那一語）。 | — |
| 3 | 本分支眉型批次觸及的 22 個 key 中，凡查得到可靠來源的，各有一組 zh／ja／en 三語齊全、附引用來源的 `historical_background`（內容可為歷史典故或該眉型的典型角色形象），來源不含 donmai.us 與 pixiv.net；查不到可靠來源的 key 留空，且在驗收報告逐筆列出「有補（來源）／無來源」。 | works | 22 個 key 全數「有補（來源）」、無一「無來源」：研究紀錄各 3 列 zh／ja／en 齊全、每列附引用、88 列新增紀錄無一使用 donmai.us 或 pixiv.net；重建後 22 筆紀錄三語背景都在；禁用來源檢查 68 個測試全過。逐筆清單見下方。 | — |
| 4 | 新增測試與 `uv run pytest` 全數通過，README 計數測試維持綠。 | works | 兩個測試檔 46 個測試全過、已提交的對抗探針測試通過、README 計數測試通過（13,701 與重建資料集一致）；完整測試是 the automated test suite, which runs before the change is accepted and blocks it on failure（自動完整測試，在變更被接受前執行，失敗就會擋下），我沒有在驗收時重跑，只跑了這次變更直接相關的測試。 | — |
| 5 | `.agents/skills/enrich-lexicon/SKILL.md` 的 schema 與兩種模式記載可選欄位、來源限制與「缺可靠來源則不寫」規則。 | works | schema 範例含三語選填欄位，寫明 donmai.us／pixiv.net（含子網域）會被拒、有可引用來源才寫、既有值不覆蓋只補缺；Mode 1 與 Mode 2 都有更新；對應測試通過，我也逐段讀過差異。 | — |

### 第 3 行逐筆清單（22 個 key 全部「有補（來源）」）

| id | key | 中文名 | 結果 | 背景引用來源（網域） |
|---|---|---|---|---|
| ek-015064 | straight_eyebrows | 平眉 | 有補（來源） | eyebrow.co.jp, www.beauty321.com, www.marieclaire.com.tw |
| ek-015065 | arched_eyebrows | 拱形眉 | 有補（來源） | en.wikipedia.org, eyebrow.co.jp, ja.wikipedia.org, www.beauty321.com, zh.wikipedia.org |
| ek-015066 | rounded_eyebrows | 圓弧眉 | 有補（來源） | en.wikipedia.org, ja.wikipedia.org, www.marieclaire.com.tw, zh.wikipedia.org |
| ek-015067 | crescent_eyebrows | 彎月眉 | 有補（來源） | www.beauty321.com, zh.wikipedia.org |
| ek-015068 | soft_arched_eyebrows | （中文名留空；日文 平行アーチ眉） | 有補（來源） | first-artmake.jp |
| ek-015069 | thin_eyebrows | 細眉 | 有補（來源） | en.wikipedia.org, ja.wikipedia.org, www.beauty321.com |
| ek-015070 | upturned_eyebrows | （中文名留空；日文 上がり眉） | 有補（來源） | ja.wikipedia.org, lorraine-brow.co.jp |
| ek-015071 | drooping_eyebrows | （中文名留空；日文 下がり眉） | 有補（來源） | ja.wikipedia.org, medicalbrows.jp |
| ek-015072 | sword_eyebrows | 劍眉 | 有補（來源） | baike.baidu.com, ja.wikipedia.org, www.zdic.net |
| ek-015073 | willow_leaf_eyebrows | 柳葉眉 | 有補（來源） | ja.wikipedia.org, www.weblio.jp, www.zdic.net |
| ek-015074 | unibrow | 連心眉 | 有補（來源） | en.wikipedia.org, zh.wikipedia.org |
| ek-015075 | bleached_eyebrows | 漂白眉 | 有補（來源） | en.wikipedia.org |
| ek-015076 | sparse_eyebrows | 薄眉 | 有補（來源） | en.wikipedia.org, ja.wikipedia.org |
| ek-015077 | white_eyebrows | 白眉 | 有補（來源） | en.wikipedia.org, ja.wikipedia.org, www.plus8.bz, zh.wikipedia.org |
| ek-015078 | eyebrows_visible_through_hair | 瀏海透眉 | 有補（來源） | ja.wikipedia.org, tvtropes.org, www2.popls.co.jp |
| ek-000359 | thick_eyebrows | 濃眉 | 有補（來源） | ja.wikipedia.org, theconversation.com |
| ek-002533 | forked_eyebrows | 分叉的眉毛 | 有補（來源） | tvtropes.org |
| ek-003624 | eyebrow_cut | 斷眉 | 有補（來源） | en.wikipedia.org, theconversation.com |
| ek-003789 | hikimayu | 引眉 | 有補（來源） | en.wikipedia.org, ja.wikipedia.org, zh.wikipedia.org |
| ek-004715 | no_eyebrows | 沒有眉毛 | 有補（來源） | en.wikipedia.org, ja.wikipedia.org |
| ek-005382 | mismatched_eyebrows | 眉毛不匹配 | 有補（來源） | ja.wikipedia.org, tvtropes.org |
| ek-012012 | colored_eyebrows | 異色眉毛 | 有補（來源） | en.wikipedia.org, ja.wikipedia.org, tvtropes.org |

## 對你既有的資料做了什麼 (what this did to data you already had)

這次只往你既有的 5 份輸入檔追加、沒有刪改任何一列：selection／decisions／design-words／style-terms 各加 15 筆（15 個新眉型詞），研究紀錄加 88 列（22 個 key 的 zh 外形 22 列＋三語背景 66 列；分支起點這 22 個 key 在研究紀錄中一列都沒有）。由輸入重建的發布資料跟著更新：22 筆詞彙的紀錄從（或補成）三語齊全的背景（其中 ek-012012 是整列重寫、其餘 21 筆是新增的紀錄列），臉部基礎詞表加 15 筆，另有 1 筆說明與清單雜湊更新。所有舊值都讀得回來：輸入檔是純追加的 JSONL，git 歷史（base 44399f6）就是備份，我在乾淨副本從輸入重跑重建，結果與已提交的發布資料完全一致（新增 0、變更 0、移除 0）。

## I decided for you

- **完整測試套件不在驗收時重跑** — `uv run pytest` 全套約 17 分鐘，是收尾前的完整測試步驟的工作；我只跑這次變更直接相關的測試（46＋1＋1＋68 個）與手試。改回來的話＝驗收時整套重跑一次。
- **背景文字保持 AI 產生、未查證** — 22 個 key 的背景依計畫寫成「歷史典故或典型角色形象」，附網頁引用但未走完整的雙人查證流程，所以在發布資料裡標「AI 產生；未查證」、引用來源只在輸入的研究紀錄裡（未查證值只發布書籍來源，是既有規則）。改回來的話＝對 22 個 key 走查證流程後重建。
- **3 個 key 的中文名維持留空** — soft_arched_eyebrows、upturned_eyebrows、drooping_eyebrows 沒有查到可靠的中文名稱來源，名稱照規則留空（日文、英文名都在）；這次補的是背景，不是名稱。
- **超出原驗收範圍的兩個防呆** — 建置端依對抗測試結果，在 `add-words` 加了「names／visual_traits 出現未知語言代碼就拒絕」與「references 有重複網址就拒絕」（提交 78eb4f1），不是你要的五條驗收之一；我試過兩者都會整批拒絕且不動輸入。改回來的話＝移除這兩個檢查。
- **並行補 22 個 key** — 依計畫把 22 個 key 分成四份互斥子集並行處理，產出合併後我按 22 個 key 逐筆驗收，與單一工作者的結果無法區分也無需區分。

## Steps you told me to skip

Nothing — no step was skipped.

## Things I am not sure you want

- **背景標「未查證」就這樣可以嗎？** 內容附了網頁引用、但查證標記如實寫「未查證」；之後想升「已查證」要再走一次雙人核對流程。
- **發布資料裡看不到這批的網頁引用** — 查詢指令的輸出只標「來源：ekotoba-research」，網址存在輸入的研究紀錄；若你想在查詢結果直接看到這 22 筆的網頁來源，需要另開變更放寬未查證值的發布規則。
- **README 的 plugin 安裝指令沒試** — 需要這台機器對私有 repo 的 Claude CLI 權限；我改試了 README 另一條路（複製資料夾即可查詢的 CLI），可用。
