# Acceptance test evidence — `2026-12-28-concept-design-skill`

- Commit tested: `fbbd7ee0d1c1ea63ee3c5ab6409b07ddae072f87`
- Clean clone path: `/private/tmp/ekotoba-accept-final`
- `git rev-parse HEAD` in clean clone: `fbbd7ee0d1c1ea63ee3c5ab6409b07ddae072f87`
- `git status --short` in clean clone: clean (empty)
- `package-tests`: PASSED (`/Users/kouko/GitHub/ekotoba/.git/loom/suite-runs/2acf48eced5d802603c517356ed5b4643a1957bd.json`)

## Prior verified evidence incorporated
1. `/private/tmp/ekotoba-takeover-acceptance/acceptance-test-report.md` (at `c0a8deb50e5596642d96455193b5a7a03d2394af`):
   - Verified A1, A2, A3, A4, A5, A11, A17, S1, S4, S11.
2. `/private/tmp/ekotoba-purpose-retest/report.md` and `/private/tmp/ekotoba-purpose-retest/evidence.md` (at `66a77464d628666a6ca3e52feaaebe1f02dfa612`):
   - Verified A14 normal available-tool lookup (generic candidate queries for apron, name tag, table, chair, wall lamp; 16 tags checked with `check`; no fabricated `找不到`) and S2 progress-before-lookup.

## Dismissed important finding
- Finding: `unsearched arbitrary view-order/light-falloff prose lacks two queries`
- Reason: Dismissed per user clarification that the lexicon's purpose is turning vague descriptions (or no extra description) into concrete words, not requiring every authored spatial/light-falloff sentence to receive two dictionary searches. Historical false-absence claims in earlier commits remain preserved in their original reports.

## Clean-copy checks at `fbbd7ee0d1c1ea63ee3c5ab6409b07ddae072f87`

### 1. Skill & template files present
- `plugin/skills/concept-design/SKILL.md` (257 lines)
- `plugin/skills/concept-design/templates/picture-setting.md` (105 lines)
- `plugin/skills/concept-design/references/`: `association.md`, `composition.md`, `fields.md`, `light-and-colour.md`, `story-and-feeling.md`

### 2. Regression check (Acceptance #18)
- `git diff f2c8393..HEAD --stat`: no modifications to `plugin/skills/character-design/` or `plugin/skills/visual-lexicon/bin/` / `ekotoba/`.
- Ran `python3 plugin/skills/visual-lexicon/bin/ekotoba search 椅 --json | head -n 15` in `/private/tmp/ekotoba-accept-final`: exit 0, returned schema v3 JSON with `total: 121` and valid candidate entries (`ek-000395`, `ek-000615`, etc.).

### 3. Contract verification for remaining Acceptance lines
- **A6 (Switching story)**: `SKILL.md` "After the setting is shown" → "Another story" specifies re-running from step 2, keeping user-decided points, keeping story numbers fixed, and listing the previous story among the four alternatives.
- **A7 (One part only)**: `SKILL.md` "One part, another or more unusual" + `association.md` "Widen one thing on request" specify lettering options A/B/C, marking `常見`/`少見`, and leaving unaffected rows word for word after selection.
- **A8 (Common choices stay)**: `SKILL.md`, `story-and-feeling.md`, and `association.md` state that avoiding blandness binds only AI additions; user-chosen common ideas stay as `你決定的`.
- **A9 (Given or unwanted story)**: `story-and-feeling.md` "Which way to a story" covers both given story (no alternatives) and unwanted story (omit `故事` section, finish remaining sections).
- **A10 (Saved characters)**: `SKILL.md` "A character with a name" and `light-and-colour.md` require read-only access to `characters/`, keeping looks/personality/colours unchanged except explicit per-picture overrides, and providing a one-picture-only fallback if not found.
- **A12 (Physical agreement)**: `light-and-colour.md` "Do the parts agree?" defines 11 consistency checks plus `刻意不合理的地方` with required purpose.
- **A13 (Slow way)**: `SKILL.md` "The slow way" defines one question per message across 11 ordered topics with explicit handling for `不知道`, `你決定`, and `先這樣`.
- **A14 (Lookup unavailable fallback)**: `SKILL.md` "Look words up" specifies completing the setting, marking lookup rows `未確認`, emitting no tags, and explaining why when `visual-lexicon` cannot be used.
- **A15 (No style or prompt)**: `SKILL.md` "What stays out" leaves drawing style and prompts out and explains they are decided when writing the prompt.
- **A16 (Save & reload/edit)**: `SKILL.md` "Save" and "Change a saved picture" specify showing first, saving to `scenes/<title>.md` only on request, never overwriting colliding titles, providing full copyable text on write failure, and updating only asked/affected rows on reload.
- **A19 (One step away from ordinary)**: `story-and-feeling.md` "Distance from reality" separates `罕見但可能`, `誇張`, and `現實中不可能`, keeps impossible elements out of everyday main settings (at least one in the four alternatives), and respects realism requests.
- **A20 (A world with other rules)**: `SKILL.md` "One world", `story-and-feeling.md` "Distance from reality", and `templates/picture-setting.md` `和現實不同的地方` take unreal premises literally, judge contradictions against that world, and support "More or less real" options.

### 4. Product code & worktree cleanliness
- No product code was modified or committed by this acceptance tester.
- Only the two requested documentation files (`acceptance-test-report.md` and `evidence/acceptance-test-evidence.md`) were written.
