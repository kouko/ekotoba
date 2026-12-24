# Styles, composition and lighting in the shared vocabulary — plan
intent: 2026-12-24-expand-style-composition-lighting@7e38cca
spec: docs/loom/2026-12-24-expand-style-composition-lighting/spec.md@1617bf7
charter: 1.1

## Task DAG

Layout as before: `plugin/` ships, `pipeline/` builds, `inputs/` holds stored
decisions. New inputs live in `inputs/records/`. New entries enter through the
existing `inputs/style-terms.jsonl` and `pipeline.selection.record`. Their names
come from the stylebook reader, Wikidata, or an AI correction backed by research.
`inputs/records/required.jsonl` lists the common styles and checked terms that must
be verified; it grows as items pass, so the inputs build after every task. The
guide holds the full target lists. `plugin/data/` is rebuilt in W3-04; until then
the comparison of a real rebuild with it is expected to differ.

### Wave 0 — record format

**W0-01 Records in the dataset loader**  after: none  acceptance: 2, 3, 4
- Files: plugin/ekotoba/dataset.py, tests/test_dataset.py, tests/fixtures/dataset/
- Test: A2 positive: style-record-loaded; negative: unknown-family-names-file. A3 positive: references-loaded; negative: ai-verified-without-reference-rejected. A4 positive: condition-list-loaded; boundary: null-and-empty-differ.
- Risk: Entry `load(root)` attaches each record to its entry (record table of the spec). Existing cases in tests/test_dataset.py are preserved; the schema number widens to 2.

### Wave 1 — lookup and build on small fixtures

**W1-01 Styles command, record details and authors**  after: W0-01  acceptance: 1, 2, 3, 4, 9
- Files: plugin/ekotoba/cli.py, tests/test_cli_styles.py, tests/test_cli_entry.py, tests/test_cli_search.py
- Test: A1 positive: style-under-each-family; negative: unknown-family-exit-2. A2 positive: traits-shown; boundary: missing-chinese-traits. A3 positive: sources-shown; negative: user-correction-not-ai-checked. A4 positive: conditions-shown; boundary: not-assessed-shown. A9 positive: author-found; negative: general-search-lists-no-author.
- Risk: Entry `main(argv)` (REQ-1 to REQ-4, REQ-9). A search matching only authors exits 0. Existing cases in tests/test_cli_entry.py and tests/test_cli_search.py are preserved, except the version number and added fields.

**W1-02 Japanese record texts**  after: W1-01  acceptance: 2, 4
- Files: plugin/ekotoba/dataset.py, plugin/ekotoba/cli.py, tests/fixtures/dataset/, tests/test_dataset.py, tests/test_cli_styles.py, tests/test_cli_entry.py
- Test: A2 positive: japanese-trait-found; boundary: missing-japanese-trait-shown. A4 positive: japanese-conditions-shown; negative: conditions-filled-in-one-language-rejected.
- Risk: user-decided after W1-01 landed (REQ-2). Existing cases in tests/test_dataset.py and tests/test_cli_styles.py are preserved. W1-03 reads the same language constant.

**W1-03 Records in the build**  after: W0-01  acceptance: 3, 8, 9, 10
- Files: pipeline/records.py, pipeline/build.py, tests/test_records.py, tests/test_build_decisions.py, tests/fixtures/inputs/
- Test: A3 positive: checked-text-is-verified; negative: changed-reference-becomes-unverified. A8 positive: verified-common-style-builds; negative: unverified-common-style-blocks. A9 positive: author-of-common-style-required; boundary: other-author-unverified. A10 positive: unsettled-synonym-exempt; negative: other-unconfirmed-synonym-blocks.
- Risk: Entry `read_records(inputs, entries, removed)`, called by `build`. It hides joining, hashes and the two-source rule. Core rule changes for `style/look`; cases in tests/test_build_decisions.py are preserved, one widened.

**W1-04 Upkeep of records**  after: W1-03  acceptance: 3
- Files: pipeline/maintain.py, tests/test_maintain.py
- Test: A3 positive: user-trait-correction-is-user-verified; negative: ai-cannot-replace-user-trait.
- Risk: Covers `correct`, `review` and `remove-source` for record values (REQ-3, source removal). Existing cases in tests/test_maintain.py are preserved.

**W1-05 Stylebook source and author domain**  after: W1-03  acceptance: 8, 9
- Files: pipeline/stylebook.py, pipeline/sources.py, pipeline/selection.py, inputs/stylebook.jsonl, inputs/sources.json, tests/test_stylebook.py, tests/test_sources.py, tests/test_selection.py
- Test: A8 positive: every-style-extracted; negative: executable-content-never-runs. A9 positive: author-selected-into-own-domain; boundary: author-without-traits-is-named.
- Risk: Entry `extract(root)` parses literals from the pinned commit; a names reader joins `read_claims`. Selection derives the domain from the category; cases in tests/test_sources.py and tests/test_selection.py are preserved.

### Wave 2 — decisions and a trial

**W2-01 Categories, layout split and research guide**  after: W1-05  acceptance: 6, 7
- Files: inputs/categories.json, inputs/decisions.jsonl, inputs/confirmations.jsonl, inputs/records/guide.md, tests/test_inputs.py
- Test: A6 positive: six-examples-placed; negative: no-entry-left-in-layout. A7 positive: ids-unchanged; negative: lost-id-is-named.
- Risk: Reassigns 72 entries one by one (REQ-6). The guide holds family rules, source rules and output shapes for researchers and checkers. agent-decided: the common list, reported to the user at acceptance.

**W2-05 Historical background and original names in the lookup**  after: W2-01, W1-04  acceptance: 2
- Files: plugin/ekotoba/dataset.py, plugin/ekotoba/cli.py, tests/fixtures/dataset/, tests/test_dataset.py, tests/test_cli_styles.py, tests/test_cli_entry.py, tests/test_cli_search.py
- Test: A2 positive: background-shown-before-traits; boundary: missing-original-name-shown.
- Risk: user-decided during the trial (REQ-2). Existing cases in the named test files are preserved.

**W2-06 Historical background and original names in the build**  after: W2-05  acceptance: 3
- Files: pipeline/records.py, pipeline/build.py, pipeline/maintain.py, tests/fixtures/inputs/, tests/test_records.py, tests/test_build_decisions.py, tests/test_maintain.py
- Test: A3 positive: original-name-with-one-native-page-verified; negative: common-style-without-background-is-named.
- Risk: The gate widens (REQ-3). Also counts record changes in the rebuild message. Existing cases in the named test files are preserved.

**W2-02 Trial of research and check**  after: W2-06  acceptance: 3, 4
- Files: inputs/records/, inputs/style-terms.jsonl, inputs/selection.jsonl, inputs/decisions.jsonl, inputs/corrections.jsonl, inputs/confirmations.jsonl, tests/test_inputs.py
- Test: A3 positive: trial-records-build-verified; negative: unsupported-statement-not-verified. A4 positive: disposable-camera-needs-frontal-flash; boundary: style-without-conditions-is-empty.
- Risk: Six styles, two terms and two authors, across origins. Writer and checker are separate agents. The guide is corrected before the volume work; repeated failure stops the wave.

**W2-07 Groups and techniques in the lookup**  after: W2-02  acceptance: 11
- Files: plugin/ekotoba/dataset.py, plugin/ekotoba/cli.py, tests/fixtures/dataset/, tests/test_dataset.py, tests/test_cli_styles.py, tests/test_cli_entry.py
- Test: A11 positive: technique-lists-its-styles; negative: unknown-group-exit-2; boundary: style-without-techniques-shown.
- Risk: user-decided after W2-02 landed (REQ-11). Existing cases in the named test files are preserved. `used_by` is derived, never stored.

**W2-08 Groups and techniques in the build**  after: W2-07  acceptance: 11
- Files: pipeline/records.py, pipeline/build.py, pipeline/maintain.py, inputs/categories.json, tests/fixtures/inputs/, tests/test_records.py, tests/test_build_decisions.py, tests/test_maintain.py
- Test: A11 positive: technique-link-built; negative: link-to-a-style-rejected; boundary: unverified-link-of-common-style-is-named.
- Risk: The core rule for entries of `style` widens from `style/look` (REQ-11). Decisions accept words that need a term record. Existing cases in the named test files are preserved.

**W2-09 Source quotes in the lookup**  after: W2-08  acceptance: 3
- Files: plugin/ekotoba/dataset.py, plugin/ekotoba/cli.py, tests/fixtures/dataset/, tests/test_dataset.py, tests/test_cli_styles.py
- Test: A3 positive: quote-shown-with-its-source; negative: quote-for-an-uncited-page-rejected; boundary: missing-quote-shows-reason.
- Risk: user-decided after W2-03 landed (REQ-3). Existing cases in the named test files are preserved. A record without the field is rejected, as for other fields.

**W2-10 Source quotes in the build**  after: W2-09  acceptance: 3
- Files: pipeline/records.py, pipeline/build.py, pipeline/maintain.py, tests/fixtures/inputs/, tests/test_records.py, tests/test_build_decisions.py, tests/test_maintain.py
- Test: A3 positive: quote-built-from-input; negative: quote-over-300-characters-rejected; boundary: quote-leaves-with-its-reference.
- Risk: Input `inputs/records/source-quotes.jsonl` (REQ-3). Quotes stay outside `research_hash`, so stored checks remain valid. Existing cases in the named test files are preserved.

**W2-11 Paraphrases in the lookup and the build**  after: W2-10  acceptance: 3
- Files: plugin/ekotoba/dataset.py, plugin/ekotoba/cli.py, pipeline/records.py, pipeline/build.py, pipeline/maintain.py, tests/, inputs/records/guide.md
- Test: A3 positive: paraphrase-shown-as-paraphrase; negative: paraphrase-beside-a-quote-rejected, unchecked-paraphrase-left-out; boundary: neither-shows-reason.
- Risk: Input `inputs/records/source-paraphrases.jsonl` with its check (REQ-3). Added after W3-03 at the user's request; stored quotes and checks stay valid. Existing cases in the test files are preserved.

**W2-03 Stylebook decisions**  after: W2-08  acceptance: 1, 8, 9, 11
- Files: inputs/records/stylebook-decisions.jsonl, inputs/style-terms.jsonl, inputs/selection.jsonl, inputs/decisions.jsonl, inputs/mappings.jsonl, inputs/wikidata.jsonl, tests/test_inputs.py
- Test: A1 positive: kept-styles-have-families; negative: unknown-family-rejected. A8 positive: every-stylebook-style-decided; boundary: omitted-style-has-reason. A9 positive: every-author-has-field; negative: biography-text-removed. A11 positive: named-movements-are-styles; negative: science-fiction-left-movement.
- Risk: AI judges group, place, family, conditions, techniques and matches, marked unverified; two judges per word, a third where they differ. Also places the 278 older `style` entries again and adds missing techniques. Texts pass the minors rules first.

**W2-04 Six suspect entries**  after: W2-02  acceptance: 10
- Files: inputs/corrections.jsonl, inputs/confirmations.jsonl, inputs/records/synonym-evidence.jsonl, tests/test_inputs.py
- Test: A10 positive: supported-synonym-finds-its-word; negative: refuted-synonym-is-gone; boundary: no-kept-synonym-contains-a-refuted-one.
- Risk: Every name and synonym in three languages gets a verdict with sources (REQ-10). A change to a value the user confirmed stops for the user.

### Wave 3 — volume research

**W3-01 Common styles**  after: W2-03, W2-04, W2-10  acceptance: 1, 2, 4, 8, 11
- Files: inputs/records/, inputs/style-terms.jsonl, inputs/selection.jsonl, inputs/decisions.jsonl, inputs/corrections.jsonl, inputs/confirmations.jsonl, tests/test_inputs.py
- Test: A1 positive: 15-per-family; boundary: analogue-and-digital-covered. A2 positive: common-styles-have-background; negative: missing-background-is-named. A4 positive: conditions-assessed; boundary: empty-list-is-checked. A8 positive: 140-to-160-verified; negative: single-language-text-fails. A11 positive: common-style-techniques-verified; negative: unverified-technique-is-named.
- Risk: Batches by origin, one writer and one checker each. A style that cannot meet the source rule is replaced (REQ-8). Batches write separate files, merged by one agent.

**W3-02 Composition and lighting terms**  after: W3-01  acceptance: 5
- Files: inputs/records/, inputs/style-terms.jsonl, inputs/selection.jsonl, inputs/decisions.jsonl, inputs/corrections.jsonl, inputs/confirmations.jsonl, tests/test_inputs.py
- Test: A5 positive: checked-terms-have-three-names; negative: missing-japanese-name-is-named.
- Risk: Existing entries such as 逆光 keep their ids and gain a record (REQ-5). Research may overlap W3-01; it follows only because both write the same inputs.

**W3-03 Authors named in common styles**  after: W3-02  acceptance: 9
- Files: inputs/records/, inputs/style-terms.jsonl, inputs/selection.jsonl, inputs/decisions.jsonl, inputs/corrections.jsonl, inputs/confirmations.jsonl, tests/test_inputs.py
- Test: A9 positive: named-authors-verified; negative: unverified-named-author-is-named.
- Risk: Links from styles to authors are added here, so earlier builds are not blocked. Sources in the author's native language first (REQ-9). Texts cover the work only, never private facts.

**W3-05 Quotes and paraphrases after the reuse check**  after: W2-11, W3-03  acceptance: 3, 9
- Files: inputs/records/, inputs/corrections.jsonl, inputs/confirmations.jsonl, tests/test_inputs.py
- Test: A3 positive: general-notice-page-quoted; negative: banned-site-has-no-quote. A9 positive: cezanne-verified; negative: unverified-named-author-is-named.
- Risk: Replaces stored quote rows by the site decisions, adds checked paraphrases and the author missed in W3-03 (REQ-3, REQ-9).

**W3-04 First expanded build, with boundary test for excluded content**  after: W1-02, W3-05  acceptance: 1, 7, 8, 10, 11
- Files: plugin/data/, tests/test_real_dataset.py, tests/fixtures/before-expansion.json
- Test: A1 positive: six-families-filled; boundary: shared-style-in-each-family. A7 positive: old-words-still-found; negative: only-listed-corrections-differ. A8 positive: english-name-finds-unverified-style; negative: no-minor-sexualising-text. A10 positive: blue-hour-synonyms; negative: refuted-synonym-finds-nothing. A11 positive: three-groups-filled; boundary: word-in-two-groups-in-each.
- Risk: The fixture records every old id, name, synonym and tag as hashes before the change (REQ-7). A real rebuild needs the cached snapshots.

**W3-06 Sources behind retelling pages**  after: W3-04  acceptance: 3
- Files: inputs/records/, inputs/confirmations.jsonl, plugin/data/, tests/test_inputs.py, tests/test_real_dataset.py
- Test: A3 positive: traced-page-replaces-retelling; negative: changed-text-needs-new-check.
- Risk: The user agreed (2026-12-24) to trace mainland Chinese pages cited for 21 foreign styles and terms to their originals. Rewritten texts need a fresh independent check (REQ-3).

### Wave 4 — skill and documents

**W4-01 Skill, notices and documents**  after: W3-04  acceptance: 1, 9
- Files: plugin/skills/visual-vocabulary/SKILL.md, plugin/NOTICES.md, plugin/.claude-plugin/plugin.json, README.md, tests/test_plugin.py
- Test: A1 positive: family-answer-without-scripts; negative: absent-style-is-not-invented. A9 positive: author-answer-names-its-mark; boundary: author-only-match-explained.
- Risk: Fresh agents run the A1 and A9 cases, since code cannot test wording. The stylebook licence text is added to the notices.

## Simplicity check
- One evidence file instead of a second list of unsettled synonyms — taken
- One list of items that must be verified, with a kind, instead of two — taken
- Author search inside the styles command task — taken

## Questions asked
① — what — 「要不要先獨立做一項「擴充詞彙庫」的修改，包含畫風、構圖和打光，完成後再做 `image-prompt`？」
① — what — 「需要你決定：第一批收多少？你想選 A、B 還是 C？」
① — what — 「要不要收錄禁止商業使用的內容？你選 A 還是 B？」
① — what — 「就採用 A，可以嗎？」
① — what — 「要不要收錄作者與作品名稱？你想選 A、B 還是 C？」
① — what — 「這就是你要的嗎？」
① — what — 「要照這個用法，並確認上一則的完整需求嗎？」
② — behaviour — 「以上就是你要的使用方式嗎？」
② — behaviour — 「這些改動可以嗎？」 (later addition by the user, unasked: 「特徵敘述也加上日文版」; 「原文名稱應該要加（作為查證用） 另外我發現特徵敘述只是單純敘述視覺 沒有先敘述為何會產生那種視覺效果的歷史因素」; 「同意，刪除 analogue_digital 並修改驗收條件」; 「特定風格會慣用特定的技法組合 但是特定技法並不見得只會綁定單一風格使用」)
② — behaviour — 「你同意這個版本和三點調整嗎？」 (answer: 「同意，更新規格並開始套用」)
② — behaviour — 「要新增 `source_quotes`，保存關鍵原句嗎？」 (answer: 「好 新增 source_quotes」)
② — behaviour — 「只寫『版權所有』的網頁，要不要收錄原句？」 (answer: 「收錄，只排除明文禁止引用的網頁」)
② — behaviour — 「要照這個方式加進這一輪嗎？」 (paraphrases in `source_paraphrase`; answer: 「同意，加進這一輪，新增 source_paraphrase」)

## Risks
1. Risk: a new name or text sexualises minors or states private facts about an author; boundary test W3-04 in `tests/test_real_dataset.py`.
2. AI checks compare texts with sources but may still err. The marks say who checked, and each verified text shows its sources.
3. Sources may be unreachable, or refuse automated reading. Such a page is not counted; a style without enough sources is replaced.
4. No image is generated in this change, so whether a model follows a trait text stays unknown.
