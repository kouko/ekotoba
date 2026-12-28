# 獨立驗收報告：`2026-12-28-enrich-lexicon-dev-skill`

Tried on 2026-12-28, in a clean copy of the project at cb680c6b532f3376926be728bc6e23de97a03d69.

## 驗收結果總覽

| # | 驗收條件 | 結果 | 證據與說明 |
|---|---|---|---|
| 1 | `maintain add-words` 在隔離測試副本中能正確新增網路來源與書籍來源（`urn:isbn:`）詞條、替既有缺外形詞條只補 `records/research.jsonl`、跳過重複詞條，並在驗證失敗時不修改任何檔案 | works | `tests/test_add_words.py`、`tests/test_add_words_adversarial.py`（27 項邊界測試，含 `secondary_categories` 與裸 `urn:isbn:` 拒絕）與隔離副本完整 `rebuild` + `ekotoba search`/`show` E2E 驗證皆通過 |
| 2 | `.agents/skills/enrich-lexicon/SKILL.md` 存在且 `.claude/skills/enrich-lexicon` 為指向該目錄的相對 symlink | works | `test_enrich_lexicon_dev_skill_and_symlink` 確認 `os.readlink` 為 `../../.agents/skills/enrich-lexicon` 且正確解析 |
| 3 | 開發用 skill 文件明確定義總控＋全新子代理迴圈、網路與掃描圖片書雙模式、`maintain add-words` 格式與三個停止條件 | works | 已於 `.agents/skills/enrich-lexicon/SKILL.md` 核對並由單元測試驗證關鍵章節與規則 |
| 4 | 新增測試與 `tests/test_maintain.py` 全數通過 | works | `package-tests`（`uv run pytest`）於乾淨 worktree 全數通過（`6bbfe0889c6103bf8be840968cf1da6589eda9b2.json`） |

## 風險與限制
- 本變更為開發用基礎設施，尚未對真實掃描圖片書批次執行實際辨識與入庫。
