---
title: "Skill-splitting architecture: character-design, appearance-design, and costume-design"
type: loom-research
status: concluded
created: 2026-12-30
updated: 2026-12-30
tags:
  - loom/research
---

# Skill-splitting architecture: character-design, appearance-design, and costume-design

## Question and scope

Evaluate how to split `plugin/skills/character-design/` (currently 1,914 lines across 16 files; `SKILL.md` 416 lines) and compare our proposed 3-skill split—**`character-design` (orchestrator + narrative layer)**, **story-free visual character base (`appearance-design` / `portrait-design`)**, and **`costume-design` (outfits + single garments)**—against AAA game, film, and anime production pipeline know-how and handoff failure modes.

Scope is design research only: no skill files edited, no intent created, no implementation authorized.

## Method and rationale

1. Repository size audit (`wc -l`) and plugin encapsulation constraint review (matching `tests/test_motif_expansion.py`: no cross-reading internal files across skills).
2. Read-only web research into AAA game/film/anime character pipelines:
   - Role handoff among Narrative Designer, Art Director, Character Artist, and Costume Designer.
   - Visual hierarchy (face vs. costume focal point, detail density, silhouette, color script).
   - Common failure modes in Japanese game/anime division of labor (`キャラ原案` vs. `衣装デザイン`).
   - Modular character pipeline boundary specifications (Base Body / Head Portrait / Costume Swap).

## Findings

### Reassessment of earlier 2-skill default (updated conclusion)

Earlier in this record, Option 1 (2 skills) was recommended over a 3-skill split under the assumption that the second skill would only manage "the face" and that story/core-first was the sole primary entry point. The user clarified two conditions that change this conclusion:
1. Both **story-free visual-first creation** and **story/core-first creation** are primary workflows.
2. The second leaf skill is a **complete story-free visual character base** (head/face/hair/expressions + baseline body proportions + optional plain-clothes head-portrait checkpoint), not a narrow face-only module.

Under these conditions, the **3-skill split maps directly to a well-established industry architecture**:

| Skill (provisional) | Industry pipeline role | Owns | Standalone use case |
|---|---|---|---|
| `character-design` | Narrative Designer + Art Director (orchestrator) | Character core, optional background, visual north star (shape language, density budget, tone/realism), master file `characters/<name>.md`, cross-part integration & 6 checks | Full character with story/personality; editing saved characters |
| `appearance-design` (story-free visual base) | Base Body & Head/Portrait Module | Face, hair, hair/eye/skin colour, body marks, baseline body proportions, neutral expression, **optional plain-clothes head-portrait checkpoint** (no story/core required) | Pure visual-first character creation; NPC/avatar portrait without backstory |
| `costume-design` | Costume Designer / Digital Tailor | 4-layer outfit stacking, 3 cultural construction archetypes × 3 visual zone callouts, 10 outfit methods, colour shares, wear marks, **optional full-body render** | Standalone uniform/outfit set, single garment (e.g. bespoke haori), or outfit for an existing character |

### Four industry handoff guardrails (preventing classic division-of-labor failures)

Industry pipelines highlight four recurring failure modes when splitting character identity from costume design—and the exact handoff constraints that prevent them:

1. **Visual hierarchy & density budget** (prevents "each module over-decorates" and costume overpowering the face)
   - *Handoff*: `character-design` passes an explicit **focal priority** (usually face anchor) and an **outfit density budget** (`簡潔` / `適中` / `繁複`). `costume-design` concentrates contrast/detail in its focal zone while leaving supporting layers quieter.
2. **World, tone & realism alignment brief** (prevents mismatched styles across modules)
   - *Handoff*: `character-design` passes **era/culture**, **realism/stylization level**, **leading line**, **baseline body proportions**, and **hair/eye/skin palette** as hard constraints before `costume-design` starts.
3. **Neck, collar & shoulder boundary contract** (prevents visual occlusion/clipping between head module and costume module, analogous to modular 3D seam specs)
   - *Handoff*: `appearance-design` exports **hair length & shoulder drape**, **fixed headwear/earwear**, and **must-stay-visible marks or features**. `costume-design` respects those boundaries when placing collars, hats, hoods, or crossbody straps.
4. **Bidirectional integration check (Squint / Readability Test)** (replaces silent one-way handoff)
   - *Handoff*: After both leaf modules finish, `character-design` checks the combined result (small silhouette readability, face still leads over costume contrast, no unintended strap/collar occlusion). Conflicts loop back to the responsible module rather than silently mutating user-fixed choices.

### Tradeoff to manage

- Loading all 3 skills during a full-character session adds orchestration overhead compared to 1 or 2 skills, and skill-routing prompts must clearly distinguish "design a person visually (`appearance-design`)" vs. "design a character with story (`character-design`)" vs. "design clothes/garment (`costume-design`)".
- Existing saved characters stay compatible by keeping character-specific outfits embedded in `characters/<name>.md`, while reusable uniforms and standalone garments may save to `costumes/<name>.md` and be linked.

## Evidence

- Local size audit (`wc -l plugin/skills/*/SKILL.md` and `plugin/skills/character-design/references/*.md`, `templates/*.md`): total `character-design` = 1,914 lines (`SKILL.md`: 416; `fields.md`: 248; `outfit-styling.md`: 223; `concept.md`: 131; `face-and-hair.md`: 112; `colour.md`: 104; `costume.md`: 97; `expression-and-pose.md`: 92; `body.md`: 70; `artist-sheet.md`: 52; stage files: 28/35/35/36; templates: 83/152).
- Cross-cultural & 3D/game garment construction record: [2026-12-30-garment-construction-and-industry-breakdown.md](2026-12-30-garment-construction-and-industry-breakdown.md).
- Existing plugin encapsulation convention: `tests/test_motif_expansion.py` verifies callers invoke sibling skills by name without cross-reading internal files.
- Industry pipeline handoff & visual hierarchy references: mimicgaming.com, cgspectrum.com, visualartspassage.com, clip-studio.com, brinkel/brinkhelsinki.com.
- Japanese game/anime division-of-labor failure modes (`キャラ原案` / `衣装デザイン`): aiming-inc.com, posemaniacs.com.
- Modular character boundary specs (Base Body / Head / Costume Swap): babylonjs.com, stellarassetstudio.com.

## Decision impact

- **Updated recommendation**: Adopt the **3-skill split (`character-design` orchestrator + `appearance-design` story-free visual base + `costume-design`)** as the target blueprint, explicitly incorporating the **4 industry handoff guardrails** above into the cross-skill contract.
- **Earlier Option 1 default superseded**: Option 1 no longer serves the user's requirement to run story-free visual-first character creation cleanly alongside story-first creation without coupling both inside one 400+-line skill.
- **Open sequencing choice for implementation**: Build all 3 skills in one change, OR execute a **phased rollout** (Phase 1: extract `costume-design` + handoff contract; Phase 2: extract `appearance-design` + optional head-portrait checkpoint).

## Limitations and open questions

- Web search summaries were inspected rather than proprietary studio internal bibles.
- Final skill names (`appearance-design` vs. `portrait-design` / `character-base`), exact standalone file schema for `costumes/<name>.md`, and integration of the newly merged `Stock characters` domain (PR #39) remain open for the next `capture-intent` step.
