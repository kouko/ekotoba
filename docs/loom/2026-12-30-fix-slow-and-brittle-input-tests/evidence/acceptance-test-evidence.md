# 修正 tests/test_inputs.py 的重複讀檔逾時並清理歷史批次脆弱測試 — acceptance test evidence

Tried on 2026-12-30, in a clean copy of the project at bd1d458.

## 1. `tests/test_inputs.py` 中對 `built[1]` 的重複 `main(["show", ...])` 呼叫皆重用已載入詞庫，且全套測試（`uv run pytest`）能在 `package-tests` 的 600 秒時限內完整通過。
- How I tried it: Inspected `tests/test_inputs.py` diff and ran `uv run pytest -q tests/test_inputs.py` at `7f79bf5`; confirmed `_CLI_LOAD_CACHE` / `_cache_cli_load` unchanged in `bd1d458`.
- What came back:
  - `_CLI_LOAD_CACHE = {}` and autouse fixture `_cache_cli_load(monkeypatch)` wrap `cli._load` keyed by `(root.resolve(), str(local_wiki))` (lines 502–514 at `bd1d458`), leaving `cli.load()` untouched.
  - `uv run pytest -q tests/test_inputs.py` at `7f79bf5` exited 0: `117 passed in 58.98s`.
  - Per closing-review dispatch, full `package-tests` (`uv run pytest`) passed on `bd1d458` in 1m11s (well under 600s).
- Evidence: `tests/test_inputs.py:502-514`; `package-tests` passed on `bd1d458` in 1m11s.

## 2. 第 2 類的 6 條一次性歷史文件字句測試及其專用常數已從 `tests/test_inputs.py` 移除。
- How I tried it: Ran `grep -nE "test_no_doc_states_the_exclusion|test_adult_words_sentences_remain|test_only_the_plain_sentence_states_the_highest_count|test_readme_takes_the_highest_count_of_the_lists|test_both_image_prompt_clauses_gone|test_other_acceptance_lines_intact" tests/test_inputs.py` and checked `git diff --stat 7f79bf5..HEAD` at `bd1d458`.
- What came back: `NONE FOUND` (all 6 tests and their dedicated constants/helpers removed; 70 lines deleted from `tests/test_inputs.py`).
- Evidence: `git diff --stat 7f79bf5..HEAD` → `tests/test_inputs.py | 70 ---`; grep returned `NONE FOUND`.

## 3. 第 3 類歷史批次測試不再寫死精確總筆數（`== 178`、`== 809`、`== 5`、`== 19`）、特定詞未查證狀態或長段中文敘述逐字比對，同時保留既有資料結構與完整性不變量檢查。
- How I tried it: Ran `grep -nE "== (178|809|5|19)\b" tests/test_inputs.py` at `bd1d458` and verified `7f79bf5..bd1d458` only deleted the 6 Bucket 2 tests.
- What came back: `NONE FOUND`.
- Evidence: `git diff 138ef242c30ce9da05e2dabf7127cc6028660607..HEAD -- tests/test_inputs.py`; grep returned `NONE FOUND`.

## 4. 不修改任何正式程式碼與詞庫資料（`plugin/`、`pipeline/`、`inputs/` 均無變動）。
- How I tried it: Ran `git diff --stat 138ef242c30ce9da05e2dabf7127cc6028660607..HEAD -- plugin/ pipeline/ inputs/` at `bd1d458`.
- What came back: Empty output (0 files changed).
- Evidence: `git diff --stat` returned empty string.

## Re-run on 2026-12-30, at bd1d458
- 1: carried over — `7f79bf5..bd1d458` only deleted the 6 Bucket 2 tests (`_cache_cli_load` unchanged at lines 502–514); full `package-tests` passed on `bd1d458` in 1m11s.
- 2: re-tested — grep for all 6 Bucket 2 test names returned `NONE FOUND`; `7f79bf5..bd1d458` shows 70 deletions in `tests/test_inputs.py` only.
- 3: carried over — `7f79bf5..bd1d458` did not touch Bucket 3 tests; grep for `== 178/809/5/19` still returns `NONE FOUND`.
- 4: carried over — `git diff --stat 138ef242c30ce9da05e2dabf7127cc6028660607..HEAD -- plugin/ pipeline/ inputs/` still empty.
