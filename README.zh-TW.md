# ekotoba（絵詞）

繁體中文 | [English](README.md) | [日本語](README.ja.md)

用中文、日文或英文查視覺詞彙，找到圖像生成要用的英文說明和 Danbooru 標籤。也可以只描述外觀，例如「很不屑的眼神」。另外可以用對話設計角色，存成能重複使用的文字設定；也可以把一句畫面想法，發展成一張圖的完整文字設定。

## 專案目的

ekotoba 是一個支援 Claude Code、Codex 以及 Antigravity (agy) 的視覺詞彙查找與角色/服裝設計 plugin。提供：

- 語彙標籤查找（畫風、構圖、打光、髮型等）支援多語言名稱
- 對話式角色設計（四個階段：人物與魅力 → 整體粗案 → 案的選擇和發展 → 細化驗證）；也可以不帶故事，以頭部與完整髮型的協調為優先設計文字外觀素體，可選基本表情與代表姿態
- 角色服裝的設計與修正，支援配色設計
- 把一句畫面想法，發展成一張圖的完整文字設定（故事、構圖、光、顏色）
- 用視覺與非視覺設定展開母題
- 資料集內容的搜尋與驗證

**資料集**：15,062 筆詞彙（17 類）、1,627 筆角色典型、1,373 位創作者
- 1,012 筆畫風紀錄；149 種常用畫風已查證；另有 43 種畫風只查證了特徵
- 2,614 個構圖、打光、攝影、配色、色名、設計、服裝、頭髮和化妝詞彙已查證
- 133 位創作者已查證
- 1,627 筆角色典型；全部 4,765 項中有 71 項已查證

色名（例如朱紅）和配色組合各分成華語、日本、韓國、歐洲與跨文化。同名的顏色在每個文化各有一筆，記錄命名由來、地區、年代、歷史背景、文化意義、外觀和參考色碼；配色組合列出組成的顏色。來源沒有說明的欄位留空。這兩類的查詢方式已經可用，詞彙還在收錄，所以目前可能查不到。

## 安裝

### Claude Code
```sh
claude plugin marketplace add kouko/ekotoba
claude plugin install ekotoba@ekotoba
```

### Codex
```sh
codex plugin marketplace add kouko/ekotoba
codex plugin add ekotoba@ekotoba
```

### Antigravity (agy)
```sh
agy plugin install https://github.com/kouko/ekotoba
```

已經有本機副本時，第一行可以改用資料夾路徑，例如 `claude plugin marketplace add ./ekotoba`。
安裝後重新開啟你的 Agent。

更新到最新版本：

```sh
# Claude Code
claude plugin marketplace update ekotoba
claude plugin update ekotoba@ekotoba

# Codex
codex plugin marketplace update ekotoba
codex plugin add ekotoba@ekotoba

# agy
agy plugin install https://github.com/kouko/ekotoba
```

## 同梱技能

| 技能 | 功能 |
|---|---|
| `visual-lexicon` | 語彙標籤查找（畫風、構圖、打光、色名與配色組合、設計、服裝、髮型）；用名稱/ID/條件搜尋；檢查標籤是否存在；列出行畫風、類型、創作者，以及依地區和年代列出色名 |
| `character-design` | 四階段設計角色：人物與魅力 → 整體粗案 → 選擇和發展方案 → 細化驗證；儲存至 `characters/<名字>.md`；用 visual-lexicon 查標籤 |
| `appearance-design` | 不帶故事，以文字協調臉部、五官與完整髮型；參考附來源、條件與限制的精選組合起點目錄；可選基本表情與代表姿態，需要時另存為一般角色檔；不產生圖片或圖像提示詞；故事與服裝交給 character-design 或 costume-design |
| `costume-design` | 為角色或獨立想法設計/修改服裝；追加新服裝、輪廓/細節層；使用 visual-lexicon 的詞彙與標籤查找；由 character-design 呼叫 |
| `color-design` | 橫向配色設計與換色比較；6 個專業參考模組、4 層疊加策略、1〜N 色彈性、4 項檢查；離線配色庫（1,609 組色票＋372 個日/中傳統色）；儲存為 `palettes/<名稱>.md`；由 costume-design、character-design 與 picture-design 呼叫 |
| `picture-design` | 把一句畫面想法發展成一張圖的文字設定：故事、感受、物件、構圖、光線、顏色；標明 AI 補完與使用者決定的部分；儲存至 `scenes/<標題>.md`；用 visual-lexicon 查標籤 |
| `motif-expansion` | 獨立、嚴格封裝的備選展開層：視覺元素（以 visual-lexicon 為第一參考來源，可加上使用者輸入與網路搜尋）與非視覺設定（個性、行動原理、習慣）；先定義核心名詞；每個類別預設 3 個方向；由 appearance-design、costume-design 與 picture-design 呼叫 |
| `design-flow` | 設計類 skill 共用的薄型編排：帶成功標準的簡報、附判定結果的階段關卡、決策紀錄、變更紀律；可由各領域 skill 呼叫，也可直接用於跨多個成品的專案；本身不設計成品 |

## 三種語言版本

[繁體中文](README.zh-TW.md) | [English](README.md) | [日本語](README.ja.md)

---

MIT 授權。來源聲明請參考 `plugin/skills/visual-lexicon/NOTICES.md` 與 `plugin/skills/color-design/NOTICES.md`。
