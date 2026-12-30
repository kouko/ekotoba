# Layer 4: Optical Contrast, Separators, PBR Bounds & Accessibility

Physical, optical, and accessibility safeguards applied after choosing hues and proportions.

## 1. Five simultaneous contrast phenomena (`松岡伸治` pp. 24–25)

1. **Value Contrast（`明度対比`）**: neighbours shift perceived lightness; larger areas dominate smaller ones.
2. **Hue Contrast（`色相対比`）**: neighbours push perceived hue away — **hair and collar colours shift perceived skin tone** (compensate when choosing face-adjacent garments).
3. **Saturation Contrast（`彩度対比`）**: low-saturation grounds boost perceived vividness of small focal/ornamental accents (like a jewel on dark navy).
4. **Complementary Contrast & Halation（`補色対比` / `ハレーション`）**: high-saturation similar-value complements vibrate; fix with value offset, unequal area, lowered saturation, or a separation trim.
5. **Border Contrast（`縁辺対比`）**: contrast intensifies along direct boundaries.

## 2. Separation colour (`セパレーション配色`)

From `松岡伸治` pp. 48–49 & `色の事典` pp. 92–93:
- Use along boundaries to either **calm clashing high-chroma complements** or **sharpen blurry similar-tone edges**.
- Choose a high-value-contrast **auxiliary** colour (never a competing bright accent):
  - **White / off-white**: clarifies both sides cleanly and softens complementary glare.
  - **Black / near-black**: tightens and anchors both sides.
  - **Gray**: dampens contrast gently.
  - **Metallic** (gold/silver/brass piping, belts, clasps): crisp luxury boundary without adding a chromatic hue.

## 3. Optical scaling & material perception (`色の事典` pp. 110–113)

- **Pattern-scale assimilation（`同化`）**: fine pinstripes and small checks visually blend toward the inserted colour at distance; wide stripes amplify contrast.
- **Area effect（`面積効果`）**: large surfaces look lighter and more saturated than small swatches — dial back brightness/saturation when scaling a small accent up to a 70% coat.
- **Coloured-shadow phenomenon（`色陰現象`）**: neutral grey beside saturated fabric picks up the complementary tint.

## 4. PBR physical albedo bounds & Fabrication Shift

- **Dielectrics (non-metals: cloth, leather, skin, hair)**: keep base colours inside **`30–240 sRGB`** (approx. `#1E1E1E`–`#F0F0F0`). Avoid pure `#000000` (kills shadow readability and GI bounce) and pure `#FFFFFF` (reserves zero highlight headroom) (`ダテナオト` pp. 38–39; PBR industry guidelines).
- **Pure metals (steel, silver, gold, brass)**: reflectance sits in **`180–255 sRGB`** (oxidized/rough metals `180–200 sRGB`). Dirt, rust, and paint are dielectrics (`metallic = 0.0`).
- **Fabrication Shift**: the same pigment reads differently on matte wool vs sheen satin vs leather; nudge lightness/chroma when carrying one colour across contrasting fabric finishes.

## 5. Colourblind / CVD-safe readability

- Never rely on **red–green hue alone** to distinguish critical adjacent elements, team roles, or interactive cues.
- Ensure separation in **value (`L%`)**, **blue–yellow axis**, or **shape/pattern/trim** so the design still reads clearly under Protanopia/Deuteranopia and in grayscale.
