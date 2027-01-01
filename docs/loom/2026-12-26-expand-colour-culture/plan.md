# Colour names and colour combinations — plan
intent: 2026-12-26-expand-colour-culture@d31db70
spec: docs/loom/2026-12-26-expand-colour-culture/spec.md@7b36ba9
charter: 1.1

## Task DAG

Wave 0 — the format, written and read.

**W0-01 Colour categories, tables and fields in build and loader**  after: none  acceptance: 2, 3, 5, 6
- Files: pipeline/colour_records.py (entry `colour_fields`), pipeline/records.py, pipeline/build.py, plugin/skills/visual-lexicon/ekotoba/dataset.py, inputs/categories.json, inputs/colour-tables.json, plugin/skills/visual-lexicon/data, tests/test_colour_records.py
- Test: A2 positive: unverified-new-field-keeps-its-page; negative: build-stops-on-from-after-to. A3 positive: member-without-entry-loads; negative: load-refuses-unknown-member-id. A5 positive: snapshot-ids-present; negative: load-refuses-hex-on-combination. A6 positive: load-culture-subcategories; boundary: empty-category-loads.
- Risk: REQ-2, REQ-3, REQ-5, REQ-6. Widens tests/test_dataset.py, test_records.py; every present check stays. agent-decided: own module; all new fields use keeps_pages so sources survive unverified.

Wave 1 — lookup and rules.

**W1-01 Show, search and mark for colours**  after: W0-01  acceptance: 1, 2, 3
- Files: plugin/skills/visual-lexicon/ekotoba/cli.py (entry `main`), tests/test_cli_colours.py
- Test: A1 positive: search-by-reading-shows-region; negative: search-unheld-exits-1. A2 positive: show-colour-fields; boundary: show-other-word-unchanged. A3 positive: show-lists-used-in; boundary: traits-verified-without-background-unverified.
- Risk: REQ-1, REQ-2, REQ-3. Widens cli tests; output for other words stays identical. agent-decided: mark rule follows main or secondary subcategory.

**W1-02 The colours command**  after: W1-01  acceptance: 4
- Files: plugin/skills/visual-lexicon/ekotoba/colours.py (entry `grouped`), plugin/skills/visual-lexicon/ekotoba/cli.py, tests/test_colours_command.py
- Test: A4 positive: spec-example-periods-give-stated-groups; negative: unknown-region-or-ambiguous-period-exits-2.
- Risk: REQ-4. agent-decided: grouping is a pure function in its own module so every table row of the spec is tested directly.

**W1-03 Research rules and usage texts**  after: W1-02  acceptance: 1, 6
- Files: inputs/records/guide.md, plugin/skills/visual-lexicon/SKILL.md, README.md, plugin/skills/visual-lexicon/NOTICES.md, tests/test_plugin.py
- Test: A1 positive: skill-names-colours-command; negative: existing-skill-limits-still-pass. A6 positive: skill-names-culture-subcategories; boundary: readme-counts-match-data.
- Risk: REQ-1, REQ-6. Rule text is read by later agents, so one cold reader applies it to a colour and a combination before commit.

Wave 2 — the words.

**W2-01 Word lists and first samples**  after: W1-03  acceptance: 1, 5
- Files: docs/loom/2026-12-26-expand-colour-culture/research/word-list.jsonl, inputs/records/research.jsonl, inputs/selection.jsonl, plugin/skills/visual-lexicon/data, tests/test_real_dataset.py
- Test: A1 positive: every-listed-word-held-or-reasoned; negative: listed-word-missing-has-reason. A5 positive: held-colour-keeps-id; negative: no-colour-twice-in-one-culture.
- Risk: REQ-1, REQ-5. Datasets first, licence checked before import. 朱紅, 靛藍, 赭色, 紅色主題 and sepia go through first. Retire the colour-absence test in test_real_dataset.py.

**W2-02 Colour names of the four cultures**  after: W2-01  acceptance: 1, 2, 6
- Files: inputs/records/research.jsonl, inputs/records/checks.jsonl, inputs/selection.jsonl, plugin/skills/visual-lexicon/data, tests/test_real_dataset.py
- Test: A1 positive: W2-01 list check covers added rows; boundary: counts reported. A2 positive: every-colour-text-and-name-origin-has-sources; negative: unchecked-field-marked. A6 positive: every-culture-subcategory-has-entries; negative: entry-without-region-reported.
- Risk: REQ-1, REQ-2. One research and one separate checking agent per culture; agents write batch files, one importer applies them in sequence.

**W2-03 Colour combinations**  after: W2-02  acceptance: 3, 4, 6
- Files: inputs/records/research.jsonl, inputs/records/checks.jsonl, inputs/selection.jsonl, plugin/skills/visual-lexicon/data, tests/test_real_dataset.py
- Test: A3 positive: every-combination-has-sourced-members; negative: load-refuses-hex-on-combination. A4 positive: colours-lists-every-region-entry; boundary: empty-region-reported. A6 positive: combination-subcategories-browsable; boundary: empty-subcategory-reported.
- Risk: REQ-3, REQ-4. Only combinations with a name in general use; a source without a fixed member set is left out and reported.
- user-decided, 2026-12-31: names of flags, arms, groups, crafts and movements with fixed colours are admitted, and so are modern fixed sets: named by their colours, of a fixed era, long-used brand liveries, and safety sets only with a general name. Colour-theory relations, mood words, numbered codes, short-lived social-media looks and software themes are not.
- Scope, 2026-12-31: all 221 combinations in the word list are researched: 195 added, 21 left out, 5 pending because no page read gives them a usable Chinese, Japanese or English name (Bergischer Dreiklang, Delft blue and white, the Zorn palette, Falu red and white, Cycladic white and blue). Candidates beyond the list are still to do.
- Beyond the list, 2026-12-31: of 42 Japanese candidates 23 are added and 19 left out. 玄纁 stays pending, because no cited page writes that name. Six CJK craft types are left out: 淺絳山水, 三藍繡, 虎皮三彩, 遼三彩, 釉裡三色, 青花釉裡紅. Of 38 European candidates 34 are added and 4 left out. Of the modern sets found later, 6 more are added (two Pan-African sets, Pan-Arab, Rastafari, the Martini stripes, 紅白藍); orange and teal is the held `ek-011171`, which gains its colours and the combination category; the yellow and black of hazard stripes has no set name and is left out; 番茄炒蛋 waits for a search.

Wave 3 — the reopened episode's fix round.

**W3-01 Verification completeness, maintenance tests and Names rule**  after: W2-03  acceptance: 1, 2, 3, 4, 5, 6
- Files: inputs/records/checks.jsonl, tests/test_maintain.py, inputs/records/guide.md, plugin/skills/visual-lexicon/data
- Test: A2/A3/A4 positive: each periods and regions row has a check by hash (10 added), no orphan checks (4 removed); negative: missing check publishes 未查證. A1–A6: structured refusal, readings language filter, JSON display tested.
- Risk: REQ-2, REQ-3, REQ-4 marks; REQ-1–6 rule text. Round-3 findings: 2 important from code (10 unchecked rows, 4 orphans; untested maintenance behaviour), 1 important from docs (Names rule). 2027-01-01 obligations; acceptance re-made at fix commit.

## Simplicity check
- Delete the add-words task; append new fields as research and check rows — taken
- Drop single-word and repeated tests — taken

## Questions asked
① — what — 文化色名要不要收羅馬拼音讀音
① — what — 這一輪要涵蓋哪些文化
① — what — 這是你要的嗎（需求確認，兩次）
② — behaviour — 色名查詢的行為是否符合（兩次）
② — behaviour — 命名由來要怎麼呈現

## Risks
1. Pages may refuse a program or state no licence; they are not worked around, and the field stays empty or unverified.
2. Data files are shared by the batch tasks, so batches are imported one at a time; word batches also touch selection, decisions, style-terms, design-words and the test snapshot.
3. Spec wording "uses and origin" of a combination means its history; the name origin goes in name_origin.
4. user-decided — field design principles go into guide.md (W1-03): one meaning one field and format; kind-only fields only where meaningful; links stored one way.
5. user-decided — one checked reliable source verifies a colour name's four texts (2026-12-30). W2-02 adds `inputs/records/reliable-sites.jsonl` and judges imported batches again. Rows also citing an unlisted site stay unverified.
6. Episode restart, 2027-01-01: the first review episode closed NON_CONVERGENT in Round 3. Reopened by the three obligations confirmed in the intent at d31db70. Fresh reviewers, Round 1; acceptance re-made at the fix commit.
