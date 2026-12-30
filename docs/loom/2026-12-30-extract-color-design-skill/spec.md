# Spec: 2026-12-30-extract-color-design-skill
intent: 2026-12-30-extract-color-design-skill@2ce488a
pre-build-review: not-required — additive cross-cutting skill and skill-level delegation without irreversible data, security/privacy, or external API changes
confirmed-behavior: 2026-12-30

## Requirements

REQ-1 — Standalone color-design skill with 4-tier progressive input, 5-step workflow, and safe single-file saving
  WHEN a user asks directly with (1) an abstract mood/theme only (no target object yet), (2) an early-stage rough target (e.g. portrait, haori, or 4-person team without finalized tailoring), (3) a locked item/outfit/character for colorways, or (4) a sibling skill invokes color-design, the color-design skill shall execute its 5-step workflow (Step 1 Entry & Context Lock → Step 2 Baseline & Value Skeleton → Step 3 2–3 distinct colourways or team matrix → Step 4 4 mandatory checks → Step 5 Selection, optional anime shadow/lighting expansion, and handoff or save), and WHEN saving standalone palettes, shall write a single self-contained `palettes/<name>.md` (compact ~6-line inline HTML proportional colour bar + Rec. 709 grayscale luminance bar, followed by the 4-section pure-Markdown table with `` `#HEX` ``; no companion `.svg` file saved) only after user confirmation without overwriting another item's existing file → Acceptance #1

REQ-2 — Modular 6-reference professional colour methodology, 4-layer composable stacking, unrestricted 1..N colours, and four mandatory checks
  WHEN generating or finalizing any palette or colourway, the color-design skill shall use its built-in 6-module progressive-disclosure references (`foundations.md`, `hue-and-gamut.md`, `layering-and-proportion.md`, `optical-and-material.md`, `anime-and-team.md`, `checks-and-fields.md`) supporting 4-layer composable stacking (Hue/Gamut Skeleton → Hue-Family Micro-Expansion → Area & Order → Optical/Separator/Accent; never stacking mutually exclusive rules inside one layer), unrestricted `1..N` hue families and swatch counts (distinguishing hue families from swatch count, with multi-colour convergence guardrails at 4+ hues and optional anime 5–10 Normal Color guidance), anti-formulaic diversity (no fixed A/B/C; internal anti-cliché screening; vary strategy/count/ratio across proposals; no repeats on 「換一批」), conditional `motif-expansion` delegation for abstract moods or contrast breaks, perceptual/physical/accessibility safeguards (OKLCH/Notan/Judd 4 principles/Zorn/`襲色目`/`四十八茶百鼠`, 5 simultaneous contrasts, `セパレーション` trims, `群化配色`, `リピティション`, `領地配色`, 8 fashion archetypes, PBR `30–240` dielectric / `180–255` metal albedo + Fabrication Shift, Core Neutrals + Role + Hero/Pop, CVD-safe contrast), and four mandatory checks: (1) adjacent-part value separation, halation & CVD-safe check, (2) exterior-visible accent (hidden linings never count as the sole `重點色`), (3) focal / face dominance & colour-volume balance, and (4) `visual-lexicon` verification (SSOT, zero copied colour datasets) with an honest `未確認` fallback and zero fabricated Danbooru tags → Acceptance #2

REQ-3 — costume-design dangling link fix and Context-Lock delegation
  WHEN `costume-design` designs or revises garment/outfit colours, it shall delegate to `color-design` by skill name (without cross-reading `../color-design/` internal files), pass structural zones, area shares, matte/sheen material finishes, and exterior-vs-lining constraints, and `costume-design/references/outfit-styling.md` shall no longer contain the dangling reference to `colour.md` → Acceptance #3

REQ-4 — character-design delegation and exemption preservation
  WHEN `character-design` designs full-character colour schemes or colourway comparisons, it shall retain character-specific rules (special colour origin, hair/eye/skin colours, and overall face-dominance integration check) while delegating hue-scheme/colourway exploration and value/accent checks to `color-design` by skill name (without cross-reading internal files), and plain characters, single-garment/colour local edits, and existing `visual-lexicon`, `motif-expansion`, `concept-design`, and `costume-design` contracts shall continue to pass → Acceptance #4

## Design decision

- Position `color-design` as a lightweight cross-cutting tool skill (same architectural tier as `motif-expansion` and `visual-lexicon`) rather than a multi-stage orchestrator, avoiding a 4-deep skill chain once Phase 2 `appearance-design` lands. (`agent-decided`)
- Keep all colour names and colour-scheme vocabulary exclusively inside `visual-lexicon` (SSOT, zero duplication into `color-design`); `color-design` owns decision workflow, colourway comparison, and checks. (`user-decided` / `agent-decided`)
- Use Context-Lock handoff inputs so callers supply hard constraints (garment zones/materials/lining for `costume-design`; hair/eye/skin/identifying colours/face dominance for `character-design`), ensuring colourways stay usable on the actual object. (`agent-decided`)
- Enforce an explicit exterior-visible accent rule: high-contrast patterns placed solely inside a hidden lining (e.g. a haori's `羽裏`) are recorded as a hidden detail, never as the sole `重點色`. (`agent-decided`)
- Ground every method reference file in `plugin/skills/color-design/references/` with exact citations to the 5 inspected books (`配色アイデア帳`, `松岡伸治`, `ダテナオト`, `色の事典`, `James Gurney`) and anime `色彩設計`/`色指定` practice recorded in `docs/loom/research/2026-12-30-color-design-methodology-and-skill-split.md`. (`agent-decided`)
- Provide a single-file Traditional Chinese 4-section save template at `plugin/skills/color-design/templates/palette-file.md` targeting `palettes/<name>.md`: a compact (~6-line) inline HTML proportional colour strip + Rec. 709 grayscale luminance strip (renders natively in Obsidian and VS Code) followed by the pure-Markdown 4-section table with `` `#HEX` `` (renders colour dots on GitHub and stays readable in plain text/terminal), with no companion `.svg` file saved so moving the `.md` file never breaks links. (`user-decided`)
- Register `"color-design"` in `plugin/.claude-plugin/plugin.json` and `README.md`, and keep Phase 2 (`appearance-design`) and mandatory `concept-design` changes out of scope. (`agent-decided`)

## Alternatives considered

- Copying `visual-lexicon` colour names and colour-scheme records into `color-design`: rejected because `visual-lexicon` already maintains verified entries (`カマイユ配色`, `ドミナントトーン配色`, `分裂補色`, `三角配色`, etc.) under build tests, and copying would cause data drift.
- Duplicating a slim `references/colour.md` inside `costume-design` without creating `color-design`: rejected because Phase 2 `appearance-design` would force three-way duplication across `character-design`, `appearance-design`, and `costume-design`, and would not provide a standalone Colorways / team-palette workflow.
- Making `color-design` rewrite `concept-design/references/light-and-colour.md`: rejected to keep scope focused; lighting-first scene colour remains valid and can adopt `color-design` optionally later.

## Current state evidence

- Forward: `plugin/skills/costume-design/references/outfit-styling.md:167` ends fixed-colour guidance with `Exact places and shares follow in colour.md.` — there is no `colour.md` inside `plugin/skills/costume-design/references/`.
- Reverse: `plugin/skills/character-design/references/colour.md:1-104` holds the only character/outfit colour rules, invoked from `character-design` stage references; `costume-design` cannot cross-read it due to encapsulation.
- Error: Dogfooding `costume-design` on a standalone Taisho reporter haori produced two adjacent low-value exterior colours (dark pine green + grey-brown) while hiding the sole high-contrast houndstooth pattern inside `羽裏`, leaving the garment front overly plain.
- Data: `plugin/skills/visual-lexicon/data/` already holds verified colour-scheme entries; `character-design/references/colour.md` and `costume-design/templates/costume-file.md` both use Traditional Chinese tables with `誰決定的` and `詞彙庫的詞：標籤（結果）` columns.
- Boundary: This change stops at `color-design` creation, `costume-design` and `character-design` delegation, registration in `plugin.json`/`README.md`, and tests; `appearance-design`, `concept-design`, `visual-lexicon` dataset data, and existing user files are untouched.

## UI flows

### 1. Standalone mood-only, early-stage, or locked colourways
- You ask: "Give me 3 palette moods for 'Taisho romance with a hint of mystery'" (Tier 1, no target object), "Try 3 rough palettes for a reporter haori" (Tier 2, early stage), or "Give me 3 colourways for this finalized haori" (Tier 3, locked).
- You see: `color-design` runs the 5-step workflow without forcing an unnecessary questionnaire, and presents 2–3 distinct colourway variants with compact inline HTML proportional colour + Rec. 709 grayscale bars followed by the pure-Markdown table (HEX, `L%`, strategy, clear-vs-dull balance, area shares excluding achromatics, optional shadow/lighting variant notes, and all 4 checks).
- Empty/edge case: If you give no fixed colour, `color-design` derives tones from era, mood, and material finish; if `visual-lexicon` is unavailable, it marks colour lookups `未確認` and states that lookup did not run without fabricating tags.
- Save confirmation: Only after you pick a palette and confirm saving (or say 「先存」), it writes a single self-contained `palettes/<name>.md` (no companion `.svg`); if `palettes/<name>.md` already exists for another item, it reports the conflict and asks for another name instead of overwriting.

### 2. Standalone team / faction palette
- You ask: "Design a non-colliding palette for a 4-person newspaper team."
- You see: `color-design` assigns a shared unifying base/tone or team accent (staggered at varying heights for visual rhythm) plus distinct lead hues/values for each member, and offers to save to `palettes/<name>.md` on confirmation.

### 3. Invoked from `costume-design` or `character-design`
- When `costume-design` or `character-design` calls `color-design` by skill name with Context-Lock constraints, `color-design` returns the proposed colourways and completed 4-check results directly to the calling skill (without saving a separate `palettes/` file unless you explicitly ask for one).
- If a colour plan puts the only high-contrast accent inside a hidden lining (such as a haori's `羽裏`) or places two clashing high-chroma complements side by side, `color-design` flags the failure and proposes an exterior adjustment or a high-value-contrast separation trim (`セパレーション`).

### 4. Preserved exemptions
- Plain characters and local edits that change only a single garment colour stay in `character-design`'s existing simplified/local path without invoking the full multi-colourway `color-design` workflow.
