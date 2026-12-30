# Extract Standalone Costume and Garment Design Skill — spec
intent: 2026-12-30-extract-costume-design-skill@5fde918
confirmed-behavior: 2026-12-30 @70774e4
pre-build-review: not-required — extracts an existing skill domain into a new markdown skill and updates sibling delegation and tests with no security/privacy impact, no irreversible data migration, and bounded requirements

## Requirements

REQ-1 — Standalone costume and single-garment design skill
  WHEN a user requests designing a standalone outfit, a reusable uniform, or a single garment without going through character-design, the costume-design skill shall guide the design independently and allow saving the finished specification to `costumes/<name>.md` after user confirmation → Acceptance #1

REQ-2 — Four-layer stacking and cross-cultural per-part construction grammar
  WHEN costume-design designs an outfit or single garment, the skill shall organize full outfits across four stacking layers (base/skin, core garments, outerwear/rigid structure, dynamic accessories/straps) and describe each garment using its applicable construction archetype (tailored 3D cut-and-sew, flat-cut geometric/bindings, or draped/unstitched loom-engineered zones) with per-part material, colour, and pattern callouts (including pattern scale) only where parts differ from the base cloth, without hardcoding per-garment schemas, and shall check for strap/accessory conflicts against focal motifs → Acceptance #2

REQ-3 — Encapsulated delegation and four handoff guardrails from character-design
  WHEN character-design designs a new character's outfit, adds another outfit, or redesigns a whole outfit for an existing character, character-design shall invoke costume-design by skill name without cross-reading costume-design internal files, pass the four handoff guardrails (visual hierarchy and density budget, world/realism/body/palette alignment, neck/collar/shoulder boundary constraints), and run a final bidirectional integration check on the returned outfit → Acceptance #3

REQ-4 — Backward-compatible embedded outfits and optional external costume links
  WHEN a character-specific outfit is saved, character-design shall keep writing it inside `characters/<name>.md` without altering existing character file compatibility; WHERE a character wears a reusable uniform or standalone garment saved in `costumes/<name>.md`, the character file shall support linking to that file and recording only character-specific wear and styling overrides → Acceptance #4

REQ-5 — Preserved simplified/local exemptions and sibling skill contracts
  WHILE a request is for a deliberately plain character or a single-item/single-colour local edit to a saved character, character-design shall remain on its existing simplified or local path without forcing full costume-design delegation, and existing visual-lexicon, motif-expansion, and concept-design contracts shall remain intact → Acceptance #5

## Design decision

- user-decided — Execute the 3-skill target blueprint in two phases: Phase 1 extracts `costume-design` with the four industry handoff guardrails; Phase 2 (`appearance-design` + optional plain-clothes head-portrait checkpoint) is deferred to a follow-up change.
- user-decided — Build garment construction around 4-layer outfit stacking and 3 cross-cultural construction archetypes (tailored, flat-cut, draped) × 3 universal visual zones (Base/Field, Contrasting Material/Pattern Callouts, Trims/Fastenings/Motion) rather than hardcoding per-garment schemas.
- user-decided — Keep character-specific outfits embedded in `characters/<name>.md` for single-file simplicity and backward compatibility, while supporting standalone `costumes/<name>.md` files linked from character files for shared uniforms and single garments.
- agent-decided — Move `outfit-styling.md` and `costume.md` from `plugin/skills/character-design/references/` into `plugin/skills/costume-design/references/` (upgrading `costume.md` with the 4-layer stacking, 3 cultural archetypes, per-part material callouts, and strap-conflict check, and retaining all original book/web citations) so there is a single source of truth with no duplicated copies.
- agent-decided — Create `plugin/skills/costume-design/templates/costume-file.md` (covering both full-outfit and single-garment sections) and `plugin/skills/costume-design/references/fields.md` (aligned with `character-design`'s `誰決定的` and `詞彙庫的詞：標籤（結果）` conventions so outputs drop cleanly into `characters/<name>.md` or save cleanly to `costumes/<name>.md`).
- agent-decided — Keep `colour.md` in `character-design` for hair/eye/skin and character-level colours, while `costume-design` owns outfit colour shares, placement, and accent check (referencing `visual-lexicon` and `motif-expansion` by skill name, never cross-reading sibling internals).
- agent-decided — Update `plugin/.claude-plugin/plugin.json` and `README.md` to register `costume-design`, and add `tests/test_costume_design.py` plus update `tests/test_character_design.py` and `tests/test_motif_expansion.py` to enforce encapsulation (`../costume-design/` absent from `character-design`, `../character-design/` and `../motif-expansion/` absent from `costume-design`) and source citations.

## Alternatives considered

- Keep all costume and single-garment rules inside `character-design`: rejected because `character-design` is already 1,914 lines (`SKILL.md` 416 lines) and cannot support standalone uniform/single-garment workflows without dragging in full character creation.
- Extract both `costume-design` and `appearance-design` in a single change: rejected per user choice (phased rollout) to validate cross-skill handoff on one boundary first and keep review scope bounded.
- Force every character's default outfit into a separate `costumes/<name>.md` file: rejected because it breaks existing `characters/*.md` single-file readability and compatibility for solo-creator AI image workflows.

## Current state evidence

- Forward: `plugin/skills/character-design/SKILL.md` ("Methods", "Final assembly and checks", "Change a saved character") and `references/stage-03-development.md` / `stage-04-refinement.md` directly read local `references/outfit-styling.md` and `references/costume.md`.
- Reverse: `plugin/.claude-plugin/plugin.json` and `README.md` list four skills (`visual-lexicon`, `motif-expansion`, `character-design`, `concept-design`); `tests/test_character_design.py` verifies every file under `character-design/references/` is named in `SKILL.md` and sourced.
- Error: `plugin/skills/character-design/SKILL.md` ("Look words up", "Show and save") defines fallback when `motif-expansion` or `visual-lexicon` is unavailable and no-overwrite rules; `costume-design` will mirror these rules for `costumes/<name>.md`.
- Data: `characters/<name>.md` (from `plugin/skills/character-design/templates/character-file.md` and `references/fields.md`); `costumes/<name>.md` will be introduced as a new optional user-saved artifact.
- Boundary: `docs/loom/intent/2026-12-30-extract-costume-design-skill.md` (Out of scope) excludes Phase 2 (`appearance-design` + head-portrait checkpoint), `visual-lexicon` dataset expansion, `Stock characters` integration, and existing character file migration.

## UI flows

| Case | What the user does | What they see |
|---|---|---|
| Standalone full outfit / uniform (Success) | Asks to design a uniform or full outfit without naming a character (e.g. "design a Taishō female press field uniform") | Receives integrated outfit proposals organized by 4 stacking layers and construction details, refines per-part fabrics/colours/patterns and proportions, sees text-check results and vocabulary lookup results, and is asked whether to save to `costumes/<name>.md` |
| Standalone single garment (Success) | Asks to design one specific garment (e.g. "design a Taishō Constructivist long haori") | Skips unnecessary full-outfit layers and focuses on that single garment's cultural construction archetype, base cloth, contrasting structural parts (e.g. collar band, lining, cuffs) with their own fabric/pattern/scale, trims/fastenings, and wear; asked whether to save to `costumes/<name>.md` |
| Character-linked outfit / new outfit / redesign | Designs a new character, adds an outfit to a saved character, or asks to redesign an outfit | Sees a seamless staged conversation where character core, body, face/hair, and neck/collar boundaries stay respected, outfit density does not overpower the face, and the finished outfit is written inside `characters/<name>.md` after approval |
| Character wearing a reusable `costumes/` file | Tells character design that a character wears an already-saved uniform or garment file | The character file records a link to that saved costume file plus only this character's own wear marks or styling differences, without copying the whole costume table |
| Plain character or single-item local edit | Asks for a background extra or asks to change only one garment's colour in a saved character | Takes the fast simplified or single-row local edit path without triggering a full costume design cycle |
| Blank or vague costume request (Empty) | Asks to design an outfit or garment with no clear idea yet | Receives about three integrated starting directions with concrete differences and tradeoffs to pick, mix, or reject before detailing |
| Unavailable vocabulary or file conflict (Error) | Vocabulary lookup is unavailable, or target `costumes/<name>.md` already belongs to another item | Still completes the design with lookup results marked unconfirmed and a plain notice (no fabricated tags), or refuses to overwrite the existing file and asks for another name |
| In progress | Waits while proposals or final vocabulary checks run | Background sampling/lookup runs silently without dumping raw lists into the chat; only clean proposals or final tables appear |

Paths:
- Standalone outfit or single garment → pick/adjust/reject proposals → refine materials/colours → vocabulary check & text checks → show in chat → save to `costumes/<name>.md` only on user confirmation (or earlier on 「先存」).
- Character design → settle person/form → delegate outfit with boundaries → return outfit to character design → bidirectional integration check → show complete character → save inside `characters/<name>.md` only on user confirmation.
- Rejecting or adjusting a proposal at any step stays at that decision until confirmed; saying 「先這樣」 stops further lookup and shows current partial settings with unresolved items marked.
