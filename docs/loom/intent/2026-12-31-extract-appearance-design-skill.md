# 拆分獨立的人物外觀設計技能並加入可選的素衣頭像確認
originator: kouko
kind: product
needs-design: yes — 新增可單獨使用的人物外觀設計技能與頭像確認步驟，並改變角色設計的對話順序，現有規格尚未涵蓋
evidence: [docs/loom/research/2026-12-30-character-costume-portrait-skill-split.md]
status: confirmed 2026-12-31
intent_confirmed_sha: f6358dabac1638843db13898136c71b7cd8a9c57
publication: automatic — authorized 2026-12-31 by kouko

## Problem

使用者有時只想先設計一個人的長相與體型，不想先談這個人想要什麼、堅持什麼或有什麼過去。目前唯一的入口是完整的角色設計，它會先問人物核心，使用者得先回答故事面的問題，才看得到外觀。

另外，現在要等整套造型談完才會看到圖。全身圖裡臉很小，五官與髮型容易失真；如果這張臉不對，前面談好的服裝也可能要跟著重來。

## Proposed outcome

作為三支分工藍圖的第二批，從角色設計拆出獨立的人物外觀設計技能（`appearance-design`）。它只管「這個人長什麼樣子」，不需要故事，也不設計服裝。

1. **負責的範圍**：臉型與五官、髮型、髮色／瞳色／膚色、妝容、身體印記、體格與頭身比例、平常的神情，以及固定配件。
   - 固定配件是每套衣服都會戴的東西，不限頭部，例如眼鏡、髮飾、耳環、婚戒、項鍊、手錶。
   - 只搭某一套衣服的配件歸 `costume-design`。還沒有服裝、分不出來時，先當作固定配件，之後可以改歸某套服裝。
2. **單獨使用**：使用者說要先設計長相、素體、頭像，或明說不要故事時，直接從外觀提案開始，不問人物核心，也不編造背景。結果存成一般的角色檔，故事與服裝可以留空，之後再由角色設計或服裝設計補上。
3. **由角色設計呼叫**：完整角色設計仍從人物與魅力開始，外觀交給 `appearance-design`，外觀定案後才進入服裝，最後由角色設計做整體檢查。
4. **素衣頭像確認（可選）**：外觀定案後問一次，要先產一張穿素面衣服的頭像確認，還是直接繼續。使用者同意才產圖；不同意就繼續，不再追問。
5. **不變的部分**：刻意普通的角色、已存角色的局部小改（例如把頭髮改短），仍走原本的簡短做法。

```mermaid
flowchart TD
    A[使用者的需求] --> B{想要什麼}
    B -- 只要長相、素體、頭像或不要故事 --> D[appearance-design]
    B -- 完整角色 --> C[character-design 先定人物與魅力] --> D
    B -- 刻意普通角色或局部小改 --> Z[維持原本的簡短做法]
    D --> E[提出外觀方案並定案]
    E --> F{要先看素衣頭像嗎}
    F -- 不要 --> K{從哪裡開始的}
    F -- 要，且有產圖工具 --> G[產一張素衣頭像]
    F -- 要，但沒有工具或失敗 --> H[說明原因並給可複製的描述] --> K
    G --> I{這個人對嗎}
    I -- 對 --> K
    I -- 外觀要改 --> E
    I -- 設定對，只是圖畫錯 --> G
    K -- 單獨使用 --> L[詢問是否存成角色檔]
    K -- 完整角色 --> M[costume-design 設計服裝] --> N[character-design 整體檢查並詢問存檔]
```

預計涉及檔案（依目前儲存庫狀態估算）：
- 新增：`plugin/skills/appearance-design/SKILL.md`、`tests/test_appearance_design.py`，以及 `docs/loom/2026-12-31-extract-appearance-design-skill/` 下的規格、計畫、審查與驗收紀錄。
- 搬移：`plugin/skills/character-design/references/face-and-hair.md` 與 `body.md` 移到 `plugin/skills/appearance-design/references/`，舊位置不留副本。
- 修改：`plugin/skills/character-design/SKILL.md` 與其 `references/`（階段檔、`fields.md`、`colour.md` 等有引用處）、`plugin/skills/costume-design/SKILL.md`、`plugin/skills/color-design/SKILL.md`、`plugin/.claude-plugin/plugin.json`、`README.md`、`tests/test_character_design.py` 及其他受影響的技能測試。
- 刪除：除上述搬移外，無。

## Acceptance

1. 使用者可以不提供故事，直接用 `appearance-design` 完成一個人物的外觀設計；過程中不詢問人物核心，也不編造背景故事。
2. `appearance-design` 涵蓋臉與五官、髮型、髮瞳膚色、妝容、身體印記、體格與頭身比例、平常的神情，以及所有固定配件（不限頭部）；它不設計服裝，只搭某一套衣服的配件歸 `costume-design`。
3. 單獨完成的外觀經使用者同意後存成 `characters/<名稱>.md`，故事與服裝可留空；之後 `character-design` 能讀取這個檔案並補上故事或服裝，而不改動已定的外觀。
4. 完整角色設計時，`character-design` 以技能名稱呼叫 `appearance-design`，外觀定案後才進入服裝設計，並保留最後的整體檢查。
5. 外觀定案後會詢問一次是否先產素衣頭像；沒有同意就不產圖並繼續流程；沒有產圖工具或產圖失敗時會說明原因，並提供可複製的描述。
6. 臉、髮與體型的設計方法只保留在 `appearance-design` 一處，`character-design` 內沒有重複副本。
7. 刻意普通的角色與已存角色的局部小改仍走原本的簡短做法；既有角色檔不需要轉換就能繼續使用。
8. 使用者說「先設計長相」「先做素體」「先不要故事」「素体を作りたい」這類話時，會選用 `appearance-design`；要設計公仔、服裝或含故事的完整角色時不會選用它。

## Constraints

- 遵守已確認的產品原則（`PRINCIPLES.md`）：標籤正確、來源清楚、可離線查詢、查詢快速。
- user-decided — 技能名稱為 `appearance-design`；「素體」只作為說明與觸發用語。
- user-decided — 每套衣服都會戴的配件全部歸 `appearance-design`，不限頭部。
- user-decided — 單獨設計的外觀存成一般角色檔 `characters/<名稱>.md`，不另設外觀檔。
- 技能之間以名稱呼叫，不讀取對方的內部檔案。

## Value case

- 受益者：kouko（想先看長相再決定故事與服裝時）。
- 時機：服裝與配色已拆出並合併，配色技能也已預留給這個技能的呼叫方式；角色設計是最後一塊還混在一起的部分。
- 現有替代：在角色設計裡加一個「略過故事」的模式。它的改動較小，但外觀無法單獨使用，角色設計也會更長。
- 被排擠的工作：更新 plugin 後實測 `color-design`、補充剪裁與紋樣詞彙，都排在這次之後。
- 結論：GO — 使用者已在 2026-12-30 確認三支分工，並表示需要純視覺起手的入口。

## Out of scope

- 角色典型（Stock characters）交乘起手的流程。
- 依個性與背景挑選妝容。
- 詞彙庫資料的擴充。
- 公仔或模型商品的設計。
- 既有角色檔的自動轉換，以及產圖工具本身的改動。

## Open questions

- none
