# GenerationRequest and capability declaration

## GenerationRequest fields

| Field | Required | Notes |
|---|---|---|
| request_id | yes | Stable per intended generation; retries reuse it |
| prompt | yes | Verbatim from prompt-compile |
| negative_prompt | no | Only sent when backend supports_negative |
| backend | yes | agent-builtin / comfyui-package / cloud name |
| model | yes | Name and version when known |
| seed | no | Requesting one requires supports_seed |
| reference_images | no | Requires supports_reference |
| loras | no | Each with name and weight; requires supports_lora |
| size, count | yes | Count multiplies estimate |

## Capability declaration shape

Each backend declares booleans: supports_seed, supports_lora,
supports_reference, supports_negative, supports_estimate, plus charge_unit
(per-image / per-second / compute-units / local) and notes. Unknown
capability is declared false, never assumed true.

## Mismatch decision

Identity-critical: reference or LoRA named as identity carrier in the
mapping table, or seed behind a reproducibility claim. Refuse.
Otherwise degrade with recorded loss and pre-run statement. When unsure
whether identity-critical, treat as critical and ask.
