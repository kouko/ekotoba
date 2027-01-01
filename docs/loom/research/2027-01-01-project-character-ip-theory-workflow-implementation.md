---
title: "Character IP Design: staged concept selection, symbol rules and evaluation tooling"
type: loom-research
status: concluded
created: 2027-01-01
updated: 2027-01-01
tags: [loom/research, appearance-design, agents, implementation]
---

# Character IP Design: staged concept selection, symbol rules and evaluation tooling

## Question and method

What theory drives the project, how does it stage decisions, and what do its HTML/Python tools implement? Snapshot: `47024b560fcd741e1e23fe5693c68d75039e1aac`, skill metadata 0.1.2; inspected 2027-01-01. Read the entry, symbol/appeal/verification/output references, intake-form script and behavioral-eval runner/tests; sampled repository-checker structure. No generated art, model evaluation, form interaction or script execution occurred.

## Theoretical basis and boundaries

The project frames character IP as a commercial identity system. It proposes one dominant recognizable feature, quieter supporting elements, a selected visual style and variation that preserves identity. It uses famous mascots as analytical examples and invokes baby-schema/cuteness and shape-language ideas.

These are the author's synthesis and prescriptions. The inspected materials do not establish the numerical magnification, eye-size, color-area, detail-count or asymmetry thresholds as general industry standards. Named research or successful IP examples do not validate every local threshold. The project is optimized for branded mascots, not all human heads or deliberately ordinary appearance bases.

## Modular architecture

| Component | Responsibility | Implementation type |
|---|---|---|
| SKILL.md | Scope selection and staged work | Host-interpreted instructions |
| market/worldbuilding references | Positioning and character interior | Research/writing protocols |
| symbol, appeal and style references | Shape, emphasis, style and subtraction choices | Conditional heuristics and examples |
| verification/output references | Produce visual checks and deliverable files | Agent-authored artifacts plus visual judgment |
| intake-form.html | Collect and serialize a brief | Browser JavaScript; not a design engine |
| repository/bundle tools | Check/package source structure | Python maintenance tooling |
| run_evals.py | Generate run sheets and score supplied results | Does not call or judge a model independently |

## Operating workflow

| Stage | User-visible work | Decision dependency |
|---|---|---|
| Intake and scope | Brief; full IP versus quick mascot | Commercial goals determine breadth |
| Research/strategy | Positioning and narrative foundation | Full mode precedes drawing |
| Concept exploration | Different motif/body constructions | User selects a direction |
| Style comparison | Same concept in different visual styles | User selects style |
| Identity refinement | Chosen feature emphasis, subtraction and appeal | Project-specific identity rules |
| Verification | Silhouette, extension and color artifacts | Agent inspects actual artifacts |
| Delivery | SVG master, HTML design sheet and requested exports | Broader mode includes business material |

The source deliberately separates concept choice from style choice. This can expose whether alternatives differ in form or merely presentation. However its mandatory brand/narrative intake and commercialization extend well beyond our confirmed scope.

## Concrete implementation methods

[Intake serializer](https://github.com/jacky-0218-lung/character-ip-design/blob/47024b560fcd741e1e23fe5693c68d75039e1aac/skills/designing-character-ips/assets/intake-form.html#L134-L168) reads browser form values and creates a plain-text brief, including explicit defaults for missing fields. The buttons render that text and copy it to the clipboard. There is no model call or automatic art generation in this script.

[SVG and output conventions](https://github.com/jacky-0218-lung/character-ip-design/blob/47024b560fcd741e1e23fe5693c68d75039e1aac/skills/designing-character-ips/references/output-spec.md) specifies separately named body/symbol/face groups so the agent can edit variants, plus silhouette/extension/scene assets and a self-contained HTML design sheet. These are output constraints, not a bundled geometry generator. Renderers/conversion tools are supplied by the host environment.

[Verification procedures](https://github.com/jacky-0218-lung/character-ip-design/blob/47024b560fcd741e1e23fe5693c68d75039e1aac/skills/designing-character-ips/references/verification-tests.md) asks for actual black silhouettes, extension variants and grayscale/hue-swapped comparisons. Artifact creation supports inspection, but a practical recognition proxy does not prove one-second audience recognition, infinite extensibility or legal distinctness. Its special handling of facial/color symbols acknowledges that not every identity carrier survives black fill.

[Evaluation runner](https://github.com/jacky-0218-lung/character-ip-design/blob/47024b560fcd741e1e23fe5693c68d75039e1aac/tools/run_evals.py) loads scenario JSON, creates per-model run sheets and blank behavior results, then scores supplied outcomes for missing scenarios, wrong trigger state and unmet behavior. It explicitly leaves the model call to the operator. `score` aggregates a filled result file; it does not examine model transcripts or images.

[Runner tests](https://github.com/jacky-0218-lung/character-ip-design/blob/47024b560fcd741e1e23fe5693c68d75039e1aac/tests/test_run_evals.py) check generated sheets/templates, preserving existing result files and scorer failure cases. They are tests of the evaluation machinery, not evidence that the character-design process passed real model trials. The inspected repository checker contains frontmatter/plugin/link checks; it is not a visual identity checker.

## Theory-to-practice tensions

The single-symbol method can help a narrow mascot brief, but it can also overconstrain an appearance base where recognition depends jointly on face, hair and fixed accessories. Default asymmetry, warmth, mouth and color requirements should not override a user's deliberate symmetry, muted palette or feature omission. A method illustrated with famous characters must not be treated as authorization to reproduce their designs.

The project shows artifacts and asks for visible verdicts, which is stronger than claiming visual success from text alone. It still relies on a host model/human to apply that judgment. A few approved poses cannot establish an unlimited generalization claim.

## Relevance and limits

Borrow separating conceptual differences from stylistic differences and retaining non-selected directions. Our existing integrated proposal workflow already covers meaningful alternatives; it needs better methods, not this entire business process.

Sources inspected: [entry](https://github.com/jacky-0218-lung/character-ip-design/blob/47024b560fcd741e1e23fe5693c68d75039e1aac/skills/designing-character-ips/SKILL.md), [symbol theory](https://github.com/jacky-0218-lung/character-ip-design/blob/47024b560fcd741e1e23fe5693c68d75039e1aac/skills/designing-character-ips/references/super-symbol.md), [appeal rules](https://github.com/jacky-0218-lung/character-ip-design/blob/47024b560fcd741e1e23fe5693c68d75039e1aac/skills/designing-character-ips/references/appeal.md), and the connected files above. License inspected: [Apache-2.0](https://github.com/jacky-0218-lung/character-ip-design/blob/47024b560fcd741e1e23fe5693c68d75039e1aac/LICENSE).

Original scientific, market and legal claims were not revalidated; no legal conclusions are adopted. No runtime, automatic routing, visual recognition or commercial outcome was established. Source structure and test definitions are evidence of design intent and implementation, not effectiveness.
