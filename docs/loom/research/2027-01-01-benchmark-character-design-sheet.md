# 社群專案交叉驗證研究：Character Sheet Skills

- **研究日期**：2027-01-01
- **目標專案**：[Saeyeon-developer/character-design-sheet](https://github.com/Saeyeon-developer/character-design-sheet)
- **版本與授權**：Apache-2.0（最後推送 `2026-11-23`，共 22 個檔案；在作者後續的 [agent-comic-kit](https://github.com/Saeyeon-developer/agent-comic-kit) 中被列為舊版相依元件）
- **對 `appearance-design` 的定位**：示範如何將「角色外觀規格」安全地轉譯為多視角角色設定圖，特別是「區分身份參考圖與版面參考圖」以及「限定次數的局部修正」機制。

## 1. 專案概覽與已查驗檔案

本專案提供兩套互補的 Skill：一套面向人類審核與製作溝通的完整角色設定表（`character-sheet`），另一套面向 AI 影片／連貫生圖模型餵圖專用的去文字三格表（`character-sheet-simple`）。

**已完整查驗的倉庫檔案**：
- `skills/content/character-sheet/SKILL.md`（8,993 bytes）
- `skills/content/character-sheet/references/prompt-guide.md`（5,645 bytes）
- `skills/content/character-sheet/references/brief-template.md`（2,227 bytes）
- `skills/content/character-sheet-simple/SKILL.md`（7,739 bytes）
- 倉庫目錄與中繼資訊（22 個檔案，確認後續與 `agent-comic-kit` 的演進關係）

## 2. 實作架構與核心機制

1. **雙模式設計（人類審核表 vs. AI 參考表）**：
   - **`character-sheet`（完整單頁橫式設定表）**：包含 `FRONT / SIDE / BACK` 三視圖、4–6 組表情特寫、細節標註（callouts）與 4–8 色色票；先產出 `Master Identity Summary` 作為單一事實來源，再以單次呼叫（single-call）生成整張設定圖。
   - **`character-sheet-simple`（無文字三格橫式參考表）**：專為下游 AI 影片／圖片模型設計，嚴格切分為左 ~40% 正面中性臉部特寫、中 ~30% 頸部以下正面全身（base-of-neck to feet）、右 ~30% 同比例頸部以下背面全身；**明文禁止**任何文字、標籤、色票、側面／四分之三視角、表情格與浮空配件。
2. **多參考圖角色標記（Role-Tagged Multi-Reference）**：明確將輸入參考圖分派角色——`Image A` 僅供提取角色身份與外觀、`Image B` 僅供參照版面排版，防止模型把版面範例的角色長相混進目標角色。
3. **有界視覺 QA 與最多 1 次局部修正**：生成後由模型視覺檢視常見錯誤（臉部漂移、服裝漏件、視角錯位），提供 3 種針對性修正模板，且硬性限制**最多修正 1 次**，避免反覆編輯導致畫質與身份劣化。

## 3. 專案知識與主張的外部交叉驗證

| 專案主張／設計模式 | 驗證結論 | 獨立外部證據與解析 |
|---|---|---|
| 單頁設定表配置（正／側／背三視圖＋表情＋色票＋細節標註），省略四分之三視角 | **支持（風格化／委託流程）／業界管線有差異** | 與一般角色設定表教學一致（[Adobe Firefly Character Design Sheet (Dec 2026)](https://www.adobe.com/uk/products/firefly/discover/character-design-sheet.html)、[SCAD Animation Design Challenge PDF](https://www.scad.edu/sites/default/files/PDF/Animation-design-challenge-character-sheets.pdf)）。但完整動畫／遊戲工作室的製作聖經（production model sheet）通常還會包含身高比例排排站（cast lineup）、動態姿勢與基礎幾何形狀拆解，單頁表僅適合前期定案。 |
| `character-sheet-simple` 裁掉全身圖的臉部（頸部以下）且完全去文字，避免 AI 參考時臉部衝突與亂碼 | **支持（條件性有效，非放諸四海皆準）** | 多家 2026 年底 AI 影片實務指南交叉印證：Runway 官方實務（經 [Vinc Nov 2026](https://vinc.ai/blog/consistent-characters-in-ai-video) 整理）建議用黑框遮住參考圖中多餘的臉部；[Nexfield Academy Seedance 2.5 (Dec 2026)](https://nexfield.academy/en/knowledge/character-sheet-ai-video/) 明確規範零文字標籤，並在全身臉部漂移時裁切全身頭像；[CawCut (Dec 2026)](https://www.cawcut.com/help/featured-tutorials/character-consistency-guide) 亦建議頸部以下服裝人台參考。**邊界**：省去側面視角對 3D 建模或非對稱髮型／裝備並不友善（[Polish Design Nov 2026](https://polish-design.com.tw/en/note-ai-video-character-scene-consistency)、[AI Animer JA](https://note.com/ai_animer/n/ndf979310c8b1)）。 |
| 單次呼叫（single-call）生成整張設定表以利用跨區塊注意力維持一致 | **部分支持** | 單圖多格確實能藉 self-attention 提升同一張圖內的色調與服裝連貫（[AI Animer JA](https://note.com/ai_animer/n/ndf979310c8b1)），但代價是每格有效解析度大幅縮水，細節容易糊化；高階製作管線仍傾向拆成獨立鎖定資產再拼版（[Vinc](https://vinc.ai/blog/consistent-characters-in-ai-video)、[Polish Design](https://polish-design.com.tw/en/note-ai-video-character-scene-consistency)）。 |
| 多參考圖角色標記（`Image A` 鎖身份 vs. `Image B` 鎖版面） | **支持** | 獲主流多參考圖模型文件直接背書：[Runway Gen-4 Image References](https://help.runwayml.com/hc/en-us/articles/40042718905875-Creating-with-Gen-4-Image-References)、Kling 4.0 / Google Omni 實務整理（[Vinc](https://vinc.ai/blog/consistent-characters-in-ai-video)）與 [LinoCut Multi-Reference Guide (Aug 2026)](https://linocut.ai/blogs/multi-reference-ai-image-models/) 均指出明確宣告每張圖的角色能顯著降低特徵汙染。 |
| 視覺 QA ＋ 硬性限制最多 1 次局部修正 | **防漂移機制（支持）／VLM 自評可靠性存疑（需補盲測）** | 多輪反覆影像編輯確實會累積 VAE 重編碼與潛空間漂移（[arXiv:2612.14437](https://arxiv.org/html/2612.14437)），驗證了「最多 1 次修正」的防線價值。但依賴 VLM 自行驗收存在風險：研究指出 VLM 評審有嚴重的文字資訊量偏誤（>30–59%），實際依賴影像證據的比例（Image Reliance Score）竟低於 3–5%（[arXiv:2604.17768v1](https://arxiv.org/html/2604.17768v1)）。 |

## 4. 對 `appearance-design` 的借鏡與邊界

### 可直接吸收的強項
- **「人類審核視圖」與「模型餵圖視圖」解耦**：外觀素體規格本身應是中立的文字／結構資料，輸出時再依下游用途切換（例如給人類看的三視圖＋色票，或給影像／影片模型吃的無文字裁切版）。
- **參考圖角色標記契約**：未來 `appearance-design` 若接受使用者附圖（如臉部參考 vs. 髮型參考 vs. 妝容／氛圍參考），應明確區分每張圖的約束範圍。
- **有界修正次數**：規範視覺微調上限，避免陷入越修越糊的迴圈。

### 跨媒介的適用邊界
- **缺乏外觀設計理論本身**：本專案解決的是「設定圖怎麼排版與不出錯」，並未處理臉部結構、髮型與臉型適配、或跨文化造型語意。
- **省略側面視角對頭部設計傷害大**：對強調頭型、鼻樑輪廓、後腦杓髮量與側臉輪廓的頭部造型設計而言，`character-sheet-simple` 拿掉側面視角的做法不可照搬。

## 5. 未查驗與誠實保留項目

- 倉庫中的範例 PNG 成圖未做人工視覺檢查，無法獨立核對其單次生成品質與細部瑕疵。
- 針對「頸部以下裁切（neck-down crop）」是否能顯著提升臉部相似度，外部實務指南雖有共識，但尚未查獲公開的 ArcFace 量化 A/B 測試數據。
