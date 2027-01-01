---
name: prompt-compile
description: Compiles an ekotoba character/setting file into image-generation prompts through a frozen intermediate representation - identity anchors verbatim, scene segment variable, forbidden drift listed - then emits one dialect (natural for Flux/GPT Image/Gemini, or danbooru-tag Illustrious/NoobAI family) with a mapping table marking every field mapped/rewritten/lost. Delivers only when identity-anchor coverage is 100%. Use for requests such as "turn this character file into a prompt", "compile this setting into tags". It never generates images, never redesigns the character, and never invents Danbooru tags; unverified tags are marked not in lexicon; tag unconfirmed.
---

# prompt-compile

Lossy compilation made visible. Domain skills own the design; this skill
owns the translation from a setting file to a prompt, and the accounting
of what the translation lost. It calls no generation backend
(`image-generate` is a separate, later skill).

## Input contract

Accept: a character file (`characters/<name>.md` shape), a scene file
(`scenes/<title>.md` shape), an appearance or costume file, or a compact
brief with fixed/open choices. Read only the given file; never cross-read sibling skill internals. Fields marked
undecided are not compiled: list them as open, do not invent values.
Guides-only fields (non-visual intent, rationale, abstract mood, or off-frame backstory — such as
personality, character core, background, or impression) never enter the prompt, directly or as
mood words. Compile only the visible feature they caused, from its own visible row.

## Step 1 - Intermediate representation (IR)

Build the IR before any dialect text (`references/intermediate-representation.md`):

- **Identity anchors**: each anchor has a **core** (the visible thing
  itself: streaked hair, eyebrow scar, pendant) and **attributes**
  (side, exact hex, material, age of scar). Cores are frozen and gated;
  attributes are compiled where the dialect can carry them and listed
  as rewritten/lost where it cannot. Anchors come from identifying features in
  order, fixed appearance (face and hair, build, fixed accessories), signature
  colour names. If the file has no identifying features (appearance/costume file or
  compact brief), promote its fixed visible features to anchors and say
  so; if it has none at all, stop and ask - never compile with an empty
  denominator. Duplicate features (identifying features repeating face and hair) merge
  into one anchor. The IR anchor list is part of the output, so the
  next compilation can reuse it verbatim.
- **Scene segment**: variable per image - pose, expression, composition,
  setting, light, outfit choice. Supplied by the request or marked open.
- **Forbidden drift**: what must not change or appear - negated anchors,
  era/world violations, unwanted readings to avoid, or ban-list items from the brief if present.

## Step 2 - Dialect emission

Emit exactly the requested dialect per compilation. Unspecified dialect
defaults to `natural` and the output states that default was taken.
Unspecified scene: compile anchors + chosen outfit only, mark scene
open, and do not invent setting, pose, or mood. Scene expansion is
limited to restating supplied scene words; added atmosphere words are
recorded as rewrites. On conflict, anchors and era/world limits win
over scene; a forbidden-drift failure is rewritten once, then reported
and stopped if it still fails.

- `natural` (Flux / GPT Image / Gemini): English sentences, order
  Scene -> Subject (anchors) -> Details -> Constraints; earlier = heavier.
  No negative field exists in these APIs: exclusions are rewritten as
  positive statements first, semantic exclusion only as a supplement.
  Colour: colour name primary, hex auxiliary (FLUX.2 binds hex to
  objects; elsewhere hex is a check value, not a guarantee). Exclusions
  are positive statements only - no `no X` supplement (e.g. forbidden
  city becomes "remote mountain ridge, snowfield and station only").
- `danbooru-tag` (Illustrious/NoobAI family only): tag string, order
  quality -> count -> fixed appearance -> composition -> outfit -> pose/
  expression -> setting -> light -> style. Quality tags are this family's
  (`masterpiece` line); never emit Pony `score_*` tags here. Spaces, not
  underscores; escape parentheses. Weights `(tag:1.1-1.4)` sparingly,
  never above ~1.5. Short targeted negative prompt allowed. No `BREAK`
  (ComfyUI's standard encoder ignores it). Every tag must come from
  `visual-lexicon` lookup or the character file's lexicon-terms column;
  anything else is marked `not in lexicon; tag unconfirmed` in the unverified list
  **outside** the copyable prompt block, never invented and never
  inlined into the prompt. Count/gender tags derive only from age/sex
  rows; multi-character files compile one anchor set per character,
  labelled, never merged.

Other families (Pony, Midjourney) are out of scope for this version:
say so and offer the two supported dialects instead of improvising.

### Lexicon lookup rules (danbooru-tag)

- **Quality tags are exempt**: family quality tags (`masterpiece` line)
  are emitted by family rule and are not lexicon vocabulary. Never send
  them to lookup and never list them as unverified.
- **Batch the check**: verify all tags in one batched check call. An
  exit code signalling unconfirmed tags is information, not failure;
  never abort the compile on it.
- **Second round for candidates**: a candidate or not-found result is
  not final. Re-check with alternative phrasings (plural, synonym,
  narrower or broader form) in a second round before marking a tag
  unverified or dropping it.
- **Compound tags split or downgrade**: colour+garment and
  shade+feature compounds are not stored as single tags. Split into
  stored parts, or downgrade to the stored form that keeps the anchor
  core; the mapping table row records which half was kept and which
  was lost.
- **Alias meaning check**: a confirmed alias is not automatically
  correct. Verify the resolved tag means the same visible thing (same
  colour, same garment, same strength); reject aliases that drift in
  meaning even when lookup confirms them, and record the rejection.

## Step 3 - Mapping table and coverage gate

Every source field gets one row (`templates/mapping-table.md`):
**mapped**, **rewritten** (with the visible form used), or
**lost** (with reason). Silence is not a status.

- Identity-anchor **core** coverage must be 100%, judged by mapping
  each anchor core to the exact prompt fragment carrying it (listed in
  the mapping table). A missing core fails the compile: return the
  uncovered anchors and stop. Attribute losses (side, hex, material)
  do not fail the gate but must appear as lost/rewritten rows.
- Non-anchor losses are allowed only when listed. Known systematic
  losses: layer order in tags, exact hex, left/right attribution,
  non-visual fields, precise measurements.
- Forbidden drift must be checked against the emitted text: no anchor
  negation, no era violation introduced by the dialect rewrite.

## Output

Return, in the conversation language: the prompt (copyable block),
negative prompt if the dialect has one, the mapping table, coverage
result, open fields, and unverified tags. State the dialect and family
explicitly. `visual-lexicon` lookup by skill name is the one allowed external
call. If it is unavailable, compile from the file's own tag column,
mark every other tag unverified, and say lookup did not run.
