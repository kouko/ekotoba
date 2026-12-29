# Stock characters group — acceptance test evidence

First tried on 2026-12-30, in a clean copy of the project at 2c62a63; every line was tried again at 9d73117, see the re-run at the end.
Two testers split the lines: one tried 1-5 and 9, the other 6-8.

## Setup and shared checks of lines 1-5 and 9

Setup: `git archive 2c62a63f... | tar x` into an empty folder, then ran `plugin/skills/visual-lexicon/bin/ekotoba` as the README says. No install step was needed. `ekotoba` below stands for that path.

Left out as told: rows 6, 7, 8 (rule texts, earlier entries, candidate table). The package suite was not run here.

Shared checks:

- `python3 ../acceptance/check_types.py` (`/private/tmp/claude-501/s/005473981381/scratchpad/acceptance/check_types.py`) calls only the shipped command and compares its answers. Output:

```
overview total 96 | collected over origins 96 | unmarked 13
combinations tried 755 without a match 618 wrong 0
options that give the same total by Chinese name 25 of 25
{'fields': 9, 'values': 575, 'verified': 76, 'printed 未查證': 510} problems 10 [10 x (id, 'looks', 'empty')]
looks per type [(0, 10), (1, 48), (2, 29), (3, 6), (4, 3)]
links {'similar': 32, 'narrower': 11, 'broader': 11} types with a broader or similar type 35
types listed as unverified 95 of 96
```

  No MISMATCH, BAD, LINK OUTSIDE or ONE-SIDED line was printed. 575 values counts each similar link from both sides (32 shown, 16 stored), so 575 - 16 = 559, the README's figure.
- `uv run --frozen pytest -q -p no:cacheprovider tests/test_cli_types.py tests/test_real_dataset.py -k "test_cli_types or type or origin"` -> `49 passed in 8.95s`. Supporting evidence; the verdicts rest on the manual runs.

## Setup of lines 6-8

Base: 61484a0e6caa45d4b3e866967c75a6b786984efb (origin/main, also the merge base).
Copies: `git archive <sha> | tar -x` into `data-base/` and `data-head/`. Scripts: `data-scripts/`.

## 1. Group with eleven origins, each with an entry
- How I tried it: `ekotoba types`; `catalogue.json` domains; wrong input `ekotoba search 偵探 --domain nope`, `ekotoba pool --subcategory stock-character/xx`, `ekotoba types --origin ''`.
- What came back: exit 0; folklore 7, general 1, ja-acg 9, ja-popular 4, ja-stage 8, ko-modern 5, ko-stage 7, west-modern 19, west-stage 15, zh-modern 10, zh-stage 13 (sum 98; two types have two origins). Domains: `stock-characters {'en': 'Stock characters', 'zh': '角色典型'}`, `visual-basics`, `visual-creators`.
- Wrong input: 沒有這個領域 plus the three domains (exit 2); 找不到相符的子分類詞彙 (exit 1); usage text (exit 2).

## 2. A type without one fixed look
- How I tried it: `ekotoba find 武術宗師`; `ekotoba show ek-015079`; `show ek-015080`, `show maid`, `show ek-005120`; a count over `data/records-types.jsonl`; wrong input `find 不存在的典型xyz`, `find ''`, `show ''`, `show 不存在xyz`.
- What came back: `ek-015079 武術宗師 ... 角色典型／華語現代作品與大眾文化`, exit 0. It shows 個性與行為, four 常見樣子 (each with its work or period), 可以改的部分, 故事作用與觀眾預期. ek-015080 蛇蠍美人 has two looks and all other parts.
- Why partly: 10 types have no look: ek-015104 紈褲子弟, ek-015166 超級反派, ek-015130 三枚目, ek-015157 absent-minded professor, ek-015158 最後的女孩, ek-015164 サイドキック, ek-015168 鄰家女孩, ek-015170 喬克, ek-015154 tricky slave, ek-015084 gentleman detective. 48 more have one look. 24 lack 可以改的部分, 4 lack 故事作用與觀眾預期, 1 lacks 個性與行為. All four parts with two or more looks: 33 of 96. REQ-2 of the spec asks for two or more looks for a type with no single fixed look. The intent also lets fields without a source stay empty, and the command prints （無資料）. Which of the 48 have one fixed look was not judged.
- Wrong input: 找不到對應的詞 (exit 1); usage (exit 2); usage (exit 2); 找不到這筆詞彙 (exit 1).

## 3. 女僕 and 偵探 from both sides, one entry
- How I tried it: `ekotoba pool --subcategory` with `subject/occupation`, `stock-character/ja-acg`, `stock-character/west-stage`, `stock-character/west-modern`; `ekotoba find 女僕`, `find 偵探`; `ekotoba search 女僕 --domain stock-characters`, and the same for 偵探.
- What came back: ek-000246 女僕 in occupation (主分類) and in ja-acg and west-stage (次要分類（主：職業與身分）); ek-005120 偵探 in occupation and in west-modern. `find` shows 人物與主體／職業與身分 and 也是角色典型（未查證）. `search --domain stock-characters` lists the same ids first.
- Wrong input: as in row 1; `pool --subcategory ''` -> 找不到相符的子分類詞彙.

## 4. Broader and similar types
- How I tried it: `ekotoba show ek-015083`, `show ek-005120`, `show ek-015080`, `show ek-015091`; every link of all 96 types by the script; `show ek-015079` (no link); `show 不存在xyz`.
- What came back: ek-015083 -> 上層典型：偵探（ek-005120）, 相近典型：gentleman detective（ek-015084）. ek-005120 -> 下層典型 ek-015083 and ek-015084. ek-015084 -> 上層典型 ek-005120, 相近典型 ek-015083. ek-015080 -> 相近典型：ヴァンプ（ek-015081）. Every link target is a type and shows the link back. No link -> （無資料）; absent id -> 找不到這筆詞彙 (exit 1).

## 5. Sources and unverified marks
- How I tried it: the script read `show --json` and the printed `show` of all 96 types: every value has at least one page, every page is printed, every filled line has 已查證 or 未查證, and no page is on pixiv.net or donmai.us. It found no breach. Wrong input: `show ''` (usage, exit 2), `show 不存在xyz` (exit 1).
- Sample, one type for each origin, unverified values of all values: 山姥 6/6, reluctant hero 5/5, 惡役千金 6/8, 太妹 7/9, 赤姫 5/5, 男二 5/5, マルトゥギ 5/6, マニック・ピクシー・ドリーム・ガール 5/5, ブリゲッラ 4/7, 惡婆婆 4/6, 彩旦 1/4. All 11 are listed as 未查證; 53 of 66 values are unverified. Read in full as printed: ek-015091, ek-015117, ek-015084, ek-015139 and the entries of rows 2 to 4.
- Pages opened with curl and compared with some of the claims citing them: en.wikipedia Elderly_martial_arts_master (strict; avenged when killed), zh.wikipedia 風清揚 (白鬚青袍, 嗓音低沉), 洪七公 (長方臉, 補釘, 打狗棒, 大葫蘆), 一代宗師 (長衫白帽, only in the title of a cited news item), en.wikipedia French_maid (black-and-white; cheeky). Each contains the claim compared. The other pages were not opened.

## 6. 收錄規則寫明角色典型的條件，並說明職業與親屬稱謂何時不收。
- How I tried it: read `git diff origin/main HEAD -- inputs/judging-guide.md`; ran `search` for 護士, 姑姑, nurse, aunt, 惡毒繼母, 蛇蠍美人, 女僕, 偵探; listed all 96 type records by name.
- What came back, section "Stock characters" of `inputs/judging-guide.md`:
  - "A word is a stock character when the word itself carries a fixed audience expectation"
  - "A fixed look is optional"
  - "The group leaves out plain occupations and kinship terms. They name a job or a relation and nothing more, such as nurse or aunt."
  - "stepmother is a kinship term, wicked stepmother is a stock character"
  - The rejection list exempts stock characters from "without a fixed visible form".
- Data: nurse = ek-001443, `subject/occupation`, no type record. 惡毒繼母 = ek-015118, in the new domain. 姑姑 finds only ek-012869 (aunt and niece), no type record.
- Named test: `test_guide_names_only_existing_categories` passed. It checks category ids only; the verdict rests on the reading.

## 7. 原有詞條沒有遺失，編號不變，原有查法仍能找到它們。
- `python3 -I data-scripts/compare.py data-base data-head`:
  - `entries base 15074 head 15167`, `lost ids: []`, `added: 93 ['ek-015079'] ['ek-015171'] highest old id: ek-015078`
  - `changed fields of old entries: {'secondary_categories': 3, 'synonyms': 1}`
  - ek-000246 maid: + `stock-character/ja-acg`, `stock-character/west-stage`
  - ek-005120 detective: + `stock-character/west-modern`
  - ek-013748 sukeban: + `stock-character/ja-popular`, + Japanese synonym スケバン
  - Records lost or changed: creators 0 of 1373, styles 0 of 1012, terms 0 of 6246; all three description files identical.
  - Old subcategories lost or changed: 0 of 120. Only `catalogue.json`, `manifest.json` and `visual-basics-subject.jsonl` differ among the old files.
- `python3 -I data-scripts/lookups.py data-base data-head`: `lookups 95 same 89`. Exit codes agree in every pair. The six that differ only gain lines or a higher total:
  - `search 水 --all`: + ek-013748, ek-015085, ek-015101, ek-015104, ek-015125
  - `search 女僕`: total 16 -> 19, the ten shown are the same
  - `search 偵探`: + ek-015083, ek-015080, ek-015084, ek-015161
  - `search detective`: + ek-015083, ek-015084
  - `show maid`, `show detective`: + origins and the type part
- `data-scripts/wide_lookups.py`, on 40 random old entries and 40 of the category `subject`, each by every name it has:
  - `searches 210 identical 204`
  - `own entry in the first ten at base but not at HEAD: 0`
  - `own entry not in the first ten at base either: 0`
  - `order of old results changed: 0`
  - A first run with a larger sample hit its 550 s limit and gave no result; the sample was made smaller.
- Named tests, `uv run pytest -q -p no:cacheprovider <tests>` in the HEAD copy, in one run with those of rows 6 and 8: `11 passed in 8.22s`.
  - `test_no_entry_lost_or_changed_what_the_snapshot_holds`
  - `test_every_name_synonym_tag_and_alias_is_what_the_search_compares`
  - `test_entry_is_found_by_its_names`
  - `test_every_published_id_keeps_its_word`
- The snapshot fixture was regenerated in this change, so the no-loss verdict rests on the direct comparison with the base, not on that test.

## 8. 候選總表的每一筆都保留在儲存庫中。
- File: `docs/loom/research/2026-12-29-start-from-base-image/type-candidates.jsonl`. `git log` shows one commit for it, b73c98b.
- `git show b73c98b:<file> > data-first-candidates.jsonl`, then `python3 -I data-scripts/candidates.py <first> <head>`:
  - `lines 20548 blank 0` for both; every line parsed as JSON
  - `byte-identical: True`, `rows lost: 0 rows added: 0`, `exact duplicate rows: 0`
- Named test: `test_table_of_candidates_keeps_every_row` passed; it requires `n` to run from 1 to 20,548.
- Scope: item 14 of `docs/loom/research/2026-12-29-start-from-base-image.md` names words that never entered the table (186 nicknames of real people, 8 unparsed slang lines, some pages not fetched).

## 9. Filtering
- How I tried it: `ekotoba types --origin 歐美現代作品與大眾文化 --role 對手 --genre 犯罪`; `--origin 華語現代作品與大眾文化 --genre 江湖武俠`; `--role 對手 --sample 5`; `--unmarked`; all 755 combinations of zero or one origin, role and genre by the script, compared with the marks of each type.
- What came back: ek-015080 蛇蠍美人 (1 筆相符, exit 0); 武術宗師, 掃地僧, 俠女; 5 of 25; 13 types without marks. 755 of 755 correct; exit 1 for each of the 618 without a match.
- Wrong input: `--role 反派` -> 沒有這個故事作用：反派 plus the six roles (exit 2); `--origin ''`, `--genre ''`, `--sample 0`, `--role` twice, `--unmarked --role 對手`, `--bogus` -> usage (exit 2); `--origin west-modern --role 旁人 --genre wuxia` -> 沒有符合全部條件的典型，請減少一個條件 (exit 1).

## Setup
- Commands, in the HEAD copy with an empty `CLAUDE_CONFIG_DIR`: `claude plugin marketplace add ./`, `claude plugin install ekotoba@ekotoba`.
- Output: `Successfully added marketplace: ekotoba`, `Successfully installed plugin: ekotoba@ekotoba (scope: user)`.
- The installed copy's `bin/ekotoba show ek-000246` and `bin/ekotoba types` returned the maid entry and the 11 origins.

## Further visible flows of the spec
HEAD export 2c62a63 against an export of origin/main (61484a0).
- `find スケバン`: base 找不到對應的詞 (exit 1); HEAD ek-013748 太妹, 也是角色典型（未查證） (exit 0). `search` likewise.
- Words only in the texts of a type: 打狗棒 -> 武術宗師, 長菸嘴 -> 蛇蠍美人, 薛蟠 -> 紈褲子弟, 低租金 -> 冷硬派偵探, each marked 只在說明文字中提到 by `find` (exit 0); base finds none. 獵鹿帽 lists the hat before 偵探; 眼罩 lists 中二病 after all ten name matches. `search` gives the same types without the mark, which the spec asks only of `find`.
- `show` of nine entries that are no type (ek-000252, ek-013757, ek-004560, ek-011125, ek-000029, ek-000108, ek-014918, ek-014113, tag jitome): text and exit code identical to base; `--json` adds only `"type": null`.

## Labelling comparison by the builders
Not run by the testers. Two AI labellers marked the 96 types apart from each other, and the builders compared the marks.
- Types with exactly the same marks, of 96: origins 92, story roles 79, genres 73.
- The weak genre option was `everyday`, with kappa 0.63.

## Package suite
Not run by the testers. `package-tests` ran it apart, in a clean worktree at 2c62a63 with the download cache present, and recorded a pass.

## Re-run on 2026-12-30, at 9d73117

Clean `git archive` export of 9d73117ccc1cd0032505dd4af4d2c6536255e886; base export of 61484a0e6caa45d4b3e866967c75a6b786984efb. Nothing was carried over. The package suite was not run here.

Setup:
- The README's commands run in the export without an install step.
- With an empty `CLAUDE_CONFIG_DIR`, `claude plugin marketplace add ./` and `claude plugin install ekotoba@ekotoba` succeeded. The installed copy found 武術宗師 and printed the overview.

Output of `check_types.py`, which calls only the shipped command:

```
overview total 96 | collected over origins 96 | unmarked 13
combinations tried 755 without a match 616 wrong 0
options that give the same total by Chinese name 25 of 25
{'fields': 9, 'values': 565, 'verified': 72, 'printed 未查證': 504} problems 8 [8 x (id, 'looks', 'empty')]
looks per type [(0, 8), (1, 56), (2, 24), (3, 7), (4, 1)]
links {'similar': 32, 'narrower': 11, 'broader': 11} types with a broader or similar type 35
types listed as unverified 95 of 96
```

It shows each similar link from both sides (32 shown, 16 stored): 565 - 16 = 549 values, the README's figure.

Tests: `uv run --frozen pytest -q -p no:cacheprovider tests/test_cli_types.py tests/test_add_words.py tests/test_real_dataset.py tests/test_inputs.py -k "test_cli_types or test_add_words or type or origin or guide or snapshot or every_published_id or candidates or found_by_its_names"` -> `103 passed in 50.44s`. Supporting evidence.

- 1: re-tested. `ekotoba types`: folklore 7, general 1, ja-acg 9, ja-popular 4, ja-stage 8, ko-modern 5, ko-stage 7, west-modern 19, west-stage 15, zh-modern 10, zh-stage 13. `search 偵探 --domain nope` lists the three domains (exit 2); `pool --subcategory stock-character/xx` -> 找不到相符的子分類詞彙.
- 2: re-tested. `find 武術宗師` -> ek-015079. `show ek-015079` has 個性與行為, 可以改的部分, 故事作用與觀眾預期 and two 常見樣子: martial arts films (an old man, calm, meditating in a dojo) and films set at Shaolin (usually the abbot). All its values are 未查證.
  - Counts over `records-types.jsonl` of 96 types, at 2c62a63 -> 9d73117: no look 10 -> 8; one look 48 -> 56; no 可以改的部分 24 -> 26; no 故事作用與觀眾預期 4 -> 6; no 個性與行為 1 -> 1; all four parts with two or more looks 33 -> 29.
  - No look: ek-015084 gentleman detective, ek-015104 紈褲子弟, ek-015118 惡毒繼母, ek-015130 三枚目, ek-015154 tricky slave, ek-015157 absent-minded professor, ek-015164 サイドキック, ek-015166 超級反派.
  - No 故事作用與觀眾預期: ek-015085, ek-015092, ek-015097, ek-015136, ek-015155, ek-015157. No 個性與行為: ek-015161.
  - Which of the 56 have one fixed look was not judged. The intent lets fields without a source stay empty.
  - `find 不存在的典型xyz` -> 找不到對應的詞 (exit 1).
- 3: re-tested. ek-000246 女僕 in `subject/occupation`, `stock-character/ja-acg` and `stock-character/west-stage`; ek-005120 偵探 in `subject/occupation` and `stock-character/west-modern`.
- 4: re-tested. ek-015083 -> 上層典型 ek-005120, 相近典型 ek-015084; ek-005120 -> 下層典型 ek-015083 and ek-015084; ek-015081 -> 相近典型 ek-015080. The script found no one-sided link and no link to a non-type. `show 不存在xyz` -> 找不到這筆詞彙 (exit 1).
- 5: re-tested. For all 96 types every value has a page, every page is printed, every filled line has a mark, and no page is on pixiv.net or donmai.us. One type for each origin: 11 of 11 listed as 未查證, 53 of their 66 values unverified.
  - Opened with curl and compared with new texts: en.wikipedia Elderly_martial_arts_master (serene and calm, meditating in a dojo, East Asian male, usually the abbot, reformed villain, lecherous in Japanese media, students rescue or avenge him), Final_girl (knife or chainsaw), Yama-uba (yōkai). Each contains the points compared. The other pages were not opened.
- 6: re-tested. `inputs/judging-guide.md` is unchanged in the fix range. Its section "Stock characters" still says that a fixed look is optional and leaves out plain occupations and kinship terms, such as nurse or aunt. `search 護士` -> ek-001443, whose `type` is null; `search 姑姑` -> only ek-012869; `search 惡毒繼母` -> ek-015118.
- 7: re-tested. `compare.py`: base 15074, head 15167, lost ids none, 93 added, changed fields of old entries only on ek-000246, ek-005120 and ek-013748; creators, styles, terms and descriptions lost or changed 0; old subcategories lost or changed 0 of 120. `lookups.py`: `lookups 95 same 89`; the six others (`search 水 --all`, 女僕, 偵探, detective, `show maid`, `show detective`) only gain lines or a higher total. `wide_lookups.py` was not run again.
- 8: re-tested. `candidates.py`: 20548 lines, none blank, byte-identical to the first commit b73c98b, rows lost 0, added 0. The file is unchanged in the fix range.
- 9: re-tested. 755 of 755 combinations correct. `--origin 歐美現代作品與大眾文化 --role 對手 --genre 犯罪` -> ek-015080. `--role 反派` lists the six roles (exit 2); `--unmarked --role 對手` and `--origin ''` -> usage (exit 2); no match -> 沒有符合全部條件的典型，請減少一個條件 (exit 1).

Flows:
- Overview: fantasy 6 -> 7 (山姥), scifi 2 -> 3 (ek-015165), lead 23 -> 22 (武術宗師); 13 unmarked.
- Filtering: as line 9; `--origin folklore --genre fantasy --sample 2` -> 5 筆相符，隨機顯示 2 筆.
- Finding a word: `find スケバン` -> ek-013748 (base: none). 長菸嘴 -> ek-015080 and 低租金 -> ek-015083, each marked 只在說明文字中提到. 打坐 -> 盤腿坐 by name, then 武術宗師 with the mark. 獵鹿帽 lists the hat before 偵探. 眼罩 lists 中二病 after the name matches. `search` gives the same types without the mark. 打狗棒 and 薛蟠 find nothing now, because the fix removed the texts about single characters.
- Reading a type: as lines 2 and 4. `show` of nine non-types (ek-000252, ek-013757, ek-004560, ek-011125, ek-000029, ek-000108, ek-014918, ek-014113, jitome) is identical to base.
- Following a result: ids from find, from filters and from links were opened with `show`; the script opened all 96.

Adding a word, in a separate export with a copy of the download cache. The stock-character row was taken from `.agents/skills/enrich-lexicon/SKILL.md` and put on one line:
- With `"synonyms": {"zh": "隱者"}`: `第 1 行（type:sample_hermit）：synonyms 的 zh 必須是清單`, `沒有儲存任何變更`, exit 1. `inputs/` and the data folder stayed identical to the clean export.
- As documented: `共 15168 筆：新增 1 筆`, `角色典型新增 1 筆`, `add-words 完成：新增 1 筆`, exit 0. `find 隱士` -> ek-015172 under 角色典型／華語傳統戲劇與表演, its text marked 未查證 with its page.
- The same row again: `跳過 1 筆`, exit 0.

### Package suite at 9d73117
`package-tests` ran it apart, in a clean worktree with the download cache present, and recorded a pass.

### Programs that tests run
The code reviewer read the tests: build.py, maintain.py, records.py, selection.py, type_records.py, cli.py and dataset.py are all run by the changed test files. No coverage tool was used.
