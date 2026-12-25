# Design vocabulary and creators — plan
intent: 2026-12-25-expand-design-fields@a043052
spec: docs/loom/2026-12-25-expand-design-fields/spec.md@3b718d2
charter: 1.1

## Task DAG

Layout as before: `plugin/` ships, `pipeline/` builds, `inputs/` holds stored
decisions. New words enter through `inputs/style-terms.jsonl` and
`pipeline.selection.record`. `inputs/records/required.jsonl` lists what must be
verified and grows as items pass, so the inputs build after every task. A task that
changes the data format changes loader and build together and rebuilds `plugin/data/`.
Research runs beside waves 0 to 2, outside the repository; it enters in wave 3.
Every task that changes `inputs/` rebuilds `plugin/data/`, so the comparison of a real
rebuild with it stays green; W3-03 is the final rebuild and its boundary checks.

### Wave 0 — rename

**W0-01 Authors become creators**  after: none  acceptance: 6, 10
- Files: plugin/ekotoba/, pipeline/, inputs/categories.json, inputs/records/, plugin/data/, plugin/skills/visual-vocabulary/, tests/, README.md
- Test: A6 positive: every-old-author-found-as-creator; negative: old-domain-name-exit-2. A10 positive: ids-unchanged; negative: lost-id-is-named.
- Risk: Only the names in the spec's rename list (REQ-6); internal `author:` keys and the stylebook kind stay. Category confirmations are re-hashed. `tests/fixtures/before-design.json` records the dataset first. Existing cases preserved.

### Wave 1 — format and lookup on small fixtures

**W1-01 Roles, creations and originators**  after: W0-01  acceptance: 6, 8, 9, 12
- Files: plugin/ekotoba/dataset.py, plugin/ekotoba/cli.py, pipeline/records.py, pipeline/build.py, pipeline/maintain.py, plugin/data/, tests/
- Test: A6 positive: role-shown; negative: unknown-role-rejected. A8 positive: inventor-shows-technique-effect; negative: link-to-missing-entry-rejected. A9 positive: role-query-lists-holders; negative: word-in-text-not-listed. A12 positive: piece-shows-designer; boundary: no-designer-recorded.
- Risk: Entries `load`, `main`, `read_records` (REQ-6, REQ-8, REQ-9, REQ-12). A creator without a role still loads; the inputs test demands roles later. Originators are derived. Existing cases preserved, those on author traits widened.

**W1-02 Design command, unverified mark and merged ids**  after: W1-01  acceptance: 1, 3, 4, 11
- Files: plugin/ekotoba/, pipeline/records.py, pipeline/build.py, pipeline/selection.py, inputs/categories.json, inputs/selection.jsonl, plugin/data/, tests/
- Test: A1 positive: field-lists-verified; negative: unknown-place-exit-2. A3 positive: shared-word-in-both; negative: design-only-word-not-in-styles. A4 positive: verified-first; boundary: record-without-text-unverified. A11 positive: real-merged-id-names-successor; negative: successor-that-is-retired-rejected.
- Risk: Entry `main(argv)` (REQ-1, REQ-3, REQ-11). `design` reuses the listing of `styles`. `merged_into` is stored for both retired ids and kept by later selection runs. Existing cases preserved.

### Wave 2 — the lists enter

**W2-01 New words and their sources**  after: W1-02  acceptance: 5, 10
- Files: inputs/, pipeline/sources.py, plugin/NOTICES.md, plugin/data/, tests/test_inputs.py, tests/test_sources.py
- Test: A5 positive: at-least-1150-words; negative: unsourced-word-left-out-with-reason. A10 positive: wardrobe-and-sofa-bed-moved; negative: other-old-name-moved-is-named.
- Risk: One committed extract with a source id per value and one reader for it (REQ-5, REQ-10). Notes and shape sentences are not imported. Overlaps are judged one by one; a match keeps the old id.

**W2-02 Regional forms in the format and the lookup**  after: W2-01  acceptance: 13
- Files: plugin/ekotoba/dataset.py, plugin/ekotoba/cli.py, pipeline/records.py, pipeline/build.py, plugin/data/, tests/
- Test: A13 positive: generic-lists-forms-with-own-marks, form-names-its-generic; negative: unchecked-link-left-out, form-of-a-form-rejected; boundary: generic-without-text-unverified.
- Risk: Entries `load`, `main`, `read_records` (REQ-13). `regional_form_of` is stored on the form, the other side derived. The mark is the listed word's own, unlike that of originators. Existing cases preserved.

### Wave 3 — checked content

**W3-01 Checked texts and names of the priority words**  after: W2-01  acceptance: 2, 4
- Files: plugin/data/, inputs/records/, inputs/corrections.jsonl, inputs/confirmations.jsonl, tests/test_inputs.py
- Test: A2 positive: seven-examples-find-their-word; negative: name-of-another-thing-removed. A4 positive: 270-verified-with-80-furniture; negative: unsupported-text-stays-unverified; boundary: word-without-background-is-listed.
- Risk: Research and check by separate agents, in 26 packets (REQ-2, REQ-4). A rejected text is rewritten at most twice, then the word stays unverified with its reason.

**W3-02 Roles, missed creators, designers and inventors**  after: W3-01  acceptance: 6, 7, 8, 9, 12
- Files: plugin/data/, inputs/records/, inputs/style-terms.jsonl, inputs/selection.jsonl, inputs/decisions.jsonl, inputs/confirmations.jsonl, tests/test_inputs.py
- Test: A6 positive: every-creator-has-role; negative: missing-role-is-named. A7 positive: named-people-held; boundary: listed-exceptions-absent. A8 positive: invented-technique-has-trait; negative: inventor-without-technique-is-named. A9 positive: ten-verified-per-role; negative: unverified-not-counted. A12 positive: credited-designers-linked; boundary: disputed-credit-noted.
- Risk: Bulk roles are AI-judged and unverified (REQ-6 to REQ-9, REQ-12). Unnamed makers no source names go to the acceptance report. Texts cover the work only, never private facts.

**W3-04 Generic words and their regional forms**  after: W3-02  acceptance: 13
- Files: inputs/, plugin/data/, tests/test_inputs.py, docs/loom/2026-12-25-expand-design-fields/research/
- Test: A13 positive: thatched-roof-names-gassho-zukuri; negative: more-than-20-added-words-fails; boundary: added-words-outside-other-counts.
- Risk: Research and check by separate agents (REQ-13). Generic texts keep only what all covered regions share. Candidates and shared looks without a source go to the acceptance report.

**W3-03 Expanded build, with boundary test for excluded content**  after: W3-04  acceptance: 1, 3, 5, 10, 11
- Files: plugin/data/, README.md, tests/test_real_dataset.py
- Test: A1 positive: four-fields-filled; boundary: empty-field-is-named. A3 positive: art-deco-in-both; negative: picture-only-style-absent. A5 positive: unverified-word-by-english; negative: no-minor-sexualising-text. A10 positive: old-words-still-found; negative: only-two-names-moved. A11 positive: ek-008921-names-ek-006552; negative: unknown-id-names-nothing.
- Risk: Compares with `tests/fixtures/before-design.json` (REQ-10). A real rebuild needs the cached snapshots. README counts change here, its prose in W4-01.

### Wave 4 — skill and documents

**W4-01 Skill and documents**  after: W3-03  acceptance: 1, 9, 13
- Files: plugin/skills/visual-vocabulary/, plugin/.claude-plugin/plugin.json, README.md, inputs/records/guide.md, docs/loom/2026-12-24-expand-style-composition-lighting/research/notes/reuse-terms.md, tests/test_plugin.py
- Test: A1 positive: field-answer-without-scripts; negative: absent-style-not-invented. A9 positive: designers-by-role-answer; boundary: unverified-role-is-marked. A13 positive: generic-answer-tells-regional-differences; negative: absent-regional-form-not-invented.
- Risk: Fresh agents run both cases, since code cannot test wording. The heading "Quoted, 10 hosts" in the reuse notes is corrected. The guide gains the rules used for design words.

## Simplicity check
- One creators task instead of two over the same files — taken
- Loader and build changed together, two tasks instead of three — taken
- One extract and one reader for all new name sources — taken
- Rename limited to the spec's list, internal keys kept — taken
- No recomputing of check hashes, which do not cover the field name — taken

## Questions asked
① — what — 「這套分類可以嗎？收錄範圍選 A 還是 B？」
① — what — 「這是你要的嗎？」
① — what — 「這樣可以嗎？」
① — what — 「有沒有想新增或刪除的詞？有沒有想改成優先查證的詞？H 字、I 字輪廓，以及平紋、斜紋布…建議刪掉這四個，可以嗎？」
① — what — 「要補上這約 50 個家具款式嗎？」
① — what — 「這樣可以嗎？有沒有想新增、刪除，或調整優先順序的詞？」
② — behaviour — 「這樣的查詢方式和收錄內容，是你要的嗎？」
② — behaviour — 「這是你要的內容和查詢方式嗎？」 (answer: 「對」)
② — behaviour — 「那些改動，加上「在驗收報告列出缺少歷史背景的詞」，這樣可以嗎？」 (answer: 「可以，開始規劃並製作」)
① — what — 「這是你要的嗎？有沒有想新增或刪除的詞？」 (regional forms; answer: 「地區版本先這樣做吧」)
② — behaviour — 「這三點可以嗎？」 (own mark beside each linked word; a generic word without a sourced shared look stays unverified; entries may share a name; answer: 「ＯＫ」)
② — behaviour — 「要拿掉這兩個上限嗎？」 (305 verified and 1,277 new words; answer: 「數量上限拿掉吧」)

## Risks
1. Risk: a new name or text sexualises minors or states private facts about a creator; boundary test W3-03 in `tests/test_real_dataset.py`.
2. AI checks compare texts with sources but may still err. The marks say who checked, and each verified text shows its sources.
3. Museum and encyclopedia sites limit automated reading. Fewer than 270 verified words would miss Acceptance 4 and goes back to the user.
4. Site terms and the project licence are settled before the repository or the dataset goes public, not in this change.
5. Requirement change confirmed 2026-12-25: Acceptance 13 added, owned by new tasks W2-02 and W3-04, and W4-01. Acceptance 1 to 12 are unchanged, so W0-01, W1-01, W1-02 and their evidence stay valid.
6. Requirement change confirmed 2026-12-25: REQ-4 and REQ-5 lose their upper limits, their floors stay. Evidence for the floors stays valid; W3-02's follow-up changes the two test cases.
7. agent-decided: an inventor is shown as 發明者 of a material or picture style too; named pieces keep 設計者. The spec names techniques only, but "設計者" of stainless steel misleads. Goes to the acceptance report.
8. agent-decided: creators that checked texts name enter with a name, a role and one source, without a trait text; they stay 未查證 until two sources hold.
9. The spec's table on regional forms still speaks of "the 270 to 305 of REQ-4"; REQ-4 has only the floor of 270 since the user's decision of 2026-12-25.
10. About twenty picture styles that are design styles too (REQ-3) had no owner. W3-03 imports them after their own research and check.
11. Gassho-zukuri is not linked to the thatched roof: its sources describe a house with such a roof. W3-04 tests the supported English thatched roof instead.
12. agent-decided: descriptions of unchecked words come from Getty AAT scope notes only; the saved Wikidata copies name no revision. Words outside AAT or with a doubtful note have none; the acceptance report counts them.
13. Spellings of makers and words for which no page was found stay unfindable, although some texts of the dataset use them. The acceptance report lists them.
