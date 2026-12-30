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

Should colour design be extracted into a standalone cross-cutting skill (`color-design`) shared by `costume-design`, `character-design`, and future `appearance-design` (plus optional `concept-design`), and which industry colour-design practices should govern its workflow?

## Context & gap observed

During dogfooding of the newly merged `costume-design` skill (PR #46, `124862a`) on a standalone Taisho-era female reporter's haori:
- Per-part construction and fabric callouts eliminated random colour-blocking completely, but the garment still looked overly plain when viewed from the front.
- Root cause: `costume-design` has no colour methodology file of its own (it cannot cross-read `character-design/references/colour.md`), and `costume-design/references/outfit-styling.md:167` still contains a dangling reference (`Exact places and shares follow in colour.md.`).
- Consequently, two adjacent low-value, low-saturation colours (dark pine green and grey-brown) were paired on the exterior, while the only high-contrast pattern (off-white & charcoal houndstooth) was hidden inside the lining (`羽裏`).
- Once `appearance-design` (story-free visual base) is extracted in Phase 2, three skills (`character-design`, `appearance-design`, `costume-design`) will all need colour-scheme generation, area-share rules, and value/accent checks.

## Findings from industry & art-practice sources

1. **Value hierarchy first (Squint / Monochrome test)**:
   - Concept art and competitive game-art guides (Riot Games / Overwatch character readability discussions; Japanese `カラーラフ` practice) converge on checking **value separation in grayscale** before judging hues.
   - Adjacent structural parts (e.g. body vs collar band, coat vs undershirt, hair vs collar) must separate in value so the silhouette and parts do not merge at thumbnail size.
   - Highest value contrast belongs around the focal point (face/upper torso for characters; front/chest focal band for standalone garments).
2. **PCCS tone unification + single-tone break**:
   - Japanese illustration practice uses PCCS tone groups (lightness + saturation combined: `vivid`, `pale`, `dull`, `deep`, `dark`, `grayish`) to keep 2–3 core hues harmonious.
   - A deliberate **single-tone break** on the 5–10% accent color creates clear focal pop without fragmenting the overall palette.
3. **Gamut masking (James Gurney) + hue schemes + area shares**:
   - Restricting palette choices to a geometric mask on the colour wheel prevents muddy or chaotic palettes.
   - Common area-share starting points: `70:25:5` / `60:30:10` (three roles), `80:20` / `70:30` (two colours, one leading), `90:10` (monochrome/neutral + point), `50:50` (two halves), near-`100` (all-one-colour with material/value depth).
4. **Colorways & multi-variant comparison workflow**:
   - Production concept art pipelines rarely lock the first palette. They lock silhouette, seams, and fabric finishes first, then generate **2–3 distinct colourway variants** (e.g. analogous/canonical, complementary/contrast, neutral+accent) for side-by-side comparison.
   - Separate variant needs include team/faction palettes (shared unifying tone/accent, non-colliding lead hues) and environment/mood variants.

## Architectural decision

Extract `color-design` as a **cross-cutting tool skill** (same tier as `motif-expansion` and `visual-lexicon`), rather than a heavy multi-stage orchestrator:
- **Context-Lock handoff**: callers pass hard constraints so `color-design` never produces "pretty swatches that fail on the actual object":
  - `costume-design` passes structural zones, area shares, matte/sheen materials, and exterior vs hidden lining.
  - `character-design` (and future `appearance-design`) passes hair/eye/skin colours, identifying/special colours, and face-dominance constraints.
  - Optional future `concept-design` caller passes lighting colour temperature and scene key.
- **Avoids 3-way duplication**: centralizes value hierarchy, PCCS tone, gamut masking, hue schemes, area shares, and colourway comparison in one skill before Phase 2 (`appearance-design`).
- **Four mandatory checks**: (1) adjacent value separation, (2) exterior-visible accent (hidden linings never count as the sole `重點色`), (3) focal/face dominance, (4) `visual-lexicon` verification with honest `未確認` fallback and no fabricated tags.

## Limitations & unknowns

- Web search summaries provide craft guidelines and industry conventions rather than controlled empirical studies.
- `color-design` rules do not guarantee automated image-generator adherence to exact hex values or subtle PCCS tone steps; visual inspection remains necessary when generating images.
