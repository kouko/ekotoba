# Admit general tags by their highest count across the tag lists — acceptance test evidence

Tried on 2026-12-28, in a clean copy of the project at 78d68bb.

Sections 1 to 8 hold the first run, at c9724aa. The last "Re-run" section, at 78d68bb, holds the current results. Ids of new entries moved between the runs, because the branch is unpublished.

Setup: a fresh clone at the full commit c9724aacc5aa8e6964953be2001553972bfce305, next to an
export of the base c03e15b. The pinned lists were copied in; the SHA-256 of all six files of the
four counting lists equals the one in `inputs/sources.json`. The lookup ran with the system
Python from the clone, with no installation, as the README says. No page was requested.
Installing as a Claude Code plugin was not tried.

The counts below come from a script written for this test. It reads the lists with the Python CSV
reader and imports nothing of the project. The before/after comparison loads each version's data
with that version's own loader. The complete package suite was not run here.

"General" is category 0 in three lists and 通用 in danbooru-zh-dict. Tags are compared in lower
case, with underscores and spaces as one.

## 1. 任一份有次數的清單記錄達 1,000 次的一般標籤，都有判斷結果：已收錄、併入現有詞條、不收錄或留待使用者決定；後兩者附理由。
- How I tried it: took the highest count of each general tag in the four lists, then looked for each tag at 1,000 or more among the anime tags and tag aliases of the dataset, and in `inputs/selection.jsonl`.
- What came back: 39,922 general tags, 10,393 at 1,000 or more.

  | outcome | tags |
  |---|---:|
  | anime tag of an entry | 9,671 |
  | tag alias of an entry | 140 |
  | rejected, with a reason | 355 |
  | undecided, with a reason | 225 |
  | no outcome of its own | 2 |

- The two without an outcome: `colorful_background` (highest 2,673, tagdb-updater; 2,192 amenorira; 2,351 wangjue520) and `fanchild` (highest 4,131, tagdb-updater). Neither is in an entry or has a row in any file of `inputs/`. `ekotoba check colorful_background fanchild` prints 找不到 for both and exits 1.
- Cause: tagcomplete names them as aliases of `multicolored_background` (undecided before this change, reason: deprecated) and `if_they_mated` (rejected). The project's test `test_every_common_tag_has_an_outcome` passes because it accepts the reason of the tag that a list names as the owner. For `colorful_background` that reason does not hold: amenorira marks the owner as deprecated and names `colorful_background` as one of its replacements.
- New in this change: 2,286 selected, 137 rejected (116 by judgement, 21 by an existing rule), 76 undecided. No older verdict changed or disappeared. No new row concerns a tag below 1,000.
- 95 tags joined 94 entries (91 older, 3 new); each is shown in its entry as the tag or as an alias.
- Evidence: script output above; `inputs/selection.jsonl`.

## 2. 搜尋 duo、white streaks、newsboy cap，都找得到對應的詞條。
- How I tried it: `ekotoba search duo`, `ekotoba search "white streaks"`, `ekotoba search "newsboy cap"`.
- What came back, first line of each, exit 0 each time:

  ```text
  ek-011704  雙人      デュオ        duo            使用 1375818 次  未查證
  ek-011713  白色挑染  （無資料）    white_streaks  使用 35582 次    未查證
  ek-001275  報童帽    キャスケット  cabbie_hat     使用 19856 次    未確認
  ```

- `search 白色挑染` and `search 報童帽` list the same entries first. In the base, `show duo` prints 找不到這筆詞彙.
- Evidence: captured output.

## 3. 新收錄的標籤顯示使用次數和次數的來源清單，且次數是各份清單中最高的。
- How I tried it: compared the count, its source and the source of the tag of all 2,286 new entries with the highest count in the lists. Then `ekotoba show` on duo, white streaks and on_food.
- What came back: 0 differences. Sources: tagdb-updater 2,261, amenorira 15, wangjue520 10. `show duo` prints `使用次數：1375818［來源：tagdb-updater；未確認］`.
- The 23 older entries that had no tag and gained one also show the highest count, among them ek-006557 (complementary_colors, 2,708) and ek-006619 (retrofuturism, 2,938).
- Evidence: script output; captured output.

## 4. 新規則實施前已收錄的詞條全部保留，編號、名稱、說明和使用次數不變；併入新標籤的詞條只增加該標籤的資訊。
- How I tried it: compared every field of all 11,701 older entries, with sources, original texts and confirmation marks, before and after. A change from empty to filled, or a list that still has every old item in the old order, counts as a gain; anything else is a violation.
- What came back: 0 lost entries, 0 violations, 93 entries with gains.

  | gain | entries |
  |---|---:|
  | Chinese name filled | 67 |
  | Japanese name filled | 58 |
  | Chinese description filled | 75 |
  | Chinese / English / Japanese synonyms | 88 / 71 / 3 |
  | tag aliases | 76 |
  | anime tag and usage count, where there was none | 23 |

- 91 of the 93 have a joined tag. The other two are ek-006557 and ek-006619, whose own tag now reaches 1,000.
- The research record files only gained lines; no line was removed or changed.
- Evidence: script output; `git diff --numstat` of the data folder.

## 5. 四份清單都低於 1,000 次的一般標籤，不會因為這次變更被收錄。
- How I tried it: took the lowest highest count among the new entries and among the joined tags.
- What came back: the lowest new entry is `bell_sleeves` with exactly 1,000. All 95 joined tags and both tags gained by older entries are at 1,000 or more.
- Evidence: script output; `test_a_rare_or_undecided_tag_is_not_collected` passed.

## 6. 頭髮等另外挑選的主題詞和媒材標籤，仍然不看次數。
- How I tried it: compared the chosen terms and the entries with a shown count below 1,000, before and after, and ran the tests of the selection rule.
- What came back: 4,353 chosen terms before and after, none lost. 230 entries show a count below 1,000, as before; 135 of them are hair words. 31 of the 50 tags that end in `(medium)` are below 1,000. All stay in the dataset.
- Evidence: script output; `test_low_count_style_term_selected` and `test_chosen_term_keeps_its_low_count_and_its_aliases` passed.

## 7. 品質詞、網站或檔案資訊，以及畫師、角色和作品的標籤，仍然不收錄。
- How I tried it: applied the terms and keys of `inputs/exclusion-rules.json` to every new tag, looked up the category that each list gives it, and read all 2,286 new tags once.
- What came back: no new tag meets a rule, and no list puts one in a category other than general. `search masterpiece` finds nothing; `show masterpiece` exits 1; `check twitter_username` prints 找不到.
- Seen while reading: `album_name`, `pairing_name`, `food_name` and `vehicle_name` are new entries for text within the picture, while the rule list rejects `song name`, `character name` and `company name`. Two costume tags carry a character's name (`…_(cosplay)`); they stand for the costume. `luminosite_eternelle` is an entry, while the similar `la_grondement_du_haine` is undecided.
- Evidence: script output; captured output; `test_common_tags_that_are_no_vocabulary_are_not_collected` passed.

## 8. README 的收錄規則寫明，使用次數取各份清單中的最高值。
- How I tried it: read the section 收錄規則.
- What came back: 「一般標籤的使用次數取四份標籤清單中的最高值；媒材標籤和另外挑選的詞彙不看使用次數。」 The next sentence says that older words keep the count they showed. The number of words in the README, 12,614 and 1,373, adds up to 13,987.
- Evidence: `README.md`, section 收錄規則.

## UI flows
- New word in full: `show duo` prints the usual fields, the count with its list and 未確認; exit 0.
- Tag joined to an older entry: `show "newsboy cap"` prints ek-001275 with `標籤別名：newsboy_cap`, `中文名稱：報童帽` and `使用次數：19856`. In the base the Chinese name and the aliases were empty and the count was the same.
- Language without a name: `show "white streaks"` prints `日文名稱：（無資料）`; exit 0.
- Existing word: the output of `show long_hair` is byte for byte the same in the base and now.
- Rejected or undecided tag: `show masterpiece` and `show areolae` print 找不到這筆詞彙; exit 1.

## Tests run in the clean copy
- Selection tests, source tests and the probe of the added words: 83 passed.
- The tests of `tests/test_real_dataset.py` for common tags, highest counts, rare or undecided tags and non-vocabulary: 9 passed.

## Other numbers
- New entries: 834 without a Japanese name, 3 without a Chinese name (`fur_cuffs`, `holding_polearm_behind_back`, `sailor_lapels`), 1 without a Chinese description. No name is marked as made by AI, and no name is marked as confirmed.
- The nine older undecided tags `detached_hair`, `calico`, `chin_strap`, `presenting_armpit`, `expressions`, `x`, `sword_behind_back`, `weapon_behind_back` and `soul_gem` are still undecided. Likely owners exist now: `severed_hair`, `calico_cat` or `calico_(pattern)`, `chinstrap`, `presenting_own_armpit`, `multiple_expressions`, `x_(symbol)`, `holding_sword_behind_back`, `holding_weapon_behind_back` and `soul_gem_(madoka_magica)`.
- 9 English names belong to both a new and another entry, such as `tripod` and `spiral`.

## Re-run on 2026-12-27, at 68826a8
The fix c9724aa..68826a8 changes how aliases are read, so every line was tried again with the same scripts and commands, in the same clone moved to 68826a890511b9483f5e71553bb705a44a02f73a.

- 1: re-tested (first run: partly) — recount of all 10,393 tags at 1,000 or more: 9,672 anime tags of entries, 140 tag aliases, 356 rejected, 225 undecided, 0 without an outcome, 0 without a reason. New in this change: 2,287 selected, 138 rejected (117 by judgement, 21 by rule), 76 undecided. `show colorful_background` prints ek-013990 彩色背景 with 2,673 uses from tagdb-updater. `fanchild` has its own rejected row with a reason, and `show fanchild` exits 1. The project's test no longer accepts the reason of an owner tag.
- 2: re-tested — the three searches give the same first lines as before.
- 3: re-tested — 2,287 new entries, 0 differences. Sources: tagdb-updater 2,262, amenorira 15, wangjue520 10.
- 4: re-tested — 11,701 older entries, 0 lost, 0 violations, 93 with gains; every kind of gain has the same number as before. 91 older entries with a joined tag + ek-006557 and ek-006619 = 93. 91 older + 3 new entries (ek-011860, ek-012871, ek-013282) = 94 entries that took in the 95 tags.
- 5: re-tested — lowest new entry `bell_sleeves`, 1,000.
- 6: re-tested — 4,353 chosen terms, none lost; 230 entries below 1,000, 135 of them hair words, as before.
- 7: re-tested — no new tag meets a rule or has another category in a list.
- 8: re-tested — the sentence is unchanged; the README now says 12,615 and 1,373, together 13,988.
- UI flows: re-tested — same output as in the first run; `show long_hair` is still byte for byte that of the base.
- Tests: selection tests, source tests and the probe, 84 passed. The nine slow real-data tests were not run again; the recount above covers what the fix changed in them.
- Other numbers: 835 new entries without a Japanese name, 3 without a Chinese name. For `colorful_background` the list's Japanese name was dropped as wrong: the text in that column, 多彩背景, is Chinese.

## Re-run on 2026-12-28, at 80ed014
The fix aa1f747..80ed014 changes 12 verdicts, a few names and the code that reads the counts, so every line was tried again with the same scripts and commands, in the same clone moved to 80ed014c52f5aa1bce28887ba1931daf62d84b33.

- 1: re-tested — all 10,393 tags at 1,000 or more: 9,660 anime tags of entries, 140 tag aliases, 356 rejected, 237 undecided, 0 without an outcome, 0 without a reason. New in this change: 2,275 selected, 138 rejected, 88 undecided. Against 68826a8 exactly 12 verdicts changed, all from selected to undecided: `looking_away`, `holding_person`, `oni_horns`, `martial_arts`, `pouty_lips`, `untied`, `watching`, `wood`, `luminosite_eternelle`, `pokemon_focus`, `shiny_and_normal`, `regional_and_normal`. No other reason changed. 95 tags joined 94 entries.
- 2: re-tested — the three searches list duo (ek-011704), white_streaks (ek-011712) and cabbie_hat (ek-001275) first.
- 3: re-tested — 2,275 new entries, 0 differences. Sources: tagdb-updater 2,257, wangjue520 10, amenorira 8.
- 4: re-tested — 11,701 older entries, 0 lost, 0 violations, no id moved, 93 with gains: 91 with a joined tag, and ek-006557 and ek-006619. The other 3 of the 94 entries are new: ek-011857, ek-012866, ek-013276.
- 5: re-tested — lowest new entry `bell_sleeves`, 1,000.
- 6: re-tested — 4,353 chosen terms, none lost; 230 entries below 1,000, 135 of them hair words, as before.
- 7: re-tested — no new tag meets a rule or has another category in a list; `check masterpiece twitter_username` prints 找不到 for both.
- 8: re-tested — the sentence on the highest count is unchanged; the README now says 12,603 and 1,373, together 13,976.
- UI flows: re-tested — same output as before for duo, newsboy cap, white streaks, masterpiece and areolae; `show long_hair` is still byte for byte that of the base.
- Tests: selection tests, source tests and the probe, 84 passed. The slow real-data tests were not run again.
- Other numbers: 832 new entries without a Japanese name, 3 without a Chinese name.
- `check` finds `hakurei_shrine` and `voile`, but not `scarlet_devil_mansion`, which was undecided in the base.
- Not tried here: the blind second judging of 160 tags. Its numbers in the report come from the implementing side.

## Re-run on 2026-12-28, at 78d68bb
The fix 80ed014..78d68bb changes data only. Every line was tried again with the same scripts and commands, in the same clone moved to 78d68bb31aed1950761f4469a45875f11f7fb1b5.

- 1: re-tested — all 10,393 tags at 1,000 or more: 9,671 anime tags of entries, 140 tag aliases, 356 rejected, 226 undecided, 0 without an outcome, 0 without a reason. New in this change: 2,286 selected, 138 rejected, 77 undecided. Against 80ed014 exactly 11 verdicts changed, all from undecided to selected: `looking_away`, `watching`, `holding_person`, `oni_horns`, `martial_arts`, `pouty_lips`, `untied`, `wood`, `pot`, `shirt_under_dress`, `naked_shoes`. Exactly 7 reasons changed, to no single fitting category: `pose`, `hair_strand`, `hidden_eyes`, `framed`, `lights`, `visor`, `brush`. Stored reasons of the 77: no longer used 6, one work only 28, meaning unclear 2, category unclear 41. 95 tags joined 94 entries.
- 2: re-tested — the three searches list duo (ek-011704), white_streaks (ek-011712) and cabbie_hat (ek-001275) first.
- 3: re-tested — 2,286 new entries, 0 differences. Sources: tagdb-updater 2,260, amenorira 16, wangjue520 10.
- 4: re-tested — 11,701 older entries, 0 lost, 0 violations, no id moved, 93 with gains: 91 with a joined tag, and ek-006557 and ek-006619. The other 3 of the 94 entries are new: ek-011860, ek-012873, ek-013284.
- 5: re-tested — lowest new entry `bell_sleeves`, 1,000.
- 6: re-tested — 4,353 chosen terms, none lost; 230 entries below 1,000, 135 of them hair words, as before.
- 7: re-tested — no new tag meets a rule or has another category in a list; `check masterpiece twitter_username` prints 找不到 for both.
- 8: re-tested — the sentence on the highest count is unchanged; the README now says 12,614 and 1,373, together 13,987.
- UI flows: re-tested — same output as before for duo, newsboy cap, white streaks, masterpiece and areolae; `show long_hair` is still byte for byte that of the base.
- Tests: selection tests, source tests and the probe, 84 passed. The slow real-data tests were not run again.
- Other numbers: 836 new entries without a Japanese name, 3 without a Chinese name.
