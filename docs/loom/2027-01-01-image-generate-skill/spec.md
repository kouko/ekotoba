# Spec: image-generate skill

## Requirements

- REQ-1 (Acceptance 1): GenerationRequest fields and capability declaration
  (supports_seed/lora/reference/negative/estimate); mismatch handling:
  refuse when the capability is identity-critical, degrade with recorded
  loss otherwise, always state which.
- REQ-2 (Acceptance 2): Estimate step before execution for every backend;
  paid backends show amount or unknown; local shows resource note.
- REQ-3 (Acceptance 3): Sidecar template with required fields; incomplete
  sidecar means not delivered.
- REQ-4 (Acceptance 4): ComfyUI portable package shape and manifest checks;
  parameter injection by node title; models never bundled.
- REQ-5 (Acceptance 5): Cloud adapters interface-only in v1.

## Out of scope

Cloud adapter implementation, visual QA loop, LoRA training, prompt writing
(prompt-compile owns it), Midjourney/Pony dialects.

## Decisions

- Two backends first (agent built-in, ComfyUI package) because they need no
  new accounts; cloud interface fixed now so later adapters slot in.
- Sidecar is JSON beside the image, human-readable, append-only per image.
