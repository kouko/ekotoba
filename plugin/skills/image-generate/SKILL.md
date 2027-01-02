---
name: image-generate
description: Generates images from prompt-compile output through a backend-independent GenerationRequest checked against declared backend capabilities (supports_seed, supports_lora, supports_reference, supports_negative, supports_estimate), with an estimate before execution and a sidecar record for every delivered image. First version connects the agent built-in image tool and a portable ComfyUI package; cloud backends are interface-only. Use for requests such as "generate this prompt", "render the compiled prompt", "make a ComfyUI package for this". It never writes or rewrites prompts itself, never invents prices, and never silently drops an unsupported capability.
---

# image-generate

Execution discipline for image generation. prompt-compile owns the prompt;
this skill owns the request, the capability check, the estimate, and the
record of what actually ran.

## Input contract

Accept prompt-compile output: prompt text, dialect and family, negative
prompt if any, mapping table, coverage result, open fields. If coverage is
below 100% or open fields affect identity, stop and return to prompt-compile
instead of generating. Never edit the prompt here; a prompt problem goes
back to prompt-compile.

## Step 1 - GenerationRequest and capability check

Only two backend kinds are connected: the current host's agent-builtin tool
and comfyui-package. Any other backend name (cloud services, direct APIs,
other hosts) is refused here, before capability check or estimate, with the
connected options offered.

Build the request (`references/request-and-capability.md`): prompt, negative,
backend, model, seed, reference images, LoRA list, size, count. Check every
requested capability against the backend declaration
(`references/backends.md`):

- Identity-critical mismatch (reference or LoRA carrying identity, seed
  required for a reproducibility claim): refuse, name the missing capability,
  offer a backend that has it.
- Non-critical mismatch (negative prompt on a backend without one): degrade
  only with the loss recorded in the sidecar and stated to the user before
  running.
- Never silently drop, substitute, or approximate a capability.

## Step 2 - Estimate before execution

Show the estimate and wait for confirmation on any paid or long-running
execution: amount when the backend can estimate, otherwise state price
unknown and the unit it charges by. Local ComfyUI shows a resource note
(model, expected VRAM class, count) instead of money. Prices are never
hardcoded in this skill; they are read at runtime or stated unknown.

## Step 3 - Execute

- `agent-builtin`: call the host image tool with the prompt verbatim. Record
  any revised prompt the tool returns; a revised prompt is a fact to record,
  not an edit to hide.
- `comfyui-package`: emit the portable package
  (`references/comfyui-package.md`) for the user's machine; do not claim an
  image exists until outputs return.

Request id is recorded for audit; neither connected backend accepts an
idempotency key, so a retry after an uncertain timeout may double-generate.
State that risk before retrying instead of promising idempotency. Download and archive outputs immediately;
a remote URL is not delivery.

## Step 4 - Sidecar and delivery

Every delivered image gets a sidecar (`templates/sidecar.json`) beside it:
request id, actual prompt sent, revised prompt if any, backend, model and
version, seed or null, reference/LoRA used, degradations, estimate, actual
cost, local note, timestamp, output file. Unknown values are the string
"unknown", never null or empty; null means not applicable. One sidecar per
image, including count above one. An image without a complete
sidecar is not delivered; state what is missing instead.

## Failure routing

Classify failures before retrying: capability (back to Step 1), prompt
(back to prompt-compile), backend transient (retry once with same request
id), quota or auth (stop and report), content refusal (report verbatim,
never rewrite the prompt to evade). QA of the image content is a separate
later step; this skill records, it does not judge.
