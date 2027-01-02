---
title: "Character Sheet Skills: identity references, sheet composition and correction"
type: loom-research
status: concluded
created: 2027-01-01
updated: 2027-01-01
tags: [loom/research, appearance-design, agents, implementation]
---

# Character Sheet Skills: identity references, sheet composition and correction

## Question and method

How do the full and simple sheet skills encode identity and control generation, and what is actually implemented? Snapshot: `3246a5331f65dccf5f4769e65728d3f0dbce064b`, inspected 2027-01-01. Read both entries and the full skill's brief/prompt references. Inspected the relevant directory listings. This is static instructional-source inspection, not a generation trial or an audit of every example image.

Related scope: [project comparison](2027-01-01-related-character-design-agent-projects.md). No installation, image call, visual QA or edit ran.

## Theoretical basis

The project assumes that a compact repeated identity description, explicit roles for reference images, and one whole-sheet generation can reduce drift. It also prioritizes correcting a localized failure without redesigning successful areas. These are author instructions and hypotheses about model behavior, not a comparative study establishing that a single call always beats separate calls.

A character reference controls identity; a layout reference controls arrangement. Conflicting references should not be averaged into a new person. This is primarily reference-to-deliverable control, not a detailed theory for inventing a face or choosing a suitable hairstyle.

## Architecture

| Component | Function | Enforcement |
|---|---|---|
| Full sheet entry | Normalize brief, establish identity, compose sheet, inspect and correct | Host follows Markdown |
| Brief template | Optional fields and a compact identity summary | Static text template; missing fields are not all mandatory |
| Prompt guide | Explicit identity/layout roles and correction wording | Prompt construction by the host model |
| Simple sheet entry | Alternative fixed composition and no-text contract | Independent Markdown workflow |
| Image backend | Produce/edit raster output | Host's image tool or an explicitly configured external backend |

No dedicated cross-view recognition model, automatic image comparator or custom orchestration runtime was established in the inspected skill subtree. The framework relies on the host agent to interpret instructions and inspect output.

## Operating workflow and two different contracts

| Stage | Full sheet | Simple sheet |
|---|---|---|
| Input | Usable brief or identity reference; layout alone insufficient | Same minimum identity requirement |
| Identity | Short summary of face, hair, proportions, costume and palette | Compact appearance summary, honoring reference roles |
| Composition | Front/side/back full body, expression row, detail areas and swatches | Face close-up plus front/rear body crops from neck base to feet |
| Generation | One complete sheet call | One complete three-panel call |
| Inspection | Identity, required views/expressions and readable hierarchy | Exact panel order/crops, neutral face and absence of text/extras |
| Repair | At most one targeted correction; preserve correct panels | At most one targeted image edit |
| Failure | Can return prepared prompt if no backend exists, explicitly no image | Reports unavailable/failed generation; does not substitute a prompt as delivery |

The simple contract intentionally excludes side view, expression grid, swatches and callouts. Therefore the two skills are alternative outputs, not a richer and poorer execution of the same acceptance conditions.

## Implementation methods and evidence

[Full entry](https://github.com/Saeyeon-developer/character-design-sheet/blob/3246a5331f65dccf5f4769e65728d3f0dbce064b/skills/content/character-sheet/SKILL.md) is the executable instruction surface. The host performs brief normalization, prompt assembly and visual judgments; no code independently enforces the instruction to keep a face unchanged.

[Brief template](https://github.com/Saeyeon-developer/character-design-sheet/blob/3246a5331f65dccf5f4769e65728d3f0dbce064b/skills/content/character-sheet/references/brief-template.md) explicitly leaves empty fields optional and warns against inventing identity features merely to fill a form. Its identity summary is temporary working context, not an obligatory additional document.

[Prompt guide](https://github.com/Saeyeon-developer/character-design-sheet/blob/3246a5331f65dccf5f4769e65728d3f0dbce064b/skills/content/character-sheet/references/prompt-guide.md) implements control through labeled reference roles, repeated invariants and separate correction examples. It favors neutral production details over new story when the brief is sparse. These examples are prompt recipes, not tested guarantees.

[Simple entry](https://github.com/Saeyeon-developer/character-design-sheet/blob/3246a5331f65dccf5f4769e65728d3f0dbce064b/skills/content/character-sheet-simple/SKILL.md) encodes a fixed face/front-body/rear-body composition. Outfit replacement can be authorized independently of identity preservation; layout or style references are not promoted to identity references.

The generation dependency is explicit: in Codex it routes to the host imagegen workflow. In other hosts the operator must map that step to an available authorized backend. Reading these instructions does not establish support on a particular host or successful image-reference delivery.

## Important boundaries and unresolved questions

The correction limit prevents indefinite refinement but is a project interaction policy, not an experimentally selected optimum. Whether the image tool preserves successful panels is model-dependent. Optional and required content can compete for page space; the full entry resolves that by removing decoration or the optional view first.

The full and simple skills differ in failure delivery. A combined caller must retain that distinction rather than promise a prompt-only fallback for both. The study did not execute either path, inspect all examples visually or compare image consistency.

## Impact on appearance-design

Borrow reference-role separation and explicit preservation scope for later image handoff. Keep the existing text-first design work separate: this project mostly specifies how to package a chosen identity into a sheet, not how to reason through coordinated head/feature/full-hair alternatives.

A smaller adaptation is a concise neutral-identity description plus requested expression/pose changes. Adding all views, swatches and mandatory image QA to the current appearance workflow would change its agreed output. License inspected: [Apache-2.0](https://github.com/Saeyeon-developer/character-design-sheet/blob/3246a5331f65dccf5f4769e65728d3f0dbce064b/LICENSE); no third-party material was copied into our skill.
