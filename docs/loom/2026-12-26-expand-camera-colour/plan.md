# Camera, photography and colour-scheme vocabulary — plan
intent: 2026-12-26-expand-camera-colour@e0cafb2
spec: docs/loom/2026-12-26-expand-camera-colour/spec.md@cf364db
charter: 1.1

## Task DAG

New words enter as in the design change: rows in `inputs/design-words.jsonl` with the
key prefixes `camera:` and `scheme:`, then `inputs/style-terms.jsonl` and
`pipeline.selection.record`. A word that the dataset already holds gets its sourced
names under its existing key and keeps its id. Every task that changes `inputs/`
rebuilds `plugin/data/` and corrects the counts in README.md, which a test compares
with the data. Research and checks run outside the repository, by separate agents,
several at a time.

### Wave 0 — the words

**W0-01 Word list, names and import**  after: none  acceptance: 1, 2, 3, 5
- Files: docs/loom/2026-12-26-expand-camera-colour/research/, inputs/, plugin/NOTICES.md, plugin/data/, README.md, tests/test_inputs.py, tests/test_real_dataset.py, tests/fixtures/before-camera.json
- Test: A1 positive: long-lens-by-three-names; negative: empty-group-is-named. A2 positive: split-complementary-by-name; negative: colour-name-absent. A3 positive: every-added-row-is-held; negative: row-without-outcome-is-named; boundary: word-without-chinese-found-in-english. A5 positive: old-ids-and-names-kept; negative: held-word-not-added-twice.
- Risk: REQ-1, REQ-2, REQ-3, REQ-5. agent-decided: reuse the extract and reader of the design words, whose per-name sources fit. The fixture records the dataset first. Existing cases preserved.

### Wave 1 — checked content

**W1-01 Checked texts of the priority words, with boundary test for excluded content**  after: W0-01  acceptance: 4
- Files: inputs/, docs/loom/2026-12-26-expand-camera-colour/research/, plugin/data/, README.md, tests/test_inputs.py, tests/test_real_dataset.py
- Test: A4 positive: every-priority-word-verified-or-explained; negative: unsupported-text-stays-unverified; boundary: word-without-background-is-listed.
- Risk: REQ-4. Researcher and checker are separate agents. A rejected text is rewritten at most twice, then the word stays unverified with its reason. Existing cases preserved.

**W1-02 Common words that were already held, with corrections from the audit**  after: W1-01  acceptance: 3, 4
- Files: inputs/, docs/loom/2026-12-26-expand-camera-colour/research/, plugin/data/, README.md, tests/test_inputs.py, tests/test_real_dataset.py
- Test: A3 positive: common-search-word-finds-its-entry; negative: contradicting-outcome-is-named. A4 positive: held-common-word-verified-or-explained; negative: barred-site-not-cited.
- Risk: REQ-3, REQ-4. agent-decided: common words held before this change count as priority words, since Acceptance 4 excludes none. agent-decided: a site whose robots.txt or terms forbid automated reading gives no new source. Existing cases preserved.

### Wave 2 — documents

**W2-01 Documents and trial of the skill**  after: W1-02  acceptance: 1, 2
- Files: README.md, plugin/.claude-plugin/plugin.json, inputs/records/guide.md, plugin/skills/visual-vocabulary/, tests/test_plugin.py
- Test: A1 positive: long-lens-look-answered; negative: absent-word-not-invented. A2 positive: triadic-scheme-answered; boundary: unverified-word-is-marked.
- Risk: REQ-1, REQ-2. Fresh agents run the chat cases, since code cannot test wording. The skill changes only if a trial fails.

## Simplicity check
- No change to `pipeline/sources.py`, whose reader takes any key — taken
- No rebuild and no new data tests in W2-01; the existing rebuild and safeguard tests cover the new words — taken

## Questions asked
① — what — 臉型五官要排在下一輪，還是併進這一輪？
① — what — 要選 A（文字＋參考色碼）嗎？
① — what — 這是你要的嗎？（範圍與數量）
② — behaviour — 這些就是你想看到的嗎？
② — behaviour — 你會需要依年代列出色名嗎？
② — behaviour — 要照這樣加上年代欄位嗎？
② — behaviour — 這是你要的嗎？（國家或地區＋年代版）
② — behaviour — 這樣分可以嗎？（共用色名）
① — what — 要拆成兩輪嗎？
① — what — 歐洲共用的色名放同一筆，可以嗎？
② — behaviour — 這是你要的嗎？（縮小後的範圍與畫面）
② — behaviour — 這是你要的嗎？（型號與動畫攝影詞的最終範圍）
① — what — 要改成這樣嗎？（拿掉數量目標，改成檢查常用詞有沒有收齊）

## Risks
1. Risk: a new name or text sexualises minors; boundary test W1-01, the existing scan in `tests/test_real_dataset.py`.
2. AI checks compare texts with sources but may still err. The marks say who checked, and each verified text shows its sources.
3. Requirement change confirmed 2026-12-26: Acceptance 3 and 4 lose their amounts and ask for coverage of the chosen lists. No task had landed; the word lists gathered so far stay valid as candidates.
4. Names without a sourced translation stay empty, so more words than before may lack Chinese or Japanese. The acceptance report counts them.
5. Licences of newly registered sources are opened and recorded before import; a source without clear terms gives names only, word by word.
6. user-decided 2026-12-26 (kouko): merge trunk as it stands — main keeps PR #4 (the exclusion rule stays retired, the 17 tags stay entries, PRINCIPLES.md and the image-prompt acceptance line stay exactly as main has them); no restoring change. 「直接先合併回 main」「幫我直接合併」
