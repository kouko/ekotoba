---
title: "Vibedgames: identity descriptions over a shared generation service"
type: loom-research
status: concluded
created: 2027-01-01
updated: 2027-01-01
tags: [loom/research, appearance-design, agents, implementation]
---

# Vibedgames: identity descriptions over a shared generation service

## Question and method

How does character-design separate stable appearance from changeable shots, and how does its generation request reach execution? Snapshot: `149b5b9f60b75bdec12a5377d25b62a5d172d023`, inspected 2027-01-01. Method: read the character entry/anchor system and base generation instructions, then trace the image CLI into typed routing, job submission and result handling. This is a selected image-path source review, not a whole-monorepo audit.

No login, upload, paid request, model generation, CLI command or test was executed. The code evidence describes this revision, not an installed release.

## Theoretical basis

The project treats continuity as repeated stable identity plus explicitly variable scene, expression, pose or permitted outfit changes. A text identity description is suitable for exploration; an approved image and edit/reference workflow are recommended when continuity matters more. This is an author-designed escalation strategy, not an empirical identity guarantee.

The character skill mainly protects an identity across outputs. It does not supply a detailed face/full-hair selection method or a geometric compatibility solver.

## Architecture

| Layer | Responsibility | Source mechanism |
|---|---|---|
| Character skill | Choose stable traits and requested variations | Markdown entry plus anchor/prompt references |
| Model/generate guidance | Choose task-compatible endpoints and inspect inputs | Shared skill contracts |
| CLI | Parse/normalize input, upload local references, submit and download | TypeScript commands and shared media helpers |
| Service | Select typed image route or named endpoint; authenticate and submit | oRPC handlers and provider queue forwarding |
| Provider | Generate model output | External backend, not verified here |
| Agent/user | Inspect identity drift and accept or revise | No semantic identity checker in the traced image request path |

## Written workflow and connected implementation

| Operation | What the source does | What it does not prove |
|---|---|---|
| Establish identity | Entry and anchor reference describe stable face/hair/build/marks | A prompt contains all true or sufficient identity cues |
| Request variation | Separate shot variables from stable description | The image model will preserve them |
| Select route | Typed image command versus arbitrary endpoint run | Identical provider behavior across both |
| Submit | Validate typed input and forward model parameters | Semantic design validity |
| Follow job | Return request ID or poll completion and fetch result | That a completed asset is visually acceptable |
| Download | Save result media and return actual local paths | A successful recognition comparison |

[CLI image command](https://github.com/kyh/vibedgames/blob/149b5b9f60b75bdec12a5377d25b62a5d172d023/apps/cli/src/commands/generate.ts#L671-L736) reads typed media input, uploads local-file inputs through a callback, validates schema and calls `client.generate.image`. The service's [image handler](https://github.com/kyh/vibedgames/blob/149b5b9f60b75bdec12a5377d25b62a5d172d023/packages/service/src/generate/media-router.ts#L28-L49) selects text-to-image versus edit based on whether `image_urls` is supplied, merges options with explicit fields and delegates to `runModel`.

[Queue submit and response](https://github.com/kyh/vibedgames/blob/149b5b9f60b75bdec12a5377d25b62a5d172d023/packages/service/src/generate/generate-router.ts#L499-L534) requires an upstream request ID and returns endpoint, ID, status and optional result. If polling fails after submission, the error retains the ID and tells the caller to follow that job. [Authenticated forwarding](https://github.com/kyh/vibedgames/blob/149b5b9f60b75bdec12a5377d25b62a5d172d023/packages/service/src/generate/generate-router.ts#L314-L415) forwards provider requests, reserves/settles accounting and keeps accounting errors separate from a received provider response. No claims about actual balances or billing correctness were tested.

[Completion and downloads](https://github.com/kyh/vibedgames/blob/149b5b9f60b75bdec12a5377d25b62a5d172d023/apps/cli/src/commands/generate.ts#L212-L266) returns an ID for async work, otherwise waits and optionally downloads. [Client polling](https://github.com/kyh/vibedgames/blob/149b5b9f60b75bdec12a5377d25b62a5d172d023/apps/cli/src/lib/media-poll.ts) distinguishes completion, failure/cancellation and deadline expiry. [Upload helper](https://github.com/kyh/vibedgames/blob/149b5b9f60b75bdec12a5377d25b62a5d172d023/apps/cli/src/lib/media-upload.ts) obtains an upload slot, sends the local file and returns its URL. Those operations are real code paths, not a character-specific consistency algorithm.

The named-endpoint `run` path has a separate provider-selection branch in [run provider selection](https://github.com/kyh/vibedgames/blob/149b5b9f60b75bdec12a5377d25b62a5d172d023/apps/cli/src/commands/generate.ts#L294-L323). Do not infer that a user preference affecting that branch also reroutes the typed `image` command. The inspected typed path reaches the service directly.

## Data and state

The reusable identity description lives in agent context and prompts; the traced service request contains prompt/reference/options, not an enforced facial-identity object. Job state is separate: endpoint/request IDs and provider status recover long-running work. A stable job ID solves recovery, not visual identity.

The anchor reference includes style and signature wardrobe as well as anatomy. Our story-free base should not inherit fixed clothing or shot/camera fields into its ordinary appearance rows.

## Applicability and limits

Borrow the separation of stable traits from allowed changes, and the distinction between generation success and visual acceptance. Its shared execution layer is appropriate to a media service but unnecessary for the existing text-only skill. The smaller design extension uses current proposal/refinement with method guidance; a remote queue, paid account and backend catalog add no evidence about choosing a head.

Inspected skill evidence: [character entry](https://github.com/kyh/vibedgames/blob/149b5b9f60b75bdec12a5377d25b62a5d172d023/skills/character-design/SKILL.md), [anchor system](https://github.com/kyh/vibedgames/blob/149b5b9f60b75bdec12a5377d25b62a5d172d023/skills/character-design/references/anchor-system.md), [prompt patterns](https://github.com/kyh/vibedgames/blob/149b5b9f60b75bdec12a5377d25b62a5d172d023/skills/character-design/references/prompt-patterns.md), [base generation instructions](https://github.com/kyh/vibedgames/blob/149b5b9f60b75bdec12a5377d25b62a5d172d023/skills/generate/SKILL.md). License inspected: [MIT](https://github.com/kyh/vibedgames/blob/149b5b9f60b75bdec12a5377d25b62a5d172d023/LICENSE).

Actual host routing, input uploads, model quality, deployed endpoints, full credit accounting and production continuity remain untested. Other media branches were not assessed. No third-party material was adopted.
