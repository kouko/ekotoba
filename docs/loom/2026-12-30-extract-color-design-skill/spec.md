# Spec: 2026-12-30-extract-color-design-skill
intent: 2026-12-30-extract-color-design-skill@2ce488a
pre-build-review: not-required — additive cross-cutting skill and skill-level delegation without irreversible data, security/privacy, or external API changes

## Requirements

REQ-1 — Standalone color-design skill with 4-tier progressive input, 5-step workflow, and safe saving
  WHEN a user asks directly with (1) an abstract mood/theme only (no target object yet), (2) an early-stage rough target (e.g. portrait, haori, or 4-person team without finalized tailoring), (3) a locked item/outfit/character for colorways, or (4) a sibling skill invokes color-design, the color-design skill shall execute its 5-step workflow (Step 1 Entry & Context Lock → Step 2 Baseline & Value Skeleton → Step 3 2–3 distinct colourways or team matrix → Step 4 4 mandatory checks → Step 5 Selection, optional anime shadow/lighting expansion, and handoff or save), and WHEN saving standalone palettes, shall write a pure-Markdown 4-section `palettes/<name>.md` (and optional offline `palettes/<name>.svg` swatch card with proportional colour bar + Rec. 709 grayscale luminance bar + legend below the bar) only after user confirmation without overwriting another item's existing `.md` or `.svg` file → Acceptance #1

REQ-2 — Book- and anime-grounded colour methodology and four mandatory checks
  WHEN generating or finalizing any palette or colourway, the color-design skill shall apply: (a) value-hierarchy ordering (grayscale separation between adjacent parts, top-light/bottom-dark vs top-dark/bottom-light, skin-vs-outfit separation), (b) PCCS tone unification + single-tone break, clear-vs-dull (`清濁`) discipline, Yellow/Blue Base alignment, and age-tone progression, (c) unity-vs-variation dual axis, Natural vs Complex Harmony, Gamut Masking (7 canonical shapes, 1 full-chroma + 2 muted limited-palette formula), and area-share templates (`70:25:5` / `60:30:10` with achromatics excluded before counting, `80:20` / `70:30`, `90:10`, `50:50`, near-`100` monochrome), (d) optical/practical safeguards (avoid pure `#000`/`#FFF` and raw 100% primary bases, area effect scaling, pattern-scale assimilation vs contrast, separation colour `セパレーション` trims, accent placement geometry, anime Normal Color 5–10 core cap, optional hue-shifted `1影`/`2影` and Sunset/Night/Flashback lighting-variant notes); and shall execute four mandatory checks: (1) adjacent-part value separation & halation check, (2) exterior-visible accent (hidden linings never count as the sole `重點色`), (3) focal / face dominance & colour-volume balance, and (4) `visual-lexicon` verification (SSOT, zero copied colour datasets) with an honest `未確認` fallback and zero fabricated Danbooru tags → Acceptance #2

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
- Provide a standalone Traditional Chinese 4-section save template at `plugin/skills/color-design/templates/palette-file.md` targeting `palettes/<name>.md` (pure Markdown, aligned with anime `色指定表` / `Color Bible` / fashion `Colorway Tech Pack`, including `誰決定的` and `詞彙庫的詞：標籤（結果）` tracking columns) plus an optional zero-dependency Python stdlib script generating `palettes/<name>.svg` (proportional colour strip + Rec. 709 grayscale luminance strip + legend beneath the bars to avoid clipping) instead of inline HTML or raw inline `<svg>`, so outputs render cleanly on GitHub, Obsidian, VS Code, and terminals with zero AI image-generation cost. (`agent-decided`)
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
- You see: `color-design` runs the 5-step workflow without forcing an unnecessary questionnaire, presents 2–3 distinct colourway variants in pure Markdown (HEX, `L%`, strategy, clear-vs-dull balance, area shares excluding achromatics, optional shadow/lighting variant notes, and all 4 checks), and optionally generates a lightweight offline SVG swatch card (`palettes/<name>.svg`) showing proportional colour bars and Rec. 709 grayscale luminance bars side by side.
- Empty/edge case: If you give no fixed colour, `color-design` derives tones from era, mood, and material finish; if `visual-lexicon` is unavailable, it marks colour lookups `未確認` and states that lookup did not run without fabricating tags.
- Save confirmation: Only after you pick a palette and confirm saving (or say 「先存」), it writes `palettes/<name>.md` (and optional `palettes/<name>.svg`); if either file already exists for another item, it reports the conflict and asks for another name instead of overwriting.

### 2. Standalone team / faction palette
- You ask: "Design a non-colliding palette for a 4-person newspaper team."
- You see: `color-design` assigns a shared unifying base/tone or team accent (staggered at varying heights for visual rhythm) plus distinct lead hues/values for each member, and offers to save to `palettes/<name>.md` on confirmation.

### 3. Invoked from `costume-design` or `character-design`
- When `costume-design` or `character-design` calls `color-design` by skill name with Context-Lock constraints, `color-design` returns the proposed colourways and completed 4-check results directly to the calling skill (without saving a separate `palettes/` file unless you explicitly ask for one).
- If a colour plan puts the only high-contrast accent inside a hidden lining (such as a haori's `羽裏`) or places two clashing high-chroma complements side by side, `color-design` flags the failure and proposes an exterior adjustment or a high-value-contrast separation trim (`セパレーション`).

### 4. Preserved exemptions
- Plain characters and local edits that change only a single garment colour stay in `character-design`'s existing simplified/local path without invoking the full multi-colourway `color-design` workflow.
