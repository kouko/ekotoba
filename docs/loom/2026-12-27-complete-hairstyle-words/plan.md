# Complete hairstyle vocabulary from books and the web — plan
intent: 2026-12-27-complete-hairstyle-words@18c2436
spec: docs/loom/2026-12-27-complete-hairstyle-words/spec.md@edcdcb1
charter: 1.1

## Task DAG

New words enter as in the camera change: rows in `inputs/design-words.jsonl` with the key
prefix `hair:`, then `inputs/style-terms.jsonl` and `pipeline.selection.record`. A held word
gets sourced names under its existing key and keeps its id. Every task that changes `inputs/`
rebuilds the plugin data and corrects the counts in README.md. Reading the books, research
and checks run outside the repository, by separate agents, several at a time; only the task's
implementer writes `inputs/`. Page images stay in the session's scratch folder.

### Wave 0 — the format and the words

**W0-01 Books as references**  after: none  acceptance: 4
- Files: pipeline/records.py, plugin/skills/visual-lexicon/ekotoba/cli.py, plugin/skills/visual-lexicon/SKILL.md, plugin/skills/visual-lexicon/references/styles-and-authors.md, inputs/records/guide.md, tests/test_records.py, tests/test_cli_entry.py
- Test: A4 positive: book-title-and-page-shown, unverified-text-keeps-its-book; negative: books-of-one-language-stay-unverified; boundary: malformed-isbn-or-page-is-named.
- Risk: REQ-4. Entries: `records.build` and the `show` command. agent-decided: `_page` returns the ISBN as host, so one book is one source; texts cite the Japanese edition only, by a guide rule. Existing cases preserved.

**W0-02 Word list, names and import**  after: none  acceptance: 1, 2, 5, 6
- Files: docs/loom/2026-12-27-complete-hairstyle-words/research/, inputs/, plugin/skills/visual-lexicon/data/, plugin/skills/visual-lexicon/NOTICES.md, README.md, tests/test_inputs.py, tests/test_real_dataset.py, tests/fixtures/before-hair.json
- Test: A1 positive: every-book-word-has-an-outcome; negative: added-row-missing-from-data-is-named. A2 positive: french-braid-by-name; boundary: word-without-chinese-found-in-english. A5 positive: missing-name-filled-or-explained; negative: gap-without-reason-is-named. A6 positive: old-ids-and-names-kept; negative: held-word-not-added-twice.
- Risk: REQ-1, REQ-2, REQ-5, REQ-6. The fixture records the dataset first. agent-decided: common words are marked before research. Existing cases preserved.

### Wave 1 — checked content

**W1-01 Checked texts of the common words, with boundary test for excluded content**  after: W0-01, W0-02  acceptance: 3, 4
- Files: inputs/, docs/loom/2026-12-27-complete-hairstyle-words/research/, plugin/skills/visual-lexicon/data/, README.md, plugin/.claude-plugin/plugin.json, tests/test_inputs.py, tests/test_real_dataset.py
- Test: A3 positive: every-common-word-verified-or-explained; negative: unsupported-text-stays-unverified; boundary: whole-hairstyle-tells-its-elements. A4 positive: book-based-text-names-its-page; negative: no-book-passage-and-no-chinese-edition-cited.
- Risk: REQ-3, REQ-4. Researcher and checker are separate agents; the checker reads the page image. A rejected text is rewritten at most twice, then left out, and the word stays unverified with its reason.

**W1-02 Checked texts of the other new words**  after: W1-01  acceptance: 3, 4
- Files: inputs/, docs/loom/2026-12-27-complete-hairstyle-words/research/, plugin/skills/visual-lexicon/data/, README.md, tests/test_real_dataset.py
- Test: A3 positive: every-new-word-verified-or-explained; negative: unsupported-text-stays-unverified. A4 positive: book-based-text-names-its-page; negative: no-book-passage-and-no-chinese-edition-cited, both over the new texts.
- Risk: REQ-3, REQ-4. The user added the 130 new words that are not common (Risk 8). Same research, check and rewrite limits as W1-01; these words are rarer, so more stay unverified. Existing cases preserved, widened to all new words.

### Wave 2 — common words still missing, and anime tags

**W2-01 Anime tags of words with their own key**  after: W1-02  acceptance: 2, 6
- Files: pipeline/, inputs/, plugin/skills/visual-lexicon/data/, plugin/skills/visual-lexicon/NOTICES.md, README.md, tests/
- Test: A2 positive: hair-word-shows-its-tag-and-source; boundary: tag-missing-from-the-count-source-comes-from-the-second-list; negative: tag-of-another-entry-is-refused. A6 positive: other-entries-stay-unchanged; negative: changed-id-is-named.
- Risk: Risk 9. Entry: `maintain rebuild`. agent-decided: a stored key-to-tag field, not corrections, so `show` names the true source. `test_every_published_id_keeps_its_word` is narrowed to that field; other cases preserved.

**W2-02 Missing common styles, tag words and corrections**  after: W2-01  acceptance: 1, 2, 3, 4, 5, 6
- Files: inputs/, docs/loom/2026-12-27-complete-hairstyle-words/research/, plugin/skills/visual-lexicon/data/, README.md, tests/
- Test: A1 positive: book-headings-have-rows; negative: missing-key-named. A2 positive: box-braids-found; boundary: mustache-spelling. A3 positive: new-words-explained; negative: unsupported-stays-unverified. A4 positive: book-page-named; negative: no-passage. A5 positive: gaps-explained; negative: false-reason-named. A6 positive: ids-kept; negative: no-duplicates.
- Risk: REQ-1 to REQ-6, Risks 9 and 10. Same research, check and rewrite limits as W1-01. Existing cases preserved, widened.

## Simplicity check
- An unverified text keeps its book references whatever its check says, without a condition — taken
- No code that joins the two ISBNs of a translation; a guide rule and one data test — taken
- No separate documents task; closing acceptance testing runs the chat cases — taken
- No new tests for cases that `tests/test_sources.py` and `test_source_rule` already hold — taken

## Questions asked
① — what — 只用書，或書＋網路查證並補上常用髮型？
① — what — 收齊元素並用文字寫出組成，或另加細分類與連結？
① — what — 這個範圍是你要的嗎？
① — what — 這 130 個只有名稱和分類的新詞，這次先不補，或一起補？
① — what — 1,000 次以下的髮型標籤與新詞的標籤，這次一起補，或之後再補？
② — behaviour — 查詢與來源顯示的結果這樣對嗎？

## Risks
1. Risk: a new name or text sexualises minors; boundary test W1-01, the existing scan in `tests/test_real_dataset.py`.
2. A page image can be misread. A second agent compares every book-based statement with the page.
3. agent-decided: the branch stands on main without the character-design change (PR #8), not cleared for merging. PR #8 and the colour-culture branch edit some same files; whichever merges later resolves them and rebuilds the data.
4. The books lie on an external drive; if it is unplugged, book work stops and web work continues.
5. user-decided 2026-12-27: men's hair must not be missed (「男性髮型也不要漏掉歐」). agent-decided: two independent list pages of men's styles also make a word common; W0-02 imports, W1-01 verifies.
6. agent-decided: each book is registered as its own source in `inputs/sources.json`, so a name taken from it shows the book title without new code.
7. user-decided 2026-12-27: merge this change through the Loom flow once its checks find no problem (「檢查沒問題就幫我走 loom 流程合併吧」); a failed or unresolved check returns to the user first.
8. user-decided 2026-12-27: the 130 new words outside the common mark get checked texts in this change too (「這 130 個也一起補完」), known to delay the merge. It widens REQ-3; names, ids and the finished texts of W1-01 stay valid.
9. user-decided 2026-12-27: review the hair tags used fewer than 1,000 times, add missing looks and attach tags to new words in this change (「一起補吧」). Widens REQ-2 and REQ-3; finished words stay valid. General limit unchanged.
10. agent-decided: acceptance testing at 8fe501e found book headings without a row and common styles missing. The books are read again completely, and general style lists are swept, instead of narrowing what "common" means.
