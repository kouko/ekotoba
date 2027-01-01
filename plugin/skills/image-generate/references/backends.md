# Backend declarations

Agent built-in backends are the image tools inside coding/chat agents.
Use only the current host's declaration; never borrow another host's
capabilities. A request naming a different host than the current one is
refused or rerouted with that statement.
Capabilities below follow public documentation where available; anything not
verified against a live host is marked unverified and declared false until
checked on that host.

## agent-builtin: Gemini

supports_seed: false. supports_lora: false. supports_reference: false (unverified on live host; public API accepts image input, identity carriage unchecked). supports_negative: false (no
negative field in the public API). supports_estimate: false in-agent;
state unknown. charge_unit: host subscription or API per-image.
Prompt may be revised by the tool; record revised_prompt.

## agent-builtin: Codex / OpenAI

supports_seed: false. supports_lora: false. supports_reference: false (unverified on live host; public API accepts image input, identity carriage unchecked). supports_negative: false (no negative field in the
public API). supports_estimate: false in-agent; state unknown.
charge_unit: host subscription or API per-image. Record revised_prompt
when the tool returns one.

## agent-builtin: Muse

supports_seed: false (unverified). supports_lora: false.
supports_reference: unverified, declare false until checked on host.
supports_negative: false (unverified). supports_estimate: false; state
unknown. charge_unit: host subscription.

## agent-builtin: Grok

supports_seed: false (unverified). supports_lora: false.
supports_reference: unverified, declare false until checked on host.
supports_negative: false (unverified). supports_estimate: false; state
unknown. charge_unit: host subscription.

## comfyui-package (connected, portable)

supports_seed: true. supports_lora: true. supports_reference: workflow-dependent,
declare in the package manifest. supports_negative: workflow-dependent.
supports_estimate: false; local resource note instead. charge_unit: local.
Execution happens on the user's machine; this skill emits the package and
records results when outputs return.

## Cloud backends (interface-only in this version)

Replicate, fal, Scenario, Layer: declared so requests can name them and be
refused with a clear statement. No API calls, no price figures, no account
assumptions until an adapter is implemented and verified.
