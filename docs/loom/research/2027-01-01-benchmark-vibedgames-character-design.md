# 社群專案交叉驗證研究：Vibedgames character-design

- **研究日期**：2027-01-01
- **目標專案**：[kyh/vibedgames/tree/main/skills/character-design](https://github.com/kyh/vibedgames/tree/main/skills/character-design)
- **版本與授權**：MIT License（最後推送 `2027-01-01`）
- **對 `appearance-design` 的定位**：在「跨鏡頭維持同一角色外觀」的工程架構上最乾淨的範本——將穩定外觀（Anchor）與單次變動（Shot Variable）分離，並把創作方法論、模型清單與生圖執行器拆開。

## 1. 專案概覽與已查驗檔案

本專案是遊戲開發代理工具集 `vibedgames` 的一環，專門處理角色在多張立繪、表情、姿態與後續動畫之間的外觀一致性。

**已完整查驗的倉庫檔案**：
- `skills/character-design/SKILL.md`（3,690 bytes）
- `skills/character-design/references/anchor-system.md`（1,898 bytes）
- `skills/character-design/references/prompt-patterns.md`（2,051 bytes）
- `skills/character-design/references/examples.md`（2,038 bytes）
- 相關相鄰 Skill：`skills/README.md`、`skills/sprite-animation/SKILL.md`、`skills/gameplay-animation/SKILL.md`、`skills/animation-lab/SKILL.md`、`skills/game-review/SKILL.md`
- **重要版本查核**：比對重構前的舊版快照（[verified-skill.com snapshot](https://verified-skill.com/skills/kyh/vibedgames/animation)）發現，舊版單一 `animation` Skill 曾明文引用 Richard Williams《Animator's Survival Kit》與 Mariel Cartwright 的《Skullgirls》GDC 演講；但目前 `HEAD` 已將其拆分為三個動畫 Skill，且移除了明確作者引註，而 `skills/character-design/*` 本身則**完全沒有**外部文獻引用。

## 2. 實作架構與核心機制

1. **雙層狀態分離（Anchor vs. Shot Variable）**：
   - **`CHARACTER ANCHOR`（10 欄位不可變核心）**：鎖定角色的穩定身份與辨識特徵，跨鏡頭原封不動沿用。
   - **`SHOT VARIABLE`（單鏡頭可變層）**：僅描述本次鏡頭的表情、動作、視角、光線與場景。
2. **五階段一致性升級階梯（5-Step Consistency Escalation）**：
   - 依任務難度與漂移程度逐步升級：純文字 Anchor → 附加已核准圖片參考 → 參考圖編輯模式 → 以核准靜態圖驅動 I2V（Image-to-Video）→ 專用身份保留端點（identity-preserving endpoint）。
   - 明文提醒用途分界：*「A sheet is for people to approve. For a 3D model make one picture per view instead」*（設定表是給人審核的；若要轉 3D 模型，應為每個視角獨立生成單張圖）。
3. **三層職責解耦**：
   - `character-design` 只管造型規格與一致性策略；
   - `ai-models` 專管各家模型與端點選型；
   - `generate`（`vg generate` CLI）專管實際生圖呼叫。
4. **盲測與對抗式審核（`game-review` 姐妹 Skill）**：採用盲測並列（blind lineup）、全新對抗視角審核者，並強制提供 `CANNOT JUDGE`（無法判斷）選項以防模型硬給評價。

## 3. 專案知識與主張的外部交叉驗證

| 專案主張／設計模式 | 驗證結論 | 獨立外部證據與解析 |
|---|---|---|
| 不可變 `CHARACTER ANCHOR` 與單鏡頭 `SHOT VARIABLE` 分離 | **支持（I2V 場景有例外細節）** | 與多家 2026 年 AI 角色連貫性實務完全一致（[Kling AI Blog](https://kling.ai/blog/ai-character-consistency-guide)、[Vinc](https://vinc.ai/blog/consistent-characters-in-ai-video)、[Polish Design](https://polish-design.com.tw/en/note-ai-video-character-scene-consistency)）。**細微例外**：Google Veo 官方實務提醒，一旦在 I2V 附上臉部參考圖，若文字提示詞又重複冗長地描述臉部靜態細節，反而會干擾動態生成。 |
| 5 階段一致性升級階梯 ＋「3D 建模應採單視角獨立生圖，而非整張設定表」 | **支持** | 多重參考實務確認逐步升級比一開始就硬套重型端點更省成本且好控（[Vinc](https://vinc.ai/blog/consistent-characters-in-ai-video)、[Flick zh-TW](https://flick.art/zh-tw/blog/img2img-consistent-character)）；3D 轉譯工具亦明確要求獨立乾淨的單視角圖以利多視角重建（[Meshy Turnaround Generator](https://www.meshy.ai/3d-tools/character-turnaround-generator)）。 |
| 將創作規格（`character-design`）、模型選型（`ai-models`）與執行器（`generate`）解耦 | **支持** | 生成模型端點淘汰極快（例如 Flow 於 2026 年 12 月即下線 Veo Fast/Quality，見 [Vinc](https://vinc.ai/blog/consistent-characters-in-ai-video)），將「穩定設計方法」與「易變模型參數」解耦是維持 Skill 壽命的關鍵架構原則。 |
| 盲測並列、獨立對抗式審核與 `CANNOT JUDGE` 逃生閥（`game-review`） | **支持** | EMNLP 2026 論文 `VIABLE`（[EMNLP 2026 PDF](https://aclanthology.org/2026.emnlp-main.1523.pdf)）揭露 GPT-5.4 作為評審時存在高達 **94.2% 的自我偏好率（self-preference rate）**；盲測與獨立審核確有必要。惟仍須注意 VLM 評審對影像本身的低依賴問題（[arXiv:2604.17768v1](https://arxiv.org/html/2604.17768v1)）。 |
| 動畫／角色工藝基礎（剪影辨識、體積守恆） | **部分支持（現行版本引註流失）** | 剪影與體積守恆屬動畫工藝正典（[Mariel Cartwright GDC Skullgirls Talk](https://www.youtube.com/watch?v=Mw0h9WmBlsw)、[Game Developer](https://www.gamedeveloper.com/art/video-i-skullgirls-i-animator-mariel-cartwright-presents-a-live-animation-demo)），但現行 `HEAD` 已拿掉出處註記，不利後續團隊追溯與校準。 |

## 4. 對 `appearance-design` 的借鏡與邊界

### 可直接吸收的強項
- **`CHARACTER ANCHOR` / `SHOT VARIABLE` 雙層分離**：可直接對應到 `appearance-design` 的「角色外觀素體（固定）」與「場景／妝造／表情變體（可變）」。
- **創作知識與生圖模型完全解耦**：`appearance-design` 應保持與特定生圖模型（Flux、MJ、Nano Banana 等）無關，只輸出結構化外觀規格。
- **明確區分「人審設定表」與「下游 3D／I2V 資產」**：避免把單一輸出格式硬套在影視、動漫、3D 遊戲三種不同管線上。

### 跨媒介的適用邊界
- **只管「如何維持一致」，不管「如何設計得好」**：10 欄位 Anchor 告訴你該記錄哪些欄位，但沒有提供五官骨相、臉型與髮型適配、或審美／文化語意判斷知識。
- **未處理跨時間弧線的「受控變化」**：影視與長篇動漫常需要在「維持可辨識同一人」的前提下呈現老化、換季造型或造型成長，需在 Anchor 與 Shot Variable 之間補上「中長期造型狀態層」。

## 5. 未查驗與誠實保留項目

- 同倉庫中的 `skills/ai-models` 與 `skills/art-direction` 尚未完整展開細讀。
- `skills/character-design/*` 未附帶跨鏡頭一致性實測圖集或量化指標，故其 10 欄位 Anchor 的實際抗漂移表現係透過外部同類實務交叉驗證，而非本專案實測數據。
