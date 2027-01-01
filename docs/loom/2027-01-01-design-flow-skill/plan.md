# Plan: design-flow skill (loom re-run)

## Questions asked
- none (scope fixed by kouko instruction to re-run loom flow)

## Wave 1 — evidence
- T1 acceptance cases (trigger/gate/criteria) via independent tester — acceptance: 1,2,3
  Files: evidence in acceptance-test-report.md; Test: 15 cases; Risk: text judgement only, not host triggering.
- T2 independent review — acceptance: 4
  Files: SKILL.md, templates; Test: reviewer verdict; Risk: same-family reviewer.

## Wave 2 — build
- T3 fix findings in SKILL.md/templates, add tests/test_design_flow.py structural checks — acceptance: 1,2,3,4
  Files: plugin/skills/design-flow/**, tests/test_design_flow.py; Test: pytest structural; Risk: repo suite not runnable locally (no clone).

## Wave 3 — ship
- T4 PR with loom docs, no merge — acceptance: 5
  Files: docs/loom/**; Test: PR created; Risk: none.

## Risks
- Installed-host auto-triggering not verified; description cases are text routing only.
