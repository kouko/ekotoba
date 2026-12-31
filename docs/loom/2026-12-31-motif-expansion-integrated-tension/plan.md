# Integrated motif proposals and diagnostic repair — plan
intent: 2026-12-31-motif-expansion-integrated-tension@bdbf6d6
spec: docs/loom/2026-12-31-motif-expansion-integrated-tension/spec.md@dc2f86c
charter: 1.1

## Task DAG

### Wave 0 — Preserve the old contract and establish comparison cases

**W0-01 Baseline behavior evidence** after: none acceptance: 5
- Files: docs/loom/2026-12-31-motif-expansion-integrated-tension/evidence/
- Test: A5 positive: red-umbrella-baseline; boundary: eyepatch-baseline. Execute retained prompts against the original skill before functional edits.
- Risk: agent-decided — REQ-5 uses actual textual runs, not image claims. Preserve the original snapshot. One pilot run per case is descriptive evidence, not a statistical improvement estimate.

### Wave 1 — Implement and exercise the integrated loop

**W1-01 Shared proposal contract and bounded self-check** after: W0-01 acceptance: 1, 2, 3, 4
- Files: plugin/skills/motif-expansion/SKILL.md (entry), tests/test_motif_expansion.py, README.md, plugin/skills/costume-design/SKILL.md
- Test: A1 positive: integrated-scopes; boundary: optional-contrast. A2 positive: repair-and-recheck; boundary: stop-with-issue. A3 positive: strength-comparison; boundary: fixed-plain. A4 positive: recall-preserved; boundary: nonvisual-unavailable.
- Risk: agent-decided — REQ-1–4 replace exclusive lanes, not caller ownership. Preserve tests/test_motif_expansion.py source, delegation, sampling, optional-contrast and fallback cases; widen coverage to category proposals. Repair obsolete section anchors without dropping exercised behaviors.

**W1-02 First-increment behavior checkpoint** after: W1-01 acceptance: 2, 3, 5
- Files: docs/loom/2026-12-31-motif-expansion-integrated-tension/evidence/
- Test: A2 positive: repair-and-recheck; boundary: already-sufficient. A3 positive: strong-trial; boundary: fixed-strength. A5 positive: red-umbrella-after; boundary: eyepatch-retained.
- Risk: agent-decided — First-increment results establish loop behavior only. Keep prompts matched to baseline; explicitly report model self-check limits and untested visual recognition. Do not use later diagnostic changes to rewrite earlier results.

### Wave 2 — Immediately refine diagnosis-to-operation selection

**W2-01 Select repairs by diagnosed failure** after: W1-02 acceptance: 2, 3
- Files: plugin/skills/motif-expansion/SKILL.md (entry), tests/test_motif_expansion.py
- Test: A2 positive: diagnosis-operation; boundary: conflicting-conditions. A3 positive: carrier-redistribution; boundary: clutter-needs-subtraction. Use behavioral trials for operation choice; structural tests cover stable entry/section boundaries without a new prose parser.
- Risk: agent-decided — REQ-2–3 refine operation choice inside the same local loop. Avoid universal scores, fixed magnification or costume construction. Preserve first-increment tests and add only distinct misrouting coverage.

**W2-02 Final behavioral and trigger checks** after: W2-01 acceptance: 1, 2, 3, 4, 5
- Files: docs/loom/2026-12-31-motif-expansion-integrated-tension/evidence/
- Test: A1 positive: integrated-scopes-final; boundary: local-grain. A2 positive: diagnosed-repair-final; boundary: no-progress-final. A3 positive: strength-retained-final; boundary: strict-limits. A4 positive: sources-final; boundary: unavailable-final. A5 positive: matched-umbrella-final; boundary: effective-eyepatch-final.
- Risk: agent-decided — Final outputs supersede intermediate outputs only for final-content claims. Assess the 20-query description corpus without claiming installed-host trigger dogfood. Complete package tests and independent closing review follow functional implementation.

## Simplicity check
- Limit intermediate trials to matched reporters and focused loop cases; keep complete boundary coverage in final trials — taken
- Verify operation choice through actual trials rather than introducing a synthetic prose parser — taken

## Questions asked

① — what — 是否確認上述 P0–P2 範圍與驗收條件，開始修改？驗證包含紅傘／眼罩、兩種 scope、弱／強底座、兩種閾值及非角色／非視覺案例；確認會授權實作與開 PR。
② — behaviour — 是否確認這組行為並進入實作：各候選整合底座、辨識與張力；開放探索有實際強度差異；弱案局部修正後共檢，保留有效特徵，縮回需具體理由；受限方向不強迫放大；卡點與查詞限制誠實回報，不自行選案或推進階段？

## Risks

1. Scope was explicitly narrowed after the initial unanswered P0–P2 question. The user accepted the narrowed restatements with continuation, then explicitly requested loop implementation followed immediately by diagnostic selection. No automatic publication or merge authorization is inferred.
2. The five Acceptance outcomes are the confirmed user-facing contract; diagnostic selection sharpens the method serving Acceptance 2–3, without introducing another actor, output surface or skill responsibility.
3. Existing caller checks continue to own final character/outfit integration. A red-umbrella no-prop requirement is case-specific; no universal carrier hierarchy or image-recognition claim is introduced.
4. second-vendor: suggest. Probe only local executable availability; no external model discovery or review without opt-in. No docs-lint setting exists, so no new linter is installed.
5. Reuse existing skill layout. Replace the obsolete lane-specific description and section tests; preserve all source, fallback and scope behaviors. Trigger-corpus checks evaluate text routing, not actual installed-host loading.
6. Engineering-quality consultation completed for code-design, baseline, tests and docs from the active installed skill. No ratified ARCHITECTURE.md exists; no architecture document or cross-skill module change is introduced.
