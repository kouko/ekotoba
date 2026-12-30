# Extract Standalone Costume and Garment Design Skill — plan
intent: 2026-12-30-extract-costume-design-skill@5fde918
spec: docs/loom/2026-12-30-extract-costume-design-skill/spec.md@bf077bd
charter: 1.1

## Task DAG

**W1-01 Create standalone costume-design skill, references, templates, and tests**  acceptance: 1, 2
- Files: plugin/skills/costume-design/SKILL.md, plugin/skills/costume-design/references/outfit-styling.md, plugin/skills/costume-design/references/costume.md, plugin/skills/costume-design/references/fields.md, plugin/skills/costume-design/templates/costume-file.md, tests/test_costume_design.py
- Test: A1 positive: test_costume_design_header_and_standalone_save; negative: test_costume_design_no_cross_reading. A2 positive: test_four_layers_three_archetypes_and_per_part_callouts; boundary: test_every_costume_reference_has_source.
- Risk: REQ-1, REQ-2; copies and upgrades outfit-styling.md and costume.md with all original citations preserved; agent-decided.

**W1-02 Delegate outfit design from character-design to costume-design with guardrails**  after: W1-01  acceptance: 3, 4, 5
- Files: plugin/skills/character-design/SKILL.md, plugin/skills/character-design/references/fields.md, plugin/skills/character-design/references/stage-03-development.md, plugin/skills/character-design/references/stage-04-refinement.md, plugin/skills/character-design/references/colour.md, plugin/skills/character-design/references/outfit-styling.md, plugin/skills/character-design/references/costume.md, tests/test_character_design.py
- Test: A3 positive: test_character_design_delegates_to_costume_design_with_guardrails; negative: test_character_design_no_cross_reading_costume. A4 positive: test_external_costume_link_and_embedded_compat; boundary: test_template_has_the_fields. A5 positive: test_plain_and_local_edit_exempt_from_costume_delegation; boundary: test_instructions_name_every_method_and_template_and_only_files_that_exist.
- Risk: REQ-3, REQ-4, REQ-5; removes duplicate outfit-styling.md and costume.md from character-design and updates test_character_design.py parametrized list; agent-decided.

**W1-03 Register costume-design in plugin manifest, README, and cross-skill tests**  after: W1-02  acceptance: 1, 5
- Files: plugin/.claude-plugin/plugin.json, README.md, tests/test_plugin.py, tests/test_motif_expansion.py
- Test: A1 positive: test_plugin_json_and_readme_list_costume_design; negative: test_costume_design_no_cross_reading_motif. A5 positive: test_callers_delegate_to_motif_expansion_without_cross_reading; boundary: test_plugin_manifest_and_readme_mention_the_skill.
- Risk: REQ-1, REQ-5; preserves existing plugin.json, test_plugin.py, and concept-design/motif-expansion contracts; agent-decided.

## Simplicity check
- none found

## Questions asked
① — what — 請問這份第 1 批意圖可以確認嗎？
② — behaviour — 以上這些你會看到的互動與行為結果對嗎？確認的話我就直接進規劃與實作。

## Risks
1. Moving outfit-styling.md and costume.md out of character-design must keep all existing character-design tests green and preserve saved-character format compatibility.
2. Cross-skill delegation between character-design and costume-design must stay strictly encapsulated by skill name without cross-reading sibling files.
