# 社群專案交叉驗證研究：Character IP Design

- **研究日期**：2027-01-01
- **目標專案**：[jacky-0218-lung/character-ip-design](https://github.com/jacky-0218-lung/character-ip-design)
- **版本與授權**：v0.1.2（commit `47024b5`），Apache-2.0 License
- **對 `appearance-design` 的定位**：唯一把「多概念提案、風格三聯比較、減法測試與剪影／縮圖驗證」做進流程的專案；但整體定位偏向吉祥物與商業 IP 變現，且內含多項「學術出處誤植」與「把經驗值包裝成科學門檻」的過度外推，必須拆解篩選後才可借鏡。

## 1. 專案概覽與已查驗檔案

本專案將商業吉祥物與 IP 開發拆解為 3 階段、13 個關卡式步驟（`S1–S13`），並提供 `Full IP`（完整商業化）與 `Quick mascot`（快速吉祥物）兩條規模路徑，涵蓋概念發想、語意化 SVG 母版（512×512，圖層 `<g id="body|symbol|face">`）、驗證測試到法務／商業授權考量。

**已完整查驗的倉庫架構與核心內容**：
- `S1–S13` 階段關卡流程與 `Full IP` / `Quick mascot` 範圍階梯
- Phase 2 視覺設計方法：超級符號法（Super Symbol Method）、3 概念提案 → 風格三聯（Style Triptych）→ 單一放大軸（1 amplification axis）→ 減法下限（Subtraction floor）
- 3 項視覺驗證測試：512px／64px 剪影測試、動態延展測試（含 Line of Action）、色彩／灰階測試（含 4 角色色板下限與雕像測試 statue check）
- 內建理論與商業案例引用：Glocker 嬰兒圖式（Baby Schema）、Nittono 可愛雙層模型、華與華超級符號、60-30-10 配色法、Hello Kitty、San-X、POP MART 與 AI 版權／商標／EU AI Act 說法

## 2. 實作架構與核心機制

1. **關卡式比較與收斂（Gated Convergence）**：不直接從靈感跳到完稿，而是先做 3 個發散概念，再以「風格三聯」橫向比較表現方向，收斂後只選 **1 個核心放大軸**，並強迫執行「減法下限」刪去不影響辨識的裝飾。
2. **三合一實戰驗收測試**：
   - **512px / 64px 剪影測試**：縮到頭像／icon 尺寸仍可辨識。
   - **動態延展測試**：檢驗角色進入動作姿態時是否依然成立。
   - **色彩／灰階與雕像測試**：抽掉色彩（轉灰階／純白雕像）後，明度層級與造型體積是否仍能辨認。
3. **語意化 SVG 母版**：將吉祥物結構拆為 `body`、`symbol`、`face` 三個語意圖層，利於衍生變體與向量縮放。

## 3. 專案知識與主張的外部交叉驗證

| 專案主張／引用來源 | 驗證結論 | 獨立外部證據與解析 |
|---|---|---|
| **嬰兒圖式（Glocker et al.）**＋「2–3 頭身、眼睛佔臉面積約 15% 上限」 | **機制支持／具體數值為過度外推** | **Glocker et al. (2009, *PNAS* 106(22):9115–9119)**（[PNAS 全文](https://www.pnas.org/doi/10.1073/pnas.0811620106)）以 17 名嬰兒照片與 16 名女性 fMRI 實驗，證實高嬰兒圖式顯著提升可愛評分（`F(2,14)=60.00, P<0.001`）並激活右側伏隔核（NAcc，`F(2,14)=12.96, P<0.001`）；研究操作的是 6 組臉部比例（`fw`, `fol/fal`, `ew/fw`, `nl/hl`, `nw/fw`, `mw/fw` 以 `±2 SD` 調整），後續亦延伸至成人與動物臉孔（[PMC4019884](https://pmc.ncbi.nlm.nih.gov/articles/PMC4019884/)）。**論文從未提出「2–3 頭身」或「眼睛 ~15% 上限」**，該數值屬專案作者自行外推的吉祥物經驗值。 |
| **Nittono 可愛雙層模型（Kawaii Two-Layer Model）**（專案標註發表於 *Frontiers in Human Neuroscience*） | **內容支持／期刊出處誤植** | 該模型確實由廣島大學／大阪大學 Nittono 提出，將 *kawaii* 連結到正向情緒與社會趨近動機（並延伸至非嬰兒物件）以及文化社會價值。但正確出處是 ***East Asian Journal of Popular Culture* 2(1):79–95 (2016; DOI `10.1386/eapc.2.1.79_1`)**，**並非** *Frontiers in Human Neuroscience*（[Intellect](https://intellectdiscover.com/content/journals/10.1386/eapc.2.1.79_1)、[CPL Lab](https://cplnet.jp/publications/)、[ResearchGate](https://www.researchgate.net/publication/301329011_The_two-layer_model_of_'kawaii'_A_behavioural_science_framework_for_understanding_kawaii_and_cuteness)）。 |
| **超級符號法（Super Symbol Method）** | **品牌行銷來源（支持）／套用於長篇敘事角色（過度外推）** | 源自中國行銷顧問公司**華與華（Hua & Hua）**《超级符号就是超级创意》，專用於快消品牌、招牌與吉祥物（如 2018 年蜜雪冰城雪王，見 [Scribd](https://www.scribd.com/document/899429875/%E8%B6%85%E7%BA%A7%E7%AC%A6%E5%8F%B7%E5%B0%B1%E6%98%AF%E8%B6%85%E7%BA%A7%E5%88%9B%E6%84%8F%E5%B8%AD%E5%8D%B7%E4%B8%AD%E5%9B%BD%E5%B8%82%E5%9C%BA10%E5%B9%B4%E7%9A%84%E5%8D%8E%E4%B8%8E%E5%8D%8E%E6%88%98%E7%95%A5%E8%90%A5%E9%94%80%E5%88%9B%E6%84%8F%E6%96%B9%E6%B3%95)）。對吉祥物有效，但若照搬到影視、動漫、遊戲的長篇敘事角色，會把角色過度簡化為單一標誌。 |
| **60-30-10 配色法則** | **部分支持** | 源自室內設計配色比例（[Adobe Firefly](https://www.adobe.com/uk/products/firefly/discover/character-design.html)、[HomeWorldDesign 2026](https://homeworlddesign.com/what-is-the-60-30-10-color-rule-in-interior-design/)）。重點在於「視覺權重（perceived visual weight）」而非僵化的像素面積比。 |
| **動態線（Line of Action）傾斜 `≥8°`** | **過度外推／未驗證** | Line of Action 屬動畫與速寫正典（[Animseeds](https://www.animseeds.com/post/21-posing-principles-for-animation-and-figure-drawing-for-animators)、[DrawGestures](https://drawgestures.com/guides/what-is-gesture-drawing)），但查無任何權威教材定義 `≥8°` 角度門檻。 |
| **Hello Kitty 無嘴設計**為情緒投射 | **支持（含歷史脈絡補充）** | 第三代設計師山口裕子確實將「無嘴」詮釋為讓觀眾投射情緒；但 1974 年原創者清水侑子曾坦言最初其實是為了視覺簡化與美感（[Tofugu](https://www.tofugu.com/japan/hello-kitty-face/)）。 |
| **San-X 淘汰率（如 198/200）** | **未驗證** | 公開資料證實 San-X 採內部提案競賽與試銷淘汰制（[多摩美術大學 2022](https://www.tamabi.ac.jp/closeup/7748/)、[日文維基：角落小夥伴](https://ja.wikipedia.org/wiki/%E3%81%99%E3%81%BF%E3%81%A3%E3%82%B3%E3%81%90%E3%82%89%E3%81%97)），但未有官方公開的 `198/200` 確切淘汰比例。 |
| **POP MART 盲盒 `12+1` 與隱藏款 `1:144` 機率** | **支持（依系列規格變動）** | 實際機率公式為 `1 / (12 × 常規款數)`（6 款系列為 1/72、12 款系列為 1/144），且整盒（full case）並不保證必中隱藏款（[ColleX 2026](https://www.collexstash.com/en/news/secret-labubu-list-names-odds)）。 |
| **AI 版權 vs. 商標與 EU AI Act 標示規範** | **支持** | 美國著作權局（USCO）Part 2 報告（2025 年 1 月）重申純 AI 生成物無人類創作性不受著作權保護（[USCO PDF](https://www.copyright.gov/ai/Copyright-and-Artificial-Intelligence-Part-2-Copyrightability-Report.pdf)、[資策會科法所](https://stli.iii.org.tw/news2019-detail.aspx?d=676&no=57)）；商標權則看商業識別使用而非創作方式（[Renderforest 2026](https://www.renderforest.com/blog/trademark-ai-generated-logo)）；EU AI Act 第 50 條規範 AI 內容透明度與浮水印（2026 年 8 月 2 日適用、舊系統標記期限依 Reg (EU) 2026/1744 延至 2026 年 12 月 2 日，罰則最高 €1,500 萬或全球營收 3%，見 [ML6 Dec 2026](https://www.ml6.eu/en/blog/ai-act-article-50-marking-deadline)）。 |

## 4. 對 `appearance-design` 的借鏡與邊界

### 可直接吸收的強項
- **多概念收斂與視覺驗收方法**：「3 概念 → 橫向比較 → 單一記憶點放大 → 減法檢查」以及「縮圖剪影＋灰階／雕像明度檢查」非常適合直接引入角色頭部／整體外觀的品質把關，而且在影視、動漫、遊戲皆成立。
- **範圍階梯（Scope Ladder）思維**：依使用者需求切換輕量版（例如單純定臉＋髮型）與完整版（含多視角、妝造變體與群像對比），避免過度工程化。

### 跨媒介的適用邊界
- **吉祥物思維不可直接套用敘事角色**：超級符號法與 2–3 頭身可愛公式只適用品牌吉祥物與 Q 版 IP，不適用寫實影視或複雜動漫／遊戲角色。
- **嚴禁把經驗數字偽裝成科學定律**：本專案是極佳的反面教材——引用外部研究時，必須嚴格區分「論文實際證明了什麼（如 Glocker 的 6 組比例與 NAcc 反應）」與「作者自訂的經驗門檻（如 `≥8°`、15% 眼面積）」。

## 5. 未查驗與誠實保留項目

- Nittono（2016）期刊論文正文受付費牆限制，係透過出版商摘要、作者實驗室著作列表與 ResearchGate 書目完成出處與核心架構核對。
- San-X 確切提案淘汰率、`≥8°` 動態線門檻與「2–3 頭身／~15% 眼佔比」均查無權威原始出處，列為未驗證經驗值。
