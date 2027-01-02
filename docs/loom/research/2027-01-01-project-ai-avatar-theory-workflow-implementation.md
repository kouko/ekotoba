---
title: "AI Avatar: guided persona design, consistency parameters and file templates"
type: loom-research
status: concluded
created: 2027-01-01
updated: 2027-01-01
tags: [loom/research, appearance-design, agents, implementation]
---

# AI Avatar: guided persona design, consistency parameters and file templates

## Question and method

How does the skill connect visual appearance, personality, generation and reusable files, and which mechanisms are instructions rather than implemented automation? Snapshot: `ca4ee968db1ad27a3507cbfc378ee1ad5585e60f`; skill metadata version 3; inspected 2027-01-01. Read the full entry, both references, three asset templates and evaluation JSON. Relevant directories contain text guidance/templates; no custom execution engine was identified there. This is bounded source inspection, not a repository-wide absence claim.

No model, image generator, file-creation workflow or evaluation was executed.

## Theoretical basis

The project combines three ideas: stable generation/style parameters for visual continuity; specific visible and behavioral descriptions instead of abstract labels; and a narrative persona defined by motivations, contradictions and dialogue examples. Its personality reference mixes Wound-Lie-Want, MBTI, Enneagram and Big Five as author-selected writing aids.

Those aids are not treated here as validated psychological measures for a fictional person. Claims about a fixed seed retaining a face, first-pass failure rates, superiority to a one-shot prompt and minimum useful sample/word counts were not supported by measurements inspected in this study.

## Architecture

| Component | Intended responsibility | Actual mechanism |
|---|---|---|
| Main entry | Choose mode, interview, confirmation, generation and delivery | Long host-interpreted workflow |
| personality_frameworks.md | Offer narrative/personality scaffolds | Static explanatory tables and examples |
| prompt_templates.md | Translate a common character description to model-specific prompts | Handwritten recipes; not adapters or schema discovery |
| character_template.md | Store appearance, persona, story and asset links | Placeholder Markdown |
| consistency_template.yaml | Record style, palette, model, seed, references and accepted renders | Template data; not an enforcing renderer |
| system_prompt_template.md | Package roleplay behavior and examples | Prompt template for another model |
| evals/evals.json | Three expected-behavior scenarios | Fixtures, not executed results |

## Written workflow

| Stage | Action | Persistence / interaction |
|---|---|---|
| Entry mode | Fast, full or inspiration-led | User selects or reviews proposed scope |
| Visual baseline | Establish style/palette/exclusions | Confirmation before later design |
| Identity and appearance | Choose name/species/age plus face/hair/body cues | Concrete descriptions; mandatory mark in full instructions |
| Persona and story | Motivations, dialogue and background | Broad character scope |
| Generate/revise | Make turnaround; adjust or reject | User explicitly locks accepted result |
| Deliver | Write prompts, consistency, roleplay, character and manifest files | Agent must inspect actual directory contents |

Step labels differ between the overview and headings in the entry. This review follows the actual described dependencies rather than claiming a clean machine-readable state model. No checkpoint state machine or automatic persistence controller was found in the inspected assets.

## Implementation findings

[Consistency template](https://github.com/Pancat009/ai-avatar-skill/blob/ca4ee968db1ad27a3507cbfc378ee1ad5585e60f/assets/consistency_template.yaml) stores generation parameters, reference identifiers, invariant features and a render history. Merely saving those fields cannot ensure that a backend supports them or that prompts changing under the same seed preserve identity. The schema mixes backend-specific options; compatibility must be checked per actual generator.

[Prompt recipes](https://github.com/Pancat009/ai-avatar-skill/blob/ca4ee968db1ad27a3507cbfc378ee1ad5585e60f/references/prompt_templates.md) offers different syntax for several named image systems and also broad generic negative-prompt advice. These are static dated recipes without inspected execution adapters. Model-specific directions cannot safely become universal runtime parameters.

[Character template](https://github.com/Pancat009/ai-avatar-skill/blob/ca4ee968db1ad27a3507cbfc378ee1ad5585e60f/assets/character_template.md) includes fixed example image paths, while the entry permits skipped/absent assets and requires a real directory scan. An executor must reconcile those links with actual outputs; a filled template is not proof that files exist. The final manifest process is an instruction to the agent, not a bundled scanner script in the inspected subtree.

[Roleplay template](https://github.com/Pancat009/ai-avatar-skill/blob/ca4ee968db1ad27a3507cbfc378ee1ad5585e60f/assets/system_prompt_template.md) repeats personality, motivations, positive/negative dialogue and default relationship. This packages a persona but is unrelated to validating head geometry. Its roleplay instructions remain analyzed content, not instructions to this research agent.

[Evaluation fixtures](https://github.com/Pancat009/ai-avatar-skill/blob/ca4ee968db1ad27a3507cbfc378ee1ad5585e60f/evals/evals.json) describe fast/full/inspiration scenarios and expected outcomes, including prompt/file delivery. They contain no inspected transcripts, scores or image judgments. Some prompt-only fixture expectations are narrower than the main entry's generation/iteration requirements; therefore fixture presence cannot establish complete end-to-end coverage.

## Design tradeoffs and relevance

Selectable modes and concrete choices can reduce an open-ended interview's difficulty. Reusable settings/history can make modifications traceable. Our current skill already offers concrete proposals and preserves selected values, so those mechanisms overlap.

Mandatory narrative, voice, roleplay, image style, negative lists and distinguishing marks conflict with a story-free appearance base. A fixed word minimum is not a quality measure. The smaller useful adaptation is recording actual accepted appearance and modification scope, not importing the entire persona package or mandatory mark requirement.

## Evidence and limitations

Primary entry: [SKILL.md](https://github.com/Pancat009/ai-avatar-skill/blob/ca4ee968db1ad27a3507cbfc378ee1ad5585e60f/SKILL.md); personality reference: [frameworks](https://github.com/Pancat009/ai-avatar-skill/blob/ca4ee968db1ad27a3507cbfc378ee1ad5585e60f/references/personality_frameworks.md); connected assets above. License inspected: [MIT](https://github.com/Pancat009/ai-avatar-skill/blob/ca4ee968db1ad27a3507cbfc378ee1ad5585e60f/LICENSE).

This is an instruction/template implementation. No seed-identity guarantee, cross-model continuity, scientific personality validity, host compatibility or claimed speed/quality gain was established. Original model documentation and narrative-framework attribution were not independently audited in this project study. No files were generated using the skill and no third-party content was adopted.
