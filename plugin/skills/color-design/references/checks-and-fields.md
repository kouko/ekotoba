# Mandatory Checks & Single-File Palette Format

Definitions for the four mandatory checks and the single-file 4-section `palettes/<name>.md` specification. `[own suggestion]`

## Four mandatory checks

Run before presenting final palettes (fix failures first):

| # | Check | Pass condition | Fix if failing |
|---|---|---|---|
| 1 | **Adjacent value separation, halation & CVD-safe** | Neighbouring parts separate clearly in Rec. 709 grayscale (`L%`); no vibrating high-chroma similar-value complement clash; critical distinctions do not rely on red–green hue alone. | Shift lightness (`L%`), adjust saturation, or insert a high-value-contrast achromatic/metallic separation trim (`セパレーション`). |
| 2 | **Exterior-visible accent** | At least one `重點色` spot is visible on the exterior front at rest. Hidden linings (e.g. a haori's `羽裏`) are hidden details, never the sole `重點色`. | Move a contrasting trim, collar band, button, clasp, or cuff fold outward. |
| 3 | **Focal / face dominance & colour volume** | Highest contrast serves the focal point (or face/eyes for characters); colour volume (`色量`) is balanced rather than crowded or overly dark; key hues repeat in 2–3 spots when needed so no colour feels isolated. | Simplify competing accents, add resting neutral space, or echo a key hue in a small secondary spot. |
| 4 | **`visual-lexicon` verification (SSOT)** | Colour names and scheme terms are verified via `visual-lexicon` without copying dataset files. | If unavailable, mark `未確認` and state lookup did not run; never fabricate Danbooru tags. |

## Single-file inline swatch bar (dynamic `1..N` swatches)

Every saved `palettes/<name>.md` stays a **single self-contained file** (no companion `.svg` beside it):
- Use a compact inline HTML `<div>` showing **all `1..N` swatches** (widths sum to `100%`) plus the matching Rec. 709 grayscale luminance bar directly beneath.
- Obsidian and VS Code render the visual bar directly; GitHub strips inline `style` attributes but natively renders colour dots beside backticked `` `#HEX` `` codes in the pure-Markdown table immediately underneath.

## Four-section file fields

1. **基本資訊（Metadata & baseline）**: `名稱`, `類型` (`純概念` / `單品` / `整套服裝` / `角色` / `小隊`), `基準光條件` (`標準日光／ノーマル色`), `色系數與色槽數`, `疊加策略（4 層）`, `面積比例`.
2. **色票與部位對應表（Palette & zone mapping — dynamic `1..N` rows）**: `色槽`, `部位`, `HEX`, `明度 L%`, `材質光澤`, `誰決定的` (`你決定的` / `AI 補的` / `還沒決定`), `詞彙庫的詞：標籤（結果）`. Optional sub-table for anime `1影` / `2影` / `高光` / `色トレス`.
3. **變體與情境（Colorways / lighting / team, optional）**: distinct strategies, lighting conversions (`夕景` / `夜景` / `回憶`), or team Core Neutrals / Role / Hero assignments.
4. **檢查與特記事項（Checks & notes）**: outcomes of all four mandatory checks plus optical/PBR/material notes.
