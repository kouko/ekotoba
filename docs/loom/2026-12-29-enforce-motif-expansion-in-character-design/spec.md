# Enforce Motif Expansion and Lexicon Sampling in Character Design — spec
intent: 2026-12-29-enforce-motif-expansion-in-character-design@7e5e1df
confirmed-behavior: 2026-12-30 @cc430a4
pre-build-review: not-required — updates skill guidance and tests with bounded scope, no security/privacy impact, no irreversible data changes, and no public contract or architectural change

## Requirements

REQ-1 — Required motif expansion for open non-plain visual exploration
  WHEN a non-plain character design enters visual form exploration with open appearance choices, including a specific brief that already names an era and role, the character-design skill shall invoke motif-expansion by name in whole-character scope instead of skipping it → Acceptance #1

REQ-2 — Archetype-based variation and local lexicon recall/sampling in whole-character mode
  WHEN motif-expansion runs in whole-character scope for open visual exploration, the skill shall treat recognizable era/role anchors as grounded bases to vary from rather than banning typical elements outright or collapsing into a single stock cliché template, and shall run local visual-lexicon record lookup and random sampling to span grounded variations through bolder departures in coherent integrated proposals, while keeping contrast optional, avoiding disconnected part-by-part assembly, and keeping design proposals separate from verified final tags → Acceptance #2

REQ-3 — Preserved exemptions for plain, fixed-look, and local-edit paths
  WHILE a request is for a deliberately plain character, already fixes the full appearance, or makes a local edit to a saved character, the character-design skill shall stay on its simplified or local path without forcing whole-character motif expansion or sampling → Acceptance #3

REQ-4 — Graceful fallback when local lexicon is unavailable
  IF the local visual-lexicon cannot be queried or read during open visual exploration, THEN the skills shall still produce archetype-varied candidate proposals, state plainly that lexicon lookup and sampling did not run, and leave terms/tags unconfirmed without fabricating tags → Acceptance #4

REQ-5 — Unchanged legacy category workflow
  WHERE a caller invokes motif-expansion without whole-character scope, including concept-design and single-category shortlists, motif-expansion shall preserve its existing 3-lane category workflow and recall rules unchanged → Acceptance #5

## Design decision

- agent-decided — Keep `scope: whole-character` in `motif-expansion` rather than removing it and forcing the legacy 3-lane per-category workflow, because per-category 3-lane assembly risks disconnected chimera characters and mandatory contrast on realistic briefs.
- user-decided — Vary from the archetype rather than banning typical elements outright: keep recognizable era/role anchors as grounded bases while preventing the proposal set from collapsing into one stock cliché template, and span grounded variations through bolder departures.
- agent-decided — Update both `plugin/skills/character-design/SKILL.md` (plus `references/stage-02-exploration.md`, and clarify `references/stage-03-development.md` for open structural motifs) and `plugin/skills/motif-expansion/SKILL.md`, because fixing only the caller would leave the inner `whole-character` vocabulary exemption active.
- agent-decided — Require targeted local lexicon record lookup and random sampling (`--sort record` and `--sample`) for open visual exploration in `whole-character` mode, while keeping exhaustive per-row tag verification deferred until refinement/final assembly as required by `PRINCIPLES.md` (correctness, provenance, offline use, speed).
- agent-decided — Keep skill encapsulation intact: `character-design` invokes `motif-expansion` by skill name with stage, fixed/open choices, goal, and roughness, without reading `motif-expansion` internal files.
- agent-decided — Do not touch pattern/cut description specificity (deferred by user to a separate future discussion), dataset contents, image generation, or existing saved characters.

## Alternatives considered

- Ban all typical first-thought elements completely: rejected per user choice (Option 1 over Option 2) because banning classic anchors risks losing era/role readability and forcing unnatural designs.
- Remove `whole-character` mode entirely and force the default 3-lane per-category workflow: rejected because it breaks integrated whole-character exploration and encourages part-by-part chimera assembly or forced contrast.
- Tighten only `character-design` to call `motif-expansion` without changing `motif-expansion`'s `whole-character` section: rejected because `motif-expansion`'s own "retrieve vocabulary only when useful" waiver would still let agents skip lexicon sampling.
- Require exhaustive tag verification of every attribute at Stage 2: rejected because it bloats early exploration and violates the progressive deferred-detail design.

## Current state evidence

- Forward: `plugin/skills/character-design/SKILL.md` ("Look words up") triggers `motif-expansion` only "When an open or vague brief needs motif proposals" and `plugin/skills/character-design/references/stage-02-exploration.md` ("Output") says "Use the main entry's motif caller when useful".
- Reverse: `plugin/skills/motif-expansion/SKILL.md` ("Choose the requested scope" and "Integrated whole-character proposals") waives fixed recall order and states "For early rough proposals, retrieve vocabulary only when useful to that decision"; `plugin/skills/concept-design/SKILL.md` calls the default category workflow.
- Error: `plugin/skills/character-design/SKILL.md` ("Look words up") and `plugin/skills/motif-expansion/SKILL.md` ("Integrated whole-character proposals") define fallback when `motif-expansion` or `visual-lexicon` is unavailable.
- Data: `plugin/skills/visual-lexicon/data/` (queried offline via `ekotoba` `--sort record` and `--sample`); no schema or dataset change.
- Boundary: `docs/loom/intent/2026-12-29-enforce-motif-expansion-in-character-design.md` (Out of scope) excludes garment pattern/cut description rules, dataset edits, image generation, and `concept-design` workflow changes.

## UI flows

| Case | What the user does | What they see |
|---|---|---|
| Blank or open brief (Empty) | Starts a new character design with no idea yet or only a rough theme | After settling the person and appeal, when entering visual look exploration, the proposals vary from obvious stock templates using real, varied design vocabulary |
| Specific 1-sentence brief (Success) | Gives a concrete era and role (for example, a young rookie female journalist in the Taishō era) without fixing the full outfit/silhouette | Visual exploration retains recognizable era/role anchors as grounded bases instead of banning them, avoids collapsing into a single stock cliché template, and offers distinct integrated directions spanning grounded variations to bolder departures while keeping tags deferred until final assembly |
| Deliberately plain character | Asks for a background extra or explicitly plain character | Takes the simplified path directly with no creative motif embellishment or forced distinctive proposals |
| Fixed look or local edit | Supplies a complete look already, or asks to change one part of a saved character (such as hair length) | Keeps fixed choices or applies the local edit directly without restarting whole-character exploration |
| Lexicon unavailable (Error) | Runs open visual exploration when the local vocabulary source cannot be accessed | Still receives archetype-varied candidate proposals, sees a plain notice that vocabulary lookup and sampling did not run and no tags are confirmed, and can continue choosing or retry once the vocabulary source is available |
| In progress | Waits while visual exploration prepares candidate directions | Offline vocabulary sampling finishes quickly in the background and returns clean integrated proposals without dumping raw lookup lists into the chat |

Paths:
- From Stage 1 (person and appeal) to Stage 2 (rough whole forms): all settled intent and user-fixed choices carry forward; open visual choices trigger archetype-varied, vocabulary-grounded proposals.
- Reject-all or "too plain" feedback at Stage 2 or later: returns to the relevant visual decision, retains unrelated user-fixed choices, avoids repeating the rejected stock template, and generates fresh vocabulary-grounded proposals.
- Switching between directions or mixing two proposals: integrates into one revised proposal and waits for confirmation before advancing, keeping fixed choices intact.
- Recovering from lexicon-unavailable fallback: user may proceed with unconfirmed proposals now and verify tags later, or re-run exploration once the local vocabulary source is accessible.
