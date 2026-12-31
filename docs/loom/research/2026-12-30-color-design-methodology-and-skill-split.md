---
title: Color-design methodology and cross-cutting skill split
type: loom-research
status: concluded
created: 2026-12-30
updated: 2026-12-30
tags: [loom/research]
---

# Color-design methodology and cross-cutting skill split

## Question

Should colour design be extracted into a standalone cross-cutting skill (`color-design`) shared by `costume-design`, `character-design`, and future `appearance-design` (plus optional `concept-design`), should colour vocabulary be copied out of `visual-lexicon`, and which industry and reference-book colour-design rules should govern its workflow?

## Context & gap observed

During dogfooding of the newly merged `costume-design` skill (PR #46, `124862a`) on a standalone Taisho-era female reporter's haori:
- Per-part construction and fabric callouts eliminated random colour-blocking completely, but the garment still looked overly plain when viewed from the front.
- Root cause: `costume-design` has no colour methodology file of its own (it cannot cross-read `character-design/references/colour.md`), and `costume-design/references/outfit-styling.md:167` still contains a dangling reference (`Exact places and shares follow in colour.md.`).
- Consequently, two adjacent low-value, low-saturation colours (dark pine green and grey-brown) were paired on the exterior, while the only high-contrast pattern (off-white & charcoal houndstooth) was hidden inside the lining (`羽裏`).
- Once `appearance-design` (story-free visual base) is extracted in Phase 2, three skills (`character-design`, `appearance-design`, `costume-design`) will all need colour-scheme generation, area-share rules, and value/accent checks.

## Findings from 5 reference books + anime industry practice

### 1. 『マンガキャラ＆世界観が引き立つ！ 配色アイデア帳』 (pp. 14–24, 57)
- **Unity vs. variation dual axis (pp. 18–19):** Close hues → separate tones; close tones → separate hues. When both are far apart, enforce area hierarchy. Avoid the ambiguous mid-hue-gap × similar-tone zone.
- **Clear vs. dull discipline (`清濁あわせもたず`, p. 15):** Pair clear tints/shades (`b`, `lt+`, `p+`, `dp`, `dk`) together and dull/greyish tones (`sf`, `d`, `ltg`, `g`) together; when mixing, lock a `7:3` dominance ratio.
- **Vertical value placement (p. 20):** Top-light / bottom-dark feels stable, natural, and formal; top-dark / bottom-light creates dynamic tension and motion.
- **Natural vs. Complex Harmony (p. 21):** Yellow-side brighter / blue-violet-side darker reads natural and approachable; inverting that rule yields fresh, avant-garde character palettes.
- **Base colour temperature (Yellow Base / Blue Base, pp. 22–23):** Aligning hues to a shared warm or cool base unifies multi-colour palettes and cues season/era mood.

### 2. 松岡伸治『イラスト、漫画のための配色教室』 (pp. 28–33, 52–53, 76–77, 82–83)
- **70:25:5 area ratio & accent geometry (pp. 52–53):** Centered accents read static; off-center accents add motion; split accents must be clustered rather than evenly scattered.
- **Team / multi-character eye-flow (p. 53):** On a shared low-chroma base across a group, placing the same accent hue at varying heights guides the viewer's eye smoothly across characters.
- **Age tone progression (pp. 32–33):** Keeping the same hue while lowering value and saturation naturally ages a character (high-value/pale for children → lower value/chroma and fewer hues for adults/elderly).
- **Valeur hierarchy & colour volume (`色量`, pp. 76–77, 82–83):** Deep/dark tones carry the largest visual weight (larger than vivid alone); insert balanced white space if volume feels crowded or gaudy.

### 3. ダテナオト『イラスト〈光と色彩〉解体新書』 (pp. 2, 18–25, 36–47, 48–54, 56–60)
- **Exclude achromatics from 70:25:5 (p. 24):** Remove white/black/grey first, then apply 70:25:5 to the remaining chromatic hues.
- **Hue count vs. contrast inverse rule (p. 2):** Many hues → lower contrast/saturation, higher value; few hues → stronger contrast, higher saturation, lower value.
- **Avoid pure `#000` / `#FFF` & extreme-saturation bases (pp. 38–39):** Use tinted near-black/near-white and leave headroom for shadow layers (`final darkness = base + shadow`, p. 37).
- **Halation / clash fixes (pp. 40–42):** High-saturation similar-value complements vibrate; fix with an achromatic buffer or a hue-shifted lookalike.
- **Skin vs. outfit separation & dark lining (pp. 44, 60):** Separate skin value from adjacent collar/clothing value; darker garment linings help separate body lines from the outer layer.

### 4. 『色の事典 色彩の基礎・配色・使い方』 (pp. 58–59, 75, 77, 84, 90–93, 104–113)
- **Separation colour (`セパレーション配色`, pp. 92–93):** Insert high-value-contrast achromatic, low-chroma, or metallic piping/belts/collars to either calm clashing complements or sharpen blurry similar-tone edges.
- **Pattern-scale assimilation vs. contrast (`同化`, p. 110):** Fine pinstripes/small checks visually blend toward the inserted colour at distance; wide stripes amplify contrast.
- **Area effect (`面積効果`, p. 113):** Large garment areas look brighter and more saturated than small swatches — dial back brightness/saturation when scaling an accent swatch up to a 70% base coat.
- **Simultaneous value contrast & coloured-shadow effect (`色陰現象`, pp. 104–106, 113):** Account for neckline/skin perception shifts and neutral linings picking up complementary casts beside saturated outer fabrics.

### 5. James Gurney『色彩與光線』 (Ch. 4–7, PDF pp. 86–88, 120–139, 144–163)
- **7 canonical Gamut Mask shapes (PDF pp. 152–157):** Balanced/Asymmetric Triad, Narrow Triad, Atmospheric Triad, Mood & Accent, Complementary Diamond, Off-Axis Near-Complementary, and Analogous.
- **Subjective Neutral & limited-palette formula (PDF pp. 123, 147):** Pair one full-chroma hue with two muted hues; mix greys from complements so neutrals harmonize automatically.
- **Local colour vs. painted colour & Color Scripts (PDF pp. 86–87, 162–163):** Local colour applies only under neutral light; shift gamut mask position/width across scenes or story beats.

### 6. Japanese anime `色彩設計` & `色指定` practice
- **Normal Color (`ノーマル色`) baseline:** Cap core character colours at **5–10 colours**, avoiding raw 100% primaries so shadows and VFX retain headroom.
- **Shadow hue-shifting (`1影` / `2影`):** Shift shadow hue and keep/nudge saturation instead of merely pulling brightness toward black (e.g. cool blue-violet ambient tint outdoors; warm red-orange on skin; indigo on cool cloth).
- **Lighting-variant derivation:** Clone the baseline for Sunset (warmer amber, slightly lower value), Night (cooler blue-violet, lower value/chroma without pitch black), and Flashback (desaturated, higher value).
- **Color tracing (`色トレス`) & background alignment:** Match interior line art to local dark tones and align darkest shadow depth with background dark values.

### 7. Industry color-specification document standards
Japanese anime `色指定表` / `カラー設定`, Game/Animation `Color Bible`, and Fashion `Colorway Tech Pack` converge on **four core sections**:
1. **Metadata & baseline:** asset/character/theme name, type, baseline lighting condition (anime `ノーマル色` standard daylight), palette strategy, and area-share ratio.
2. **Palette & zone mapping matrix:** colour slot ID (`主色` / `副色` / `重點色` / `分隔色` / `內襯`), mapped part/zone, HEX code, Rec. 709 luminance `L%`, material finish (matte/sheen/metallic), and optional anime shading tier (`1影` / `2影` / `高光` / `色トレス`).
3. **Variants & lighting/team matrix (optional):** side-by-side Colorways (A/B/C), anime time-of-day conversions (Sunset/Night/Flashback), or team shared-vs-unique hues.
4. **Checks & special notes:** material/optical remarks, forbidden clashes, and the four mandatory check outcomes.

### 8. Markdown visual-swatch rendering compatibility evaluation
| Rendering method | GitHub (GFM) | Obsidian | VS Code Preview | Plain text / Terminal |
|---|---|---|---|---|
| Inline HTML (`style="..."`) | Stripped by sanitizer | Renders | Renders | Cluttered HTML noise |
| Raw inline `<svg>...</svg>` in `.md` | Stripped by sanitizer | Reading view | Preview only | Cluttered XML diff |
| Pure `.md` + external `palettes/<name>.svg` (`![...](./<name>.svg)`) | Renders cleanly (plus `` `#HEX` `` colour dot) | Renders cleanly | Renders cleanly | Clean `.md` + ~6 KB static `.svg` |

**Decision (`user-decided` — single-file portability):** Save **only a single file** `palettes/<name>.md` (no companion `.svg` saved beside it) containing a compact (~6-line) inline HTML proportional colour bar + Rec. 709 grayscale luminance bar (renders natively in Obsidian & VS Code) followed by the pure-Markdown 4-section table with `` `#HEX` `` (renders natively with colour dots on GitHub and stays readable in plain text/terminal). Standalone `.svg` preview cards remain optional ad-hoc previews only when explicitly requested in chat.

### 9. Second-pass deep research (advanced book chapters, colour science, PBR, & accessibility)
- **Perceptual colour science & classical frameworks:** OKLCH / Munsell / Rec. 709 vs HSV lightness traps; Japanese Notan (`濃淡`) 2-value study & value grouping; Judd's 4 harmony principles (Order, Familiarity, Similarity, Clarity) & Moon–Spencer aesthetic measure; Zorn 4-pigment limited palette (ivory black substituting for blue); Japanese traditional systems (`襲色目` layered front/lining hues, `四十八茶百鼠` micro-shifts in low-chroma browns/greys).
- **『色の事典』 advanced chapters (pp. 76, 78–81, 86–89, 172–177):** Exact distinctions across `トーンオントーン`, `トーンイントーン`, `トーナル`, `カマイユ`, `フォ・カマイユ`; `リピティション` unit repetition; 2–6 hue divisions (`ビコロール`, `トリコロール`, `ダイアード`, Split-Complementary, `トライアド`, `テトラード`, `ペンタード`, `ヘクサード`); silhouette/proportion correction via colour; 8 fashion image archetypes (Romantic, Mannish, Elegant, Active, Sophisticated, Country, Modern, Ethnic).
- **松岡伸治 advanced chapters (pp. 24–25, 48–51, 72–75, 78–80):** 5 simultaneous contrast phenomena (including hair/costume hue shift on skin); `セパレーション` separator rules (white clarifies, black anchors, gray softens); `群化配色` (harmony within groups, tension between groups); `リピート配色` (preventing isolated colours); `領地配色` (open negative space elevating understated focal subjects).
- **3D PBR, fashion architecture, & CVD-safe readability:** Non-metal dielectric safe albedo range `30–240 sRGB` (`#1E1E1E`–`#F0F0F0`), pure metal reflectance `180–255 sRGB` (oxidized `180–200`); fashion Fabrication Shift across matte vs sheen fabrics; Colorway Architecture (`Core Neutrals` + `Role/Seasonal` + `Hero/Pop`); CVD-safe readability (never rely on red–green hue alone; pair with value/pattern/icon).

## Architectural decisions

1. **Extract `color-design` as a self-contained, 6-module cross-cutting tool skill** (same tier as `motif-expansion` and `visual-lexicon`), organizing built-in strategies into 6 focused `references/*.md` files loaded on demand (`foundations.md`, `hue-and-gamut.md`, `layering-and-proportion.md`, `optical-and-material.md`, `anime-and-team.md`, `checks-and-fields.md`). Core strategies live inside `color-design`, NOT outsourced to `visual-lexicon`.
2. **4-layer composable stacking with anti-formulaic diversity & unrestricted `1..N` colour count:** Stack across layers (Layer 1 Hue/Gamut Skeleton → Layer 2 Hue-Family Micro-Expansion → Layer 3 Area & Order → Layer 4 Optical/Separator/Accent) without stacking mutually exclusive rules inside one layer. Distinguish **hue families** from **swatch count** (`1..N` open-ended, multi-colour convergence guardrails at 4+ hues). Prevent repetitive outputs via internal anti-cliché screening, varying strategy/count/ratio across proposals, and forbidding repeats on 「換一批」.
3. **Conditional `motif-expansion` & SSOT `visual-lexicon` delegation:** Call `motif-expansion` by skill name only for Tier 1 abstract moods lacking visual carriers or explicit contrast breaks. Call `visual-lexicon` strictly for colour-name, scheme-term, and Danbooru-tag verification (zero copied dataset files; honest `未確認` fallback).
4. **Four mandatory checks:** (1) adjacent value separation, halation & CVD-safe check, (2) exterior-visible accent (hidden linings never count as the sole `重點色`), (3) focal/face dominance & colour-volume balance, (4) `visual-lexicon` verification with honest `未確認` fallback and zero fabricated tags.

## Limitations & unknowns

- Two additional PDFs in the reference folder were not read: `美少女イラストの配色がわかる本` (156 MB, exceeds single-file 100 MB limit) and `色の教科書` (pure scanned PDF with no embedded text layer and unavailable OCR in the read-only sandbox).
- Book rules and anime production conventions are craft guidelines rather than controlled empirical studies; visual inspection remains necessary when generating images.
