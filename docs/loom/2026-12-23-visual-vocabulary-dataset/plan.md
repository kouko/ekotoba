# Shared visual vocabulary dataset with zh/ja/en lookup — plan
intent: 2026-12-23-visual-vocabulary-dataset@5651728
spec: docs/loom/2026-12-23-visual-vocabulary-dataset/spec.md@ac9076c
charter: 1.1

## Task DAG

Layout: `plugin/` is what ships (manifest, skill, lookup, dataset);
`pipeline/` holds build code; `inputs/` holds stored decisions;
`.cache/` holds downloaded snapshots and is Git-ignored.

### Wave 0 — shared format

**W0-01 Dataset loader and test setup**  after: none  acceptance: 6, 10
- Files: pyproject.toml, uv.lock, .gitignore, docs/loom/KICKOFF-DEFAULTS.md, plugin/ekotoba/dataset.py, tests/test_dataset.py, tests/fixtures/dataset/
- Test: A6 positive: load-entry-without-tag; negative: reject-entry-without-any-name. A10 positive: load-with-network-blocked; negative: damaged-file-is-named.
- Risk: Entry `load(root)` hides files, manifest and licence joins (REQ-3, REQ-10). agent-decided: `uv` environment, pytest for tests, standard library only under `plugin/`.

### Wave 1 — lookup and build on small fixtures

**W1-01 Search command**  after: W0-01  acceptance: 1, 5, 14
- Files: plugin/ekotoba/cli.py, plugin/bin/ekotoba, tests/test_cli_search.py
- Test: A1 positive: search-three-languages; boundary: local-wiki-searched-when-present. A5 positive: domain-filters-results; negative: unknown-domain-exit-2. A14 positive: count-shown; boundary: no-tag-stated.
- Risk: Entry `main(argv)`; order and totals follow REQ-1 and REQ-7. agent-decided: matching stays inside this module. The Git-ignored local wiki file is joined when present, else its field is empty.

**W1-02 Show, sources and check commands**  after: W1-01  acceptance: 3, 4, 8, 11, 12
- Files: plugin/ekotoba/cli.py, tests/test_cli_entry.py
- Test: A3 positive: show-all-fields; boundary: empty-field-shown. A4 positive: check-tag-alias; negative: check-unknown-tag. A8 positive: excluded-reason; negative: search-omits-excluded. A11 positive: origin-shown; negative: unconfirmed-shown. A12 positive: sources-listed; boundary: revision-shown.
- Risk: JSON is a contract for later skills, so tests compare the complete object (REQ-4). Converted Chinese shows its original (REQ-3). Retired ids and held tags have their own messages.

**W1-04 Deterministic build**  after: W0-01  acceptance: 8, 9
- Files: pipeline/build.py, tests/test_build.py, tests/fixtures/inputs/
- Test: A8 positive: excluded-tag-and-aliases-absent; negative: undecided-tag-held-back. A9 positive: two-builds-byte-identical; negative: failed-check-keeps-old-dataset.
- Risk: Entry `build(inputs, claims, out)`; claims are passed in, so tests need no downloads (REQ-9). agent-decided: OpenCC `s2tw`, script only, pinned by the lock file.

**W1-05 Corrections and confirmations**  after: W1-04  acceptance: 15, 17
- Files: pipeline/build.py, tests/test_build_decisions.py
- Test: A15 positive: correction-survives-rebuild; negative: orphan-correction-listed. A17 positive: core-confirmed; negative: unconfirmed-core-blocks-publish-but-is-reviewable; boundary: changed-value-becomes-unconfirmed.
- Risk: Confirmations bind to a value hash (REQ-17). The build merges first and checks the core last, returning merged entries and the unconfirmed list without replacing the dataset.

**W1-06 Source removal and a second domain**  after: W1-01, W1-05  acceptance: 7, 16
- Files: pipeline/build.py, tests/test_build_changes.py
- Test: A7 positive: old-domain-results-unchanged; negative: referenced-home-domain-removal-fails. A16 positive: removed-source-has-no-values; boundary: shared-value-and-correction-remain.
- Risk: The second domain exists only in fixtures (REQ-7). AI results derived from a removed source must go too (REQ-16).

### Wave 2 — real sources and upkeep

**W2-01 Source fetch and readers**  after: W1-04  acceptance: 12
- Files: pipeline/sources.py, inputs/sources.json, .gitignore, tests/test_sources.py, tests/fixtures/snapshots/
- Test: A12 positive: values-carry-pinned-source; negative: checksum-mismatch-rejected; boundary: local-wiki-text-absent-from-built-files.
- Risk: Raw files hold adult rows and stay in `.cache/`. Wiki text goes to `.local/`, never into build claims. agent-decided: Wikidata and Wikipedia extracts are committed; they cannot be re-fetched byte for byte.

**W2-02 Selection, exclusion and ids**  after: W2-01  acceptance: 8, 13
- Files: pipeline/selection.py, inputs/exclusion-rules.json, inputs/categories.json, tests/test_selection.py
- Test: A8 positive: adult-meaning-in-description-excluded; negative: work-specific-clothing-kept. A13 positive: low-count-style-term-selected; negative: quality-word-rejected.
- Risk: `inputs/selection.jsonl` is both decision record and id register: id, key, status, reason, core flag (REQ-8, REQ-13). Ids are never reused; the build only reads them.

**W2-03 Maintenance command**  after: W1-06, W2-02  acceptance: 15, 16
- Files: pipeline/maintain.py, tests/test_maintain.py
- Test: A15 positive: correct-shows-old-and-new; negative: correction-of-unknown-id-refused. A16 positive: removal-preview-counts; negative: failed-download-keeps-dataset; boundary: preview-changes-nothing.
- Risk: Commands: fetch, rebuild, review, correct, confirm, remove-source (REQ-15, REQ-16). Review and confirm read the merged result, not `plugin/data/`. Removal needs an apply flag, used only after the user's yes.

### Wave 3 — real content

**W3-01 Fetch, exclusion rules and 300-tag trial**  after: W2-02  acceptance: 3, 8
- Files: inputs/sources.json, inputs/exclusion-rules.json, inputs/categories.json, inputs/judging-guide.md, tests/test_inputs.py
- Test: A3 positive: trial-tags-have-valid-category; negative: wrong-verdicts-change-nothing (in tests/test_selection.py). A8 positive: known-adult-tags-excluded; negative: harmless-lookalike-kept.
- Risk: One reading decides exclusion, category and selection together. A second judge repeats the trial blind, to measure agreement. Report counts and adjust subcategories; a main-category change stops for the user.

**W3-03 Style and texture terms**  after: W3-01  acceptance: 12, 13
- Files: inputs/style-terms.jsonl, inputs/mappings.jsonl, inputs/wikidata.jsonl, inputs/wikipedia.jsonl, tests/test_inputs.py
- Test: A12 positive: article-has-url-and-revision; negative: missing-revision-rejected. A13 positive: style-terms-are-candidates; negative: wrong-sense-article-not-mapped.
- Risk: Articles can have the wrong sense, so each mapping is reviewed (REQ-13). Fetch slowly; Wikipedia limited requests earlier. The list precedes the full pass, so one pass judges every candidate.

**W3-02 Full decision pass and id assignment**  after: W3-03  acceptance: 3, 8, 13
- Files: inputs/decisions.jsonl, inputs/exclusions.jsonl, inputs/selection.jsonl, tests/test_inputs.py
- Test: A3 positive: every-selected-id-has-category; negative: unplaced-tag-goes-to-review. A8 positive: every-candidate-has-one-decision; negative: doubtful-tag-not-selected. A13 positive: five-style-groups-filled; negative: style-term-below-threshold-kept.
- Risk: Names alone miss adult tags, so AI reads every description (REQ-8). Results carry origin `ai`. Ids and the 300 most-used tags are fixed after the pass.

**W3-06 Corrections made by the AI**  after: W2-03, W3-02  acceptance: 8, 17
- Files: pipeline/build.py (entry: `build`), pipeline/maintain.py, tests/test_build_decisions.py, tests/test_maintain.py
- Test: A8 positive: dropped-claim-lets-next-source-win; negative: adult-text-is-stored-as-hash-only. A17 positive: ai-correction-is-not-user-confirmed; negative: unmatched-dropped-claim-is-reported.
- Risk: The build counts every correction as the user's, false for AI ones (REQ-17). agent-decided: bad source texts are dropped by hash, so their text never enters Git.

**W3-07 Include adult tags, and fix the core**  after: W3-06  acceptance: 3, 8
- Files: inputs/exclusion-rules.json, inputs/categories.json, inputs/judging-guide.md, inputs/selection.jsonl, inputs/decisions.jsonl, inputs/exclusions.jsonl, inputs/held.jsonl, tests/test_inputs.py
- Test: A3 positive: explicit-tags-have-their-subcategory; negative: wrong-verdicts-change-nothing (in tests/test_selection.py). A8 positive: adult-tag-is-selected; negative: tag-sexualising-minors-excluded.
- Risk: user-decided: only what sexualises minors stays excluded (REQ-8). AI judges every tag released by the changed rules. Existing ids stay.

**W3-04 Core content review**  after: W3-07  acceptance: 17
- Files: inputs/confirmations.jsonl, inputs/corrections.jsonl, tests/test_inputs.py
- Test: A17 positive: core-fields-all-confirmed; negative: changed-value-becomes-unconfirmed (in tests/test_build_decisions.py).
- Risk: AI checks every filled core field against its sources; doubtful items go to the user (REQ-17). Known faults from the source research are corrected.

**W3-05 First real build, with boundary test for excluded content**  after: W1-02, W3-04  acceptance: 1, 8, 9
- Files: plugin/data/, tests/test_real_dataset.py
- Test: A1 positive: jitome-by-japanese-name; negative: known-bad-names-absent. A8 positive: entries-hold-no-excluded-tag; boundary: exclusion-list-holds-name-and-reason-only. A9 positive: real-rebuild-identical; negative: input-change-detected.
- Risk: Boundary cases come first. The rebuild case needs `maintain fetch`; without `.cache/` it skips, saying "snapshots not fetched". One recorded run with snapshots is required (REQ-9).

### Wave 4 — skill and documents

**W4-01 Vocabulary skill, plugin manifest and documents**  after: W3-05  acceptance: 2, 10, 12
- Files: plugin/.claude-plugin/plugin.json, .claude-plugin/marketplace.json, plugin/skills/visual-vocabulary/SKILL.md, README.md, plugin/NOTICES.md, tests/test_plugin.py
- Test: A2 positive: disdain-description-finds-jitome; negative: no-match-invents-no-tag. A10 positive: fallback-reads-files-without-scripts; negative: no-file-access-is-stated. A12 positive: every-source-has-notice; negative: the same case names a source without one.
- Risk: Fresh agents run the A2 and A10 cases, since code cannot test meaning (REQ-2). Notices include both `amenorira` texts and CC BY-SA attribution (REQ-12).

## Simplicity check
- One reading pass for exclusion, category and selection instead of two — taken
- Excluded-content boundary cases inside the first real build, review as its own task — taken
- Show, sources and check commands as one task — taken
- Skill, README and notices as one task — taken
- One file as selection record and id register — taken

## Questions asked
① — what — 「你現在在 ComfyUI 裡怎麼找標籤、寫提示詞？最花時間或最常出錯的是哪一步？」
① — what — 「你最想畫的是哪一種圖：動漫插畫、寫實照片，還是其他風格？」
① — what — 「先做這個，會延後你手上的什麼事？」
① — what — 「內容正確的話，請回覆「確認，縮小版」或「確認，完整版」」
② — behaviour — 「這些行為符合你要的嗎？」
② — behaviour — 「作品專屬的服裝和道具要收錄嗎？」
② — scope — 「請回覆「照建議」，或告訴我哪幾組要改。」 (held groups; answer: 「全部都收」)
② — scope — 「請回覆 A 或 B，或告訴我哪一列要改。」 (adult rule; answer: 「B」, changed Acceptance 8 confirmed with 「確認」)

## Risks
1. Risk: a text that sexualises minors reaches the shipped dataset through a synonym, alias or description; boundary test W3-05 in `tests/test_real_dataset.py`.
2. An upstream repository may disappear, so a rebuild on a new machine could fail. The committed dataset stays usable.
3. AI classification and review cover about 10,000 tags and may contain errors. They are marked as AI, and everything outside the core stays unconfirmed.
4. A source licence may have changed since the research. It is read again before each source is pinned.
