# 社群專案交叉驗證研究：Nuyoah 人像角色設定師

- **研究日期**：2027-01-01
- **目標專案**：[nuyoah-ai-works/nuyoah-portrait-character-designer](https://github.com/nuyoah-ai-works/nuyoah-portrait-character-designer)
- **版本與授權**：v0.2.1（commit `99b9a2c`），MIT License
- **對 `appearance-design` 的定位**：五個基準專案中最接近「角色外觀素體（臉部結構、妝容適配、固定／可變分離）」核心問題的參考實作；屬於社群實務規則與驗證腳本，非業界正式標準。

## 1. 專案概覽與已查驗檔案

本專案旨在將抽象的「氣質／風格要求」拆解為可驗證的臉部骨相、軟組織、妝容與光線提示詞，並透過程式碼檢查避免多角色「撞臉（same-face）」與預設網紅審美收斂。

**已完整查驗的倉庫檔案**：
- `SKILL.md`（31 行薄路由，負責載入各項參考規格）
- `references/decision-rules.md`、`structure-and-compatibility.md`、`makeup-adaptation.md`、`lexicon.md`、`check-contract.md`、`acceptance-and-gpt.md`、`sources.md`（共 7 份規則文件）
- `scripts/check_design.py`（144 行 Python 標準函式庫 JSON 檢查器；內建 11 個單元測試均驗證通過）
- `scripts/export_gpt.py`（將規則打包為 ≤8,000 字元的 Custom GPT 指令）
- `evals/cases.json`（21 組手動測試情境）
- `examples/real-cases.md`（4 筆 2026-09-11 實際跑圖紀錄，記錄了唐風髮髻裁切、強反光干擾、微笑被拒、憑空生成斜背包等實際失敗案例）

## 2. 實作架構與核心機制

1. **純文字預設模式與薄路由**：預設輸出結構化外觀描述與提示詞，不綁定單一繪圖引擎。
2. **四層拆解與三大必填骨相區**：
   - 四層依序為：**骨相（bone）→ 軟組織（soft tissue）→ 妝容（makeup）→ 光線（lighting）**。
   - 強制要求交代三個骨相區域：眉骨／眼窩（brow ridge / orbit）、顴骨（寬度、高度、前突度）、下顎與下巴（jaw / chin）。
3. **雙向鎖定契約（Bidirectional Lock Contracts）**：
   - `identity` 鎖定：換妝、換髮型或換光線時保留原臉骨相與五官結構。
   - `same_makeup` 鎖定：跨不同角色（`distinct` faces）套用同一組妝容時，以 4 欄位精確契約鎖定 `palette`（色板）、`finish`（質地）、`direction`（線條走勢）、`placement`（落點），再依各自臉部結構做適配。
4. **程式化撞臉檢查（`scripts/check_design.py`）**：
   - 將臉部編碼為 **6 大群組（`face`、`jaw`、`eyes`、`nose`、`lips`、`brows`）、共 16 個離散軸**。
   - 多角色兩兩比對時，要求至少 **4/6 群組不同**，且必須包含 **核心組 `{face, eyes, nose}` 中至少 2/3 不同**。
   - **刻意排除**髮型、膚色、痣與妝容（避免靠換髮色掩蓋撞臉），但亦**未編碼 3D 骨相縱深**。
5. **參考圖認識論標記（Epistemic Tags）**：讀取參考圖時強制區分 `可见`（可直接觀察）、`推测`（合理推斷）、`不可确认`（受光影／角度遮蔽無法判斷），避免把打光陰影當成真實骨相。

## 3. 專案知識與主張的外部交叉驗證

| 專案主張／引用來源 | 驗證結論 | 獨立外部證據與解析 |
|---|---|---|
| 引用 **Proko**《How to Draw the Head – Side View》作為四層拆解的結構基礎 | **部分支持／過度外推** | Proko 課程教授的是 Loomis 球體削側平面、三庭比例與側面輪廓角度關係，並未提出 Nuyoah 的「骨相→軟組織→妝容→光線」四層分類法（[Proko Side View](https://www.proko.com/course-lesson/how-to-draw-the-head-side-view)、[Proko Any Angle](https://www.proko.com/course-lesson/how-to-draw-the-head-from-any-angle)、[Asaro Head 平面頭像](https://gridmakerpro.com/learn/asaro-head/)）。 |
| 引用 **MAC Cosmetics** 眼線與腮紅教學作為妝容適配契約依據 | **支持（視覺錯覺原理）／過度外推（形式契約）** | MAC 官方教學明確指出眼線可改變視覺眼型、不同腮紅落點可拉提／修飾臉型（[MAC Eyeliners](https://www.maccosmetics.com/collections/eyeliner)、[MAC Colourstruck Blush](https://www.maccosmetics.com/product/13842/143488/products/makeup/face/blush-bronzer/skinfinish-colourstruck-blush?shade=Cheeky%20Chili)、[MAC Strobe Beam](https://www.maccosmetics.com/products/strobe-beam-liquid-blush?shade=Good+Vibes)）；但品牌零售教學並未定義 4 欄位鎖定契約，該契約屬專案作者自創的工程化抽象。 |
| 骨相與軟組織分離，且顴骨寬度／高度／前突度為正交 3D 軸 | **支持** | 整形解剖學指出上眼瞼摺痕屬軟組織結構（提眼瞼肌腱膜、眼眶隔膜與 ROOF 脂肪層；白種人約 8–10 mm、亞洲人約 6–8 mm），獨立於骨性眼眶（[thePlasticsFella 2025](https://www.theplasticsfella.com/upper-eyelid-anatomy/)）；法醫人類學（Buikstra & Ubelaker 系統）亦將顱骨特徵分項評分（[Skull Sex Estimation Review 2024](https://www.researchgate.net/publication/386573054_Sex_estimation_techniques_based_on_skulls_in_forensic_anthropology_A_scoping_review)）；顏面形態測量學將顴弓寬度（bizygomatic breadth）與顴骨突出度、下臉高度分開度量（[Facial Metrics](https://www.researchgate.net/publication/257492195_Telling_Facial_Metrics_Facial_Width_Is_Associated_with_Testosterone_Levels_in_Men)）。 |
| 反面相學（Anti-Physiognomy）：不把五官特徵直接等同真實人格 | **支持（實證心理學）／創作脈絡需保留彈性** | 社會認知研究證實，人類雖會在約 100 ms 內依效價（valence）與支配性（dominance）兩維度快速評價臉孔，但這類直覺判斷對真實性格的預測力極低（[Oosterhof & Todorov 2008 PNAS](https://pubmed.ncbi.nlm.nih.gov/18685089/)、[Todorov et al. 2015](https://www.researchgate.net/publication/265419044_Social_Attributions_from_Faces_Determinants_Consequences_Accuracy_and_Functional_Significance)、[Zebrowitz 過度類化理論](https://www.cambridge.org/core/books/emotion-communication-by-the-aging-face-and-body/facial-aging-and-its-influence-on-facial-stereotypes-and-trait-judgments/534AB52F318F26AAB2A0998CFE156064)）。**細微差異**：虛構作品常刻意運用或反轉觀眾的「第一印象偏誤」作為視覺敘事工具，因此反面相學不應簡化為「禁止使用視覺刻板印象訊號」，而是區分「觀眾感知」與「角色真實性格」。 |
| 撞臉檢查門檻（`>=4/6` 群組且核心組 `>=2/3`）與反預設美女收斂 | **問題真實（支持）／數值門檻缺乏實證（部分支持）** | 多人 T2I 生成確實存在嚴重的「同臉崩潰」，Qualcomm DisCo 研究亦針對此提出解方（[arXiv:2510.01399v3](https://arxiv.org/html/2510.01399v3)），動漫繪畫教學亦反覆警示（[Palmie](https://www.palmie.jp/lessons/301)、[TV Tropes Only Six Faces](https://tvtropes.org/pmwiki/pmwiki.php/Main/OnlySixFaces)）；但 `>=4/6` 與 `>=2/3` 屬經驗值而非實驗門檻。至於「預設審美收斂」則獲強烈實證：Alvero 等人評測 27 個 T2I 模型（51,300 張生成圖對比 160,196 張真人照片、550 名評分者）發現 **24/27 模型**在自動化審美指標超越真人、**23/23** 在人類評分中顯著更美，且 **37%** 女性提示詞生成圖超越時尚模特兒中位數（[arXiv:2610.22553v1](https://arxiv.org/html/2610.22553v1)，另見 [arXiv:2612.25664](https://arxiv.org/html/2612.25664)）。 |
| 陰影推斷陷阱（`可见 / 推测 / 不可确认`）與文字規範不等於成圖結果 | **支持** | 電腦視覺經典理論 **Generalized Bas-Relief (GBR) 歧義性**在數學上證明，僅憑單一陰影視角無法唯一還原 3D 表面起伏與光源（[Belhumeur, Kriegman & Yuille 1999 PDF](https://vision.ucsd.edu/sites/default/files/publications/pdfs/The%20Bas-Relief%20Ambiguity%202_0.pdf)、[Vision Research 2025 PDF](https://oars.uos.ac.uk/4550/1/Perceived%20intrinsic%203D%20shape%20of%20faces%20is%20robust---.pdf)、[PNAS 2011 Light-from-Above](https://www.pnas.org/doi/10.1073/pnas.1100794108)）。文字指令與生成結果的落差亦獲大規模實證：Gautam 等人（WACV 2027，評測 6 模型、916,272 張圖）發現開源模型否定詞抑制指數 NSI ≤0.038，閉源模型仍有 27–36% 抑制不足（[arXiv:2611.09304](https://arxiv.org/html/2611.09304)，另見 [arXiv:2410.14398v3](https://arxiv.org/html/2410.14398v3)）。 |

## 4. 對 `appearance-design` 的借鏡與邊界

### 可直接吸收的強項
- **四層外觀分層（骨相→軟組織→妝容→光線）**與**雙向鎖定契約（固定素體換妝／固定妝容套不同臉）**：這與「去故事化外觀素體」的底層資料模型高度契合。
- **認識論三級標記（`可見 / 推測 / 不可確認`）**：對處理使用者上傳的劇照、單張參考圖非常有保護作用，可直接防堵 GBR 陰影誤判。
- **將「外在第一印象」與「角色真實性格」脫鉤**：能精準服務影視、動漫、遊戲常見的反差萌與氣質設計。

### 跨媒介（影視／動漫／遊戲）的適用邊界
- **過於偏重寫實人像**：`check_design.py` 的 16 個離散軸預設寫實解剖（例如缺乏動漫眼頭／瞳孔形狀、漫畫線條簡化、非寫實頭身比與 3D 遊戲角色輪廓線）。
- **缺少 3D 縱深軸與髮型結構連動**：專案為了反撞臉而把髮型排除在檢查外，但在動漫與遊戲角色設計中，髮際線、瀏海輪廓與頭骨體積是識別度的一級訊號，不能只放在附屬層。
- **數值門檻不可直接神聖化**：`>=4/6` 適合作為提示性的「防同臉提醒」，不宜寫成跨媒介的硬性通行線。

## 5. 未查驗與誠實保留項目

- Proko 付費課程的完整影音與文字講義受付費牆限制，僅交叉查驗其公開頁面與課程大綱。
- `examples/real-cases.md` 記錄了實際失敗情境，但倉庫內並未附帶 21 組 `evals/cases.json` 的自動化成圖量化評分，故無法驗證該規則集在實際生圖上的定量提升幅度。
