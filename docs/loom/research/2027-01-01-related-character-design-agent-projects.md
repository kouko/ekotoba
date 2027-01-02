---
title: "Related public agents and skills for character appearance design"
type: loom-research
status: concluded
created: 2027-01-01
updated: 2027-01-01
tags: [loom/research, appearance-design, agents, skills]
---

# Related public agents and skills for character appearance design

## Question and scope

Are there existing agent or skill projects serving a similar purpose to the planned appearance-design skill, and which mechanisms are worth examining before specifying its operation?

Preserve the confirmed complete, story-free appearance base with priority on coordinated head/face/full-hairstyle design, integrated alternatives, user selection and fixed-choice preservation, basic expressions and representative posture. Image generation remains a separate workflow. This is research, not authorization to install, execute third-party code, upload private material, generate images, or modify the skill.

## Method and rationale

Searched public project descriptions in English, Japanese, Korean, Simplified Chinese, Traditional Chinese and French. Representative queries included `GitHub "character design" "SKILL.md"`, `キャラクターデザイン AI エージェント skill GitHub`, `캐릭터 디자인 에이전트 스킬 GitHub`, `角色设计 智能体 skill GitHub 角色一致性`, and French/Traditional-Chinese agent/face/hair terms. Coverage is an accessible sample, not a market census or proof of regional absence. Directory entries were discovery leads; conclusions below use first-party repositories and original skill/reference text.

The installed skill-on-demand reader's offline inventory had no matching character-design search term. Its closest fixed art-bible entry returned `Source unavailable or invalid`, exit 1. That failed response was not used as evidence. The user's explicit request to research public agent/skill projects governs the broader discovery scope: general web search found candidates, and the GitHub connector read their original static files. No directory installation commands were executed. Reader failure returned no residual temporary path; its cleanup was not independently audited.

For each included public repository, resolved `main` through GitHub commit metadata, read the selected files at the resulting immutable commit, and read the license file. Where earlier mutable-file reads existed, their contents matched the pinned reads. The review concerns written mechanisms and scope; it does not establish that automatic selection, actual generation, visual checks or host integration work. Seven repositories were inspected; one commercial product is an adjacent reference, explicitly not an agent-skill equivalent.

No new vault scan was necessary: the immediately preceding read-only note pass addressed head-design methods rather than external-project adoption. No private note, local path or project document was included in an external query.

## Findings

### Comparison against the same target

| Project | Written operation and output | Useful overlap | Important mismatch or uncertainty |
|---|---|---|---|
| Nuyoah portrait character designer | Text-first face structure and makeup design; independent image prompts; optional image execution | Fixed/free features, conditional makeup, conflict handling and cast differentiation | Prompt deliverable; no inspected integrated full-hairstyle design mechanism or evidence of visual success |
| Saeyeon character-sheet / simple | Generate one reference image from brief/reference; preserve identity, inspect and selectively correct | Explicit reference roles, stable identity, bounded correction | Packages an appearance into images; not a conversational head-design knowledge system |
| Vibedgames character-design | Reuse fixed identity description while changing requested shot/expression/outfit | Stable appearance versus variable expression/pose; reference-based continuation | Image/video toolchain; emphasizes continuity rather than explaining initial face/hair choices |
| Pancat009 ai-avatar | Guided OC/persona design, story, prompts, roleplay and files | Concrete descriptions, selectable modes, persisted selected settings | Requires narrative and visual style; mandatory marks and seed-based identity claims conflict with our scope or lack evidence |
| AgentSkills game-character-design | Concept critique using silhouette, emphasis, gameplay and production context | Explicit design priorities and context-aware checks | Broad game-production checklist; little face/hair pairing detail in inspected files |
| Character IP Design | Concept/style alternatives, mascot design, verification and commercialization | Meaningfully different directions, separating concept from presentation | Brand/story/commercial scope; rigid symbol/detail rules are project prescriptions |
| Kara | Visual face controls, hairstyle menus, prompt building and agent-facing MCP tools | Concrete adjustable face parameters, head/hair controls and separate prompt/generation actions | App/tool backend; control exposure is not evidence of expert pairing or agent decision quality |

These projects establish that adjacent workflows exist. They do not establish an industry standard or measured advantage over our current workflow. Public availability, stars, fixture counts and test files are not evidence of professional adoption or artistic effectiveness.

### Closest method reference: Nuyoah

The inspected v0.2.1 entry separates decision rules, structural relationships, vocabulary, makeup adaptation, internal checks, sources and evaluation fixtures. It preserves specified anatomy when only makeup changes. Its structural reference separates genuine conflicts from combinations such as a round face with an austere impression. The check contract distinguishes text-record consistency from actual image identity. These are directly relevant mechanisms.

Its thresholds for cast differentiation and required facial regions are explicitly local heuristics. Its source note lists unverified recognition contributions and model behavior. Evaluation cases are review fixtures, not proof that routing or generation passed. The internal schema does not cover every described depth relationship. Full-hairstyle coordination was not established by the inspected entry and references; do not claim repository-wide absence based on this sample.

Borrowable idea: represent constraints and modification scope explicitly, consult only the relevant method, and return concrete relationship changes. Our current skill already preserves fixed choices and makes integrated proposals; the additional value is a more specific conflict taxonomy and conditional adaptation, not another proposal generator or new default questionnaire.

### Identity continuity and reference roles

Saeyeon's full sheet distinguishes identity references from layout references and asks for actual visual inspection plus a limited correction. Its simple skill is a different composition: face close-up and front/rear cropped body views, without expression grids or side views. These should not be merged into one claimed capability. Vibedgames separates a compact identity description from shot variables and lists what should not drift.

Borrowable idea: record neutral identity separately from the requested expression, pose or styling change, and keep reference roles distinct. These are useful later handoff boundaries. They do not add image generation or camera settings to the current text-only appearance output. A written check does not prove visual recognition.

### Approaches that would add unwanted work

Pancat009 requires broad personality/story and roleplay delivery. It also prescribes a distinguishing mark and presents fixed seeds as a route to identity retention without evidence inspected here. Those are not adopted. Character IP Design includes distinct concepts and style comparison, but its business intake, mandatory narrative, singular-symbol rules and numeric budgets are broader than an appearance base. No business, psychological or legal claims from those files were independently verified or adopted.

AgentSkills supplies useful high-level review concerns but not sufficient detailed head-design know-how. None of these broad workflows warrants replacing our existing appearance/character/costume responsibilities.

### Tool-assisted parameter exploration: Kara

The README describes direct face-shape/feature controls and hairstyle menus. Static MCP source defines menu discovery, prompt building and applying selections separately from image generation; it can therefore be driven by an agent. No server was started and no live control or image generation was exercised. These interfaces demonstrate an exposed control surface, not that an agent can choose a coherent head design or that providers obey it. Runtime compatibility, privacy claims, model listings, prices and tests reported by its README were not independently verified.

### Commercial adjacent reference: LTX Studio Elements

The official help page documents storing character references and reusing them by name. It distinguishes characters from style/object assets and documents model-dependent consistency limits. This supports the general pattern of reusable approved identity assets. It is a commercial image/video workspace feature, not a public text-first head-design agent or a reusable SKILL.md. Vendor claims were not tested and no commercial adoption survey was conducted.

## Evidence and revision register

All entries inspected on 2027-01-01. Pinned revisions are review snapshots, not claims that the same revision remains latest later.

| Project | Revision | Inspected entry and supporting files | License file read |
|---|---|---|---|
| Nuyoah | `99b9a2c90e5b09507c6a61b5c27b9e2740ddb63d` | [SKILL.md](https://github.com/nuyoah-ai-works/nuyoah-portrait-character-designer/blob/99b9a2c90e5b09507c6a61b5c27b9e2740ddb63d/SKILL.md); references: decision-rules, structure-and-compatibility, makeup-adaptation, check-contract, sources; evals/cases.json | [MIT](https://github.com/nuyoah-ai-works/nuyoah-portrait-character-designer/blob/99b9a2c90e5b09507c6a61b5c27b9e2740ddb63d/LICENSE) |
| Saeyeon | `3246a5331f65dccf5f4769e65728d3f0dbce064b` | [character-sheet entry](https://github.com/Saeyeon-developer/character-design-sheet/blob/3246a5331f65dccf5f4769e65728d3f0dbce064b/skills/content/character-sheet/SKILL.md); [simple entry](https://github.com/Saeyeon-developer/character-design-sheet/blob/3246a5331f65dccf5f4769e65728d3f0dbce064b/skills/content/character-sheet-simple/SKILL.md) | [Apache-2.0](https://github.com/Saeyeon-developer/character-design-sheet/blob/3246a5331f65dccf5f4769e65728d3f0dbce064b/LICENSE) |
| Vibedgames | `149b5b9f60b75bdec12a5377d25b62a5d172d023` | [character-design entry](https://github.com/kyh/vibedgames/blob/149b5b9f60b75bdec12a5377d25b62a5d172d023/skills/character-design/SKILL.md); references/anchor-system.md | [MIT](https://github.com/kyh/vibedgames/blob/149b5b9f60b75bdec12a5377d25b62a5d172d023/LICENSE) |
| Pancat009 | `ca4ee968db1ad27a3507cbfc378ee1ad5585e60f` | [SKILL.md](https://github.com/Pancat009/ai-avatar-skill/blob/ca4ee968db1ad27a3507cbfc378ee1ad5585e60f/SKILL.md), version metadata 3 | [MIT](https://github.com/Pancat009/ai-avatar-skill/blob/ca4ee968db1ad27a3507cbfc378ee1ad5585e60f/LICENSE) |
| AgentSkills | `33fb0443f69973c880fc85a35ff0fd1d1f5019a3` | [game-character-design entry](https://github.com/jeremylongworth-source/AgentSkills/blob/33fb0443f69973c880fc85a35ff0fd1d1f5019a3/skills/game-character-design/SKILL.md); readability checklist read on main, not separately pinned | [MIT](https://github.com/jeremylongworth-source/AgentSkills/blob/33fb0443f69973c880fc85a35ff0fd1d1f5019a3/LICENSE) |
| Character IP Design | `47024b560fcd741e1e23fe5693c68d75039e1aac` | [designing-character-ips entry](https://github.com/jacky-0218-lung/character-ip-design/blob/47024b560fcd741e1e23fe5693c68d75039e1aac/skills/designing-character-ips/SKILL.md), version 0.1.2; README | [Apache-2.0](https://github.com/jacky-0218-lung/character-ip-design/blob/47024b560fcd741e1e23fe5693c68d75039e1aac/LICENSE) |
| Kara | `2f1d86aa40a5ec8ab2263f9846bd019457fdef56` | [README](https://github.com/DashDashDesign/Kara/blob/2f1d86aa40a5ec8ab2263f9846bd019457fdef56/README.md); [static MCP source](https://github.com/DashDashDesign/Kara/blob/2f1d86aa40a5ec8ab2263f9846bd019457fdef56/mcp.js) | [MIT](https://github.com/DashDashDesign/Kara/blob/2f1d86aa40a5ec8ab2263f9846bd019457fdef56/LICENSE) |

Additional exact Nuyoah references: [structural relationships](https://github.com/nuyoah-ai-works/nuyoah-portrait-character-designer/blob/99b9a2c90e5b09507c6a61b5c27b9e2740ddb63d/references/structure-and-compatibility.md), [check contract](https://github.com/nuyoah-ai-works/nuyoah-portrait-character-designer/blob/99b9a2c90e5b09507c6a61b5c27b9e2740ddb63d/references/check-contract.md), [source limits](https://github.com/nuyoah-ai-works/nuyoah-portrait-character-designer/blob/99b9a2c90e5b09507c6a61b5c27b9e2740ddb63d/references/sources.md), [makeup adaptation](https://github.com/nuyoah-ai-works/nuyoah-portrait-character-designer/blob/99b9a2c90e5b09507c6a61b5c27b9e2740ddb63d/references/makeup-adaptation.md).

Commercial adjacent source: [LTX Studio, Introduction to Elements](https://help.ltx.io/hc/en-us/articles/33578393195922-Introduction-to-Elements), official help page displaying update 2026-05-06. The page was read; no account or feature was operated.

License labels report inspected repository files, not a full rights assessment of every image, dependency, model or output. No third-party source text or code was incorporated into our skill. Any later adaptation must preserve applicable notices and separately check the exact material being reused.

## Decision impact

The prior plan should not be described as an entirely novel mechanism: integrated exploration and fixed-choice preservation already exist locally, and external projects implement neighboring constraint, reference-role and continuity mechanisms. Retain those existing capabilities and deepen head-design methods selectively.

Recommend close reading of Nuyoah's constraint/conflict/adaptation organization for method design, and using Saeyeon/Vibedgames only for identity-versus-variation and later image-handoff boundaries. Kara is a possible future tool-integration reference, not a dependency needed for this text-first skill. Broad IP/persona workflows are useful counterexamples to unnecessary scope.

The smaller next design artifact can specify how an open head-design question selects a bounded method and returns integrated alternatives without changing fixed choices. It need not add a database, mandatory history/personality interview, full business process or image tool. This recommendation is based on static scope fit, not a demonstrated performance improvement. Detailed module layout and acceptance behavior remain later design work; no implementation is authorized by finding these examples.

## Limitations and open questions

- This review does not establish industry prevalence, studio adoption, artistic quality, maintenance reliability or end-user outcomes. Search visibility is not maturity.
- No included project was installed or executed, and no third-party tests, model calls or live UI flows ran. Static evaluation fixtures and authored checks are not observed passing behavior.
- No inspected source established the complete combination of evidence-backed face/full-hair coordination, interactive option selection, basic expression/posture design and ordinary text-base delivery with verified outcomes.
- Uninspected reference files may contain additional useful methods; absence claims are bounded to inspected files. Search-directory mirrors and same-name skills are not counted as separate implementations.
- Roleplay-oriented Character Skill Producer and narrative-only character-design-narrative surfaced as leads but were excluded from the close comparison because their stated task concerns behavior/story rather than head appearance. Their implementations were not audited.
- The failed art-bible reader request and transient web-page errors are access limits, not evidence that those projects lack relevant content. No fallback installation or execution was attempted.
- Source mechanisms are candidates for our design specification, not automatically adopted rules. Complete hairstyle coordination remains a particularly important unresolved method area.


## Individual project studies

The following fixed-revision studies separately examine rationale, module responsibilities, workflow, implementation and untested boundaries. They are source reviews, not execution or artistic-effectiveness reports.

- [Nuyoah: constraint-led portrait design and encoded checks](2027-01-01-project-nuyoah-theory-workflow-implementation.md)
- [Character Sheet Skills: identity references, sheet composition and correction](2027-01-01-project-character-sheet-theory-workflow-implementation.md)
- [Vibedgames: identity descriptions over a shared generation service](2027-01-01-project-vibedgames-theory-workflow-implementation.md)
- [Kara: parameterized face controls, prompt compilation and agent tools](2027-01-01-project-kara-theory-workflow-implementation.md)
- [Character IP Design: staged concept selection, symbol rules and evaluation tooling](2027-01-01-project-character-ip-theory-workflow-implementation.md)
- [AI Avatar: guided persona design, consistency parameters and file templates](2027-01-01-project-ai-avatar-theory-workflow-implementation.md)
- [Game Character Design: context-led concept direction and critique checklist](2027-01-01-project-game-character-theory-workflow-implementation.md)
