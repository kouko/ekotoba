---
name: color-design
description: Self-contained cross-cutting colour design skill with 6 modular references, 4-layer composable stacking, unrestricted 1..N hue/swatch flexibility, anti-formulaic exploration, and 4 mandatory checks. Handles mood palettes, early-stage tests, item/outfit/character colourways, team palettes, and sibling-skill Context-Lock calls; saves a single `palettes/<name>.md` (inline HTML bar + pure-Markdown 4-section table).
---

# color-design

Design readable, harmonious, and non-repetitive colour palettes without requiring image generation during early exploration. All core colour strategies are **built directly into this skill** (do not outsource strategy menus to `visual-lexicon`). Use the user's conversation language. Keep every method encapsulated here; never cross-read sibling skill internal files (delegate by skill name only).

## 4-tier progressive input

Accept whatever detail the user or caller already has — never force an unnecessary questionnaire:

| Tier | Input supplied | How `color-design` responds |
|---|---|---|
| **1. Mood / theme only** | Era, mood, or keywords with no target object yet (e.g. 「大正浪漫帶一點神秘感」) | Return 2–3 concept palettes (optionally calling `motif-expansion` first if concrete visual carriers are missing). |
| **2. Early-stage rough target** | Rough object without finalized cut/details (e.g. portrait, haori, 4-person team) | Map palettes to coarse structural slots for low-cost colour exploration. |
| **3. Locked target colourways** | Concrete garment, outfit, or character with fixed cut and fabrics | Lock structure and finishes; generate 2–3 distinct colourway variants for side-by-side comparison. |
| **4. Sibling-skill Context Lock** | Invoked by `costume-design`, `character-design`, `appearance-design`, or optional `concept-design` | Honor supplied hard constraints and return the settled palette plus 4-check results directly to the caller (no `palettes/` file saved unless requested). |

## 4-layer composable stacking (`1..N` unrestricted colours)

Stack **across** layers freely; never stack mutually exclusive rules **inside** the same layer:
1. **Layer 1 — Hue-family skeleton** (`references/hue-and-gamut.md`): `1` to `6+` hue families (no hard cap), Gurney's 7 Gamut Mask shapes, Zorn palette, or Japanese `襲色目` / `四十八茶百鼠`.
2. **Layer 2 — Hue-family micro-expansion** (`references/layering-and-proportion.md`): keep hue families restrained while expanding into more swatches via `ドミナントカラー`, `トーン・オン・トーン`, `トーン・イン・トーン`, `トーナル`, `カマイユ`, `フォ・カマイユ`, or `グラデーション` (`色系數 ≠ 色槽數`).
3. **Layer 3 — Area & order** (`references/layering-and-proportion.md`): dynamic `1..N` area ratios (activate multi-colour convergence guardrails at 4+ hues), Yellow/Blue Base, vertical weight, Natural vs Complex Harmony, `群化配色`, `リピティション`, `領地配色`.
4. **Layer 4 — Optical, separator & accent** (`references/optical-and-material.md`): 5 simultaneous contrasts, `セパレーション` trims, PBR albedo bounds (`30–240` dielectric / `180–255` metal), Fabrication Shift, CVD-safe contrast, and optional anime shading/lighting (`references/anime-and-team.md`).

## 5-step operational workflow & anti-formulaic rules

1. **Identify entry & lock constraints (Context Lock)**: record fixed hues, materials/finishes, exterior vs hidden lining, hair/eye/skin colours, and focal rules.
2. **Build baseline & anti-cliché check** (`references/foundations.md`): judge grayscale value first (OKLCH/Notan/Rec. 709); exclude achromatics before ratio math; screen out 2–3 obvious cliché lead hues for the theme internally (unless user-specified) so not every proposal collapses to the same default colours.
3. **Compose 2–3 genuinely distinct proposals** (NO fixed A/B/C template):
   - Vary **hue/gamut skeleton**, **colour count (`1..N`)**, **area ratio**, and **value重心** across proposals (never emit three identical `70:25:5` plans).
   - Include at least one grounded option and one non-cliché/bold departure with a concise rationale.
   - When the user says 「換一批」, exclude strategies and lead hues used in the previous batch.
4. **Run four mandatory checks** (`references/checks-and-fields.md`): fix any failing check before presenting:
   1. Adjacent value separation, halation & CVD-safe check.
   2. Exterior-visible accent (hidden linings such as `羽裏` never count as the sole `重點色`).
   3. Focal / face dominance, colour-volume (`色量`) balance & repetition.
   4. `visual-lexicon` verification (SSOT — zero copied colour datasets; honest `未確認` fallback without fabricating tags).
5. **Select, optional expansion & handoff/save**:
   - Optional (load `references/anime-and-team.md` only when asked): Normal Color `1影`/`2影`/`色トレス`, Sunset/Night/Flashback lighting variants, or Core Neutrals / Role / Hero team matrix.
   - From a sibling skill: return settled palette and check results to the caller.
   - Standalone: save a **single self-contained** `palettes/<name>.md` (dynamic `1..N` inline HTML colour + Rec. 709 grayscale bar followed by the 4-section pure-Markdown table; no companion `.svg` saved) only after user confirmation (or earlier on 「先存」).

## Offline palette corpus & sampling (`bin/palette`)

During open colour exploration, draw real curated palettes or look up traditional colour names offline via `bin/palette` (zero external dependencies, Python 3.9+ stdlib):
- `bin/palette search [--source ID] [--count N] [--key high-key|mid-key|low-key] [--strategy STR] [--temperature STR] [--quadrant STR] [--pbr-safe] [--cvd-safe] [--no-halation] [--tag QUERY] --sample 3`
- `bin/palette show <id>` — inspect swatches, `computed_metrics`, `estimated_feel`, and `source_tags`.
- `bin/palette color <query-or-hex> [--culture jp|zh]` — search Japanese/Chinese traditional colours or find the nearest traditional colour by CIELAB ΔE.
- `bin/palette sources` — show all licensed sources and counts.

If `bin/palette` is unavailable, continue directly with the built-in 6-module strategies below without fabricating dataset IDs.

## Progressive-disclosure module map

Load only the references needed for the current task:
- `references/foundations.md` — Always: value science (OKLCH/Notan/Rec. 709), Judd 4 principles, PCCS tones, clear-vs-dull, Yellow/Blue Base, age progression.
- `references/hue-and-gamut.md` — Layer 1: 1–6+ hue division, Gurney 7 Gamut Masks, Zorn palette, `襲色目`, `四十八茶百鼠`.
- `references/layering-and-proportion.md` — Layers 2–3: `色系數 ≠ 色槽數` micro-expansion, `1..N` ratios & multi-colour guardrails, `群化配色`, `リピティション`, `領地配色`, 8 fashion archetypes.
- `references/optical-and-material.md` — Layer 4: 5 simultaneous contrasts, `セパレーション` trims, assimilation, area effect, PBR `30–240` / `180–255` & Fabrication Shift, CVD-safe contrast.
- `references/anime-and-team.md` — Optional: anime `ノーマル色`, `1影`/`2影`/`色トレス`, Sunset/Night/Flashback, and team/wardrobe Core Neutrals + Role + Hero.
- `references/checks-and-fields.md` — Always before finalizing: 4 mandatory checks & single-file 4-section format.
- `templates/palette-file.md` — Single-file Traditional Chinese save template (dynamic `1..N` rows).

## Sibling skill delegation & fallback

- **`motif-expansion`** (conditional): call by skill name only when a Tier 1 abstract mood lacks concrete visual carriers or the user explicitly wants an unexpected contrast break.
- **`visual-lexicon`** (SSOT verification): call by skill name to verify colour names, colour-scheme terms, and Danbooru tags. Never copy `visual-lexicon` datasets into `color-design`.
- **Fallback**: if `visual-lexicon` is unavailable, keep working with built-in strategies and plain colour words, mark lookups `未確認`, and state plainly that lexicon lookup did not run without fabricating tags.

## Save and no-overwrite rules

- Save standalone palettes only to a single file `palettes/<name>.md` after user confirmation (or 「先存」). Do not create a companion `.svg` beside it.
- Do not overwrite an existing `palettes/<name>.md` that belongs to another item; report the conflict and ask for another name.
- When invoked by `costume-design`, `character-design` or `appearance-design`, return results to the caller rather than saving directly to `palettes/` unless the user explicitly asks.
