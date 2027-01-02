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
- **Body axes**: Apparent Age, Proportion and Body Shape rows, when
  settled, are identity anchors - the enum token is the core, the prose
  supplement and any exact Head-to-Body Ratio are attributes. The three
  axes are independent: never infer one from another, from real age, or
  from build prose. A missing or undecided axis is listed as open and
  no value is invented for it; settled axes still compile.
- **Face and hair structure**: settled Face Shape, Eye Shape, Usual
  Brow Shape, Nose Shape and Lips rows are identity anchors - the
  enum token (brow: shape and weight together) is the core, the prose
  supplement an attribute. The Hairstyle row splits into a styling
  group (hairstyle name plus length_delta and the bangs, tie and
  mark terms) and the Hair Colour row into a colour group (base
  colour plus each stacked pattern - streak, inner, gradient,
  split, tips - with its colour and placement term); the name, the
  base colour and each pattern are separate cores, and so is each
  settled variant element (length_delta, bangs term or none, tie
  term or loose, each mark term); prose supplements are
  attributes.
  With no hairstyle term, the prose form in the supplement is the
  styling core instead. A missing row, an undecided dimension, or an
  old file's free-prose face/hair leaves that dimension open: the
  prose still compiles as an attribute, no enum value is invented,
  and no dimension is inferred from another. A length_delta with no
  hairstyle name stays open. If a variant contradicts the name's
  defining form, the variant wins, the name stays out of the prompt,
  and the mapping table records the rewrite; length_delta and bangs
  keep are defined relative to the name, so both turn open in the
  same conflict, and the length and fringe the name implied are
  recorded as lost, never silently dropped. A legacy distinctive
  Nose row from an older file compiles as a nose attribute with the
  Nose Shape dimension open; it is never dropped and never promoted
  to an enum value. Legacy hair values compile as they did: bangs
  or tie enum values by their fixed sentences, prose marks or
  placement as attributes; none is silently promoted to a term.
  A legacy prose placement compiles after "at" as written, the
  pattern type and colour stay core, and the placement half is
  recorded as an attribute.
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

### Body-axis mapping (both dialects)

Fixed sentences for `natural`, placed in the Subject segment; an exact
ratio replaces the band's head count. Only the visible part of a
prose supplement compiles, as an attribute after its axis sentence;
meta notes (deliberate-deviation records, relations to real age)
are guides only, never compiled, and are listed as such. A visible
supplement is rewritten positive-only like every natural sentence.

| Axis | Value | natural sentence |
|---|---|---|
| Apparent Age | child / teen / young-adult / adult / middle-aged / elder | "a child" / "a teenager" / "a young adult" / "an adult" / "a middle-aged adult" / "an elderly person" |
| Proportion | chibi | "chibi proportions, about two to three heads tall" |
| Proportion | compact | "compact proportions, about four to five and a half heads tall" |
| Proportion | stylized | "stylized proportions, about five and a half to six and a half heads tall" |
| Proportion | realistic-adult | "realistic proportions, about six and a half to seven and a half heads tall" |
| Proportion | elongated | "elongated proportions, about eight heads tall" |
| Body Shape | trapezoid | "trapezoid build, shoulders slightly wider than the waist" |
| Body Shape | inverted-triangle | "inverted-triangle build, broad shoulders and chest over a narrow waist" |
| Body Shape | rectangle | "rectangle build, shoulders, waist and hips about the same width" |
| Body Shape | triangle | "triangle build, waist and hips wider than the shoulders" |
| Body Shape | oval | "oval build, widest through the midsection" |
| Body Shape | hourglass | "hourglass build, chest and hips balanced over a narrow waist" |

Exclusions stay positive-only in `natural`: never emit "not chibi" or
any "not X" form. A short adult is carried by the positive sentences
alone - apparent age plus proportion plus body shape. Example: adult +
compact at about 5.5 heads + inverted-triangle compiles to "an adult,
compact proportions, about five and a half heads tall,
inverted-triangle build, broad shoulders and chest over a narrow
waist". An unsettled axis contributes no sentence and is listed open;
in particular no chibi wording is added or negated for an unsettled
proportion.

For `danbooru-tag`, axis tags follow the same lookup rules as every
tag: batch-check candidate tags in the lexicon and emit only
confirmed tags whose meaning matches the axis value. Confirmed
carriers known at writing time: chibi proportion -> `chibi`;
elongated -> `tall`; inverted-triangle -> `broad shoulders` plus
`narrow waist`; hourglass (adult apparent age only) -> `wide hips`
plus `narrow waist`; middle-aged -> `mature female` (it means
middle-aged, never merely adult). Every other axis value has no
confirmed carrier: its core is lost in this dialect, the coverage
gate fails, and compilation stops and reports instead of delivering
a prompt silently missing the axis. Never substitute `petite` for
compact: it drags apparent age down. No negative axis tag without a
confirmed lookup for that exact tag. Count-tag derivation uses
Apparent Age when settled, but a minor real Age never yields an
adult count tag.

Other families (Pony, Midjourney) are out of scope for this version:
say so and offer the two supported dialects instead of improvising.

### Face and hair mapping (both dialects)

Fixed sentences for `natural`, placed in the Subject segment, hair
colour group before styling group. Only the visible part of a prose
supplement or marks compiles, as an attribute after its sentence;
meta notes are guides only, never compiled. Exclusions stay
positive-only: bangs none compiles as hair worn off the forehead,
never as a negation.

| Dimension | Value | natural sentence |
|---|---|---|
| Face Shape | oval / round / square / oblong / heart / diamond / triangle | "an oval face" / "a round face" / "a square face" / "an oblong face" / "a heart-shaped face" / "a diamond face" / "a triangular face" |
| Eye Shape | almond / round / narrow | "almond-shaped eyes" / "round eyes" / "narrow eyes" |
| Usual Brow Shape | straight / arched / angled, thin or thick | "{shape}, {weight} brows" |
| Nose Shape | small / straight / aquiline / button | "a small nose" / "a straight nose" / "an aquiline nose" / "a button nose" |
| Lips | thin / full / small / wide | "thin lips" / "full lips" / "a small mouth" / "a wide mouth" |
| Hair Colour | base {colour} | "{colour} hair" |
| Hair Colour | streak: {colour} at {placement term} | "{colour} streaks {placement phrase}" |
| Hair Colour | inner: {colour} at {placement term} | "inner layer dyed {colour} {placement phrase}" |
| Hair Colour | gradient: {colour} | "fading from the base colour at the roots to {colour} at the tips" |
| Hair Colour | split: {colour} on the {side} | "split-coloured hair, {colour} on the character's {side}" |
| Hair Colour | tips: {colour} at {landmark term} | "{colour} tips reaching the {landmark term}" |

Placement phrases: fringe "at the fringe", sidelocks "in the
sidelocks", nape "at the nape", ear-side inner layer "in the
ear-side inner layer", face-framing streaks "as face-framing
streaks", one side (left/right) "on the character's left/right
side", scattered "scattered through the hair", ahoge "in the
ahoge".
| Hairstyle | {name}, length shorter / longer | "a shorter {name}" / "a longer {name}" (as-is: the name alone) |
| Hairstyle | bangs: {term} / none | the term itself ("blunt bangs", "curtained hair") / "hair worn off the forehead" (keep: no sentence) |
| Hairstyle | tie: {term} / loose | the term itself ("high ponytail", "twin braids"); the bare terms ponytail / braid / twintails compile "tied in a ponytail" / "tied in a braid" / "tied in twintails", the same sentence legacy enum values take, so old and new files read alike / "worn loose" |
| Hairstyle | marks: {term}, … | each term itself ("ahoge", "hair intakes") |
| Hairstyle | legacy bangs straight / side / parted; legacy tie ponytail / twintails / braid / bun / side-ponytail | "straight bangs" / "side-swept bangs" / "parted bangs"; "tied in a ponytail" / "tied in twintails" / "tied in a braid" / "tied in a bun" / "tied in a side ponytail" |

Example: base black with inner deep red at nape and a white streak
at fringe, bob cut worn longer with blunt bangs, loose, ahoge mark,
compiles to "black hair, inner layer dyed deep red at the nape,
white streaks at the fringe, a longer bob cut, blunt bangs, worn
loose, ahoge". An unsettled
dimension contributes no sentence and is listed open.

For `danbooru-tag`, face and hair tags follow the same lookup rules
as every tag: batch-check candidate tags in the lexicon and emit
only confirmed tags whose meaning matches the settled value. No
carrier is claimed confirmed in this skill; the lookup at compile
time decides. A settled core with no confirmed carrier is lost, the
coverage gate fails, and compilation stops and reports instead of
delivering a prompt silently missing the dimension. The same gate
covers settled variant elements: a tie term, bangs term, mark
term, length_delta, bangs none or tie loose with no confirmed
carrier is a lost core, not an attribute loss. Bangs keep is
carried by the hairstyle name; with no name it stays open. A
term's copied danbooru_tag in the appearance vocabulary table is
a candidate for lookup, never a confirmed carrier by itself; a
placement term's candidates are the carrier rows mapped to that
placement. Placement is part of the pattern core in natural; in
danbooru-tag a downgrade losing only placement is the one
recorded attribute-loss exception, because pattern type and
colour are the identity half.
Compound colour-pattern tags split or downgrade by the lookup rules
below: a downgrade that keeps the pattern type is rewritten and
covered, with the lost colour or placement half recorded as an
attribute loss; a downgrade that loses the pattern type is a lost
core and fails the gate. Left/right placement of a
split or streak is an attribute: its loss in tags is listed, never
silently dropped.

### Costume mapping (both dialects)

The chosen outfit compiles from its four axes. Settled silhouette
fields and landmark prose lead the outfit segment, before item names:
`silhouette_shape` as its outline in words (A-line widening to the
hem, H-line straight, X-line with a defined waist, Y-line with
upper-body emphasis, O-line cocoon volume), `balance` and
`volume_distribution` as plain phrases, and each landmark with its
relative ratio kept (a ratio written as 1.4 times shoulder width
compiles as that ratio; never shrink it to "large"). Where enum and
landmark prose conflict, the prose compiles and the enum is listed as
rewritten. An X or Y made by costume landmarks compiles as clothing
shape, never as body shape. The overall line compiles only through
its concrete forms (pointed collar, rounded shoe toe); the identity
line and abstract shape labels never compile. Layer-matrix items
compile layer by layer, L0 edges that show (camisole strap, sock
above the shoe) included; an interface `none` decision compiles as a
positive statement of what shows instead (bare legs, bare feet in
sandals), never silently dropped and never refilled by the model.
Material prose compiles as surface response (stiff, matte, glossy,
translucent); hue comes only from the settled colour rows. A
signature carried prop compiles with its landmark size and carrying
relation; an everyday prop compiles as an ordinary item. In
`danbooru-tag`, silhouette and landmark wording with no confirmed
carrier is listed as attribute loss, while a settled item name with
no confirmed carrier follows the lexicon lookup rules below. An
unsettled silhouette field or an old outfit file without the new rows
stays open and is listed; no value is invented.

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
