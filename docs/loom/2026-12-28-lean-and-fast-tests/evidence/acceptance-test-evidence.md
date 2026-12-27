# Lean and fast tests on the shipped dataset — acceptance test evidence

Tried on 2026-12-28, in clean copies of the project at 86734c5; line 5 again at a421d2d, lines 1 to 3 again at a0b6f29, lines 2, 3, 5 and 6 again at 348638e.
Two independent testers: one for lines 1, 4, 5, 6 and 7, one for lines 2 and 3.

## 1. 完整測試在這台電腦上兩分鐘內跑完，而且全部通過。

First run: works.

- Setup: `git clone`, checkout, `uv sync --locked`. 16 cores.
- Runs with the pinned source files in `.cache`:
  - `uv run pytest -p no:cacheprovider --durations=8`, run 1: `863 passed in 77.83s`, 1:18.18 wall time. Load average (1 min) 15.5 before, 19.8 after.
  - Run 2: `863 passed in 76.38s`, 1:16.71 wall time. Load 19.8 before, 21.5 after. No skipped tests in either run.
  - The computer was not idle: the other tester's Python, Chrome and search processes were running.
- `.cache` was copied from the worktree instead of running `pipeline.maintain fetch` (no outside requests allowed). All 8 files match the sha256 in `inputs/sources.json`.
- First heavy command, bare clone without `.cache`: 14 s, `1 failed, 792 passed, 70 skipped`. The failure is `test_a_dropped_minor_text_is_present_in_its_entry` (FileNotFoundError on the missing source file). The same test fails the same way in the base clone, so this change did not cause it. The README names `fetch` as needed on first use, under dataset maintenance.
- Not measured: the old suite's time. 308 s and 1,015 tests are the intent's figures; I confirmed only the 1,015 by collecting.

## 2. 目前的 13,987 個詞條中，任何一個遺失，或編號、標籤、名稱、說明、次數被改掉，測試都會失敗。

First run: works.

Setup of the tester for lines 2 and 3:

- `git clone` of the worktree, checkout 86734c5; `uv run --offline` with the project's lock; `PYTHONDONTWRITEBYTECODE=1`; 4 workers.
- Fresh clone, no source snapshots: 78 passed, 3 skipped, 1 failed (`test_a_dropped_minor_text_is_present_in_its_entry`, `FileNotFoundError` under `.cache/`). The README has these files fetched over the network. That was not allowed here, so the worktree's `.cache` (60 MB) was copied in instead; the fetch command itself was not tried.
- With the snapshots, dataset unchanged: `pytest tests/test_real_dataset.py -n 4 -q` -> `82 passed in 39.46s`.
- The full suite was not run; another tester owns it.
- Probe scripts: `/private/tmp/claude-501/s/716787569993/scratchpad/acc-lean-b-scripts/` (`mem.py`, `wrong.py`, `miss.py`, `plant.py`, `lose.py`).

**In memory (`mem.py`).** Each kind of defect was planted in every entry where it can occur, all entries of a kind in one pass, and the ids returned by `changed` (the comparison inside the snapshot test) were compared with the planted ids. The unchanged dataset gave `[]`.

| Kind | Trials (entries) | Missed | Wrongly named |
|---|---|---|---|
| Name lost, last character changed, or trailing space added (zh / ja / en) | 12,377 / 10,292 / 13,870 for each of the three | 0 | 0 |
| Description lost, last character changed, or trailing space added (zh / ja / en) | 10,184 / 156 / 723 for each of the three | 0 | 0 |
| Name or description gained where there was none | 1,610 / 3,695 / 117 and 3,803 / 13,831 / 13,264 | 0 | 0 |
| Source's original text changed (zh names / descriptions) | 7,235 / 9,506 | 0 | 0 |
| Last synonym lost, or one character changed (zh / ja / en) | 10,521 / 1,156 / 2,037 for each of the two | 0 | 0 |
| Synonym gained | 13,987 per language | 0 | 0 |
| Main name and first synonym swapped (zh / ja / en) | 10,502 / 1,148 / 2,035 | 0 | 0 |
| zh and ja names swapped | 9,257 | 0 | 0 |
| Tag lost, changed in case, `_` turned into a space, or gained | 9,864 / 9,864 / 7,504 / 4,123 | 0 | 0 |
| Alias lost or changed | 3,263 for each | 0 | 0 |
| Count +1, -1, lost, or gained | 9,864 / 9,864 / 9,864 / 4,123 | 0 | 0 |
| Category changed | 13,987 | 0 | 0 |
| Entry lost (every 7th) | 1,999 | 0 | 0 |
| Id changed (every 11th; old and new id both named) | 1,272 | 0 | 0 |
| Ids of two entries swapped | 1 pair, both named | 0 | 0 |
| Entries added | 2, both named | 0 | 0 |
| Information only: synonyms in reverse order | 10,913 | 10,913 | 0 |

The script's total for the per-field kinds was 384,694 trials, which includes the 10,913 reorderings; without them, 373,781 trials, none missed. With the 3,271 lost or renumbered entries that is 377,052. All 15 categories were covered, except where fewer hold the field.

**In real files of the clone (`plant.py`, `lose.py`).** One data file and its checksum in the manifest were edited, then four tests ran: snapshot, wrong names, rebuild, search forms.

| Case | Result |
|---|---|
| A nature: line of ek-002326 deleted, its description left behind | Load error `KeyError: 'ek-002326'` (3 errors); rebuild test failed |
| B scene: id of ek-001774 changed, its description left behind | Load error `KeyError: 'ek-001774'` (3 errors); rebuild test failed |
| C clothing: tag of ek-001763 changed | Snapshot test: `assert ['ek-001763'] == []`; rebuild test failed |
| D pose: ja name of ek-002576 changed | Snapshot test names ek-002576; rebuild test failed |
| E objects: zh synonym 頭上放毛巾 of ek-002685 removed | Snapshot test names ek-002685; rebuild test failed |
| F symbols: count of ek-002213 one lower | Snapshot test names ek-002213; rebuild test failed |
| G creator: en name of ek-007803 changed | Snapshot test names ek-007803; rebuild test failed |
| H one full stop added to the zh description of ek-003272 | Snapshot test names ek-003272; rebuild test failed |
| K subject: entry ek-990004 added | Snapshot test names ek-990004; rebuild test failed |
| L face: ek-000351 removed everywhere, dataset still loads | Snapshot test: `assert ['ek-000351'] == []`; rebuild test failed |
| M face: 30 entries removed | Snapshot test: `Left contains 30 more items, first extra item: 'ek-000351'`; `-vv` lists all 30 |

Making the snapshot again on the unchanged dataset, with the command in the test file's docstring, left `git status` empty: the stored snapshot is exactly that of the shipped data.

## 3. 任何一個已記錄的錯誤名稱重新出現在它的詞條時，測試會失敗。

First run: works.

**In memory (`wrong.py`, `miss.py`).** The recorded wrong texts are 4,519 rows of dropped claims plus the three tables in the tests: 4,533 combinations of entry, field, language and text. `dropped-claims.jsonl` holds hashes only; all 4,483 different texts were recovered locally by hashing the source snapshots and inputs. No recovered text is printed here.

| Planted | Trials | Result |
|---|---|---|
| As a synonym (rows for descriptions and aliases in their own field), 15 categories | 4,532 | 4,531 named in the bulk pass, see note |
| The same, with the wrong text as the source's original | 4,532 | 4,531 named, see note |
| As the main name, one per entry and language (same rows for descriptions and aliases) | 3,066 | 3,065 named, see note |
| Each description and alias row alone | 40 | 40 named |

- Note: the one miss comes from the probe. `white bloomers` has two recorded zh descriptions and the second plant overwrote the first; planted alone, both are named.
- 1 of the 4,533 was not planted: its key `shiny and normal` waits for a decision and has no entry.
- In each bulk pass `test_no_recorded_wrong_name_stands_in_its_entry` itself failed.
- Up to 7 of the planted texts already stood in that same field and are listed exceptions (`STILL_HELD`), so for those the plant changed nothing that the check could newly report. The 14 exceptions are exact to field, language and text.

**In real files, with the snapshot made again, so that only the wrong-name check guards the name.**

| Case | Result |
|---|---|
| I `design:powder_coating` gets 粉末塗料 back | Extra item `('design:powder coating', 'synonyms', 'zh', '54cfef47...')`; rebuild test failed too |
| J `wide_shot` gets 大遠景 back | Extra item `('wide shot', 'synonyms', 'zh', 'c9965720...')`; rebuild test failed too |
| N 混凝土 set as the zh name of `design:exposed_concrete` with the project's own `correct --by user` and `rebuild` | Extra item `('design:exposed concrete', 'names', 'zh', '907b8a00...')`; the only one of the four tests to fail, as the data matches the inputs and the snapshot |

With `--by ai` instead, the rebuild refused case N as an unconfirmed core field and left the dataset as it was.

**Limits seen.** 和室 planted in `design:japanese_traditional_style` as a tag alias, a search form, an English synonym, or a zh synonym with a trailing space was not named by the wrong-name check; the snapshot test named ek-010143 each time. `removed-tests.md` records the limit for aliases, search forms and other languages.

## 4. 用來比對的舊資料只剩一份。

First run: works.

- `git ls-files tests/fixtures`: base has `before-camera/counts/design/expansion/hair.json`; now only `snapshot.json` (13,987 ids). The files under `tests/fixtures/snapshots/` are small made-up source files, unchanged, not old data.
- `git grep` for the five old names in tests, pipeline, plugin and README: no hits. Older records in `docs/loom/` still mention them as history.
- Size: 9.0 MB before, 3.9 MB now.
- The command in the docstring that makes the file again gave a byte-identical file (`git status` clean).

## 5. 每一項被刪除的測試，都在紀錄中寫明哪一項保留的檢查會發現同樣的錯誤。

First run: partly.

- Collected names, base against now: 1,015 to 863 tests. 26 test functions with 175 cases are gone; 9 functions with 23 cases are new. No case was lost in a function that stays.
- `removed-tests.md` has 20 rows with 169 cases. All counts are right, and every test it names as a catcher exists.
- Missing rows, 6 functions with 6 cases. The record says it compares with f6f83ff, a commit inside this change that had already removed these:
  - `test_former_entries_keep_id_and_tag`
  - `test_former_words_are_found_except_the_refuted_ones`
  - `test_entries_from_before_the_design_words_keep_id_names_and_tag`
  - `test_entries_from_before_the_camera_words_keep_id_names_and_tag`
  - `test_entries_from_before_the_hair_words_keep_id_names_and_tag`
  - `test_entries_from_before_the_highest_counts_keep_names_descriptions_and_count`
- Do the six have a catcher? Every id in the five old files is in the new snapshot. I removed the old spellings of every 97th entry in memory: 1050 + 1182 + 1233 + 1239 + 1259 losses, and the snapshot comparison named the entry each time.
- Documented rows tried in memory (one entry changed, then the kept comparison run):

  | Defect | snapshot | wrong names |
  |---|---|---|
  | Chinese name of `short_stack` lost | fails | - |
  | Japanese name of `jitome` lost | fails | - |
  | 三白眼 back in `jitome` | fails | fails |
  | 沙發床 back in `couch` | fails | fails |
  | 髮帶頭髮 in `ribbon_hair` | fails | fails |
  | 猫系男子 in `cat_boy` | fails | fails |
  | 変則ツインテール in `hair_rings` | fails | fails |
  | all 6 refuted synonyms back | fails | fails |
  | Chinese name gained by `author:caroline_leaf`, `hair:taper_fade` | fails | - |
  | count of `duo` changed; alias of `braid` lost; tag of `hair:mullet` lost | fails | - |

- Lookup behaviour changed in memory through a pytest plugin; the three small-data files and `test_real_dataset.py` were run:
  - order of results reversed: 8 failures, e.g. `test_order_is_match_kind_then_count_then_id`
  - the "no data" mark changed: 18 failures, e.g. `test_empty_field_shown`
  - Japanese synonyms not searched: `test_every_name_synonym_tag_and_alias_is_what_the_search_compares` and `test_entry_is_found_by_its_names[synonyms-ja]`
  - The first two confirm claims that the record marks "by reading". Those rows name only "small data", not a test.
- The committed probe `test_lost_alias.py` passes.

## 6. 測試檔寫明新增詞條時不為個別詞加測試。

First run: works.

- By reading `tests/test_real_dataset.py`: "Entries are added without tests for single words: the general checks here guard every entry, an added one as soon as it is in the snapshot. Add a general check, over all entries, only for a new kind of error."
- "# Stays: ..." comments give the reason above the kept single-word tests that I looked at.

## 7. 查詢指令和資料集的內容沒有任何變動。

First run: works.

- `git diff --stat 658b8c0 86734c5 -- plugin pipeline inputs README.md pyproject.toml uv.lock`: empty. The tree ids of `plugin`, `pipeline` and `inputs` are equal; `diff -r old/plugin new/plugin`: no difference.
- 136 commands run in both clones: search, find, show, styles, design, check, sources, help and wrong usage, as text and as JSON, plus 25 random entries. Exit code, output and error output were compared: 0 differ (exit codes 0: 122, 1: 10, 2: 4; 366,350 bytes).

## Re-run on 2026-12-28, at a421d2d

5: re-tested, works.

- Collected names, 658b8c0 against a421d2d: 26 functions with 175 cases gone, 9 with 23 cases new, 234 to 82 cases in the file. The record gives the same numbers.
- The record has 26 rows with 175 cases: no removed test without a row, no extra row, no wrong case count. Every kept test it names exists.
- The entry counts in the six new rows (7,517, 9,591, 10,995, 11,185, 11,701) match the old files. Trial P12 (5,963 losses) matches my first-run trial.
- Both findings are closed: the six rows are there, and "small data" now names `test_order_is_match_kind_then_count_then_id` and `test_empty_field_shown`, the tests that failed in my first-run trials.
- `pytest` on `test_real_dataset.py` plus those two small-data tests: `84 passed in 24.84s`.
- The record now also says that an error already in the dataset when the snapshot was made is not caught, and that none was known because the six old comparisons passed. Run at 658b8c0, the six old comparisons pass.

Other lines:

`git diff --stat 86734c5 a421d2d`: one file, `removed-tests.md` (16 insertions, 5 deletions). No test, data or program file changed.

- Line 1: carried over — no test or program file changed.
- Line 4: carried over — no fixture changed.
- Line 6: carried over — the test file is unchanged.
- Line 7: carried over — dataset and lookup program are unchanged.

Findings: none.
- Lines 2 and 3: carried over — no test or data file changed.

## Re-run on 2026-12-28, at a0b6f29

Tried on: a0b6f29 (full: a0b6f298811a07d7f0876168b3458cf564bb5dcc), clone `acc-lean-b`, clean, fetched from the worktree. The verdicts, sentences and open questions here replace the earlier ones.

| Line | Verdict | Re-run | What came back, or reason |
|---|---|---|---|
| 1 | works | re-tested | The full suite took 73 seconds on this computer; all 863 tests passed. |
| 2 | works | re-tested, small sample | About 5,400 sampled losses, changes and additions were each named; the unchanged data passed. |
| 3 | works | re-tested in full | All 4,532 recorded wrong names and texts were caught when put back (at most 7 already stood there as listed exceptions), now also as tag aliases. |
| 4 | works | carried over from part A | The fix touches no fixture; `tests/fixtures/snapshot.json` is still the only old-data file (listed again). |
| 5 | works | carried over from part A's re-run at a421d2d | No test was removed or added, still 82 cases in the file. The table of removed tests is unchanged. The one changed row, on the wrong-name check, was tried and is true (below). |
| 6 | works | carried over from part A | The docstring at the head of the test file and the comments on kept tests are not in the fix diff. |
| 7 | works | carried over from part A | `git diff 658b8c0 a0b6f29 -- plugin inputs pipeline` is empty. |

Open questions: none. The known limits are in the acceptance test report (translated and moved there when the two results were put together).

**Line 1.** `uv run --offline pytest`, once, with `.cache` in the clone, no other pytest running: `863 passed in 73.07s`, 1:13.42 wall time, no skips. Load average (1 min) 13.3 before, 23.5 after, so the computer was not idle.

**Line 2.** `mem.py small`: about 40 to 57 entries for each kind of defect in the first table, spread over the ids. 2,131 field trials, 41 of them the reordering that is for information only; the other 2,090 were all named and nothing was wrongly named. 1,999 entries lost, 1,272 ids changed, 2 ids swapped and 2 entries added: all named. Unchanged dataset: `[]`. The snapshot code is not in the fix diff.

**Line 3.** `re3.py` judges only by the wrong-name check; the snapshot is left out. Each text was planted on its own in the entry it is wrong for.

| Planted as | Trials | Missed | Already a listed exception |
|---|---|---|---|
| Main name | 4,492 | 0 | 7 |
| Synonym | 4,492 | 0 | 6 |
| Tag alias (new) | 4,492 | 0 | 0 |
| Each of the three again, as the source's original text | 3 x 4,492 | 0 | 7 / 6 / 0 |
| Descriptions and aliases recorded as wrong in their own field | 40 | 0 | 1 |

- 4,492 + 40 = 4,532, the same set as before, in all 15 categories. `shiny and normal` still has no entry.
- All as aliases at once: 4,481 new findings, which is the number of different pairs of entry and text. An alias has no language, so a text wrong in two languages counts once.
- `test_no_recorded_wrong_name_stands_in_its_entry` itself: passes on the unchanged dataset with its 14 exceptions, so no recorded wrong name stands as an alias today. It failed for each of 12 single alias plants, spread over the records.
- Real files, in the separate copy `acc-lean-b-case-P`: 扇形 added as an alias of `design:scalloped` (ek-010514), snapshot made again. Extra item `('design:scalloped', 'tag_aliases', None, 'a76545fd...')`; the rebuild test failed too, the snapshot test passed.
- Still not named by this check: another language (三白眼 as an English synonym of `jitome`), a search form, a trailing space, and the anime tag itself (和室 in `design:japanese_traditional_style`).

**Line 5, the changed row.** It says that aliases are now searched (true, above), that another language or a search form is not named (true, above), and that several hundred texts wrong in Japanese are right in Chinese. Counted: 674 texts recorded as wrong in Japanese stand among the Chinese names or synonyms of the same entry. Whether each is right there was not judged.

**Findings**

- nit | `removed-tests.md`, row "wrong names" | suggestion (non-blocking): the limit leaves out the anime tag itself and spelling variants. | Add both to the sentence that starts with "Limit:".

**Notes on the run**

- The command guard blocked one redirect to a path held in a shell variable. It was not retried; the script was written with the file tool instead.
- The first run of `re3.py` was stopped because it re-read the selection file on each call. The figures come from the second run, which kept that lookup in memory.

## Re-run on 2026-12-28, at 348638e

Tried on: 348638e (full: 348638ea225fbd6c6bd0e4d65643910884e74602), clone `acc-lean-b`, clean, fetched from the worktree.

| Line | Verdict | Re-run | Reason |
|---|---|---|---|
| 1 | works | carried over from a0b6f29 | The code diff holds only text, a renamed helper that gives the same hash, and an imported constant, so no added work. The full suite was not run here; it passed at this commit in the recorded package run, which was not timed. |
| 2 | works | re-tested, small sample | 2,090 field trials, 1,999 entries lost, 1,272 ids changed, 2 ids swapped, 2 entries added: all named, none wrongly. Unchanged dataset: `[]`. |
| 3 | works | re-tested in full | Each of the 4,492 names planted singly as main name, synonym and tag alias, and 40 descriptions and aliases in their own field: 0 missed (at most 7 already listed exceptions). The test itself failed for 12 of 12 single alias plants. |
| 4 | works | carried over from part A | No fixture is in the diff; making the snapshot again left it unchanged. |
| 5 | works | changed rows re-tested, rest carried over | The three changed places in the record are true, see below. No test was removed or added; the table of removed tests is unchanged. |
| 6 | works | re-tested by reading | The docstring still says "Entries are added without tests for single words", and now also where to record a wrong name found later. The two safety tests now have a "Stays:" comment. |
| 7 | works | carried over from part A | `git diff 658b8c0 348638e -- plugin inputs pipeline` is empty. |

**The docstring's command**, copied as written, with `PYTHONDONTWRITEBYTECODE` unset: exit 0, `git status` empty (snapshot unchanged), no `__pycache__` under `plugin`. Then `uv run pytest tests/test_plugin.py tests/test_real_dataset.py -n 8`: `108 passed in 16.43s`, again no `__pycache__`.

**Docstring on the diff of the snapshot.** One entry added in memory changed two lines: the new one and the former last one, as it says.

**Changed places in `removed-tests.md`.**
- Wrong names, limits: 和室 planted in ek-010143 as the anime tag, a search form, an English synonym, or a zh synonym with an extra space is not named by the wrong-name check, and the snapshot names ek-010143 each time. The count of 674 was reproduced.
- Safety tests, the first: in the copy `acc-lean-b-case-Q` the text was removed from its entry (it is not printed here). The snapshot comparison named the entry. After the snapshot was made again, the snapshot, wrong-name, search and other safety tests passed and only `test_a_dropped_minor_text_is_present_in_its_entry` failed. The rebuild test was not in that selection.
- Safety tests, the second: `test_records_and_creators_hold_nothing_that_sexualises_minors` passes on the shipped data, so it finds nothing there; that only the kept test shows it would find such wording is by reading.
- "All 460 cases" became "all cases": only a number was dropped; that earlier run was not repeated.

Findings: none. The nit of the previous re-run is closed.
