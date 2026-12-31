# Integrated motif proposals and bounded repair — spec
intent: 2026-12-31-motif-expansion-integrated-tension@bdbf6d6
confirmed-behavior: 2026-12-31 @1c0a6f4
pre-build-review: not-required — reversible skill instructions with behavior settled through dialogue; no saved-data migration, new provider, public file schema or cross-system architecture

## Requirements

REQ-1 — Integrated proposals at the requested grain
  WHEN a caller requests category or whole-character alternatives, motif-expansion shall return comparable integrated proposals that each address grounding consistency, recognition and expressive emphasis with a concise reality rationale, using the requested grain and fixed choices rather than assigning one quality to each exclusive option or requiring contrast in every proposal → Acceptance #1

REQ-2 — Bounded proposal-local repair
  WHEN any proposal has a concrete weakness, motif-expansion shall repair open choices locally, preserve effective features and user-fixed conditions, and recheck all three qualities; it shall return sufficient proposals, or return the retained proposal with a specific unresolved point when improvement stops, fixed choices conflict or resolution exceeds its requested scope, without selecting a direction or advancing the caller's stage → Acceptance #2

REQ-3 — Observable exploration and retention of strength
  WHILE visual exploration is open and the brief permits expressive variation, motif-expansion shall explore visible differences in expressive strength rather than relying only on conservative self-assessment; when using amplification it shall compare the original with a concretely stronger trial, justify any retreat with a specific conflict and retain still-effective features in later drafts, without a fixed multiplier, mandatory amplification of plain or tightly constrained briefs, or a permanently designated creative option → Acceptance #3

REQ-4 — Preserved retrieval, honesty and scope
  WHEN expanding proposals, motif-expansion shall retain the two entry streams, grounding and expression axes, local-first record/balanced recall and sampling, existing Mandala/Verbalized Sampling methods without new fill quotas or probability thresholds, and honest term/detail labels and unavailable-capability fallback, applying divergence to candidate exploration rather than an exclusive third lane and avoiding whole-character requirements for category or non-visual requests → Acceptance #4

REQ-5 — Case comparison without visual overclaim
  WHEN accepting this change, the evidence shall contain matched before/after textual proposals for the Taisho-era female reporter with a red umbrella and an after-change eyepatch case, checking preservation of the supplied motif and useful non-prop form relationships without unnecessary amplification of an already effective design, and shall distinguish textual behavior from untested image recognition → Acceptance #5

## Design decision

- agent-decided — Keep a single shared proposal-and-repair procedure inside the existing motif skill. Category versus whole-character determines grain and recall detail, not ownership of different qualities. Retain category's usual three alternatives and whole-character's comparable multiple proposals; do not introduce rigid new proposal counts or weight percentages.
- agent-decided — Grounding means consistency with the established era/world, role, function and fixed requirements. Recognition means concrete distinguishing cues appropriate to the requested visual or non-visual material, not guaranteed audience recognition or the ability to name a profession. Expressive emphasis means a clear intended impression and a readable distribution of emphasis; it is not mandatory strangeness, anachronism or literal enlargement.
- agent-decided — Preserve both entry streams and allow interleaving: identify existing constraints before exploration, but do not require completing a historically accurate design before considering memorable forms. Similar elements may reinforce a theme; contrast, amplification and subtraction remain distinct optional operations.
- agent-decided — The repair loop is local to each proposal at the caller's requested roughness. The system privately identifies a concrete weakness, changes relevant open features and rechecks the whole proposal, including the effect on other qualities. Internal drafts are not new persistent character states. Return concise proposal content rather than hidden reasoning or a transcript of internal attempts.
- agent-decided — In open visual exploration, inspect the proposal set for actual differences in form, relative proportions, color-block relationships or motif placement. A role/era template with merely renamed accessories is not sufficient variation. Plain, fixed or strict-realism requests keep their limits; variation stays within any remaining freedom.
- agent-decided — An amplification trial changes an intended feature or relationship, rather than merely using stronger adjectives. Preserve the original as an explicit comparison artifact internally; the public proposal may briefly state the useful difference, not all discarded drafts. A numeric local trial is allowed only with a stated reference; no universal 1.5–2x threshold is introduced.
- agent-decided — Retreat requires a concrete conflict such as obstruction of a fixed recognition cue, impaired use, competing focal features or mismatch with a fixed style. Resolve the affected relation without automatically normalizing all proportions. AI-provisional choices remain revisable with reasons; user-fixed choices require the caller's resolution.
- agent-decided — Stop when the three qualities are sufficiently specified at the requested grain. If a repair yields no substantive improvement, do not repeat cosmetic paraphrases indefinitely: return the retained candidate with the unresolved issue. If requirements conflict or implementation requires outfit construction/full palette decisions, return that boundary to the caller. Do not promise success or silently relax requirements.
- agent-decided — The red-umbrella no-prop criterion is a supplied case requirement, not a universal ban on prop-led identities. Furniture and personality options are not required to invent faces, bodies, outfits or color palettes to satisfy character-specific checks.
- agent-decided — Keep retrieval encapsulated through skill names. Whole-character open visual exploration retains targeted record lookup and sampling, deferring exhaustive tag verification as before. Category visual expansion retains record/balanced recall, with sampling and existing divergence aids when freshness or candidate-set collapse requires exploration. Removing the old option-3 trigger does not redesign the underlying Mandala/VS methods.
- agent-decided — Change caller wording only where it explicitly promises the obsolete three-lane output. Do not rewrite character stages, costume/color workflows, data or CLI behavior. Existing skip/delegation/fallback behavior remains authoritative in callers.
- agent-decided — Existing PRINCIPLES.md correctness/source/offline requirements constrain every vocabulary claim. Unavailable lookup is a disclosed fallback, never evidence that a term is absent or a tag exists.
- agent-decided — Treat the original broad P0–P2 reference as superseded in scope by the later dialogue. Mandatory dynamic moments, expanded Mandala, new probability output and whole-character ownership are not designed or tested in this change.

- agent-decided — Implement in two sequential increments as explicitly requested: first the shared self-check loop, then diagnosis-to-operation selection serving REQ-2 and REQ-3. The second increment distinguishes weak cues, removable-only carriers, competing cues, template collapse and concrete grounding conflicts, using reversible trial comparisons without a universal aesthetic score. Retain first-increment evidence as intermediate evidence, not proof of the later increment.

## Alternatives considered

- Keep three exclusive lanes and add a generic “consider everything” sentence — leaves the workflow and caller contract in conflict.
- Force grounding → symbol → break for every proposal — excludes legitimate entry streams and risks premature commitment.
- Require amplification only when the generator self-reports weakness — can leave conservative outputs unchallenged; actual comparative exploration is required when applicable.
- Force all proposals to grow by a fixed multiplier — ignores brief limits, established strengths and output scale.
- Rebuild character/costume/color coordination around a new loop — exceeds the expressly narrowed worktree purpose.
- Replace Mandala and VS with new probability/fill rules — independent redesign unrelated to fixing exclusive proposal qualities.

## Current state evidence

- Forward: `plugin/skills/motif-expansion/SKILL.md`, “Default category workflow” step 4, assigns grounded, symbolic and contrast qualities to three options; step 3 reserves added divergence for option 3.
- Reverse: `plugin/skills/concept-design/SKILL.md`, the Stream B motif caller, and `plugin/skills/costume-design/SKILL.md`, “Sibling skill delegation”, describe category alternatives; `plugin/skills/character-design/SKILL.md`, motif caller, already passes whole-character scope and fixed/open context.
- Error: `plugin/skills/motif-expansion/SKILL.md`, “Guardrails & Scaling”, bounds noisy stacking but has no shared repair loop; category guardrails refer to option-number quotas while whole-character explicitly rejects them.
- Data: `plugin/skills/motif-expansion/SKILL.md`, “Choose the requested scope” and “Information Sources”, already define compact requests, source labels and unavailable lookup; `tests/test_motif_expansion.py` locks the two divergent workflow sections.
- Boundary: `plugin/skills/costume-design/SKILL.md`, “Handoff inputs accepted from character-design”, assigns final integration to character-design; `plugin/skills/character-design/references/stage-02-exploration.md` keeps broad whole forms provisional and defers exact construction. This change does not transfer those responsibilities.

## UI flows

### Motif proposals

- UI-1 — The user requests category or whole-character ideas → they receive several comparable integrated options at that grain, each stating its concrete identity, intended emphasis and brief believability rationale; they do not choose between isolated correctness, symbolism and contrast.
- UI-2 — The user permits open visual exploration → the options have actual form/strength differences within fixed constraints; where an amplification trial is useful, its concrete difference from the original informs the proposal, rather than merely saying “bolder”.
- UI-3 — A draft is weak → the skill revises relevant open features and checks the integrated proposal again before returning it; a later simplification does not silently erase the feature that made it work.
- UI-4 — A draft is already sufficient, plain, fixed or tightly constrained → it is retained or explored only within remaining freedom, without forced exaggeration, forced contrast or new character-stage decisions.
- UI-5 — Fixed choices conflict, a repair stops improving, or the problem needs construction/palette decisions beyond the request → the user or caller receives the retained candidate and a concrete unresolved point, without silent relaxation or an endless cosmetic loop; they can clarify a condition or pass that issue to the appropriate existing design skill.
- UI-6 — The brief lacks context that materially changes the wanted result → the skill asks only for that consequential missing choice; otherwise it uses the supplied context without a mandatory questionnaire or invented fixed values.
- UI-7 — Vocabulary lookup/sampling is unavailable or returns insufficient candidates → the user sees the actual limitation and unconfirmed terms, with useful plain-language proposals where possible; no tags or completed lookups are fabricated, and the caller can continue with the disclosed limitation or provide the missing reference.
- UI-8 — The user asks only for a local category or non-visual trait → they receive alternatives relevant to that material, with no invented full character/body/palette requirements and no change of the caller's stage.
- UI-9 — Work is in progress → the skill performs retrieval and bounded proposal revision within the existing conversation; it adds no progress-state UI, persistent draft file, automatic selection or save action. Only a material blocker is surfaced for a decision.
- UI-10 — The user requests the supplied red-umbrella or eyepatch reporter direction → the supplied motif and fixed features remain; proposals name useful form relationships and the limits of text-only checking, without claiming that an unseen image passed a silhouette test.
