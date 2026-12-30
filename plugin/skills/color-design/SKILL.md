---
name: color-design
description: Designs standalone mood palettes, early-stage colour tests, item/outfit/character colourways, multi-character team palettes, or sibling-skill Context-Lock palettes using value hierarchy, PCCS tone discipline, gamut masking, and four mandatory checks. Saves a single self-contained `palettes/<name>.md` (compact inline HTML proportional colour + grayscale bar and pure-Markdown 4-section table) or returns settled palettes to the caller.
---

# color-design

Design readable, harmonious, and characterful colour palettes without requiring image generation during early exploration. Use the user's conversation language. Keep every method encapsulated here; never cross-read sibling skill internal files (delegate by skill name only).

## 4-tier progressive input

Accept whatever detail the user or caller already has — never force an unnecessary questionnaire:

| Tier | Input supplied | How `color-design` responds |
|---|---|---|
| **1. Mood / theme only** | Era, mood, or keywords with no target object yet (e.g. 「大正浪漫帶一點神秘感」) | Return 2–3 concept palettes with dominant/assort/accent hues, tone strategy, and suggested material/object directions. |
| **2. Early-stage rough target** | Rough object without finalized cut/details (e.g. portrait, haori, 4-person team) | Map palettes to coarse structural slots (e.g. portrait: hair/eyes/skin/collar; garment: base/trim/focal) for low-cost colour exploration. |
| **3. Locked target colourways** | Concrete garment, outfit, or character with fixed cut and fabrics | Lock structure and finishes; generate 2–3 distinct colourway variants for side-by-side comparison. |
| **4. Sibling-skill Context Lock** | Invoked by `costume-design`, `character-design`, future `appearance-design`, or optional `concept-design` | Honor supplied hard constraints and return the settled palette plus 4-check results directly to the caller (no `palettes/` file saved unless requested). |

## 5-step operational workflow

1. **Identify entry & lock constraints (Context Lock)**: record fixed hues, materials/finishes (matte/sheen/metallic), exterior vs hidden lining, hair/eye/skin colours, and focal-point rules.
2. **Build baseline & value skeleton** (`references/theory.md`): order adjacent parts by grayscale value first; pick vertical weight (top-light/bottom-dark vs top-dark/bottom-light); exclude achromatics before applying `70:25:5` (or other share template); cap core hues at 5–10 Normal Colours; avoid pure `#000`/`#FFF` and raw 100% primaries; choose Yellow Base or Blue Base and age-tone zone.
3. **Generate 2–3 distinct colourway variants** (or a **team matrix**):
   - Variant A (grounded / unified): analogous or dominant-tone strategy, clear-vs-dull consistent (`7:3` when mixed).
   - Variant B (contrast / focal pop): complementary, split-complementary, or Mood & Accent gamut mask.
   - Variant C (refined / bold break): neutral + single-tone-break accent, or Complex Harmony.
   - Team palette: shared low-chroma base or unifying tone/accent, distinct lead hues/values, and staggered accent heights for eye-flow.
   - Adjust for area effect, pattern-scale assimilation vs contrast, and accent placement geometry.
4. **Run four mandatory checks** (`references/checks-and-fields.md`): fix any failing check before presenting final output:
   1. Adjacent value separation & halation/separation-trim check (`セパレーション`).
   2. Exterior-visible accent (hidden linings such as `羽裏` never count as the sole `重點色`).
   3. Focal / face dominance & colour-volume (`色量`) balance.
   4. `visual-lexicon` verification (SSOT — zero copied colour datasets; honest `未確認` fallback without fabricating tags).
5. **Select, optional anime expansion, and handoff/save**:
   - Optional (only when requested): expand Normal Color baseline into hue-shifted `1影` / `2影` / `色トレス` and Sunset / Night / Flashback lighting variants.
   - From a sibling skill: return the settled palette and check results to the caller.
   - Standalone: save a **single self-contained** `palettes/<name>.md` (compact inline HTML proportional colour + Rec. 709 grayscale bar followed by the 4-section pure-Markdown table; no companion `.svg` saved) only after user confirmation (or earlier on 「先存」).

## Context-Lock inputs accepted from sibling skills

- From **`costume-design`**: structural zones, approximate area shares, matte/sheen/metallic fabric finishes, and exterior vs hidden lining designation.
- From **`character-design`** (and future `appearance-design`): hair/eye/skin colours, special/identifying colour and visibility rule, build/age impression, and face-dominance priority.
- From **`concept-design`** (optional): key-light colour temperature and scene mood.

## References & templates

- `references/theory.md` — Value hierarchy, PCCS tone discipline, unity-vs-variation dual axis, Natural vs Complex Harmony, Yellow/Blue Base, 7 Gamut Mask shapes, area shares, optical safeguards, and anime Normal Color / shadow hue-shifting rules (with exact book/source citations).
- `references/checks-and-fields.md` — The 4 mandatory checks and field definitions for the 4-section `palettes/<name>.md` format.
- `templates/palette-file.md` — Single-file Traditional Chinese save template (compact ~6-line inline HTML proportional colour + grayscale bar + 4-section pure-Markdown table).

## Sibling skill delegation & fallback

- **`visual-lexicon`**: call by skill name to verify colour names, colour-scheme terms (e.g. `類似色`, `互補色`, `分裂補色`, `三角配色`, `ドミナントトーン配色`), and Danbooru tags. Never copy `visual-lexicon` datasets into `color-design`.
- **Fallback**: if `visual-lexicon` is unavailable, keep working with plain colour words and mark lookups `未確認`, stating plainly that lexicon lookup did not run without fabricating tags.

## Save and no-overwrite rules

- Save standalone palettes only to a single file `palettes/<name>.md` after user confirmation (or 「先存」). Do not create a companion `.svg` beside it.
- Do not overwrite an existing `palettes/<name>.md` that belongs to another item; report the conflict and ask for another name.
- When invoked by `costume-design` or `character-design`, return results to the caller rather than saving directly to `palettes/` unless the user explicitly asks.
