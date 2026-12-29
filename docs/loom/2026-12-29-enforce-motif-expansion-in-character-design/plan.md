# Enforce Motif Expansion and Lexicon Sampling in Character Design — plan
intent: 2026-12-29-enforce-motif-expansion-in-character-design@7e5e1df
spec: docs/loom/2026-12-29-enforce-motif-expansion-in-character-design/spec.md@673c9a1
charter: 1.1

## Task DAG

**W1-01 Require archetype-varied lexicon recall and sampling in whole-character motif-expansion**  acceptance: 2, 4, 5
- Files: plugin/skills/motif-expansion/SKILL.md, tests/test_motif_expansion.py
- Test: A2 positive: test_whole_character_requires_sampling_and_archetype_variation; negative: test_whole_character_keeps_contrast_optional. A4 positive: test_whole_character_unavailable_fallback; boundary: test_no_fabricated_tags. A5 positive: test_motif_expansion_covers_sources_visual_non_visual_and_guardrails; boundary: test_callers_delegate_to_motif_expansion_without_cross_reading.
- Risk: REQ-2, REQ-4, REQ-5; preserves tests/test_motif_expansion.py and legacy 3-lane category workflow; agent-decided.

**W1-02 Require motif-expansion for open non-plain character visual exploration**  after: W1-01  acceptance: 1, 3, 4
- Files: plugin/skills/character-design/SKILL.md, plugin/skills/character-design/references/stage-02-exploration.md, plugin/skills/character-design/references/stage-03-development.md, tests/test_character_design.py
- Test: A1 positive: test_open_visual_exploration_requires_motif_expansion; negative: test_specific_brief_not_skipped. A3 positive: test_plain_fixed_and_local_edit_exempt; boundary: test_legacy_combined_section_preserved. A4 positive: test_motif_unavailable_fallback; boundary: test_tags_deferred_until_refinement.
- Risk: REQ-1, REQ-3, REQ-4; preserves tests/test_character_design.py and encapsulation (no cross-reading); agent-decided.

## Simplicity check
- none found

## Questions asked
① — what — 請問這份意圖和上述條件可以確認嗎？
② — behaviour — 以上這些你會看到的互動與行為結果對嗎？確認的話我就直接進規劃與實作。
② — what — 你想改採 1（基於典型做變化），還是維持 2（完全排除典型）？

## Risks
1. Over-constraining whole-character proposals could reintroduce chimera assembly or forced contrast; keep contrast optional and preserve coherent integrated packages.
2. Running early sampling must not trigger exhaustive per-row tag verification before refinement; keep proposals distinct from verified final tags.
