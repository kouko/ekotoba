# Mandatory Checks & Palette File Fields

Definitions for the four mandatory checks and the single-file 4-section `palettes/<name>.md` specification. `[own suggestion]`

## Four mandatory checks

Run these before finalizing any palette or colourway (fix failures before presenting):

| # | Check | Pass condition | Fix if failing |
|---|---|---|---|
| 1 | **Adjacent value separation & halation** | Neighbouring parts separate clearly in Rec. 709 grayscale (`L%`), with no vibrating high-chroma similar-value complement clash. | Shift lightness of one part, or insert a high-value-contrast achromatic/metallic separation trim (`セパレーション`). |
| 2 | **Exterior-visible accent** | At least one `重點色` spot is visible on the exterior front at rest. Hidden linings (e.g. a haori's `羽裏`) are recorded as a hidden detail, never as the sole `重點色`. | Move a contrasting trim, collar band, button, clasp, or cuff fold outward. |
| 3 | **Focal / face dominance & colour volume** | Highest contrast serves the focal point (or face/eyes for characters), and colour volume (`色量`) does not feel crowded or overly dark. | Simplify competing accents or add breathing room / lighter neutral space. |
| 4 | **`visual-lexicon` verification (SSOT)** | Colour names and colour-scheme terms are checked via `visual-lexicon` without copying dataset files. | If unavailable, mark `未確認` and state that lookup did not run; never fabricate Danbooru tags. |

## Single-file inline swatch bar

Every saved `palettes/<name>.md` stays a **single self-contained file** (no companion `.svg` beside it):
- Include a compact (~6-line) inline HTML `<div>` showing the proportional colour bar (e.g. `70% / 25% / 5%`) and the Rec. 709 grayscale luminance bar (`L = round((0.2126*R + 0.7152*G + 0.0722*B)/255*100)`).
- Obsidian and VS Code render the visual bar directly; GitHub strips inline `style` attributes but natively renders colour dots beside backticked `` `#HEX` `` codes in the pure-Markdown table immediately underneath.

## Four-section file fields

Aligned with anime `色指定表`, Game `Color Bible`, and Fashion `Colorway Tech Pack`:

1. **基本資訊（Metadata & baseline）**: `名稱`, `類型` (`純概念` / `單品` / `整套服裝` / `角色` / `小隊`), `基準光條件` (default `標準日光／ノーマル色`), `色調與色域策略`, `面積比例`.
2. **色票與部位對應表（Palette & zone mapping）**: `色槽` (`主色` / `副色` / `重點色` / `分隔色` / `內襯`), `部位`, `HEX`, `明度 L%`, `材質光澤`, `誰決定的` (`你決定的` / `AI 補的` / `還沒決定`), `詞彙庫的詞：標籤（結果）`. Optional columns or sub-table for anime `1影` / `2影` / `高光` / `色トレス`.
3. **變體與情境（Colorways / lighting / team, optional）**: comparison of Variants A/B/C, lighting conversions (`夕景` / `夜景` / `回憶`), or team member hue assignments.
4. **檢查與特記事項（Checks & notes）**: outcomes of all four mandatory checks plus optical/material notes (e.g. pattern scale assimilation, area effect adjustment).
