# Intermediate representation

The IR separates what must stay identical across images from what varies
per image. It is built from the setting file once per file version and
reused; only the scene segment changes between compilations.

| Segment | Source fields | Rule |
|---|---|---|
| Identity anchors | 辨識特徵 (in order), 臉與頭髮， 體型， 固定配件， signature colours | Frozen verbatim; coverage gate 100% |
| Outfit (chosen) | The selected 服裝 section, layer by layer | Rewritable per dialect; layer order loss listed in tags |
| Scene | Request: pose, expression, composition, setting, light | Variable; unspecified parts stay open, never invented silently |
| Forbidden drift | Negated anchors, 年代與世界 limits, brief ban list | Checked against emitted text before delivery |
| Guides only | 個性、人物核心、背景、印象 | Never compiled directly; may justify a recorded rewrite |

Anchor wording: one short visible phrase per anchor, colour as
name + hex. When the character file changes an anchor, the IR is rebuilt
and the change is named in the mapping table; old anchor text is never
silently kept.
