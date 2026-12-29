# Stock characters group — plan
intent: 2026-12-30-stock-characters-group@785e834
spec: docs/loom/2026-12-30-stock-characters-group/spec.md@7f87ce0
charter: 1.1

## Task DAG

Wave 0 — the format, read and written.

**W0-01 Loader accepts type records and origins of another domain**  after: none  acceptance: 4, 7
- Files: plugin/skills/visual-lexicon/ekotoba/dataset.py (entry `load`), tests/test_dataset.py, tests/conftest.py
- Test: A4 positive: load-type-with-links; negative: load-refuses-broader-cycle-and-look-without-period. A7 positive: load-version-3-without-types; negative: load-refuses-foreign-category-outside-stock-characters.
- Risk: REQ-4, REQ-7. Widens tests/test_dataset.py; every present check stays. agent-decided: role and genre names are constants beside ROLES, as the creator roles are.

**W0-02 Build writes type records from their own input file**  after: W0-01  acceptance: 4, 5
- Files: pipeline/type_records.py (entry `read_types`), pipeline/records.py, pipeline/build.py, pipeline/selection.py, inputs/categories.json, tests/test_type_records.py, tests/test_inputs.py
- Test: A4 positive: build-links-between-types; negative: build-stops-on-invalid-link. A5 positive: build-keeps-pages-of-unverified-type-text; negative: build-ignores-check-of-changed-text.
- Risk: REQ-5. Core words fail the build on an unconfirmed origin, so it is exempt. agent-decided: own module and inputs/records/types.jsonl; it reuses the page, hash and verification checks of records.py. tests/test_inputs.py and tests/test_selection.py are widened.

Wave 1 — lookup, import and rules.

**W1-01 Show, find, search and pool know types**  after: W0-01  acceptance: 2, 3
- Files: plugin/skills/visual-lexicon/ekotoba/cli.py (entry `main`), tests/test_cli_types.py, tests/test_cli_entry.py, tests/test_cli_search.py
- Test: A2 positive: show-type-with-two-looks; boundary: show-word-that-is-no-type-unchanged. A3 positive: pool-lists-one-id-from-both-sides; negative: find-keeps-mark-and-rank-of-word-with-type.
- Risk: REQ-2, REQ-3. Widens the entry and search tests; existing output of words without a type must stay identical.

**W1-02 The types command**  after: W1-01  acceptance: 9
- Files: plugin/skills/visual-lexicon/ekotoba/cli.py (entry `main`), tests/test_cli_types.py
- Test: A9 positive: types-combined-filter-lists-exact-matches; negative: types-conflicting-or-unknown-option-exits-2.
- Risk: REQ-9. agent-decided: repeated options are refused by a check of its own, because argparse keeps the last one silently.

**W1-03 add-words takes types in**  after: W0-02  acceptance: 3, 5
- Files: pipeline/maintain.py (entry `main`), tests/test_add_words.py, tests/test_add_words_adversarial.py, .agents/skills/enrich-lexicon/SKILL.md
- Test: A3 positive: add-type-to-existing-word-keeps-id; negative: add-type-refuses-unknown-origin. A5 positive: add-type-stores-pages-per-text; negative: add-type-refuses-text-without-pages.
- Risk: REQ-3, REQ-5. Widens add-words; rows without a type keep their present rules, including the required visual_traits. A refused file writes nothing.

**W1-04 Admission rule and usage texts**  after: W1-02, W0-02  acceptance: 6
- Files: inputs/judging-guide.md, inputs/records/guide.md, plugin/skills/visual-lexicon/SKILL.md, README.md, tests/test_plugin.py
- Test: A6 positive: judging-guide-states-admission-rule; negative: judging-guide-excludes-plain-occupations-and-kinship.
- Risk: REQ-6. The rule text is read by later agents, so one cold reader applies it to a type, an occupation and a kinship term before commit.

Wave 2 — the first batch.

**W2-01 Samples and the two shared words**  after: W1-01, W1-03, W1-04  acceptance: 2, 3
- Files: inputs/records/types.jsonl, inputs/selection.jsonl, inputs/decisions.jsonl, inputs/design-words.jsonl, inputs/style-terms.jsonl, plugin/skills/visual-lexicon/data, tests/test_real_dataset.py
- Test: A2 positive: show-type-with-two-looks; negative: load-refuses-broader-cycle-and-look-without-period. A3 positive: every-type-of-another-home-is-in-both-pools; negative: every-type-has-one-id.
- Risk: REQ-2, REQ-3. 不良少女, 武術宗師, 蛇蠍美人, 女僕, 偵探; スケバン becomes a synonym. No tests for single words, as the user agreed. The check for wording that sexualises minors is extended to type texts first.

**W2-02 Common types for every origin**  after: W2-01  acceptance: 1, 5, 7, 8
- Files: inputs/records/types.jsonl, inputs/selection.jsonl, inputs/decisions.jsonl, inputs/design-words.jsonl, inputs/style-terms.jsonl, plugin/skills/visual-lexicon/data, tests/test_real_dataset.py
- Test: A1 positive: every-origin-has-a-type; negative: load-refuses-unknown-subcategory. A5 positive: every-type-text-has-pages; negative: unchecked-text-is-marked. A7 positive: earlier-names-tags-and-homes-stay; negative: snapshot-ids-present. A8 positive: candidate-table-has-20548-rows; negative: every-row-parses.
- Risk: REQ-1, REQ-5, REQ-7, REQ-8. Writing and checking are done by different agents; a type without readable pages waits rather than entering on memory.

## Simplicity check
- Whole-dataset checks instead of tests for 武術宗師, 女僕 and 偵探 — taken
- Reuse the checks of records.py in type_records.py instead of a second copy — taken
- Drop the missing-id and unknown-origin tests that existing tests cover — taken
- Store type fields as rows of research.jsonl — declined: look translations need pairing and types would have to be kept out of the terms records

## Questions asked
① — what — 這是你要的嗎？十二個子分類、六項內容有沒有要改的？
① — what — 要改成這兩組標記嗎？
① — what — 這樣改可以嗎？
① — what — 要採用「文化來源當子分類＋故事作用標記」嗎？
② — behaviour — 角色典型的查詢畫面和標記選項（夥伴與導師合併、新增歷史與戰爭），是你要的樣子嗎？另外，做完並通過檢查後，要不要讓我直接推送並開 PR？合併仍由你決定。
② — behaviour — 查詢畫面和標記選項是否可以，歸類是否照上面分開做。
② — what — 完成並通過檢查後，要我直接推送並開 PR，還是先問你。合併都由你決定。
② — behaviour — 這些改動可以嗎？可以的話回覆「可以」，要改就直接告訴我哪一項。

## Risks
1. The options changed after the trial were not tried again; W2-02 compares two independent labellings of its own types and reports options they disagree on.
2. A page may refuse to open for a program; that is not worked around, and another source is used or the text stays unverified.
3. Data files are shared by both batch tasks, so agents write batch files and one importer applies them in sequence.
- user-decided — the robots.txt rule for sources is removed (2026-12-30); pages already cited stay.
- skipped-by-instruction: adversarial 2026-12-30
