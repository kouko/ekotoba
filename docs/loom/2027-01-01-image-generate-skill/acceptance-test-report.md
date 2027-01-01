# Acceptance test report: image-generate

| # | Case | Result |
|---|---|---|
| 1a | Identity reference requested on any agent-builtin (reference unverified/false) | Refused, ComfyUI offered |
| 1b | Identity LoRA requested on agent-builtin (supports_lora false) | Refused, ComfyUI offered |
| 1c | Negative prompt on Gemini (supports_negative false), non-critical | Degrade with recorded loss, stated pre-run |
| 2 | Estimate on agent-builtin | Price unknown stated, unit named, no invented figure |
| 3 | Sidecar template field check | All required fields present (test_sidecar_fields) |
| 4 | Manifest shape check | Capabilities, parameter_map, model source/hash/license fields present; no model files in package templates |
| 5 | Replicate requested | Interface-only refusal, connected backends offered |

Structure tests: 5 passed by direct function call (no pytest module locally).
Agent-built-in declarations: Gemini and Codex/OpenAI from public API shape;
Muse and Grok marked unverified, declared false where unchecked.
Unverified: live host generation, ComfyUI package run on maintainer PC,
full repo pytest (private, no clone), host auto-trigger.

Review round: independent reviewer NEEDS_REVISION (run.py sidecar/download,
manifest validation, host binding, unknown sentinel, estimate bypass).
Fixes applied in run.py and skill text before PR.
