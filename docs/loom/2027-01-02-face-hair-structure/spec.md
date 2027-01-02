# Spec: face and hair structure

intent: 2027-01-02-face-hair-structure
pre-build-review: not-required — text skill fields, no security/irreversible/public-contract risk; old files stay readable

## Requirements
REQ-1 — Face five dimensions as enum plus supplement
  WHEN an appearance or character file records the face, it shall offer Face Shape (oval/round/square/oblong/heart/diamond/triangle), Eye Shape (almond/round/narrow), Usual Brow Shape (straight/arched/angled, each thin or thick), Nose Shape (small/straight/aquiline/button) and Lips (thin/full/small/wide), defined in appearance-design references/face-hair-structure.md, each an enum token plus an optional prose supplement for detail the enum cannot carry (eye spacing, lids, tilt, feature placement) → Acceptance #1, #3
REQ-2 — Hairstyle styling group: name plus variant elements
  The Hairstyle row shall hold a hairstyle name (a visual-lexicon term where one exists) plus variant elements length_delta (shorter/as-is/longer, relative to the name's usual form), bangs (keep/straight/side/parted/none), tie (loose/ponytail/twintails/braid/bun/side-ponytail) and marks prose. IF a variant contradicts the name's defining form, THEN the variant wins, the name stays out of the prompt, and the mapping table records the rewrite. A length_delta with no name is relative to nothing: it stays open and no absolute length is invented → Acceptance #1, #2
REQ-3 — Hairstyle colour group: base plus stackable patterns
  The Hair Colour row shall hold a base colour plus any number of colour patterns (streak/inner/gradient/split/tips), each with its colour and placement. Styling and colour are orthogonal groups: changing one never rewrites the other → Acceptance #1
REQ-4 — Compile mapping, both dialects
  WHEN prompt-compile builds the IR, settled face dimensions and the two hair groups shall become identity anchors (enum token / name / base colour / each pattern is a core; supplements and marks are attributes). Natural shall emit the fixed mapping sentences, colour group before styling group, exclusions positive-only. Danbooru-tag shall emit only lexicon-confirmed tags; a settled core with no confirmed carrier is lost, the coverage gate fails, and compilation stops and reports → Acceptance #1
REQ-5 — Missing or prose-only rows stay open
  IF a file lacks the Nose Shape or Lips row, a dimension is undecided, or an old file records face/hair as free prose, THEN compilation lists the unsettled dimension as open and invents no enum value; prose that is present still compiles as an attribute of its row → Acceptance #2
REQ-6 — Compatibility
  Appearance and character templates shall carry identical Face and Hair rows; existing files without the new rows remain usable unchanged → Acceptance #3, #4

## Design decision
Enum plus prose supplement, mirroring body axes. Only dimensions an image model reliably carries get an enum (Chang 2027-01-02, after the nine-dimension research proposal was judged over-complex for generation). Hairstyle keeps its mature vocabulary: the lexicon name is the primary field and four variant elements fix the specification, because a name alone denotes a family (hime cut adherence is low) while a full slot decomposition is over-engineering where vocabulary exists; slots remain the fallback prose when no term exists. Hair colour splits from styling because the two vary independently, and patterns stack because multi-colour designs (inner colour, gradient, streaks) are now the mainstream case, not the exception. Face-shape seven forms are a naming convention for generation prompts, not a drawing-construction system; construction relationships stay in face-and-hair.md prose.

## Alternatives considered
- Face nine dimensions / hairstyle multi-slot (research proposal): rejected by Chang — over-complex for generation; model adherence does not reach eye spacing or slot-level detail.
- Hairstyle name only: rejected — name denotes a family, variants uncontrolled.
- Colour inside marks prose: rejected — patterns are identity anchors and must pass the coverage gate individually.
- Costume five axes in the same change: deferred by Chang to a later round.

## Current state evidence
- Forward: Face Shape / Eye Shape / Usual Brow Shape / Hairstyle / Hair Colour rows are free prose; no Nose Shape or Lips row in templates (Nose exists only as an optional distinctive-feature definition).
- Reverse: character-design template must mirror appearance rows (test_compatible_file); fields.md exists in both skills.
- Error: body-axis precedent — a missing field compiles to nothing and the model fills the gap wrongly.
- Data: existing character files have prose face/hair and no new rows; they must keep compiling with dimensions open.
- Boundary: expression, make-up, body axes, costume and character core untouched; color-design still owns palette choice, appearance owns where hair colour sits.
