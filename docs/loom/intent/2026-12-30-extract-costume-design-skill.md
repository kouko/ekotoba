# 拆分獨立服裝與單品設計技能並建立跨技能交接契約
originator: kouko
kind: product
needs-design: yes — 新增獨立服裝與單品設計技能並調整角色設計的服裝交接與檔案引用行為，現有規格尚未涵蓋
evidence: [docs/loom/research/2026-12-30-garment-construction-and-industry-breakdown.md, docs/loom/research/2026-12-30-character-costume-portrait-skill-split.md]
status: confirmed 2026-12-30
intent_confirmed_sha: fba4485e1c46801bb37b3415cb2726434b32a2d3
publication: automatic — authorized 2026-12-30 by kouko

## Problem

目前角色設計流程同時承載「人物本體」與「服裝穿搭細節」，規則篇幅已過度膨脹，且單品只能填單一材質與單一紋樣，設計複雜服裝時容易產出不合剪裁結構的抽象色塊（例如像運動風衣般的憑空斜條），或整件單品過度花哨。此外，使用者想單獨設計一件精細服裝單品或一套通用制服時，無法不經過完整角色設計流程直接開工；既有設計中也缺少明確的階層疊穿與配件壓線檢查。

## Proposed outcome

作為三支分工藍圖的第一批落地，從既有角色設計技能中拆出獨立的服裝與單品設計技能（`costume-design`），並建立角色設計與服裝設計之間的交接護欄與彈性檔案機制：

1. **獨立服裝與單品設計技能（`costume-design`）**：
   - 支援三個入口：**幫角色配衣／加新服裝／重設計**、**獨立設計一整套服裝或制服**、以及**獨立設計單一件服裝單品**。
   - 採用「**4 層疊穿（貼身底層 → 核心主衣 → 外衣／硬結構 → 動態披掛與背帶配件）＋ 3 種跨文化製作原型（立體剪裁／平面剪裁／無裁縫懸垂）× 3 條視覺分區原則（底面／異質異色部位標註／邊緣固定與動態）**」，不預先替每種單品寫死欄位表，只對與主布不同的結構部位展開材質、顏色與紋樣（含尺度），並檢查斜背帶或配件是否切壞主要圖案。
   - 承接原本的 10 種穿搭做法、密度、配色比例與重點色檢查、生活磨損與詞庫查證流程，並沿用 `motif-expansion` 詞庫抽樣與 `visual-lexicon` 查詞規則。
2. **角色設計（`character-design`）瘦身與交接契約**：
   - 保留人物核心、可選背景、體格比例、臉與頭髮、平常習慣、辨識特徵與角色主檔組裝，移除重複的服裝製作細則，改由技能名稱呼叫 `costume-design` 處理服裝設計、新增服裝與重設計（維持封裝，不跨讀內部檔案）。
   - 納入業界 4 條交接護欄：**① 視覺階層與密度預算**（主焦點與服裝密度上限）、**② 世界觀與寫實度對齊單**（時代、寫實度、主要線條、體格比例、髮瞳膚色）、**③ 頸肩領口邊界契約**（髮長披肩、固定頭耳飾、不可遮擋印記）、**④ 雙向整合總檢**（由角色設計在組裝時複查縮小剪影、臉部主導與無意外遮擋）。
   - 刻意普通角色與既有角色僅改單一衣物顏色／小處的局部修改，維持原簡化／局部路徑，不強制走完整服裝流程。
3. **彈性檔案策略（專屬內嵌／共用與單品獨立引用）**：
   - 替單一角色設計的專屬服裝，預設仍寫回該角色主檔（`characters/<角色名>.md`），保持既有角色檔 100% 相容。
   - 獨立設計的通用制服、套裝或單品，存成獨立檔案（`costumes/<名稱>.md`）；角色穿上時可在角色檔的服裝段落直接連結引用，並只補寫該角色專屬的穿法與磨損。

```mermaid
flowchart TD
    A[使用者需求] --> B{入口類型}
    B -- 完整角色設計 / 替既有角色加新衣或重設計 --> C[character-design 準備交接單與邊界護欄]
    C --> D[呼叫 costume-design]
    B -- 獨立設計整套制服或單一件單品 --> D
    B -- 刻意普通角色 / 單一衣物局部小改 --> E[維持 character-design 既有簡化或局部路徑]
    D --> F[4 層疊穿 ＋ 3 文化原型 × 分區材質標註]
    F --> G{是否綁定角色？}
    G -- 角色專屬服裝 --> H[回傳給 character-design 雙向總檢並寫入 characters/<名>.md]
    G -- 獨立制服或單品 --> I[存成 costumes/<名>.md，可被角色檔連結引用]
```

預計涉及檔案（依目前儲存庫狀態估算）：
- 新增：`plugin/skills/costume-design/SKILL.md`、其 `references/` 與 `templates/`（承接並升級原服裝參考與單品／套裝模板）、`tests/test_costume_design.py`、`docs/loom/intent/2026-12-30-extract-costume-design-skill.md`，以及 `docs/loom/2026-12-30-extract-costume-design-skill/` 下的規格、計畫、審查與驗收紀錄（並隨本變更納入兩份研究紀錄 `docs/loom/research/2026-12-30-*.md`）。
- 修改：`plugin/skills/character-design/SKILL.md`、`plugin/skills/character-design/references/fields.md`、`stage-03-development.md`、`stage-04-refinement.md`、`colour.md`、`plugin/.claude-plugin/plugin.json`、`README.md`、`tests/test_character_design.py`、`tests/test_motif_expansion.py`（視測試清單調整）。
- 搬移／刪除：原 `plugin/skills/character-design/references/outfit-styling.md` 與 `costume.md` 搬移整併至 `plugin/skills/costume-design/references/`（舊位置移除重複副本）。

## Acceptance

1. 新增獨立的 `costume-design` 技能，可不經 `character-design` 直接獨立完成「整套服裝／制服」或「單一件服裝單品」設計，並可存為 `costumes/<名稱>.md`。
2. `costume-design` 依「4 層疊穿」與「3 種跨文化製作原型（立體剪裁／平面剪裁／無裁縫懸垂）× 3 條視覺分區原則」運作，不預先替各單品寫死模板，能替單品內不同結構部位（如羽織的身頃／衿／羽裏、西裝的領片／袖口、紗麗的 Field／Border／Pallu）各自標註材質、顏色與紋樣（含尺度），並檢查斜背帶與配件是否切壞主要圖案。
3. `character-design` 在設計新角色服裝、替既有角色新增另一套服裝或重設計整套服裝時，以技能名稱呼叫 `costume-design`（不跨讀其內部檔案），並傳遞 4 條業界交接護欄（視覺階層與密度預算、世界觀與寫實度對齊、頸肩領口邊界、最後由 `character-design` 做雙向整合總檢）。
4. 檔案相容與彈性引用：角色專屬服裝維持寫入 `characters/<角色名>.md` 且不破壞既有角色檔；角色檔亦支援連結引用獨立的 `costumes/<名稱>.md` 並只覆寫該角色專屬穿法與磨損。
5. 刻意普通角色與既有角色僅改單一衣物或顏色的局部修改仍走 `character-design` 既有簡化／局部路徑，不強制啟動完整 `costume-design` 流程；既有的 `visual-lexicon`、`motif-expansion` 與 `concept-design` 呼叫契約維持通過。

## Constraints

- 遵守既有已確認的產品原則（`PRINCIPLES.md`）：標籤正確、來源清楚、可離線查詢、查詢快速。
- 維持跨技能封裝邊界：`character-design` 與 `costume-design` 透過技能名稱交接，不跨技能讀取對方內部檔案。
- 本次為三支分工藍圖的第 1 批，保留未來第 2 批抽出 `appearance-design`（純視覺人物本體＋可選頭像檢查點）的介面彈性，不預先綁死。
- 所有 `costume-design` 的方法參考檔遵守既有的來源標註規範（書目頁碼、網址或 `[own suggestion]`）。

## Value case

- 受益者：kouko（設計角色服裝、獨立單品或通用制服時）。
- 時機：剛完成跨文化剪裁與 3D／遊戲業界研究，並透過實測確認單品分部位材質標註能顯著改善服裝真實感，且 `character-design` 主檔已達 416 行亟需瘦身。
- 現有替代：把跨文化剪裁與分區材質硬塞進既有 `character-design`（會讓單一技能更臃腫，且無法獨立設計單品／制服）。
- 被排擠的工作：第 2 批「抽出純視覺人物本體與頭像檢查點（`appearance-design`）」與「詞庫擴充剪裁／紋樣詞」排在本批完成後接續處理。
- 結論：GO — 明確縮小單一技能上下文負擔、解鎖獨立單品／制服工作流，並直接為第 2 批驗證跨技能交接契約。

## Out of scope

- 第 2 批的純視覺人物本體技能（`appearance-design`）抽出與素衣頭像影像檢查點。
- `visual-lexicon` 詞庫資料擴充（新增剪裁／紋樣詞條留待後續任務）。
- `Stock characters` 角色典型交乘起手流程整合。
- 產圖工具本身改動與既有角色檔案自動遷移。

## Open questions

- none
