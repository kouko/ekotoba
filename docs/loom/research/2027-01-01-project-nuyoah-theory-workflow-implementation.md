---
title: "Nuyoah: constraint-led portrait design and encoded checks"
type: loom-research
status: concluded
created: 2027-01-01
updated: 2027-01-01
tags: [loom/research, appearance-design, agents, implementation]
---

# Nuyoah: constraint-led portrait design and encoded checks

## Question and evidence conditions

How does this project turn a brief into face/makeup choices, preserve selected identity, and check the result? Sufficient evidence means following its instructions into the actual checker and exporter, not treating its README or test fixtures as a successful execution.

Snapshot: `99b9a2c90e5b09507c6a61b5c27b9e2740ddb63d`, skill metadata v0.2.1, inspected 2027-01-01. Method: static document and connected-code inspection. No third-party program, model call, export or test was executed. This is a deeper follow-up to the [project comparison](2027-01-01-related-character-design-agent-projects.md).

## Theoretical basis and its status

The project's organizing idea is that a face is a set of interacting structural relationships, with makeup and expression as separate presentation controls. This is a constraint-led design approach, our classification of its written method, not a claim that it implements a formal solver. Its structural priority levels are author heuristics. The source note cites artist construction guidance and cosmetics advice, but explicitly leaves recognition contributions, difference thresholds and image adherence unverified.

It distinguishes contradictions on one attribute from intentional combinations across layers: an unchanged round face can have an austere presentation; a naturally downward eye corner can coexist with upward eyeliner. Reference observations also remain separate from invented design. This supplies conditional operations rather than one face for each personality label.

## Architecture and responsibility

| Component | Responsibility | Actual mechanism |
|---|---|---|
| Entry and decision rules | Choose text versus explicitly requested image work; collect fixed/free choices | Markdown instructions interpreted by the host model |
| Structural and makeup references | Select relative form and adapt makeup without silently changing anatomy | Conditional prose, examples and tables |
| Lexicon | Supply concrete candidate descriptions | Static vocabulary; no vector retrieval or random sampler inspected |
| Check contract and checker | Validate encoded internal records | Canonical discrete axes, locks, identity and pairwise comparison |
| GPT exporter | Derive instructions, knowledge and config from selected source files | Concatenation, hashes and filesystem writes |
| Unit tests and eval cases | Describe mechanical and model-behavior expectations | Python tests plus separate review fixtures; not observed passing runs |

## Written operating workflow

| Stage | Input and action | Output / boundary |
|---|---|---|
| Interpret request | Determine requested action and keep fixed/open features | Text is default; tool availability alone does not select image work |
| Construct candidates | Select compatible relative structure, then makeup/expression | The language model authors candidates; no automatic candidate-search algorithm in the checker |
| Normalize complex work | Map values into the internal plan when needed | Discrete record separate from user-facing prose |
| Check and repair | Check locks, exact identity or roster differences | Repair free choices; report insufficient freedom rather than changing locks |
| Deliver | Compress selected relationships into an independent prompt | Prompt text; optional real-image inspection is a separate operation |
| Export, if requested | Read the same source-rule files | Derived GPT files; export is not a live GPT update |

## Implementation findings

[Checker entry, parsing and results](https://github.com/nuyoah-ai-works/nuyoah-portrait-character-designer/blob/99b9a2c90e5b09507c6a61b5c27b9e2740ddb63d/scripts/check_design.py#L130-L143) loads one JSON file, rejects duplicate keys through `unique_keys`, and returns JSON with exit status. [Axis schema and validation](https://github.com/nuyoah-ai-works/nuyoah-portrait-character-designer/blob/99b9a2c90e5b09507c6a61b5c27b9e2740ddb63d/scripts/check_design.py#L8-L53) defines 16 axes in six groups; unsupported keys/values fail. `distinct` and `identity` require complete axes, while `single` and `related` can retain partial information.

[Locks and identity](https://github.com/nuyoah-ai-works/nuyoah-portrait-character-designer/blob/99b9a2c90e5b09507c6a61b5c27b9e2740ddb63d/scripts/check_design.py#L97-L106) compares supplied records against global/local locks and an identity reference. [Makeup and all-pairs comparison](https://github.com/nuyoah-ai-works/nuyoah-portrait-character-designer/blob/99b9a2c90e5b09507c6a61b5c27b9e2740ddb63d/scripts/check_design.py#L107-L128) compares four makeup strings exactly and uses every character pair. A group changes once even if several eye subfields change. Its default distinctness rule requires four changed groups, including two of face/eyes/nose. These are project thresholds, not measured perceptual distances.

The checker neither reads the prompt semantically nor observes an image. It does not encode hair shape, cheekbone depth, skin or the whole makeup vocabulary. An image-request boolean is an executor-supplied assertion; it does not independently interpret consent. Passing its records cannot establish that generated text or pixels follow them.

[Exporter](https://github.com/nuyoah-ai-works/nuyoah-portrait-character-designer/blob/99b9a2c90e5b09507c6a61b5c27b9e2740ddb63d/scripts/export_gpt.py#L8-L54) composes three rule documents into instructions, two knowledge documents into another file, configuration and a hash manifest. It rejects an output directory inside the source tree. It writes files, not an application session; the limit check is a literal string-length check in that snapshot. No live platform-limit or deployment claim was tested.

[Unit-test definitions](https://github.com/nuyoah-ai-works/nuyoah-portrait-character-designer/blob/99b9a2c90e5b09507c6a61b5c27b9e2740ddb63d/tests/test_design.py) cover all-pair comparison, group counting, lock/identity failures, malformed axes and export contents. [Model-review fixtures](https://github.com/nuyoah-ai-works/nuyoah-portrait-character-designer/blob/99b9a2c90e5b09507c6a61b5c27b9e2740ddb63d/evals/cases.json) explicitly describe review fixtures, not automatic routing success.

## Theory-to-practice gap and relevance

This is the strongest inspected example for explicit constraints and conflict classification. The smallest useful adaptation is method records plus existing fixed/open-choice handling, not importing its scoring threshold or requiring a new JSON form for every user. Our appearance skill already preserves choices; the extra contribution is more detailed conditions and narrower repair rules.

It does not establish a complete head-and-full-hairstyle coordinator or a validated aesthetic judge. Its vocabulary offers only limited hair assistance. The exporter also does not prove that knowledge retrieval or model behavior succeeds in a deployed GPT.

## Sources and limitations

Core documents inspected: [entry](https://github.com/nuyoah-ai-works/nuyoah-portrait-character-designer/blob/99b9a2c90e5b09507c6a61b5c27b9e2740ddb63d/SKILL.md), [decision rules](https://github.com/nuyoah-ai-works/nuyoah-portrait-character-designer/blob/99b9a2c90e5b09507c6a61b5c27b9e2740ddb63d/references/decision-rules.md), [structure](https://github.com/nuyoah-ai-works/nuyoah-portrait-character-designer/blob/99b9a2c90e5b09507c6a61b5c27b9e2740ddb63d/references/structure-and-compatibility.md), [makeup adaptation](https://github.com/nuyoah-ai-works/nuyoah-portrait-character-designer/blob/99b9a2c90e5b09507c6a61b5c27b9e2740ddb63d/references/makeup-adaptation.md), [lexicon](https://github.com/nuyoah-ai-works/nuyoah-portrait-character-designer/blob/99b9a2c90e5b09507c6a61b5c27b9e2740ddb63d/references/lexicon.md), [check contract](https://github.com/nuyoah-ai-works/nuyoah-portrait-character-designer/blob/99b9a2c90e5b09507c6a61b5c27b9e2740ddb63d/references/check-contract.md), [source boundaries](https://github.com/nuyoah-ai-works/nuyoah-portrait-character-designer/blob/99b9a2c90e5b09507c6a61b5c27b9e2740ddb63d/references/sources.md), [acceptance/export guidance](https://github.com/nuyoah-ai-works/nuyoah-portrait-character-designer/blob/99b9a2c90e5b09507c6a61b5c27b9e2740ddb63d/references/acceptance-and-gpt.md). License file inspected: [MIT](https://github.com/nuyoah-ai-works/nuyoah-portrait-character-designer/blob/99b9a2c90e5b09507c6a61b5c27b9e2740ddb63d/LICENSE).

Original artistic/brand references were not independently revalidated in this project study. No claims about medical truth, studio adoption, host routing, visual recognition or improved design quality follow from this static review. No source text or code was incorporated into our skill.
