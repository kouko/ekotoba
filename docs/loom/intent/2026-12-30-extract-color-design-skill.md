# 拆分獨立配色設計技能並建立跨技能配色交接契約
originator: kouko
kind: product
needs-design: yes — 新增獨立配色設計技能（color-design）並調整 costume-design 與 character-design 的配色交接契約，現有規格尚未涵蓋
evidence: [docs/loom/research/2026-12-30-color-design-methodology-and-skill-split.md]
status: confirmed 2026-12-30
intent_confirmed_sha: d112bc24f336634cee1895ebdeb386ad1744a18e
publication: automatic — authorized 2026-12-30 by kouko

## Problem

目前設計服裝單品或整套穿搭時，缺少獨立的配色決策與多組色票比較流程，容易憑直覺配出相鄰部位明度糊在一起、或把唯一亮點藏在內襯導致正面過於樸素的結果。同時，現有配色規則分散且服裝流程本身缺少配色依據；未來純視覺人像技能獨立後，角色、人像與服裝三邊都會需要同一套配色方法，若各自維護會重複並難以一致。

## Proposed outcome

新增獨立的橫向配色工具技能（`color-design`），支援獨立嘗試多組換色變體與團隊色票，並讓服裝設計與角色設計透過技能名稱交接共用同一套配色與檢查規則：

1. **獨立配色設計技能（`color-design`）**：
   - 支援三個入口：**單品／套裝／角色換色變體（Colorways，鎖定造型一次產出 2～3 組不同策略色票比較）**、**多人小隊不撞色色票**、以及 **被上游技能呼叫（帶約束交接 Context Lock）**。
   - 內建明度階層檢查（黑白縮圖相鄰部位明度差）、PCCS 色調統一與單點破調、色域遮罩（Gamut Masking）與 6 種色相組合、面積比例參考（`70:25:5` / `60:30:10`、`80:20` / `70:30`、`90:10`、`50:50`、近 `100` 單色異材），以及四項檢查：**① 相鄰明度差**、**② 正面可見重點色（藏在內襯不算重點色）**、**③ 焦點／臉部主導**、**④ 詞庫查證與離線降級不捏造標籤**。
   - 獨立完成的色票可在使用者確認後存為 `palettes/<名稱>.md`（不覆寫既有他物檔案）。
2. **`costume-design` 修復斷鍊並委派配色**：
   - 移除 `costume-design/references/outfit-styling.md` 裡對不存在 `colour.md` 的懸空引用，改以技能名稱呼叫 `color-design`（不跨讀內部檔案），並傳遞部位面積、霧面／絲光材質與外層／內襯約束。
3. **`character-design` 精簡並委派配色**：
   - 保留角色專屬的特殊色由來、髮瞳膚色與臉部主導整合總檢，將色相／色票探索與明度、重點色檢查改以技能名稱呼叫 `color-design`。
   - 刻意普通角色與既有角色僅改單一衣物或顏色的局部小改維持原有簡化／局部路徑，既有 `visual-lexicon`、`motif-expansion`、`concept-design` 與 `costume-design` 契約維持通過。

```mermaid
flowchart TD
    A[使用者或上游技能需求] --> B{入口類型}
    B -- 獨立換色變體 / 角色配色 --> C[color-design 直接執行]
    B -- 獨立多人小隊色票 --> C
    B -- costume-design 呼叫 --> D[傳入部位面積 / 材質光澤 / 外層與內襯約束] --> C
    B -- character-design 呼叫 --> E[傳入髮瞳膚色 / 辨識色 / 臉部主導約束] --> C
    C --> F[明度階層 + PCCS 色調 + 色域策略產出 2-3 組變體與 4 項檢查]
    F --> G{是否來自上游技能？}
    G -- 是 --> H[回傳定案色票給呼叫方寫入角色檔或服裝檔]
    G -- 否 --> I[確認後存為 palettes/<名稱>.md，不覆寫既有他物檔]
```

預計涉及檔案（依目前儲存庫狀態估算；無刪除既有使用者資料）：
- 新增：`plugin/skills/color-design/SKILL.md`、其 `references/` 與 `templates/palette-file.md`、`tests/test_color_design.py`、`docs/loom/research/2026-12-30-color-design-methodology-and-skill-split.md`、`docs/loom/intent/2026-12-30-extract-color-design-skill.md` 及 `docs/loom/2026-12-30-extract-color-design-skill/` 下規格、計畫、審查與驗收紀錄。
- 修改：`plugin/skills/costume-design/SKILL.md`、`references/outfit-styling.md`、`references/costume.md`、`plugin/skills/character-design/SKILL.md`、`references/colour.md`、`references/stage-04-refinement.md`、`plugin/.claude-plugin/plugin.json`、`README.md`、`tests/test_costume_design.py`、`tests/test_character_design.py`、`tests/test_motif_expansion.py`。

## Acceptance

1. 新增獨立的 `color-design` 技能，可直接獨立完成「既有單品／服裝多組換色（Colorways）」、「角色配色方案」或「多人小隊不撞色色票」，並可於使用者確認後存為 `palettes/<名稱>.md`（不覆寫既有他物檔案）。
2. `color-design` 具備完整的明度階層（相鄰部位明度差）、PCCS 色調統一與單點破調、色相／色域策略（含面積比例）、以及四項必要檢查（相鄰明度差、重點色必須於正面靜止可見不可藏於內襯、焦點／臉部主導、`visual-lexicon` 查證與離線降級不捏造標籤）。
3. `costume-design` 修復原本對 `colour.md` 的懸空引用，在設計服裝與單品配色時改以技能名稱呼叫 `color-design`（不跨讀其內部檔案）並傳遞部位面積、材質光澤與外層／內襯約束。
4. `character-design` 保留角色專屬的特殊色由來、髮瞳膚色與臉部主導總檢，並改以技能名稱呼叫 `color-design` 處理色票組合與多組換色比較；刻意普通角色與局部單色小改維持原有簡化路徑，既有 `visual-lexicon`、`motif-expansion`、`concept-design` 與 `costume-design` 契約維持通過。

## Constraints

- 遵守既有已確認的產品原則（`PRINCIPLES.md`）：標籤正確、來源清楚、可離線查詢、查詢快速。
- 維持跨技能封裝邊界：呼叫方與 `color-design` 透過技能名稱交接，不跨讀對方內部檔案。
- 本次為橫向工具技能抽出，保留未來第 2 批 `appearance-design`（純視覺人像／素體）與 `concept-design` 選擇性呼叫的介面彈性。

## Value case

- 受益者：kouko（替單品、角色或多人小隊嘗試不同配色組合時）。
- 時機：剛於實測 `costume-design` 羽織單品時確認缺乏配色流程與懸空引用，且接下來即將拆分 `appearance-design`，避免三處重複維護配色規則。
- 結論：GO — 以輕量橫向工具技能統一配色方法論、解鎖 Colorways 多組比較與小隊色票，並一次修補 `costume-design` 的規格缺口。

## Out of scope

- 第 2 批的純視覺人物本體技能（`appearance-design`）抽出與素衣頭像影像檢查點。
- 強制更動 `concept-design` 現有的光色流程。
- `visual-lexicon` 詞庫資料擴充與既有角色／服裝檔自動遷移。

## Open questions

- none
