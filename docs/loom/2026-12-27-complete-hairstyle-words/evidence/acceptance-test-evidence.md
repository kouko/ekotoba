# Complete hairstyle words — acceptance test evidence

Tried on 2026-12-27, in a clean copy of the project at ff29df9.

Three independent testers used clean clones without an install step. The command is
`plugin/skills/visual-lexicon/bin/ekotoba`. Rounds: 8fe501e, 3405616, 0187978, 5b697ba, ff29df9.
The per-word list of words without verified text, with reasons, is `unverified-words.md` beside this file.

## 1. 五本髮型書中有名稱的髮型與可組合的元素都逐一檢查過
- How tried: a script compared every row of `research/book-review.jsonl` with the dataset; 103 book pages were viewed for missed names (a sample, at 3405616); the rows changed since were compared with their printed pages.
- What came back: 1,227 rows: 608 held, 313 added, 306 left out; 0 rows disagree with the dataset or lack a reason. Rows changed at 5b697ba: 縮毛矯正 p. 35 and デジタルパーマ p. 93 added, ストレートパーマ p. 35 and ストパ p. 92 left out; all right against the page.
- Nits: デジタルツールで描く! p. 24 (hair ornaments, out of scope) has no row; `search ストレートパーマ` finds nothing.

## 2. 用中文、日文或英文能查到書裡沒有的常用髮型
- How tried: `ekotoba search` for the four examples and three name lists; then the 17 names missed at 0187978, and 錫紙燙, 五分刈り, 哪吒頭, 海灘波浪.
- What came back: the four examples are first hits; list 1: 65 of 65 rows; list 2: 141 of 162 names; list 3: 47 of 47 looks. Of the 17, 10 are found (8 new entries, 2 synonyms) and 7 are left out with a recorded reason (黑長直, 油頭推剪, 髮簪盤髮, 漂髮, cornrow ponytail, afro fade, ネオウルフ). 錫紙燙 is found; 五分刈り, 哪吒頭 and 海灘波浪 find nothing and are left out with a reason. The look of 海灘波浪 is held as beach waves / ビーチウェーブ (ek-011678).
- Limit: list 4 was fresh at 0187978 and found 14 of 31. The newest entries came from its misses, so the final figure is not a fresh sample.
- History: partly at 8fe501e, 3405616 and 0187978; works at 5b697ba and ff29df9.

## 3. 常用的髮型與元素，以及新增的其他頭髮詞彙，可以查看查證過的外觀特徵
- How tried: recount of all common or added words; the 10 newest entries, the 17 of the round before and about 65 earlier ones read in three languages; a sample compared with the cited pages.
- What came back: 615 words: 425 verified (272 hairstyles, 153 elements), 141 described and unverified, 49 without text. 0 words lack a recorded reason; 0 verified texts have fewer than two languages or two sites. No contradiction with a page. The 14 texts reworded at ff29df9 agree across their languages.
- Nits: 110 of the 141 unverified texts show no source line in `show`, by design; `wig` (ek-005138) has no 未查證 mark.

## 4. 出自書籍的說明會顯示書名與頁碼，而且不含書中的原文段落或圖片
- How tried: `show` on every word citing a book; 20 printed pages compared by eye at 3405616 and page 74 for ek-000726 at 0187978; Japanese texts compared with machine-read page text; search for picture files.
- What came back: 202 of the counted words plus ek-000726 cite a book; 0 malformed references, 0 stored book quotes or paraphrases, 0 pictures. The longest run shared with a page is 11 characters, an ordinary phrase.

## 5. 原本缺少日文名或中文名的頭髮詞彙都查找過
- How tried: a script compared all 82 records of `research/missing-names.jsonl` with the dataset; the 28 web addresses of filled names were opened.
- What came back: 82 of 82 match; ja 29 filled and 45 empty, zh 2 filled and 6 empty; every empty one has a reason. 26 of the 28 names were found on their page; トップノット and オールバック rest on search results, because the page shows a challenge to programs.

## 6. 原有詞彙仍然可以查到，編號不變；已收錄的髮型不會重複成兩筆
- How tried: entry-by-entry comparison with e916809; 646 old names searched with the old and the new command; new entries read beside their neighbours; 98 selected dataset tests.
- What came back: 11,185 ids kept, 516 added, 11,701 in total; 0 names, synonyms or tags lost. All 646 found; one first hit changed (まとめ髪: ek-001690 now before ek-002918). 98 tests passed.
- Changed at ff29df9: 飛仙髻 finds ek-000726 and ek-011296; the tags of ek-011267 and ek-011248 read 未確認.
- Nit: ek-011703 錫紙燙 and ek-011479 ツイストパーマ read alike; both are new.

## Flow: Asking the agent in chat
- How tried: a tester followed SKILL.md by hand (not a separate chat session) for a hairstyle, an unverified word, a list, a source, a word not held, and a missing dataset.
- What came back: 公主切 gives ek-001174 with look, parts and six sources; 本多髷 and 錫紙燙 are marked 未查證.

## Flow: Looking up directly by command, also offline
- How tried: search, show, no match, no network, an empty data folder; 38 focused tests for damaged data.
- What came back: `search 離子燙` gives ek-011700 first, exit 0; `search 'zzqqxx髮型'` gives 找不到相符的詞 with advice, exit 1. The real dataset was not damaged by hand, because a safety guard blocked those commands.

## Re-run on 2026-12-27, at ff29df9
- 1 to 6: re-tested by script and by search. The comparison with printed pages rests on the earlier rounds, because no book reference changed.
- Flows: one chat row and the two success rows of the command re-tested; the other rows rest on 5b697ba, because the command and the skill did not change.
- Preview of `remove-source` for a book: works. In a fresh clone it first stops until the source files are fetched; that message is partly English and does not name the fetch command (nit).

Mechanical checks at ff29df9: 986 package tests passed; the rebuild changes nothing; the one kept adversarial program passes.
