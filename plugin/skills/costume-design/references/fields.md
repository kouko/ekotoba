# Costume and Garment Fields

Definitions for standalone outfit/uniform files and single-garment files saved under `costumes/<name>.md`. These mirror `character-design`'s provenance and lookup marks so outputs drop cleanly into a character file or stand alone. `[own suggestion]`

## Shared columns

Every table row uses these two tracking columns: `[own suggestion]`

| 欄 | What it is for |
|---|---|
| 誰決定的 | Records who set the value: `你決定的`, `AI 補的`, or `還沒決定`. |
| 詞彙庫的詞：標籤（結果） | Records verified `visual-lexicon` lookup output as `詞：標籤（已確認 / 只是相近 / 找不到 / 未確認）`, or `—` when not looked up. |

## Standalone metadata and archetype

Fields at the top of `costumes/<name>.md`: `[own suggestion]`

| 項目 | What it is for |
|---|---|
| 名稱 | Short name of the outfit, uniform, or single garment. |
| 類型 | `整套服裝` / `通用制服` / `單品`. |
| 年代與世界 | Historical era, modern setting, or fictional world context. |
| 密度 | `簡潔` / `適中` / `繁複` (see `costume.md`). |
| 製作原型 | One of the three cultural construction archetypes: `立體剪裁` / `平面剪裁` / `無裁縫懸垂`. |
| 設計重點 | Which item or structural part leads visually and why. |

## Four-layer outfit rows (full outfit / uniform)

Used when `類型` is `整套服裝` or `通用制服`, mapping items to `Layer 0`–`Layer 3` from `costume.md`: `[own suggestion]`

| 欄 | What it is for |
|---|---|
| 層級 | `Layer 0` (base/skin), `Layer 1` (core), `Layer 2` (outer/rigid), or `Layer 3` (dynamic/straps). |
| 單品 | Garment or accessory name. |
| 製作原型 | `立體剪裁` / `平面剪裁` / `無裁縫懸垂`. |
| 底面（Base/Field） | Primary fabric, colour, weight/weave, and base pattern with scale (`尺度`). |
| 穿法與磨損 | Open/closed/rolled state and visible traces of use. |

## Per-part material callouts (single garment & contrasting parts)

Used in single-garment files and for any garment in a full outfit that has parts differing from its `Base/Field`: `[own suggestion]`

| 欄 | What it is for |
|---|---|
| 部位 | Structural part name (e.g. `衿`, `羽裏`, `領片`, `袖口`, `Border`, `Pallu`). |
| 異質異色材質與紋樣（含尺度） | Material, colour, pattern, and scale (`尺度`) for this part only. |
| 邊緣固定與動態 | Bindings, piping, buttons, clasps, ties, or drape behavior on this part. |

## Colour summary and strap check

Tracks outfit-level colour balance and Layer 3 conflict verification from `costume.md`: `[own suggestion]`

| 項目 | What it is for |
|---|---|
| 配色組合 | Short summary of the palette strategy. |
| 主色 | Dominant colour and where it sits. |
| 副色 | Supporting colour and where it sits. |
| 重點色 | Accent colour and its small placement. |
| 背帶與配件壓線檢查 | Confirms Layer 3 straps/accessories do not unintentionally cut across focal patterns or fastenings. |
