# Spec: design-flow skill

intent: 2027-01-01-design-flow-skill
pre-build-review: not-required — text contract only, no data or security surface

## Requirements
REQ-1 — Triggering
  WHEN a request concerns reusable/handed-off/multi-asset design or names brief/gate/decision-record, the skill shall engage; WHEN one-off casual, it shall not → Acceptance #1
REQ-2 — Gate verdicts
  WHEN a gate is reviewed, the skill shall return exactly one of PASS/CONCERNS/FAIL with unmet tests named → Acceptance #2
REQ-3 — Checkable criteria
  WHEN a brief is opened, success criteria shall be checkable statements, adjective criteria rejected or rewritten → Acceptance #3
REQ-4 — Independent review
  The skill text shall contain no unresolved contradiction found by independent review → Acceptance #4
REQ-5 — Delivery
  Loom artifacts shall ship in a new PR without merging and without touching PR #56/#57 → Acceptance #5

## Design decision
- Thin orchestration, enhancement layer not dependency — agent-decided, from 2026-12-31 research step 1.
- Hooks excluded this change — user-decided (scope stated by kouko via parent brief).

## Alternatives considered
- Caller hooks in every domain skill — deferred to PR #56 decision.
- Pure description triggering only — retained as current mechanism, tested by REQ-1 cases.

## Current state evidence
- Forward: plugin/skills/design-flow/SKILL.md on main e2862b9 (PR #55).
- Reverse: no domain skill calls it yet (hooks in PR #56, unmerged).
- Error: no verdict examples or file-location rules in current text.
- Data: brief/decision-record templates exist.
- Boundary: this change touches design-flow only plus loom docs and tests.

## UI flows
N/A — skill text contract, no UI surface.
