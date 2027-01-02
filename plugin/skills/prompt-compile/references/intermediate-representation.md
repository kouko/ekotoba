# Intermediate representation

The IR separates what must stay identical across images from what varies
per image. It is built from the setting file once per file version and
reused; only the scene segment changes between compilations.

| Segment | Source fields | Rule |
|---|---|---|
| Identity anchors | identifying features (in order), face and hair,  build,  fixed accessories,  signature colours | Frozen verbatim; coverage gate 100% |
| Body axes | Apparent Age, Proportion, Body Shape rows when settled | Identity anchors: enum token is the core, prose supplement and exact ratio are attributes; a missing or undecided axis stays open, never inferred |
| Face and hair structure | Face Shape, Eye Shape, Usual Brow Shape, Nose Shape, Lips, Hairstyle, Hair Colour rows when settled | Identity anchors: enum token (brow: shape and weight together), hairstyle name, each settled variant element (length_delta, bangs/tie/mark terms, none/loose), base colour and each colour pattern are cores; prose supplements are attributes; a missing, undecided or prose-only dimension stays open, never inferred |
| Outfit (chosen) | The selected outfit section: silhouette fields and landmark prose, layer-matrix items, interface `none` decisions, material prose, carried-prop landmarks | Rewritable per dialect; layer order loss listed in tags; an unsettled silhouette field stays open, never invented |
| Scene | Request: pose, expression, composition, setting, light | Variable; unspecified parts stay open, never invented silently |
| Forbidden drift | Negated anchors, era/world limits, unwanted readings, brief ban list | Checked against emitted text before delivery |
| Guides only | Non-visual intent, rationale, abstract mood, off-frame backstory (e.g. personality, character core, background, impression) | Never compiled directly; may justify a recorded rewrite |

Anchor wording: one short visible phrase per anchor, colour as
name + hex. When the character file changes an anchor, the IR is rebuilt
and the change is named in the mapping table; old anchor text is never
silently kept.
