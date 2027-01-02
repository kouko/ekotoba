---
name: appearance-design
description: Design how a person looks without needing a story, including optional basic expressions and a representative pose, and optionally save an ordinary character file. Use for "design the appearance first", "make a base character", "no story yet", "design an avatar", face, build or avatar design in words. Not for figurines, garments, full characters with stories, or editing saved characters; those go to character-design or costume-design as appropriate. Produces text settings, not pictures or image prompts.
---

# Appearance design

Turn an idea, or no idea yet, into a person's settled appearance.
Use the conversation language for dialogue and recognize equivalent requests in that language; English pause/save and other quoted requests below are source examples.
Source instructions and canonical field names are English; proper names and domain know-how concepts may stay English or Japanese. For new character files, write headings, descriptions, labels, decision marks and lookup results in the conversation language. Retain necessary Japanese original terms as words, separately from exact stored dataset tags in the existing lexicon cell; never translate or invent tags. When reading, editing or continuing an existing file, preserve its labels, fixed values and ownership marks verbatim, with no automatic language migration.
Paths below are relative to this skill; `characters/` is in the working folder.
The workflow is `[own suggestion]`, extracted from character-design's visual
exploration and shared decisions; the cited design methods are retained below.

## Scope and starting point

For a caller's `check-only` request, preserve supplied rows word for word and
their decision marks. Run only the requested applicable checks under "Methods
and checks", and return check results only: carrier and comparison, or unmet
point and a concrete suggestion. Keep fixed rows immutable even on failure.
Offer no alternative looks, run no motif expansion, sampling or vocabulary
lookup, repair no rows, and neither ask to save nor save. Reuse supplied
applicable results; skip checks with open supporting rows and all checks after
"pause here". This mode ends on return, before the design workflow below.

For a request limited to basic expressions or a representative pose with
settled appearance supplied, keep that appearance immutable and propose only
the requested visible variations under "Choose and refine". Invent no new
whole-look alternatives and require no variant count. `[own suggestion]`

For other design requests, start directly with about three integrated looks, even with no idea yet. Each
has a stable label, visual appeal, concrete differences and a trade-off. Cover
face and features, hair, hair/eye/skin colours, make-up when wanted, body marks,
build and head-to-body proportions, resting expression and fixed accessories.
Ask no character-core questions and invent no past event or life story. Use
only supplied context; personality examples in the methods mean visible
impressions here, not a reason to invent a personality. A missing story is not
a blocker. Ask a separate question only when a fact blocks the current choice.

When an impression or a relevant proposal choice is open, consult
`references/impression-combinations.md` for applicable alternatives and their
source limits. Compose the complete head at run time with the relational
methods below; never return a catalogue row as the finished look. Distinguish
the cited construction seed from your authored face/eye/hair combination.
If there is no usable entry, say so and compose from relational methods,
marking the proposed impression as an own suggestion or unverified hypothesis.
With no impression supplied, propose varied coordinated looks directly; do
not require an impression choice first. Fully fixed and check-only requests
need no catalogue lookup or alternative proposals. `[own suggestion]`

For each proposed or refined head, use the relevant relationships in
`references/face-and-hair.md`: explain how the face outline, feature placement
and complete hairstyle work together, what remains visible and what the change
would emphasize or soften. Compare distinct arrangements for the same intended
impression, rather than one default face with renamed hair. Name the method's
source status (sourced craft guidance, own suggestion or unverified hypothesis)
and its relevant limit; the proposed combination remains a proposal. Keep
user-fixed forms intact when changing their framing or make-up. This adds no
anatomy questionnaire, mandatory drawing or separate selection stage.
`[own suggestion]`

All accessories worn in every outfit belong here, wherever on the body:
glasses, hair ornaments, earrings, wedding rings, necklaces and watches.
An accessory tied to one outfit belongs to `costume-design`. With no outfit
and no stated distinction, treat it as fixed, allowing later reassignment.
Leave garments to `costume-design`; if clothes are mentioned, say they come
after the appearance. Design no garments here.

Saved-character edits, including a whole-look redesign, belong to
`character-design`, which owns file changes and can invoke this skill.
Deliberately plain characters and small saved-character edits keep that
skill's short path. Full story-led characters also start there.

## Choose and refine

Keep a brief account of user-fixed, AI-provisional and open choices. Retain
already settled choices; a hairstyle name alone does not settle its shape.
Wait for selection, adjustment, rejection or delegation. Selection settles
only the values stated in that package. A generic "good" selects no package;
ask which. "I do not know" brings new concrete looks and grants no delegation.
Reject-all brings new looks based on feedback.

Integrate a mix or adjustment into one revised look, identify retained and
changed parts, and wait for its selection. User-picked parts are user-decided;
joins, inferences and exact AI-added values are AI-added. A later whole-look
approval changes no marks. Only the user may change a user-fixed value;
raise conflicts as concrete suggestions and retain unrelated choices.
"you decide" delegates this decision only; explicit quick completion or
"you decide everything else" delegates the remainder, retaining fixed choices. Neither
permits saving. Skipped choices stay undecided.

When basic expressions or a representative pose are wanted, offer visible
alternatives within this same propose/select/refine flow, without a new
mandatory stage or count. Describe expressions by brow/eye/mouth changes and
the pose by weight, shoulders, neck and silhouette; retain fixed construction
and decision marks. The user can choose, adjust or skip either; skipped items
stay undecided. Ask no biography questions and add no identifying mark to fill
an expression or pose. Preserve any supplied marks unchanged. Reusable variants
are choices for later use, not states every picture must show simultaneously.
`[own suggestion]`

"pause here" stops proposals and lookup; show current settings with open items.
"save now" follows saving below before more lookup. Resume at the first open
decision with prior choices intact; store no menus or stage logs.

## Methods and checks

Read only the needed methods:

| Need | Method |
|---|---|
| Build, proportions, outline and leading line | `references/body.md`, `references/body-axes.md` |
| Face, eyes, brows, hair, make-up and marks | `references/face-and-hair.md`, `references/face-hair-structure.md` |
| Face and hair terms by dimension, hairstyle role and defaults, colour patterns | `references/vocabulary-face.md`, `references/vocabulary-hair.md` |
| Open impression or relevant proposal choice: sourced seeds, alternatives and gaps | `references/impression-combinations.md` |
| Resting expression, optional basic expressions and representative pose | `references/expression-and-pose.md` |
| Field meanings and shared character format | `references/fields.md` |
| File to fill | `templates/appearance-file.md` |

The methods retain full-character examples for later callers. In this skill,
choose a leading line from the selected visual direction or supplied context,
or choose none; apply it only to the person's own parts, leaving clothes open.
Describe resting expression by brows, lids and mouth under Usual Habits / Expression;
keep it distinct from the optional expression repertoire and representative
pose. Leave gaze and hand habits open unless supplied; story-led habits belong
to character-design. Do not add a scar solely for
recognition; prefer an existing facial feature's distinctive form. User-given
and existing marks need no invented cause; AI-added acquired marks require
established circumstances. Never sexualise a minor.

Before final settings, run the body-axes combination check in
`references/body-axes.md` when any axis is settled (baseline
deviation recorded deliberate or corrected), then check face alone (distinctive facial form; glasses or
other removable accessories cannot independently pass), the same plain white
shirt (recognition still carried by the person), and the leading line in the
person's own parts when present. These text checks are `[own suggestion]`,
retained from character-design's recognition and line checks; they promise no
image recognition or aesthetic quality. Report the carrier and why it differs
from others of the same kind, or the unmet point and a concrete suggestion.
Repair only AI-added choices, at most twice per unresolved issue across
returns; after that, or if a fixed choice needs changing, stop and report it.
Skip checks whose supporting rows are open, and all after "pause here".
The clothed small-figure and final whole-character checks stay with the caller.

## Other skills and honest lookup

Invoke skills by name; read none of their internal files. For open visual
exploration, even a specific era, role or premise, invoke `motif-expansion`
with `scope: whole-character`, Stream A, character/performance-first, limited
to the person's appearance. Pass fixed/open choices, stage, goal and roughness;
keep existing whole-character context for local questions. Fully fixed looks
need no expansion. Vary complete looks, not one unrelated unusual item per
category; contrast is optional and remove surplus competing cues. Record an
identity-level selective transformation once in appearance prose, in three
parts: carrier dimension, anchor, and restraint where the restrained part has
no natural anchor (for example long ribbon tails with loops staying normal
size).

Invoke `color-design` for hair/eye/skin palette exploration with the settled
forms, desired visual impression and fixed colours. It returns choices for
this decision, not an outfit or story. For face and hair vocabulary, consult
this skill's own tables first (`references/vocabulary-face.md`,
`references/vocabulary-hair.md`): dimension terms, hairstyle names with
their role and defaults, and colour-pattern carriers. A hairstyle term
whose role is tie or mark is not a hairstyle name; record it as the
tie term or a mark term instead. Bangs, tie and marks are term
selections from these tables (keep/none and loose are the special
values); length_delta and the face dimensions stay enum.
Invoke `visual-lexicon` for tag verification, cross-category
lookup, and vocabulary outside those tables; never invent a tag from memory. Keep
raw lookup output out of conversation.

The vocabulary tables are a copy of visual-lexicon terms, reorganized by
dimension, and the copy in this skill is authoritative for appearance
work. Mother-lexicon updates do not flow in automatically; re-copying
compares by lexicon id, the skill copy wins any conflict, and the
difference is recorded when re-copied. Corrections to roles, defaults
or mappings are made in the generator's classification tables (kept
with the change record in docs/loom) and the tables regenerated, so a
re-copy never silently overwrites them; a mother term with no
classification yet is reported by the generator, never silently
treated as a hairstyle name. Rows marked `added here` are skill-local
terms with no lexicon id; their tag stays unconfirmed until lexicon
lookup. A term absent from both the tables and visual-lexicon stays
unconfirmed. Hairstyle defaults are design convention recorded in the
table, not lexicon facts.
Proposals are not verified vocabulary: defer exhaustive row lookup until
refinement is settled, except early lookup that helps the current decision.

Look up decided visible details and age/gender when known, splitting compound
details and checking every stored tag. Write word, tag and result in the last
column: confirmed for a fitting checked word, partial match with the partial fit,
not found after a second search, or unconfirmed if lookup did not run. A fitting
word without a tag says no tag. Open rows, pointers, names and guiding leading
lines have —. Escape a table tag's pipe as `\|` and explain the stored tag
has no backslash. Dataset source marks are not word-fit results.
If a delegated skill is unavailable, finish with concrete varied proposals,
state which lookup or sampling did not run, and keep unverified words/tags
unconfirmed without fabricating tags. Colour choices may be proposed in plain words.

## Show, return or save

Read fields and fill a copy of the template; leave the template unchanged.
Keep optional, split or added rows inside the uninterrupted table of their
section, with the same headers and column count; insert no blank line between
its rows. Before showing or saving, check the final rendered tables: every
row, including added make-up, mark and accessory rows, must remain under its
section's header rather than render as a loose pipe-delimited paragraph.
Write a feature in full once in its own section. Elsewhere use a short pointer,
"{short name} (see {item})", without repeating size, side, notes or tags.
Keep the character's own left and right. Keep core and outfit rows explicitly
undecided, omit Background, and leave undecided habits open. Existing supplied facts
may stay; infer no story. Exclude one-picture camera, lighting, place, mood
and drawing style. Make-up and optional features may be absent; add no default
scar or mole. Show open rows honestly, not alternatives disguised as settled.

When called by character-design, return settled rows word for word, their
decision marks (including selected expressions and representative pose), check
results, hair length and shoulder drape, fixed head/ear/
neck accessories, and marks that must stay visible. Return without a separate
save question; the caller continues to costume-design and owns final saving.

When standalone, show complete settings, check results and any omitted items,
then ask "Save to a file?" with `characters/<name>.md`. Save only after
agreement, or immediately on "save now". Obtain a name if missing; check the
destination first. If it exists, overwrite nothing and ask for another name.
Create the directory when needed. Save an ordinary character file, without
comments, menus or process logs. Story and outfits can be completed later by
character-design while preserving settled appearance rows word for word.

For a picture request, explain that this skill writes text settings only;
point to character-design once an outfit exists, where clothed full-body
pictures omit open items. Generate no picture and write no image prompt here.
