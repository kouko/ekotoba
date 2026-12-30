# Spec: 2026-12-30-extract-color-design-skill
intent: 2026-12-30-extract-color-design-skill@2ce488a
pre-build-review: not-required — additive cross-cutting skill and skill-level delegation without irreversible data, security/privacy, or external API changes

## Requirements

REQ-1 — Standalone color-design skill with three entry modes and safe saving
  WHEN a user asks directly for single-item/outfit/character colorways, a multi-character team palette, or a sibling skill invokes color-design, the color-design skill shall execute in the matching entry mode (generating 2–3 distinct colourway variants for locked forms, non-colliding team palettes with a shared unifying tone/accent, or returning a settled palette to the caller), and WHEN saving standalone palettes, shall write to `palettes/<name>.md` only after user confirmation without overwriting another item's existing file → Acceptance #1

REQ-2 — Colour methodology and four mandatory checks
  WHEN generating or finalizing any palette or colourway, the color-design skill shall apply value-hierarchy ordering (grayscale separation between adjacent parts), PCCS tone unification with a single-tone break on the 5–10% accent, gamut masking with six hue schemes (analogous, complementary, split-complementary, triad, soft triad, neutral + accent) and area-share templates (`70:25:5` / `60:30:10`, `80:20` / `70:30`, `90:10`, `50:50`, near-`100` monochrome with material/value depth), and shall run four mandatory checks: (1) adjacent-part value separation, (2) exterior-visible accent (hidden linings never count as the sole `重點色`), (3) focal / face dominance, and (4) `visual-lexicon` verification with an honest `未確認` fallback and zero fabricated Danbooru tags → Acceptance #2

REQ-3 — costume-design dangling link fix and Context-Lock delegation
  WHEN `costume-design` designs or revises garment/outfit colours, it shall delegate to `color-design` by skill name (without cross-reading `../color-design/` internal files), pass structural zones, area shares, matte/sheen material finishes, and exterior-vs-lining constraints, and `costume-design/references/outfit-styling.md` shall no longer contain the dangling reference to `colour.md` → Acceptance #3

REQ-4 — character-design delegation and exemption preservation
  WHEN `character-design` designs full-character colour schemes or colourway comparisons, it shall retain character-specific rules (special colour origin, hair/eye/skin colours, and overall face-dominance integration check) while delegating hue-scheme/colourway exploration and value/accent checks to `color-design` by skill name (without cross-reading internal files), and plain characters, single-garment/colour local edits, and existing `visual-lexicon`, `motif-expansion`, `concept-design`, and `costume-design` contracts shall continue to pass → Acceptance #4

## Design decision

- Position `color-design` as a lightweight cross-cutting tool skill (same architectural tier as `motif-expansion` and `visual-lexicon`) rather than a multi-stage orchestrator, avoiding a 4-deep skill chain once Phase 2 `appearance-design` lands. (`agent-decided`)
- Use Context-Lock handoff inputs so callers supply hard constraints (garment zones/materials/lining for `costume-design`; hair/eye/skin/identifying colours/face dominance for `character-design`), ensuring colourways stay usable on the actual object. (`agent-decided`)
- Enforce an explicit exterior-visible accent rule: high-contrast patterns placed solely inside a hidden lining (e.g. a haori's `羽裏`) are recorded as a hidden detail, never as the sole `重點色`. (`agent-decided`)
- Provide a standalone Traditional Chinese save template at `plugin/skills/color-design/templates/palette-file.md` targeting `palettes/<name>.md` with the same `誰決定的` and `詞彙庫的詞：標籤（結果）` tracking columns used by `character-design` and `costume-design`. (`agent-decided`)
- Register `"color-design"` in `plugin/.claude-plugin/plugin.json` and `README.md`, and keep Phase 2 (`appearance-design`) and mandatory `concept-design` changes out of scope. (`agent-decided`)

## Alternatives considered

- Duplicating a slim `references/colour.md` inside `costume-design` without creating `color-design`: rejected because Phase 2 `appearance-design` would force three-way duplication across `character-design`, `appearance-design`, and `costume-design`, and would not provide a standalone Colorways / team-palette workflow.
- Folding colour exploration into `motif-expansion`: rejected because `motif-expansion` handles broad object/motif/style ideation via lexicon sampling rather than value hierarchy, PCCS tones, gamut masking, and exterior-vs-lining checks.
- Making `color-design` rewrite `concept-design/references/light-and-colour.md`: rejected to keep scope focused; lighting-first scene colour remains valid and can adopt `color-design` optionally later.

## Current state evidence

- Forward: `plugin/skills/costume-design/references/outfit-styling.md:167` ends fixed-colour guidance with `Exact places and shares follow in colour.md.` — there is no `colour.md` inside `plugin/skills/costume-design/references/`.
- Reverse: `plugin/skills/character-design/references/colour.md:1-104` holds the only character/outfit colour rules, invoked from `character-design` stage references; `costume-design` cannot cross-read it due to encapsulation.
- Error: Dogfooding `costume-design` on a standalone Taisho reporter haori produced two adjacent low-value exterior colours (dark pine green + grey-brown) while hiding the sole high-contrast houndstooth pattern inside `羽裏`, leaving the garment front overly plain.
- Data: `plugin/skills/character-design/references/colour.md` and `plugin/skills/costume-design/templates/costume-file.md` both use Traditional Chinese tables with `誰決定的` and `詞彙庫的詞：標籤（結果）` columns.
- Boundary: This change stops at `color-design` creation, `costume-design` and `character-design` delegation, registration in `plugin.json`/`README.md`, and tests; `appearance-design`, `concept-design`, `visual-lexicon` dataset data, and existing user files are untouched.

## UI flows

### 1. Standalone colourways for a garment, outfit, or character
- You ask: "Give me 3 different colourways for this Taisho reporter haori, keeping the green fabric idea or trying new palettes."
- You see: `color-design` locks the cut and fabric finishes, applies value hierarchy + PCCS tone + gamut masking, and presents 2–3 distinct colourway variants (e.g. analogous/canonical, complementary or split-complementary contrast, neutral + single accent) with area shares and results for all four checks (adjacent value separation, exterior-visible accent, focal dominance, `visual-lexicon` status).
- Empty/edge case: If you give no fixed colour, `color-design` derives tones from the item's era, mood, and material finish; if `visual-lexicon` is unavailable, it marks colour lookups `未確認` and states that lookup did not run without fabricating tags.
- Save confirmation: Only after you pick a palette and confirm saving (or say 「先存」), it writes `palettes/<name>.md`; if `palettes/<name>.md` already exists for another item, it reports the conflict and asks for another name instead of overwriting.

### 2. Standalone team / faction palette
- You ask: "Design a non-colliding palette for a 4-person newspaper team."
- You see: `color-design` assigns one shared unifying tone or team accent plus distinct lead hues/values for each member so they look unified as a group without blending together, and offers to save to `palettes/<name>.md` on confirmation.

### 3. Invoked from `costume-design` or `character-design`
- When `costume-design` or `character-design` calls `color-design` by skill name with Context-Lock constraints, `color-design` returns the proposed colourways and completed 4-check results directly to the calling skill (without saving a separate `palettes/` file unless you explicitly ask for one).
- If a colour plan puts the only high-contrast accent inside a hidden lining (such as a haori's `羽裏`), `color-design` flags it as failing the exterior-visible accent check and proposes an exterior adjustment (such as shifting a contrast trim, collar band, or clasp outward).

### 4. Preserved exemptions
- Plain characters and local edits that change only a single garment colour stay in `character-design`'s existing simplified/local path without invoking the full multi-colourway `color-design` workflow.
