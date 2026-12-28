# Complete modern clothing vocabulary from a fashion book and the web — plan
intent: 2026-12-28-complete-modern-clothing-words@c1f1b5f
spec: docs/loom/2026-12-28-complete-modern-clothing-words/spec.md@cbe1ac6
charter: 1.1

## Task DAG

New words enter as in the hairstyle change: rows in `inputs/design-words.jsonl` with the key
prefix `clothing:` (styles: `design:`), then `inputs/style-terms.jsonl` and
`pipeline.selection.record`. A held word gets sourced names under its existing key and keeps its
id. No task changes the pipeline or the lookup. Reading the book, research and checks run outside
the repository, by separate agents, several at a time; only the task's implementer writes
`inputs/`. Page images stay in the session's scratch folder. Every task that changes `inputs/`
rebuilds the plugin data and corrects the counts in README.md.

### Wave 0 — the words

**W0-01 Word list, names and import**  after: none  acceptance: 1, 2, 6, 7
- Files: docs/loom/2026-12-28-complete-modern-clothing-words/research/, inputs/, plugin/skills/visual-lexicon/data/, plugin/skills/visual-lexicon/NOTICES.md, README.md, tests/test_inputs.py, tests/test_real_dataset.py, tests/fixtures/snapshot.json
- Test: A1 positive: book-rows-have-outcomes; negative: added-row-missing-is-named. A2 positive: listed-names-held; boundary: missing-chinese-found-by-another-name (existing). A6 positive: gap-filled-or-explained; negative: gap-without-reason-named. A7 positive: old-ids-and-names-kept; negative: held-word-not-added-twice.
- Risk: REQ-1, REQ-2, REQ-6, REQ-7. The old snapshot is compared before it is made again. agent-decided: list and common mark are fixed before texts are written; hairstyle test helpers are parametrised, their cases preserved.

### Wave 1 — checked content

**W1-01 Styles: checked texts and prepared notes, with boundary test for excluded content**  after: W0-01  acceptance: 3, 4, 5, 8
- Files: inputs/, docs/loom/2026-12-28-complete-modern-clothing-words/research/, plugin/skills/visual-lexicon/data/, README.md, tests/test_inputs.py, tests/test_real_dataset.py
- Test: A3 positive: style-verified-or-explained; boundary: existing minors scan; negative: unsupported-stays-unverified. A4 positive: text-names-items-and-colours; negative: missing-colour-named. A5 positive: book-page-shown; negative: no-book-passage. A8 positive: 54-complete-notes; negative: missing-note-named.
- Risk: REQ-3, REQ-4, REQ-5, REQ-8. Researcher and checker are separate agents; the checker reads the page image. A rejected text is rewritten at most twice, then the word stays unverified with its reason.

**W1-02 Items, patterns, materials and silhouettes: checked texts**  after: W1-01  acceptance: 3, 5
- Files: inputs/, docs/loom/2026-12-28-complete-modern-clothing-words/research/, plugin/skills/visual-lexicon/data/, README.md, tests/test_inputs.py, tests/test_real_dataset.py
- Test: A3 positive: every-new-or-mapped-word-verified-or-explained; negative: unsupported-stays-unverified. A5 positive: book-based-text-names-its-page; negative: no-book-passage.
- Risk: REQ-3, REQ-5. Same research, check and rewrite limits as W1-01. agent-decided: widens the cases of W1-01 to all words instead of adding new ones; existing cases preserved.

## Simplicity check
- No new case for a word without a Chinese name; `test_unverified_word_without_a_name_is_found_by_another` covers it — taken
- No new scan for minors; `test_records_and_creators_hold_nothing_that_sexualises_minors` reads the new styles too — taken
- `plugin/.claude-plugin/plugin.json` stays unchanged; its description already names fashion — taken

## Questions asked
① — what — 54 種風格、通用單品、花紋素材和輪廓都收，配色只寫進風格說明，這樣可以嗎？
① — what — 書裡沒有的常用現代服裝，要不要用現成資料集和網路一起補？
① — what — 要能從風格查到它常用的單品嗎（先用文字寫，不新增連結欄位）？
① — what — 這是你要的範圍嗎？
② — behaviour — 這樣呈現對嗎？

## Risks
1. Risk: a new name or text sexualises minors, above all for styles worn by the young; boundary test W1-01, the existing scan in `tests/test_real_dataset.py`.
2. A page image can be misread. A second agent compares every book-based statement with the page.
3. user-decided 2026-12-28: merge this change once its checks find no problem (「途中沒有明顯問題可以直接合併」, typed 「圖中」); a failed or unresolved check returns to the user first.
4. user-decided 2026-12-28: the fashion world is the main field of research (「搜尋的領域應該要包含時尚界」); film, games, animation and manga support it.
5. user-decided 2026-12-28: Google's AI Mode is used through a browser. It leads to pages first; Risk 12 says when its answer itself is used.
6. The branch `feat/2026-12-26-expand-colour-culture` edits some same files; whichever merges later resolves them and rebuilds the data.
7. agent-decided: a source that blocks programs or asks for a human check is left; it is not worked around.
8. user-decided 2026-12-28: an item's text leaves colour out unless it identifies the item; a customary colour is worded as common, not required; styles always name colours. `inputs/records/guide.md` holds the rule.
9. user-decided 2026-12-28: an item's text tells its common variants, such as lengths, where sourced; no link field.
10. agent-decided 2026-12-28, after the user's question: garment lengths are describing words like the held sleeve lengths, so they are entries whose texts name the items they are common for.
11. user-decided 2026-12-28: a name that tells a cut or form of its own is a type and gets an entry without proof of being classic. agent-decided: names that only add a material or pattern need that proof.
12. user-decided 2026-12-28: when no readable page gives a fact, an AI Mode answer may be cited. The text stays unverified and names the statement; `inputs/records/guide.md` gets this exception.
13. user-decided 2026-12-28: every word, new or held, that the book maps to is researched and checked before the merge.
14. agent-decided: new rows cite no site whose robots.txt or terms refuse automated reading, and no page that reads as AI-written or machine-translated. Existing rows on such sites stay and are reported.
15. Main gained 223 clothing and uniform words on 2026-12-28. agent-decided: sixteen planned words are the same garments and map to those ids; checked texts replace one-book texts field by field, other fields stay.
16. agent-decided: a Chinese name found only in listings needs two Taiwan users or one authority; else it stays empty.
17. agent-decided: `clothing:silk_scarf` stays although the pages that showed it as a classic were barred later; its text rests on usable pages.
18. skipped-by-instruction: adversarial 2026-12-28
19. user-decided 2026-12-28: words are not merged lightly; one with its own background or tone is an entry (guide.md, "One word or two"). agent-decided: "duplicate" in Acceptance 7 means one word twice in one sense.
20. agent-decided: a name of this change stands on two entries only with a reason in `research/shared-names.jsonl`; that test replaces the clothing case of held-word-not-added-twice, which read main names only.
21. Fourteen held words got their book row only when the rows were mapped again. They have no checked text yet; `research/text-outcomes.jsonl` names them.
