# Progressive character-design decisions — spec
intent: 2026-12-29-progressive-character-design@df80f49
confirmed-behavior: 2026-12-29 @834d972
pre-build-review: not-required — reversible skill-instruction change with behavior explicitly settled through dialogue; no saved-data migration, new provider, public file-schema change or cross-system architecture

## Requirements

A stage is a bounded design decision, not a complete character file. User-fixed values are explicitly supplied or specifically chosen; AI-provisional values are proposed or inferred without that choice. The default is interactive selection of integrated proposals. No count of stages or successful text check establishes visual quality.

REQ-1 — Progressive decisions
  The character-design skill shall organize applicable new-character design into intent, whole-character exploration, selected-direction development, and refinement with a distinct purpose, output and completion condition for each → Acceptance #1
REQ-2 — Deferred detail
  WHILE early decisions remain open, the skill shall keep proposals at comparable roughness and defer complete settings, tags and decorative specifications until refinement or an explicit partial-output request → Acceptance #2
REQ-3 — Proposal-first interaction and continuity
  WHEN a stage has meaningful open choices, the skill shall offer multiple integrated proposals with appeal, concrete differences and tradeoffs, wait for selection, adjustment, rejection or delegation before advancing, and preserve user-fixed choices across subsequent stages and relevant returns → Acceptance #3
REQ-4 — Integrated motif support
  WHEN motif expansion is useful, the skill shall request proposals at the current whole-character or local scope, consider intent, recognition and coherence together, treat contrast as optional, and distinguish proposals from verified vocabulary → Acceptance #4
REQ-5 — Scoped and delegated paths
  WHEN the user delegates, requests quick completion, supplies existing visual choices, deliberately wants a plain character or edits a saved character locally, the skill shall apply the appropriate autonomous, constrained, simplified or local path without silently redesigning unrelated decisions → Acceptance #5
REQ-6 — Maintainable stages and evidence
  The change shall place each stage in a separately maintainable file reached from the main entry, keep shared rules authoritative in one place, and compare old and new behavior separately from aesthetic judgment → Acceptance #6
REQ-7 — Local bounded implementation
  WHILE implementing this change, the work shall change only the scoped skill, directly related documentation and verification records, preserving existing character files, dataset, installed versions and external sources and performing no publication → Acceptance #7

## Design decision

- user-decided — The dialogue changed the original planning-only scope: after the user restated stage-level proposal selection, the assistant read back that the agent waits except on delegation; the user answered “ＯＫ 開始實作流程吧”. This is renewed implementation authorization and visible-behavior confirmation, not publication consent. Preserve the original seven Acceptance topics, updated to implemented outcomes; no Build task has yet landed, so there is no retry reset or discarded passing implementation evidence.
- user-decided — Every applicable stage defaults to integrated alternatives, then user selection/adjustment before advancing. This supersedes the old quick-by-default and field-by-field detailed flows. A local “你決定” delegates the current decision; “其他都你決定” and explicit quick completion delegate remaining decisions. A generic “好” after a menu does not identify a selection.
- agent-decided — Use four flat files `references/stage-01-intent.md` through `references/stage-04-refinement.md`, reusing the skill's existing flat references convention rather than adding a second hierarchy. Main SKILL.md owns routing, shared interaction/ownership, lookup and save rules. Stages own their decisions and completion/return conditions. Domain methods remain references, not a second workflow. No root architecture document is ratified; no repository-wide architecture is introduced.
- agent-decided — Retain the description's trigger scope unchanged. Three proposals are a default when useful, not a quota. Fully fixed stages carry choices forward without manufacturing alternatives or reopening them. Ordinary daily life is not the plain-character exemption.
- agent-decided — Stage proposals contain only current decision detail. Stage 1 combines motive, conduct and appeal; Stage 2 combines proportion, silhouette, stance and defining motif relationships; Stage 3 develops the selected direction and compares concrete strength/structure choices; Stage 4 combines remaining palette/material/detail choices before lookup, final checks and assembly. Do not add invented details just to create another Stage 4 menu.
- agent-decided — A proposal card states its appeal, actual differences and tradeoff/open issue. An optional small dimension table helps when alternatives are too similar or the user asks; no mandatory quadrant, rarity ranking, numeric strength scale or 70/20/10 quota. The agent integrates a mix, distinguishes user-selected values from its joins, and returns the affected proposal for a decision before progressing.
- agent-decided — Keep accepted core and shape across later menus; revise AI-provisional values if they conflict, naming the reason. A necessary change to a user-fixed decision is proposed, not performed. Local returns affect only relevant decisions. Two autonomous repair rounds per unresolved issue remain bounded across returns; user-requested revisions are new inputs, not silent retries.
- agent-decided — Preserve saved-file fields, ownership marks, pointer rules, lookup provenance, no-overwrite behavior, existing plain path and minor-safety rule. Partial show/save uses current format and unresolved marks, with no new persistence schema or unused alternatives in the final file. No existing character files are migrated.
- agent-decided — Use a narrow optional whole-character proposal mode in motif-expansion if the existing per-category three-lane contract cannot express the caller's need. Legacy per-category lanes remain default for concept-design and other callers. Character caller passes current stage, fixed/open choices and scope by skill name; does not read another skill's internals. Early vocabulary retrieval is allowed only if useful for the current design question, not exhaustive lookup.
- agent-decided — Shared motif principles distinguish combination, contrast and amplification. Grounded/symbolic/contrast are not mutually exclusive whole-character quality classes. Scope-specific proposals may use multiple related cues, and all respect fixed conditions. No changed term verification policy or fabricated tags.
- agent-decided — Replace random outfit method/item selection for this caller with alternatives that serve the selected character direction. Retain the ten methods and source-backed development techniques; randomness may provide optional inspiration, never choose against the selected purpose. Update dependent instructions rather than leaving both mandates active.
- agent-decided — Previously committed decisions in c03e15b (#10) favor core, form and recognition; retain those outcomes while replacing premature shape freezing. Decision 2d2b233 (#35) uses random outfit draws to avoid repetitive choices; current user-directed coherent proposals supersede mandatory draws but retain distinct outfit methods. 1b1f4fa (#27) keeps local vocabulary/provenance and encapsulation; retain legacy consumers through an additive scope.
- agent-decided — Existing phrase tests cover legacy scar/ownership/file contracts. Preserve their exercised protections. Add no tautological sentence-presence test to claim dialogue behavior. Reuse file/reference invariants, extend them only for stage reachability if necessary, and retain actual fresh-context old/new transcripts for behavior. This is not a rendering or preference test.
- agent-decided — Non-negotiables 1–2 in PRINCIPLES pin truthful terms and source labels; 3 keeps offline local queries; 4 favors stage-relevant lookup. No new external generation provider, subscription or installation is required.

## Alternatives considered

- Keep quick completion by default — contradicts the user's explicit per-stage selection preference.
- Offer individual feature menus — pushes combination work to the user and misses the confirmed package-first behavior.
- Force three choices in every stage — invents changes to fixed values or unnecessary detail to fill a quota.
- Copy motif methodology into each stage — makes later changes inconsistent and violates the requested maintainability.
- Replace motif's legacy output globally — needlessly changes concept-design and unrelated local vocabulary callers.
- Add persistent stage state to character files — changes a reusable file contract without a need; conversation decisions and existing fields suffice.

## Current state evidence

- Forward: `plugin/skills/character-design/SKILL.md`, “The quick way (default)” and “Make the settings”, completes settings and freezes the selected large shape early.
- Reverse: `plugin/skills/character-design/references/outfit-styling.md`, “Three candidates”, uses mandatory random draws; `plugin/skills/concept-design/SKILL.md`, motif-expansion caller, still needs legacy local options.
- Error: `plugin/skills/character-design/SKILL.md`, failed-check repair and “Look words up”, bounds repairs and labels unavailable capability; keep those contracts.
- Data: `plugin/skills/character-design/references/fields.md` and `templates/character-file.md` define chosen values, ownership and lookup outcomes, not stage logs or unselected menus.
- Boundary: `docs/loom/intent/2026-12-29-progressive-character-design.md`, Acceptance #7 and Out of scope, limits implementation and excludes publication, installed caches, dataset and existing characters.

## UI flows

### Character conversation

| Case | What the user does | What they see |
|---|---|---|
| Empty | Wants a character without an idea | A few different person/appeal packages and one current choice, rather than a blank field questionnaire |
| Initial proposal | Gives a character brief | Integrated options for the first meaningful open stage, comparable in detail, with appeal, differences and tradeoffs; then a wait |
| In progress | Chooses a package | A brief account of what is retained and options for the next meaningful stage, without a full premature character file |
| Adjust | Says “B, but less gloomy” | A revised B with affected choices and concrete changes; it stays at the current decision until settled |
| Mix | Requests elements from A and B | An integrated proposal preserving selected parts and identifying the agent's joins; a decision on that proposal before advancing |
| Reject | Says “all too cautious” | New whole alternatives addressing that feedback, not a request to specify each feature |
| Ambiguous | Says only “OK” to several options | A concise request to identify a choice or delegate; no silent selection |
| Fixed | Supplies an appearance or later chooses a package | Those explicit values persist; new proposals explore only open parts |
| Conflict | Requests incompatible fixed choices | A plain account of the conflict and concrete resolution options; the original fixed choices stay until changed by the user |
| Delegate current | Says “you decide this part” | An agent choice for this decision, marked agent-added, followed by the next user choice |
| Delegate remainder | Says “quickly finish it; everything else you decide” | Internal traversal, one completed character and concise relevant alternatives/check results; no stage waits |
| Scope | Asks to edit only hair in a saved file | The local change and directly affected dependencies; no new whole-character proposal cycle |
| Plain | Explicitly requests a plain background extra | A simple applicable path without forced core, three whole directions or recognition embellishment |
| Partial | Says “stop here” or “save this partial result” | Current settings with unresolved parts, no more lookup after stop; save only as authorized |
| Resume | Continues a partial design | First relevant open decision with previous choices retained; asks for missing context only if unavailable |
| Refinement | Settles remaining palette/material/detail package | Vocabulary results, checks and complete selected settings; unselected alternatives remain outside the reusable file |
| Missing capability | Motif or vocabulary capability is unavailable | Honest fallback or unconfirmed terms; no invented tags, success claim or required provider change |
| Repair exhausted | A check still fails after two autonomous repairs | The retained character, failed point and a concrete suggestion; no silent overwriting of user choices |

Selection identifies a direction and advances after the current package is settled; a change or mix stays at its affected decision until settled. A return reuses unrelated accepted decisions and rechecks only affected dependencies before proceeding. Already settled stages are summarized, not reopened to fill a menu. Existing display, overwrite, save, picture and illustrator-sheet operations retain their authorization rules; no automatic image generation or saving is added.

```mermaid
flowchart TD
  A[Character request] --> B[First meaningful open stage]
  B --> C[Integrated proposals]
  C --> D{User response}
  D -->|Select| E[Retain explicit choices]
  D -->|Adjust or mix| C
  D -->|Reject| C
  D -->|Delegate| E
  D -->|Stop| P[Partial result]
  E --> F{Open work remains}
  F -->|Yes| B
  F -->|No| G[Lookup, checks, chosen character]
  P -->|Resume| B
  G -->|Relevant revision| B
```
