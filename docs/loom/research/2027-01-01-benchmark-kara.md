# 社群專案交叉驗證研究：Kara

- **研究日期**：2027-01-01
- **目標專案**：[DashDashDesign/Kara](https://github.com/DashDashDesign/Kara)
- **版本與授權**：v1.6.1（commit `2f1d86a`），MIT License
- **對 `appearance-design` 的定位**：展示如何把「臉部五官、髮型、表情與構圖」具體化為可由 Agent 操作的結構化選單、提示詞組裝器與 MCP 工具；同時也是「只有參數枚舉、沒有視覺層級與搭配審美判斷」的典型對照組。

## 1. 專案概覽與已查驗檔案

Kara 是一個零相依（zero-dependency）的 Node.js 本機應用與 stdio MCP 伺服器，提供法／英雙語選單、多引擎提示詞編譯與 ComfyUI 工作流整合，讓使用者或 AI Agent 以結構化參數控制角色外觀生成。

**已完整查驗的倉庫檔案與核心模組**：
- `mcp.js`（stdio MCP 伺服器，暴露 6 個工具，含 dry-run 預覽 `kara_prompt` 與付費 API 兩段式 `quote_id` ＋ 10 秒防呆等待機制）
- `data/options.json`（6 大區塊、30 組英／法雙語選單，涵蓋 28 種髮型、25 種 Plutchik 情緒表情、10 種版面含 `facepair`）
- `lib/prompt.js`（提示詞組裝邏輯，含獨立分句、風格首尾呼應與 2D 藍圖導引）
- 引擎與工作流清單（支援 74 個模型／14 種引擎，另附 14 份 ComfyUI 工作流 JSON）

## 2. 實作架構與核心機制

1. **Agent 可控的參數化外觀選單（`data/options.json`）**：將角色臉部細節、28 種髮型、25 種表情（Plutchik 8 原色情緒 × 3 強度＋中性）與 10 種版面配置轉為明確枚舉，降低自由撰寫提示詞的漂移。
2. **針對擴散模型弱點的提示詞編譯技巧（`lib/prompt.js`）**：
   - **局部五官獨立成句**：刻意將 `nose`（鼻型）與 `browJoin`（眉心／眉間結構）抽離主描述，獨立成單獨句子，試圖減輕模型忽略細部五官。
   - **風格首尾包夾（Style Bookending）**：將自訂 `look`／畫風同時放在提示詞最前端與最末端。
   - **2D 正側藍圖導引（`facepair`）**：配合正／側面雙視圖版面與空間控制流程，穩定頭部三維比例。
3. **安全與成本護欄（`mcp.js`）**：提供不花費額度的 `kara_prompt` 試組裝，以及針對付費生圖 API 的兩段式報價確認（`quote_id`）與 10 秒緩衝。

## 3. 專案知識與主張的外部交叉驗證

| 專案主張／設計模式 | 驗證結論 | 獨立外部證據與解析 |
|---|---|---|
| 以 **Plutchik 情緒輪（8×3＋中性＝25 種）** 作為角色表情選單 | **部分支持（語意分類有用，但非臉部肌肉標準）** | Plutchik（2001, *American Scientist* 89(4):344，見 [American Scientist](https://www.americanscientist.org/article/the-nature-of-emotions)、[全文 PDF](https://www.emotionalcompetency.com/papers/plutchiknatureofemotions%202001.pdf)、[RMIT SLR](https://research-repository.rmit.edu.au/ndownloader/files/53684945/1)）是演化心理與語意情緒分類，其中包含 *trust（信任）*、*vigilance（警覺）*、*submission（順從）* 等認知／關係狀態，**並沒有對應到唯一臉部肌肉配置**。動畫製作與電腦視覺界真正用於表情控制的是 **Ekman & Friesen 的 FACS（約 30 個動作單元 AU）**（[FACS Psychometric Evaluation](https://www.researchgate.net/publication/2523285_A_Psychometric_Evaluation_of_the_Facial_Action_Coding_System_for_Assessing_Spontaneous_Expression)、[Safety 2020 PDF](https://cris.vtt.fi/ws/files/50753797/safety6040055.pdf)）。 |
| 將 `nose` 與 `browJoin` 拆成獨立句子以防五官遺漏 | **部分支持** | 擴散模型確實存在「災難性忽略（catastrophic neglect）」與屬性錯綁問題（*Attend-and-Excite*，[arXiv:2301.13826v2](https://arxiv.org/html/2301.13826v2)）；對採用 T5 編碼器或 MM-DiT（如 FLUX）的模型而言，獨立分句有助於釐清語法歸屬範圍（[arXiv:2510.24657v2](https://arxiv.org/html/2510.24657v2)）。但純文字排版無法保證細部屬性綁定，仍不如空間／注意力條件控制可靠。 |
| 風格首尾包夾（Style Bookending：前後重複 `look`） | **部分支持（高度依賴模型架構）** | Transformer 確有位置 U 型偏好與 attention sinks 現象（[arXiv:2507.13334v2](https://arxiv.org/html/2507.13334v2)、[NeurIPS 2025 PDF](https://proceedings.neurips.cc/paper_files/paper/2025/file/62caaa619dfa26bbc6eb7a0c1b8026f1-Paper-Conference.pdf)）。但 **CLIP（77 token 因果截斷）、T5（雙向編碼）與 MM-DiT** 的權重分配截然不同（[arXiv:2510.24657v2](https://arxiv.org/html/2510.24657v2)）；在 MM-DiT 中重複風格詞反而可能稀釋罕見五官特徵的注意力。 |
| 2D 正＋側面藍圖配置（`facepair`）搭配 ControlNet 類空間導引 | **支持** | 多視角正交藍圖配合空間條件控制，在維持五官幾何一致與側臉輪廓上顯著優於純文字提示詞（[GenVidAtlas 2026](https://genvidatlas.com/character-sheet/)、[Prompting Systems 2026](https://prompting.systems/blog/best-ai-character-generator-for-2026)）。 |
| 純參數枚舉卻缺乏視覺主次層級（Visual Hierarchy） | **支持（反向驗證其缺口）** | 角色設計可讀性對照研究（`n=40` 張角色表、`n=210` 次強迫選擇實驗）指出，具備「單一主導幾何簽名＋兩階明度層級」的角色設計，辨識速度快 **1.9 倍**（312 ms vs. 592 ms）、辨識錯誤率低 **34%**、縮圖辨識度高 **+28 個百分點**（[Visual Character Design PDF](https://www.scribd.com/document/1069541112/08-Visual-Character-Design)）。單純把 30 組選單填滿，反而容易產生視覺雜訊。 |

## 4. 對 `appearance-design` 的借鏡與邊界

### 可直接吸收的強項
- **結構化可控詞表與 Dry-Run 預覽思維**：將抽象外觀轉成可檢視、可複現的參數與文字預覽，方便使用者在實際生圖或交給美術前先逐項核對。
- **正／側雙視圖（`facepair`）意識**：頭部素體設計必須同時顧及正面與側面輪廓，尤其是鼻樑、眉弓、額頭與後腦髮量。

### 跨媒介的適用邊界
- **無法判斷「搭配品質」與「視覺主次」**：Kara 能讓你把「銳利鷹鉤鼻＋圓鈍厚瀏海＋華麗妝容」全選進去，但沒有任何規則提醒你這組搭配會造成焦點打架或違背目標氣質。
- **情緒選單不可直接等同表情控制**：在 `appearance-design` 中，表情設計應區分「情緒意圖（語意層）」與「五官肌肉動作（FACS／眉眼口型層）」，不可只用 Plutchik 詞表帶過。
- **模型特定的提示詞黑魔法應與設計知識隔離**：如 style bookending 這類隨架構變動的技巧不該寫進素體設計規則中。

## 5. 未查驗與誠實保留項目

- 尚未在實機 ComfyUI／生圖引擎上對 `lib/prompt.js` 的獨立分句與首尾包夾做控制變因消融實驗（ablation study），其效能評價係依據外部擴散模型與注意力機制論文推論。
