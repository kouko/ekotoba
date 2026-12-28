# Complete modern clothing words — acceptance test evidence

Tried on 2026-12-28, in clean copies of the project: line 8, the counts and the suite at 95b3d6d, all other lines at ed53d44 or earlier as the re-runs say.

Complete package suite in a clean clone at 95b3d6d: `uv run pytest -q -rs` → 916 passed, 0 failed, 0 skipped, 54 s.
The adversarial step was skipped on the user's instruction (plan, Risk 18). Independent testers, never the implementer, tried every line.

## 1. 書中 54 種穿搭風格，以及有名稱的衣服、包、鞋、小物飾品、花紋素材與輪廓都逐一檢查過：已收錄的對應到原有詞條，符合條件的新增，其餘記下沒有收錄的原因。
- How I tried it: Seven rounds. Every row of `research/book-review.jsonl` was counted and compared with the dataset; about 50 printed pages were compared with the images; in the last two rounds all rows with a word of size, width, length or fit were read, not sampled.
- What came back: Book rows 4,663 and list rows 2,833: 0 without a reason or a target. Early rounds found missed words (cuts, lengths, sizes); the class was searched in full (168 groups) and the last six words were added at ed53d44.
- Evidence: tester notes of this change, commits named under the re-runs below.

## 2. 用中文、日文或英文能查到書裡沒有的常用現代款式與穿搭風格；某個語言沒有既有名稱時留空，仍可用其他語言查到。
- How I tried it: Common words chosen by the testers were searched in Chinese, Japanese and English with `ekotoba search <word>`: 145, 69, 45 and 59 words in four rounds. Every miss was searched again after its fix, and all names of the new entries were searched.
- What came back: All names of the new entries find their own entry first. Still without an entry, all in the gap table: tote backpack, 3WAY / convertible backpack, nylon pants, low cap, gathered bag, padded headband. Several gap rows say "not looked for". "barrel-leg jeans" finds nothing, "barrel jeans" works; the former is in the table since 95b3d6d.
- Evidence: tester notes of this change, commits named under the re-runs below.

## 3. 書裡對應到的已收錄詞，以及這次新增的詞，可以查看外觀特徵並知道是否查證過；無法查證的標為未查證並記下原因。
- How I tried it: Script over all book-mapped and new words: a look in zh, ja and en, a mark, a reason where unverified. Entries of each batch read in three languages; source pages of samples opened.
- What came back: No word without a look; no unverified word without a reason; no disagreement between the outcome table and the mark in the dataset.
- Evidence: tester notes of this change, commits named under the re-runs below.

## 4. 查詢書中的穿搭風格時，說明會寫出常用的單品與配色；有可靠來源時也可以查看由來。
- How I tried it: `ekotoba show <id>` for all 54 styles (script) and by eye against the book pages for more than 20 of them.
- What came back: Each names items and colours. No wrong item or colour was found. Styles without a sourced background show （無資料）.
- Evidence: tester notes of this change, commits named under the re-runs below.

## 5. 出自書籍的說明會顯示書名與頁碼，而且不含書中的原文段落或圖片。
- How I tried it: `ekotoba show` on book-based entries; every Japanese sentence that cites the book was compared with the page as read by text recognition.
- What came back: Title and page are printed. At 395ad78 two texts nearly repeated captions. All 1,406 Japanese sentences were ranked against their pages; 130 texts of 51 entries were reworded, checked by readers who had not written them. At ed53d44, 15 further texts were compared with the page images: no repeated sentence.
- Evidence: tester notes of this change, commits named under the re-runs below.

## 6. 書裡對應到的已收錄詞如果缺中文名或日文名，都查找過：找到有來源的名稱就補上，找不到就留空並記下原因。
- How I tried it: Script over the 75 missing (id, language) pairs; three cited pages opened.
- What came back: 0 pairs without an outcome, 0 empty names without a reason; the names stand on the three pages.
- Evidence: tester notes of this change, commits named under the re-runs below.

## 7. 原有詞彙仍然可以查到，編號不變；已收錄的詞不會重複成兩筆。
- How I tried it: All ids, names, synonyms, tags and aliases of origin/main compared with the new dataset; 60 random old names searched; new entries compared with old ones for near names.
- What came back: 14,210 ids kept; 0 names, synonyms or tags lost; one first name changed (ek-000190, the old name is a synonym); no doubles.
- Evidence: tester notes of this change, commits named under the re-runs below.

## 8. 54 種風格各有一筆整理資料，寫出整體感覺、輪廓、典型單品、配色與書中頁碼，供下一次修改角色設計 skill 使用。
- How I tried it: Script and eye over `research/style-notes.jsonl`.
- What came back: 54 notes, 54 different entries, no empty required field, every id opens. At ed53d44 this was wrong: 35 notes held an internal key instead of the id, found by the closing review. Fixed at 95b3d6d, where `ekotoba show` opened all 54 ids; see the last re-run.
- Evidence: tester notes of this change, commits named under the re-runs below.

## 9-16. chat flows
- How I tried it: Chat: the instructions of the skill were followed by hand and its commands run. `claude plugin install` was not tried. One live chat was held at ed53d44, see the re-run.
- What came back: Style 量產型, item 切爾西靴, list `design fashion-style`, source line of ek-014681, unverified ek-014681, unknown word 太空襪披肩: as specified. Missing or damaged file: the file is named, exit 2.
- Evidence: tester notes of this change, commits named under the re-runs below.

## 17-22. command flows
- How I tried it: Commands: `search`, `show`, `design fashion-style`, an unknown word, a copy with a missing file and one with a damaged file; `search` also with the network denied.
- What came back: Exit 0 on success, 1 with advice when nothing is found, 2 with the name of the file on damage. 1.3 s at a load average of about 16.
- Evidence: tester notes of this change, commits named under the re-runs below.

## Re-runs on 2026-12-28

- Rounds at 5f72710, a33ac48, 7d5d63d, 7951c3f and afd6303 found the defects named above; each was fixed and tried again.
- At 395ad78: lines 3, 4 and 7 work; line 1 partly (six words filed under wider words or missing); line 2 partly (names missing from the gap table); line 5 with the finding on wording.

## Re-run on 2026-12-28, at ed53d44

- Lines 1, 2, 3, 4, 5 and 7, and the flows search, show and source question: work. No defect found.
- Counts: 14,210 active entries on the base, 15,060 now, 850 new, 0 ids lost (two retired ids on both sides are not counted). The tester printed 15,058 because the retired ids were subtracted twice; recounted by the main agent from two plain copies.
- Marks of the 850: traits and background verified 59; traits verified with no background recorded 339; traits verified with an unverified background 165; traits unverified 287. 179 of the last show no source for the look, because the build publishes only book references of unverified values (existing rule of `pipeline/records.py`).
- Live chat, one question about 量產型 (look, items, colours, source), Claude Code with only this plugin loaded from the clean copy: it announced the lookup, ran `search` and `show ek-014719`, named items and colours, marked the background unverified, and gave the book with pages 256 and 257. 21 s.

## Re-run on 2026-12-28, at 95b3d6d, after the closing review

- Run by the main agent, not by an independent tester: line 8 (`ekotoba show` on the id of every note: 54 of 54 open), the counts and the complete suite.
- The other lines were not tried again: this commit changed punctuation in 32 zh texts and one colour, three ja texts, the ids of the notes, the guide, and removed one entry (化粧, make-up, out of scope).
- Counts: 15,059 active entries, 849 new, 0 ids lost; ek-014818 stays unused.
- Marks of the 849: 59 / 339 / 165 as above; traits not verified in all three languages 286 (276 in none, 10 in one or two, ek-014886 among them); 178 of the 286 show no source.
