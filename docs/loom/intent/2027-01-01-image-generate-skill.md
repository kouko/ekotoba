---
originator: kouko
kind: product
status: confirmed 2027-01-01
needs-design: yes — new skill surface with backend capability and cost behaviour, no spec covers it
---

# Intent: image-generate skill

## Problem

prompt-compile produces prompts, but generation itself has no shared
discipline: each backend differs in seed, LoRA, reference, negative prompt
and pricing, and nothing records what was actually sent, what it cost, or
which model produced an image. Capability mismatches surface only after
paying, and results cannot be reproduced or audited.

## Proposed outcome

A backend-independent image-generate skill. Input is prompt-compile output.
Every generation goes through a GenerationRequest checked against the chosen
backend's declared capabilities, an estimate before execution, and a sidecar
record after. First version connects the agent built-in image tool and a
portable ComfyUI package; cloud adapters are interface-only.

## Acceptance

1. A GenerationRequest naming an unsupported capability is refused or
   explicitly degraded with the loss recorded, never silently dropped.
2. Every execution is preceded by an estimate (cost or local-resource note)
   shown before running; unknown price is stated as unknown, never invented.
3. Every delivered image has a complete sidecar: actual prompt, backend,
   model/version, seed if any, revised prompt if any, cost, timestamp.
4. The ComfyUI portable package contains manifest, UI and API workflow JSON,
   run.py and README, and no model files; manifest lists nodes, model files
   with source/hash/license.
5. Cloud backends (Replicate, fal, Scenario, Layer) are declared as
   interface-only and refused with that statement, not improvised.

## Constraints

- Skill files English only except proper nouns; no source lists in runtime files.
- Prices never hardcoded; estimate at runtime or state unknown.
- Merge is the maintainer's decision; deliver as PR.
