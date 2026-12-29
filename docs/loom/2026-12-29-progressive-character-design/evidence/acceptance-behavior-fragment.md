# Tester A — 驗收片段

在全新本機副本測試精確提交 1664964e69a6fa4871f0564d471ed3c1cf036496。README 支援的本機查詞命令成功；角色技能以原始指令直接載入，由獨立 tester 實際產生逐字多輪回覆。這不是已安裝主機的 dogfood，也沒有證明圖片辨識或美感改善。沒有安裝快取或重新啟動 Claude；已安裝插件的載入未驗證。

| # | 使用者要求 | Verdict | 實際結果 | 重跑 |
|---|---|---|---|---|
| 1 | 技能按人物與目標、整體粗案、選案發展、細化驗證四階段運作，每階段有目的、產出及前進條件。 | works | 實走四階段，前階段選定才前進，細化後才組成完整設定。 | — |
| 2 | 早期方案只包含當下決策需要的資訊，詳細設定與完整角色檔延後到細化或明確要求顯示／儲存部分結果時。 | works | 前三階段只有當下整合選案；停止時才顯示未完成設定，細化後才完整組成。 | — |
| 3 | 每階段預設提供多個整合方案，使用者可選、調整、混合或要求重提，決定後才推進；保留先前明定內容並支援針對相關決策回看。 | works | 調整、混合都先回傳整合案等確認；全拒絕有新案，模糊同意不擅選，停止續作保留既定內容。 | — |
| 4 | 母題展開依整體與局部問題提供候選，各案兼顧人物意圖、辨識與可信度；不強制反差，設計提案與詞彙確認分開。 | works | 直接依母題技能實走整體粗案與舊式局部三方向；整體案各自兼顧意圖與可信度，沒有強迫反差，提案未冒充詞彙確認。 | — |
| 5 | 快速完成或明確委託可由 agent 推進；已有外觀、刻意普通的角色與既有角色局部修改保留相應簡化或範圍限制。 | works | 實試單階委託、剩餘委託、快速普通路人、固定外觀及合成已存角色改髮；只改髮與失效的髮帶佩戴方式。完整檔案／舊格式保障由 tester B 另附。 | — |

## 規格對話流程

| 流程 | Verdict | 實際結果 | 證據 |
|---|---|---|---|
| Empty | works | 無想法時先提人物整合案。 | boundaries.md 第一段 |
| Initial proposal | works | 原始 brief 得到同粗細人物選案並等待。 | dialogue.md 首輪 |
| In progress | works | 選定後摘要保留項目並進下一階段。 | dialogue.md revised B 確認後 |
| Adjust | works | B 減少陰鬱後仍等確認。 | dialogue.md 第二輪 |
| Mix | works | 保留指定部分，標明 AI 接合，等確認。 | dialogue.md 混合粗案 |
| Reject | works | 全拒絕後重新提出 D/E/F 整合案。 | dialogue.md 第三階段 |
| Ambiguous | works | OK 後詢問選哪案或委託。 | boundaries.md 第一段 |
| Fixed | works | 指定外觀完整保留，只探索人物。 | boundaries.md 固定外觀 |
| Conflict | works | 固定要求矛盾時保留條件並提具體解法。 | boundaries.md 最後一段 |
| Delegate current | works | AI 選當前發展案，細化恢復等使用者。 | dialogue.md D 選擇 |
| Delegate remainder | works | 細化後委託其餘小項，直接完成不存檔。 | dialogue.md 最後兩輪 |
| Scope | works | 真實查詞後只寫合成檔髮型與直接失效項。 | boundaries.md 局部髮型；commands.md 6–10 |
| Plain | works | 快速普通路人不強塞核心或辨識裝飾。 | boundaries.md 普通路人 |
| Partial | works | 停止不查詞；另以「先存」真寫新合成檔並讀回確認未定／未確認標記，沒有再查詞。 | boundaries.md stop/resume、partial explicit save；commands.md 11 |
| Resume | works | 從首個未定的結構決策續作，保留原選擇。 | boundaries.md stop/resume |
| Refinement | works | 選定配色後完整設定、無未選菜單入檔、未擅存；缺能力以明示測試條件執行。 | dialogue.md 最後回覆 |
| Missing capability | works | 明示測試能力不可用，使用 AI 提案、需查詞項皆未確認且無標籤；未聲稱真實主機缺工具。 | dialogue.md 最後兩輪 |
| Repair exhausted | not verified | 明示已達兩次失敗的狀態下確實停修、保留設定並建議具體解法；沒有實際連續執行兩輪修復，跨回看計數仍未驗。 | boundaries.md repair exhausted state |

## 對既有資料做了什麼

沒有碰使用者既有角色。只在全新臨時副本建立合成測試檔，局部修改髮型與因短髮失效的髮帶佩戴方式，其餘逐字保留；另新增未完成的合成設定驗證「先存」。沒有更新安裝版、詞庫或外部來源，沒有發布。

## 代為決定

- 依 README 直接本機使用路徑驗證；依派工限制不安裝插件快取，因此已安裝主機的發現及啟用仍未驗證。
- 對話由本 tester 直接依原始指令執行，沒有另外開第二模型；不把這項證據稱為安裝版 dogfood。
- 無收到被主代理駁回的重要以上發現。

## 略過與未確定

使用者沒有要求略過驗證；完整測試套件與 tester B 的 focused pytest 由其他工作分擔，本 tester 未重跑。兩次失敗後的反應以已達狀態測試，但跨真實自主修復的計數未實試。沒有圖片品質結論。

完整命令、輸出與測試界線見 [commands.md](commands.md)；逐字回覆在 [dialogue.md](dialogue.md)、[boundaries.md](boundaries.md)、[motif.md](motif.md)。此處已按保留位置更新參照；原始臨時副本命令路徑維持原文。本片段不寫 canonical 驗收報告或 evidence；由 root 彙整。
