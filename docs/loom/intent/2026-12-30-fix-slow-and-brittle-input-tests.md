# 修正 tests/test_inputs.py 的重複讀檔逾時並清理歷史批次脆弱測試
originator: kouko
kind: engineering
needs-design: no — 僅最佳化並清理 tests/test_inputs.py 測試套件，不改變任何正式程式碼、CLI 行為或資料集
status: confirmed 2026-12-30
intent_confirmed_sha: 282158c18013be50d55c266d44d90f3485302b50
publication: automatic — authorized 2026-12-30 by kouko

## Problem

執行全套測試（`uv run pytest`）時，`tests/test_inputs.py` 的迴圈測試在 800 多次 `show` 呼叫中重複從磁碟載入整份詞庫，導致完整測試超過 600 秒上限而逾時，卡住 `package-tests` 與其他 PR（例如服裝技能拆分變更）的驗證流程。同時，該檔殘留一批鎖死一次性歷史 PR 文件字句、精確詞數與特定未查證名單的脆弱測試，日後正常改寫文件或補查證詞彙時容易誤爆。

## Proposed outcome

在不修改任何正式程式碼（`plugin/`、`pipeline/`）或詞庫資料（`inputs/`）的前提下，於 `tests/test_inputs.py` 完成三項整理：

1. **快取並重用測試詞庫（第 1 類）**：透過 monkeypatch `cli._load`（僅供唯讀的 `cli.main()` 使用，不影響直接呼叫 `cli.load()` 並會修改資料的測試），讓對 `built[1]` 與預設 `local_wiki` 的重複呼叫只從磁碟載入一次詞庫。
2. **移除 6 條一次性歷史 PR 文件字句測試（第 2 類）**：移除 `test_no_doc_states_the_exclusion`、`test_adult_words_sentences_remain`、`test_only_the_plain_sentence_states_the_highest_count`、`test_readme_takes_the_highest_count_of_the_lists`、`test_both_image_prompt_clauses_gone`、`test_other_acceptance_lines_intact` 及其專用常數與輔助函式。
3. **鬆綁歷史詞庫批次快照測試（第 3 類）**：保留資料結構與完整性不變量（非空、ID 唯一、已查證連結與來源合規、CLI 顯示地區版本與通用詞區塊），移除精確總筆數等號（`== 178`、`== 809`、`== 5`、`== 19`）、特定詞未查證狀態寫死與長段中文敘述逐字比對。

預計涉及檔案（依目前儲存庫狀態估算；無刪除檔案）：
- 修改：`tests/test_inputs.py`
- 新增：`docs/loom/intent/2026-12-30-fix-slow-and-brittle-input-tests.md` 及 `docs/loom/2026-12-30-fix-slow-and-brittle-input-tests/` 下的計畫、審查、驗收與證明檔

## Acceptance

1. `tests/test_inputs.py` 中對 `built[1]` 的重複 `main(["show", ...])` 呼叫皆重用已載入詞庫，且全套測試（`uv run pytest`）能在 `package-tests` 的 600 秒時限內完整通過。
2. 第 2 類的 6 條一次性歷史文件字句測試及其專用常數已從 `tests/test_inputs.py` 移除。
3. 第 3 類歷史批次測試不再寫死精確總筆數（`== 178`、`== 809`、`== 5`、`== 19`）、特定詞未查證狀態或長段中文敘述逐字比對，同時保留既有資料結構與完整性不變量檢查。
4. 不修改任何正式程式碼與詞庫資料（`plugin/`、`pipeline/`、`inputs/` 均無變動）。

## Constraints

- 維持正式程式碼與資料集零變動（僅修改 `tests/test_inputs.py` 與 `docs/loom/` 紀錄）。
- 快取必須只攔截 `cli._load`（唯讀 CLI 入口），不可影響直接呼叫 `cli.load(built[1])` 並就地修改測試物件的測試。

## Out of scope

- 修改 `plugin/`、`pipeline/`、`inputs/` 或其他測試檔。
- 變更 `pyproject.toml` 或 `package-tests` 的預設命令與逾時設定。

## Open questions

- none
