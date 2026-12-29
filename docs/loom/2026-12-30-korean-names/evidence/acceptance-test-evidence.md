# Names in more languages, Korean first: acceptance test evidence

Tried on 2026-12-30, in a clean copy of the project at 81a37f2.

## Setup

- `git clone` of the worktree, checked out at 81a37f2, with the git-ignored `.cache` copied in; `uv sync`.
- README step `uv run python -m pipeline.maintain rebuild`: 15167 entries, 0 added / changed / removed; `git status --short` empty.
- Import trials ran in a second disposable clone (`try`). All Korean, French and Thai words below are made-up test words with example.com pages.
- Targeted tests: `uv run pytest -q tests/test_add_words.py tests/test_add_words_adversarial.py tests/test_cli_search.py tests/test_dataset.py tests/test_cli_types.py tests/test_cli_entry.py` gave `360 passed`.
- Complete suite (`uv run pytest`): not run here; the station reports it passed on this HEAD.

## 1. A new word with only a Korean name and a Korean source can be imported
- How I tried it: `add-words words.jsonl` with one plain row (`clothing/traditional`, names `{"ko": "시험복"}`) and one stock character row (origin `ko-modern`, names `ko: 시험인물`, synonym `ko: 시험별칭`).
- What came back: `add-words 完成：新增 2 筆、補外形 0 筆、補角色典型 0 筆、跳過 0 筆`; ids ek-015172 and ek-015173.
- A first attempt used a wrong origin id (`ko-screen`, my mistake) and was refused whole with nothing written.
- Evidence: captured output; `tests/test_add_words.py::test_add_korean_only_word`.

## 2. A Korean name or synonym finds the entry
- How I tried it: `ekotoba search` for 시험복, 시험인물, 시험별칭, the NFD form of 시험복; `find`; `--json`.
- What came back: `ek-015172 시험복 （無資料） 無 Danbooru 標籤 無使用次數 未查證`; 시험별칭 returned ek-015173 with `matched_field: synonyms.ko`; NFD input returned ek-015172.
- Also: `correct jitome names --language ko --set 시험눈`, rebuild, `search 시험눈` returned jitome (ek-000852).
- Evidence: captured output; `tests/test_cli_search.py::test_entry_is_found_by_its_korean_name_and_synonym`.

## 3. Viewing an entry shows its Korean name
- How I tried it: `ekotoba show ek-015172`, `show ek-015173`, `show jitome` after correct and confirm.
- What came back: `韓文名稱：시험복［來源：網頁；未確認；條目：https://example.com/ko-test］`; `韓文同義詞：시험별칭［…］`; `韓文名稱：시험눈［來源：ekotoba；人工修正；已確認（使用者）］`.
- Evidence: captured output; `tests/test_cli_search.py::test_show_has_the_korean_name_and_synonym_lines`.

## 4. Existing entries without a Korean name give the same results as before
- How I tried it: one script run against the base (f6566f4) and against 81a37f2, printing exit code and output hash for every command: `show` of every entry; `show --json`, `search` by each name, `search` by a Japanese synonym and `check` of the tag for 500 sampled entries; `types`, `styles`, `design`, `sources`, `find` and filtered lists, text and JSON.
- What came back: 18634 commands on each side; `cmp` of the two result files: identical. 18632 exit 0, 2 exit 1 (the Korean query with no match).
- Rebuild on 81a37f2 left every data file byte-identical.
- Evidence: captured output (`SAME`).

## 5. Adding a language to the list is enough
- How I tried it: changed only `NAME_LANGUAGES` in `ekotoba/dataset.py` to add `fr`, `th` (`git diff`: 1 line). Imported a French-only plain word and a Thai-only stock character with a Thai synonym; searched, showed, `types`, `find`; `correct` and `confirm` on jitome in `fr`/`th`; rebuilt.
- What came back: `新增 2 筆`; all queries found the words; `法文名稱：robe d'essai`, `th名稱：ตัวละครทดสอบ`, `th同義詞：ชื่ออื่นทดสอบ`; `de` (not listed) still refused by `correct`.
- Evidence: captured output; `tests/test_add_words.py::test_language_added_to_the_list_is_imported`, `tests/test_cli_search.py::test_name_language_added_to_the_list_is_looked_up_and_shown`.

## U1. UI flow: Korean name or synonym lookup, same layout
- How I tried it: shared with section 2.
- What came back: result lines have the same six columns as other entries.
- Evidence: section 2; `tests/test_cli_search.py::test_entry_is_found_by_its_korean_name_and_synonym`.

## U2. UI flow: Korean word with no match
- How I tried it: `search 없는말` and `search 沒有這種詞`.
- What came back: both `找不到相符的詞 / 可以換一個詞，或改用描述詢問 agent`, exit 1.
- Evidence: captured output; `tests/test_cli_search.py::test_unknown_korean_word_is_not_found`.

## U3. UI flow: viewing an entry with a Korean name
- How I tried it: shared with section 3.
- What came back: 韓文名稱 follows 英文名稱; 韓文同義詞 follows 英文同義詞.
- Evidence: section 3.

## U4. UI flow: viewing an entry without a Korean name
- How I tried it: shared with section 4; `show jitome` before the trial correction.
- What came back: no Korean line; pages identical to the base.
- Evidence: section 4.

## U5. UI flow: Korean-only entry in a result list
- How I tried it: `search 시험복`, `types --origin ko-modern`, `find`.
- What came back: `ek-015173 시험인물 （無資料） （無資料） 韓國現代作品與大眾文化 …`.
- Evidence: captured output; `tests/test_cli_search.py::test_entry_with_only_a_korean_name_has_it_in_the_name_column`.

## U6. UI flow: importing a Korean-only word with a reference counts as added
- How I tried it: shared with section 1.
- What came back: `新增 2 筆`.
- Evidence: section 1.

## U7. UI flow: a language not on the list
- How I tried it: `add-words` with a good row followed by a `de` row.
- What came back: `未接受這些新詞：第 2 行 names 語言代碼不合法：de / 沒有儲存任何變更`, exit 1, `git status` unchanged. Also: a Korean name with `references: []` was refused (`缺少 references`).
- Evidence: captured output; `tests/test_add_words.py::test_unlisted_language_is_rejected_and_nothing_is_written`.

## U8. UI flow: Korean long text
- How I tried it: `add-words` with `visual_traits.ko`; with an extra `ko` in `historical_background`; a stock character row with `personality.ko`; `correct` of `descriptions` and `visual_traits` with `--language ko`.
- What came back: `第 2 行 visual_traits 語言代碼不合法：ko`; `historical_background 需 zh、ja、en 三種語言皆為非空字串`; `unknown field ko`; both `correct` calls exit 2 with usage; nothing written in any case.
- Evidence: captured output; `tests/test_add_words.py::test_korean_long_text_is_rejected_and_nothing_is_written`.

## Older problem: synonyms on a plain row are dropped
- How I tried it: at the base f6566f4, `add-words oldsyn.jsonl --no-rebuild` with a plain row carrying `synonyms.en`.
- What came back: `新增 1 筆`; the synonym is in no file under `inputs/`. Same at 81a37f2 with `synonyms.ko`.
- Evidence: captured output.

## Re-run on 2026-12-30, at 11c53fd

Reason: the branch was rebased onto trunk 8a7bec4 (range f6566f4..8a7bec4: character-design and motif-expansion skills and their tests).

- Setup: fresh `git clone` checked out at 11c53fd, git-ignored `.cache` copied in, `uv sync`; `uv run python -m pipeline.maintain rebuild` gave 15167 entries, 0 added / changed / removed; `git status --short` empty.
- Usable: `plugin/skills/visual-lexicon/bin/ekotoba search jitome` returned ek-000852 (exit 0); `show jitome` printed the entry page.
- Same change: the diff of the branch before the sync (f6566f4..81a37f2) and after it (8a7bec4..11c53fd, without the acceptance report and evidence) is identical apart from blob index lines.
- Complete suite: not run here; the station reports it passed on this HEAD.
- Lookup comparison of section 4: not repeated; no data or visual-lexicon code differs from what it was run on.
- 1: carried over — the trunk commit changes no data, pipeline or visual-lexicon file, and the branch patch is unchanged.
- 2: carried over — the trunk commit changes no data, pipeline or visual-lexicon file, and the branch patch is unchanged.
- 3: carried over — the trunk commit changes no data, pipeline or visual-lexicon file, and the branch patch is unchanged.
- 4: carried over — the trunk commit changes no data, pipeline or visual-lexicon file, and the branch patch is unchanged.
- 5: carried over — the trunk commit changes no data, pipeline or visual-lexicon file, and the branch patch is unchanged.
- U1: carried over — the trunk commit changes no data, pipeline or visual-lexicon file, and the branch patch is unchanged.
- U2: carried over — the trunk commit changes no data, pipeline or visual-lexicon file, and the branch patch is unchanged.
- U3: carried over — the trunk commit changes no data, pipeline or visual-lexicon file, and the branch patch is unchanged.
- U4: carried over — the trunk commit changes no data, pipeline or visual-lexicon file, and the branch patch is unchanged.
- U5: carried over — the trunk commit changes no data, pipeline or visual-lexicon file, and the branch patch is unchanged.
- U6: carried over — the trunk commit changes no data, pipeline or visual-lexicon file, and the branch patch is unchanged.
- U7: carried over — the trunk commit changes no data, pipeline or visual-lexicon file, and the branch patch is unchanged.
- U8: carried over — the trunk commit changes no data, pipeline or visual-lexicon file, and the branch patch is unchanged.

## Re-run on 2026-12-30, at af2fcbe

Reason: documentation fix (11c53fd..af2fcbe). Outside this report and evidence, `git diff` shows `README.md`, `.agents/skills/enrich-lexicon/SKILL.md` and the module docstring of `pipeline/maintain.py` only.

- Setup: clean `git worktree add --detach` at af2fcbe, git-ignored `.cache` copied in, `uv sync`; `uv run python -m pipeline.maintain rebuild` gave 15167 entries, 0 added / changed / removed; `git status --short` empty.
- Usable: `plugin/skills/visual-lexicon/bin/ekotoba search jitome` returned ek-000852 (exit 0); `show jitome` printed the entry page.
- Complete suite: not run here; the station reports it passed on this content.
- UI-flow rows are now labelled U1-U8 (earlier 6-13).
- 1: carried over — the fix changes only documentation text and a docstring; no behaviour, test or data differs.
- 2: carried over — the fix changes only documentation text and a docstring; no behaviour, test or data differs.
- 3: carried over — the fix changes only documentation text and a docstring; no behaviour, test or data differs.
- 4: carried over — the fix changes only documentation text and a docstring; no behaviour, test or data differs.
- 5: carried over — the fix changes only documentation text and a docstring; no behaviour, test or data differs.
- U1: carried over — the fix changes only documentation text and a docstring; no behaviour, test or data differs.
- U2: carried over — the fix changes only documentation text and a docstring; no behaviour, test or data differs.
- U3: carried over — the fix changes only documentation text and a docstring; no behaviour, test or data differs.
- U4: carried over — the fix changes only documentation text and a docstring; no behaviour, test or data differs.
- U5: carried over — the fix changes only documentation text and a docstring; no behaviour, test or data differs.
- U6: carried over — the fix changes only documentation text and a docstring; no behaviour, test or data differs.
- U7: carried over — the fix changes only documentation text and a docstring; no behaviour, test or data differs.
- U8: carried over — the fix changes only documentation text and a docstring; no behaviour, test or data differs.
