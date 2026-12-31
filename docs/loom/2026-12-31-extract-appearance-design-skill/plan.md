# Extract Story-Free Appearance Design Skill — plan
intent: 2026-12-31-extract-appearance-design-skill@a994e85
spec: docs/loom/2026-12-31-extract-appearance-design-skill/spec.md@b16c05c
charter: 1.1

## Current State Evidence

- See spec.md, Current state evidence and Design decision; existing tests in tests/test_character_design.py preserve field definitions, method sources, motif invocation, costume delegation, short paths and legacy files.

## Task DAG

### Wave 1 — Standalone appearance and shared format

**W1-01 Extract the appearance skill**  after: none  acceptance: 1, 2, 3, 5, 6, 8
- Files: plugin/skills/appearance-design/SKILL.md (public entry), plugin/skills/appearance-design/references/, plugin/skills/appearance-design/templates/, plugin/skills/character-design/references/body.md, plugin/skills/character-design/references/face-and-hair.md, tests/test_appearance_design.py
- Test: A1 positive: story_free; boundary: no_idea. A2 positive: fixed_accessories; negative: outfit_accessories. A3 positive: compatible_file; boundary: collision. A5 positive: text_only; negative: picture_request. A6 positive: single_home; negative: copied_methods. A8 positive: appearance_trigger; negative: figurine_trigger.
- Risk: agent-decided — REQ-1/2/3/5/6/8: move cited methods unchanged; define only appearance-owned rows plus open core/outfit placeholders. Existing source and anti-scar assertions in tests/test_character_design.py retain coverage at the moved home.

### Wave 2 — Character orchestration and compatibility

**W2-01 Integrate appearance before clothing**  after: W1-01  acceptance: 3, 4, 7
- Files: plugin/skills/character-design/SKILL.md (public entry), plugin/skills/character-design/references/, plugin/skills/costume-design/SKILL.md (public entry), plugin/skills/color-design/SKILL.md (public entry), tests/test_character_design.py, tests/test_costume_design.py, tests/test_color_design.py
- Test: A3 positive: complete_open_rows; negative: overwrite_settled. A4 positive: appearance_before_outfit; boundary: integration_reopens_appearance. A7 positive: legacy_file; boundary: plain_and_local_edit. Reuse existing motif, short-path, costume and source cases; adapt moved paths without removing assertions.
- Risk: agent-decided — REQ-3/4/7: keep existing picture section byte-identical and legacy format handling. tests/test_character_design.py coverage is preserved; motif responsibilities move to the appearance entry without retaining duplicate full-character exploration instructions.

### Wave 3 — Discovery and delivery

**W3-01 Register and document the skill**  after: W2-01  acceptance: 8
- Files: plugin/.claude-plugin/plugin.json, README.md, tests/test_appearance_design.py, docs/loom/2026-12-31-extract-appearance-design-skill/evidence/
- Test: A8 positive: registered_skill; negative: broken_local_link. Run uv run pytest after integration; preserve all existing cases and inspect every changed skill's internal links.
- Risk: agent-decided — REQ-8: extend existing registration and README patterns; no new model service or image interface. Use repository version policy, avoiding unrelated release changes.

### Wave 4 — Resume against the advanced trunk

**W4-01 Integrate the advanced trunk**  after: W3-01  acceptance: 4, 8
- Files: README.md, plugin/skills/costume-design/SKILL.md, tests/test_motif_expansion.py
- Test: A4 positive: test_character_design_delegates_to_costume_design_with_guardrails; boundary: test_plain_and_local_edit_exempt_from_costume_delegation. A8 positive: test_registered_skill; negative: test_local_paths_exist. Re-run native full-character completion against the incoming motif caller contract.
- Risk: agent-decided — origin/main advanced during the interruption; retain its integrated motif candidates and dataset changes, preserve appearance ownership, and resolve only the README conflict. Leave the concept-design quota contradiction already present on origin/main unchanged.

### Wave 5 — Restore checks for directly supplied fixed appearances

**W5-01 Retain intrinsic checks without reopening fixed looks**  after: W4-01  acceptance: 4, 7
- Files: plugin/skills/character-design/SKILL.md (public entry), plugin/skills/character-design/references/concept.md, plugin/skills/character-design/references/stage-02-exploration.md, plugin/skills/appearance-design/SKILL.md (public entry), tests/test_character_design.py
- Test: A4 positive: fixed_appearance_missing_checks; boundary: existing_checks_not_repeated. A7 positive: fixed_rows_unchanged; boundary: plain_and_local_edit. Keep existing shortcut assertions; independently exercise the named check-only request without proposals, motif sampling or mutations.
- Risk: agent-decided — Round 1 correctness finding: missing delegated results left fully fixed non-plain looks unchecked. Level 2 ownership repair delegates checks only when absent, preserving fixed choices and existing short paths; no new design rounds.

## Simplicity check

- none found

## Questions asked

① — what — 以上是你要繼續的範圍與行為嗎？同意後我會接續完成規格、計畫、實作與審查，檢查通過後推送並開 PR；沿用你原先的選擇，合併前再給你驗收報告並詢問。

## Risks

1. File-shape drift: appearance fields must remain a compatible subset of the ordinary character file; settled appearance rows must survive completion without reinterpretation (REQ-3).
2. Existing source and motif tests protect earlier behavior; adapt ownership rather than dropping cases. A fixed look, plain character or local edit must not gain new rounds (REQ-7).
3. Saved session work occurred in another worktree; continue only on feat/2026-12-31-extract-appearance-design-skill and preserve unrelated drafts.
