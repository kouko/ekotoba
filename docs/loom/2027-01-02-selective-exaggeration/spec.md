# Spec: selective exaggeration

intent: 2027-01-02-selective-exaggeration
pre-build-review: not-required — skill prose only, no security/irreversible/public-contract risk; existing character files stay readable

## Requirements
REQ-1 — Effect first, enlargement as one means
  WHEN motif-expansion proposes or repairs an expressive cue, it shall name an observable effect first (recognition, gaze hierarchy, character impression, tension/contrast, identity readability, implied motion in a static design), then choose a carrier (sub-part, single dimension, relation, reduction, or depth tier). Uniform scaling shall be stated deliberately when chosen; when the effect already reads, no enlargement is added → Acceptance #1
REQ-2 — Carrier choice by two questions
  Carrier selection shall be guided by semantic fit (the carrier's everyday function or association already points at the effect) and reading distance (silhouette/color-block carriers read far, detail carriers read near), written as comparison questions, not a scoring table or mandatory checklist → Acceptance #1
REQ-3 — Restraint only without a natural anchor
  A focal selective transformation shall record its restraint in the same sentence only when the restrained part has no natural anchor (body fit such as a hat crown, or a garment-zone boundary such as a named skirt panel); only dimensions a reader would otherwise scale along are named. Secondary details need no restraint statement; uniform scaling states itself instead; user-fixed wording is recorded literally without invented restraint → Acceptance #1, #2
REQ-4 — Carrier depth tiers, cross-domain
  The same motif may sit at three depth tiers — flat marking (print, dye, woven pattern, tattoo, paint, hair streak), flat construction or layering (lace, fabric layering, applique, embroidery, semi-relief ornaments such as brooches), and volumetric construction (pleated construction, sculptural ornaments, horns, wings). Tier is decided by depth, not technique name; the boundary is whether silhouette or front-back depth landmarks change, and the recording point follows depth. Depth budget: the main motif may take high depth while secondary motifs stay flatter → Acceptance #3
REQ-5 — One recording point, landmark three-part form
  A selective transformation is recorded once, in three parts (carrier dimension, anchor, restraint where REQ-3 requires it): identity-level in appearance prose, outfit-level in silhouette landmark prose. Decision ownership stays with the existing appearance/costume boundary; prompt-compile fidelity relies on the existing anchor gate, no new layer → Acceptance #1, #3
REQ-6 — Dimension semantics reference, read on demand
  A dimension-semantics reference (form group: silhouette and volumetric form; pattern group: surface pattern and edge shape; secondary group retained) shall live under motif-expansion references, read only when candidates stall or collapse into one template. Effect tendencies are heuristics that context can reverse and are marked own suggestion; the table does not enter the skill body → Acceptance #4
REQ-7 — Undecided proposals marked own suggestion
  Pattern three-part recording in material/trim prose, and focal patterns defaulting to constructed form with flat marking as a deliberate choice, are carried in marked own suggestion, not as settled rules → Acceptance #3, #4

## Design decision
Two touchpoints only (user-decided 2027-01-02): motif-expansion wording plus the landmark three-part recording form. Decision ownership and prompt-compile fidelity reuse existing mechanisms; a multi-layer split was rejected because the same feature would be written in several places and drift. Restraint conditionality rests on a pilot image comparison (four pairs, one image each, not proof): restraint wording visibly shrank bow loops, and made no visible difference for a wide hat brim, a single large rose, or large polka dots — the three anchored cases. Depth tiers rest on a three-image rose comparison (print / lace applique / pleated construction, same motif and size): the image model distinguishes carrier form, and the volumetric version changes depth landmarks. Sources and experiment notes live in docs/research/2027-01-02-selective-exaggeration-notes.md, not in runtime files.

## Alternatives considered
- Three/four-layer split (motif definition, appearance/costume decision, silhouette encoding, prompt-compile fidelity): rejected — duplicate writing and drift; existing boundaries already cover decision and fidelity.
- Restraint always required: rejected — prose fills with empty "rest stays normal" clauses and invites invented restraint items, the same failure as field-stuffing.
- Restraint never required: rejected — the bow case shows unanchored parts drift to uniform scaling.
- Dimension table in the skill body: rejected — invites per-item scanning; on-demand reference keeps it a widening tool.

## Current state evidence
- Forward: motif-expansion diagnostic table is size-first ("cue too small → change salient size"); expressive emphasis already says enlargement is not required.
- Reverse: appearance-design and costume-design call motif-expansion by name; neither records selective transformations in a fixed form.
- Error: bow written as 1.4x shoulder width rendered with giant loops; pilot restraint pairs in the research notes.
- Data: existing character files carry no selective-transformation records; they remain usable unchanged.
- Boundary: prompt-compile, costume four axes, and image backends untouched; overlap with the costume-four-axes branch (costume-design SKILL.md and references) and PR #70 (appearance-design SKILL.md) noted for merge order.
