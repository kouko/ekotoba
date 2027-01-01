# Plan: image-generate skill

Wave 1 — skill text: SKILL.md, references (request/capability, backends,
comfyui-package), templates (sidecar, manifest, run.py, README), tests.
Wave 2 — evidence: acceptance cases (capability refuse/degrade, estimate,
sidecar completeness, manifest check, cloud interface refusal), independent
review, fixes.
Wave 3 — ship: branch push, PR, report. No merge.

Risks: agent built-in tool capabilities vary by host (declare per host,
never assume); ComfyUI package unverified until run on maintainer PC.
