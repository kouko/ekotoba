# Progressive character-design — plan
intent: 2026-12-29-progressive-character-design@df80f49
spec: docs/loom/2026-12-29-progressive-character-design/spec.md@e9deb63
charter: 1.1

## Task DAG

### Wave 1 — Compatible proposal capability

**W1-01 Add integrated motif proposal scope** after: none acceptance: 4,7
- Files: `plugin/skills/motif-expansion/SKILL.md` (entry), `tests/test_motif_expansion.py`
- Test: A4 positive: C7-whole; boundary: C7-legacy. A7 positive: C8-local; boundary: C8-no-data.
- Risk: agent-decided — REQ-4 keeps legacy per-category consumers, provenance and private internals. Existing tests/test_motif_expansion.py coverage is preserved; additive whole-scope behavior is evaluated through C7, not prose equality.

### Wave 2 — Stage decisions and shared interaction

**W2-01 Replace character ordering with four stage modules** after: W1-01 acceptance: 1,2,3,5,6,7
- Files: `plugin/skills/character-design/SKILL.md` (entry), `plugin/skills/character-design/references/stage-*.md`, `plugin/skills/character-design/references/concept.md`, `plugin/skills/character-design/references/outfit-styling.md`, `plugin/skills/character-design/references/costume.md`, `tests/test_character_design.py`, `README.md`
- Test: A1 positive: C1; boundary: C4. A2 positive: C1; boundary: C6. A3 positive: C2; boundary: C6. A5 positive: C3; boundary: C5. A6 positive: C8-links; boundary: C8-reachability. A7 positive: C8-local; boundary: C8-no-data.
- Risk: agent-decided — REQ-1–7 replace quick-default, field questionnaires, premature freezes and mandatory draws; preserve tests/test_character_design.py distinct scar, ownership, template and legacy protections. Existing method/source records remain authoritative; no schema migration or description-trigger change.

### Wave 3 — Retained verification

**W3-01 Record bounded behavioral and integration evidence** after: W2-01 acceptance: 6,7
- Files: `docs/loom/2026-12-29-progressive-character-design/evidence/`, `docs/loom/2026-12-29-progressive-character-design/acceptance-test-report.md`
- Test: A6 positive: C1-C3-comparison; boundary: C4-C7. A7 positive: C8-local; boundary: C8-no-data.
- Risk: agent-decided — REQ-6 separates observed text behavior from aesthetics, rendering and installed-plugin dogfood; no unavailable timing/token metrics are invented.

## Simplicity check

- none found

## Questions asked

① — what — User authorized planning with “開始吧”; original confirmed intent is preserved in commit 05e6a16. No new question was asked for the explicit implementation extension.
② — behaviour — “對，這就是預設互動模式：每個階段由 agent 提出多個整合方案，你選擇、調整，或要求重新提案；方向決定後才進入下一階段。…除非你明確說『這階段你決定』或要求快速完成，否則 agent 不會自行替你選案並跳到下一階段。” User answered “ＯＫ 開始實作流程吧”.

## Risks

1. Agent-decided — No change to character-file format or installed versions. Local implementation does not authorize push, PR, merge or installation.
2. Agent-decided — Exact proposal count is flexible; preserve fixed decisions and meaningful differences instead of manufacturing options. See spec REQ-3.
3. Agent-decided — C1–C3 baseline is retained before editing; new-version runs and independent grading assess eight process assertions, not taste or measured recognition. Vocabulary capability is unavailable in these runs.
4. Agent-decided — No new permanent test is required for prose behavior; retain runnable link/schema invariants and actual agent transcripts. Structural checks alone are not behavior evidence.
