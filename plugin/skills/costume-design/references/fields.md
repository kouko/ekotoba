# Costume and Garment Fields

Definitions for standalone outfit/uniform files and single-garment files saved under `costumes/<name>.md`. These mirror `character-design`'s provenance and lookup marks so outputs drop cleanly into a character file or stand alone. `[own suggestion]`

## Shared columns

Every table row uses these two tracking columns: `[own suggestion]`

| 欄 | What it is for |
|---|---|
| 誰決定的 | Records who set the value: `你決定的`, `AI 補的`, or `還沒決定`. |
| 詞彙庫的詞：標籤（結果） | Records verified `visual-lexicon` lookup output as `詞：標籤（已確認 / 只是相近 / 找不到 / 未確認）`, or `—` when not looked up. |

## Standalone metadata and silhouette

Fields at the top of `costumes/<name>.md`. The silhouette rows are settled before garment selection, in every method; prose wins over the enum on conflict. `[own suggestion]`

| 項目 | What it is for |
|---|---|
| 名稱 | Short name of the outfit, uniform, or single garment. |
| 類型 | `整套服裝` / `通用制服` / `單品`. |
| 年代與世界 | Historical era, modern setting, or fictional world context. |
| 密度 | `簡潔` / `適中` / `繁複`, with its item ceiling (see `costume.md`). |
| 剪影形狀 | `silhouette_shape`: `A` / `H` / `X` / `Y` / `O` by shoulder, waist and hem widths; X/Y note whether costume landmarks or the base body make them. |
| 左右平衡 | `balance`: `symmetric` / `asymmetric`, sides from the character's own view. |
| 體積分布 | `volume_distribution`: `top` / `bottom` / `balanced` / `ends`. |
| 剪影地標 | Landmark prose: position, relative ratio against the base body's shoulder width, front/back depth, edge texture, length and exposure lines; which of head/shoulders/waist/back/feet enter the silhouette and which deliberately do not. |
| 整體線 | The overall shape line of base body plus this outfit (curved/straight/pointed or a mix), its relation to the identity line (echo/contrast/override with reason), and the identity feature kept readable. |
| 設計重點 | Which item or structural part leads visually and why. |
| 構造註記（選填） | Construction prose only when non-default or deliberately hybrid (flat-cut, draped, moulded shell); leave out for ordinary tailored construction. |

## Layer matrix rows (full outfit / uniform)

Used when `類型` is `整套服裝` or `通用制服`, one row per item in the layer → part → item matrix of `costume.md`. Interface cells left empty by design get a row of their own with `none` and its reason, so a deliberate absence never reads as a blank. `[own suggestion]`

| 欄 | What it is for |
|---|---|
| 層級 | `L0` base, `L1` mid, `L2` shell, or `L3` over, assigned by the item's purpose in this outfit. |
| 部位 | Primary part: `head / neck / torso / arms / hands / waist / legs / feet / back`, plus `spans` for secondary parts a cross-part item covers. |
| 單品 | Category entry name; shape variants are entries of their own. A modifier-composed fallback marks the missing entry to add. `none` with its reason for a deliberately empty interface cell or layer. |
| 材質 | Material name plus surface response (stiffness, matte/sheen, translucency, wear); the lead item instead carries its three-zone check. Colour itself comes from `color-design`. |
| 穿法與磨損 | Open/closed/rolled state and visible traces of use. |
| 交接標註（選填） | Production annotations where needed: `separate_part`, `physics`, `underneath`, `toggle` (see `costume.md`). |

## Per-part material callouts (lead item & contrasting parts)

The lead item's three-zone check, and any garment with parts differing from its `Base/Field`. A zone with nothing to say writes `none`. `[own suggestion]`

| 欄 | What it is for |
|---|---|
| 部位 | Structural part name (e.g. `衿`, `羽裏`, `領片`, `袖口`, `Border`, `Pallu`), or `Base/Field` for the primary cloth. |
| 異質異色材質與紋樣（含尺度） | Material, pattern, and scale (`尺度`) for this part only; colour is filled by `color-design`. Where the part holds the silhouette, the support method. |
| 邊緣固定與動態 | Bindings, piping, buttons, clasps, ties, or drape behavior on this part. |

## Carried props, colour summary and checks

One line per prop; colour rows record the palette `color-design` settled, never a hue choice made here. `[own suggestion]`

| 項目 | What it is for |
|---|---|
| 攜帶道具 | Per prop: name, `significance` (`signature` / `everyday`), `relation` (`worn` / `mounted` / `hand-held`). Worn/mounted props may also stand in the matrix; hand-held props stay here and in the landmark prose. |
| 配色組合 | Short summary of the palette strategy returned by `color-design`. |
| 主色 | Dominant colour and where it sits. |
| 副色 | Supporting colour and where it sits. |
| 重點色 | Accent colour and its small placement. |
| 介面相容檢查 | Confirms socks × shoes, underlayer × neckline/hem, glove liner × cuff, hat liner × hairstyle agree, or records the L0 change made. |
| 掃欄檢查 | Confirms every interface cell (legs/feet L0, hands L1/L2, head L1/L2) holds an item or a reasoned `none`. |
| 背帶與配件壓線檢查 | Confirms L3 straps/accessories do not unintentionally cut across focal patterns or fastenings. |
