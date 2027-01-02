# Spec: body three axes

intent: 2027-01-02-body-three-axes
pre-build-review: not-required — text skill fields, no security/irreversible/public-contract risk; old files stay readable

## Requirements
REQ-1 — Three independent axes in the Body section
  WHEN an appearance or character file records the body, it shall offer Apparent Age (child/teen/young-adult/adult/middle-aged/elder), Proportion (chibi/compact/stylized/realistic-adult/elongated) and Body Shape (trapezoid/inverted-triangle/rectangle/triangle/oval/hourglass), defined in appearance-design references/body-axes.md with age baseline bands and a combination check as separate rows, each an enum token plus an optional prose supplement → Acceptance #1, #3
REQ-2 — No axis inferred from another
  The skill text shall state that no axis is inferred from another axis, from Age, or from Build; an undecided axis stays undecided → Acceptance #1, #2
REQ-3 — Compile mapping, both dialects
  WHEN prompt-compile builds the IR, settled axes shall become identity anchors; natural shall emit the fixed mapping sentences and danbooru-tag shall emit verified tags or mark unverified, natural exclusions staying positive-only (no not-X form) and no danbooru axis negative tag without a confirmed lookup → Acceptance #1
REQ-4 — Missing axes stay open
  IF a file lacks one or more axis rows, or a row is undecided, THEN compilation shall list that axis as open and invent no value → Acceptance #2
REQ-5 — Compatibility
  Appearance and character templates shall carry identical Body rows; existing files without the rows remain usable unchanged → Acceptance #3, #4

## Design decision
Enum plus prose supplement (user-decided 2027-01-01): enum carries the coarse class a compiler can map to a fixed sentence; prose carries the individual detail. Proportion bands are anchors, not a partition: an exact Head-to-Body Ratio, when present, refines the class (e.g. compact class at about 5.5 heads). Body Shape uses the tailoring outline classes shared across sexes, defined by shoulder/waist/hip relations; mass and muscle stay in the prose supplement. Rendering simplification is style, not body data, and is excluded (Chang 2027-01-02, after six-language research in docs/research/2027-01-02-body-three-axes-research.md). Apparent Age is separate from Age (real age) and from both other axes; combinations outside the age baseline band must be recorded as deliberate or corrected.

## Alternatives considered
- Prose only: rejected — dogfood showed prose ("compact broad-shouldered") does not stop chibi drift; no anchor for the compiler.
- Numeric ratio only: rejected — a head count alone still lets the model bind low ratio to child/chibi.
- One combined "body type" enum: rejected — collapses the three axes that must vary independently.

## Current state evidence
- Forward: appearance-design Body has Build / Head-to-Body Ratio (optional) / Silhouette; prompt-compile anchors come from build prose.
- Reverse: character-design template must mirror appearance rows (test_compatible_file).
- Error: dogfood 2027-01-01 — no proportion field, compiled prompt omitted ratio, image drifted chibi.
- Data: existing character files have no axis rows; they must keep compiling with axes open.
- Boundary: Build prose and exact ratio row unchanged; costume and character core untouched.
