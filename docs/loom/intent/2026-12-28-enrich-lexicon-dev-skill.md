# 新增 maintain add-words 匯入指令與三工具共用 enrich-lexicon 開發用 skill
originator: kouko
kind: engineering
needs-design: no — internal developer CLI subcommand and project-local dev skill outside plugin/; no user-facing plugin changes.
status: confirmed 2026-12-28
intent_confirmed_sha: d2d191be57eb5ca12dd18f64d107b33f06aace29
publication: automatic — authorized 2026-12-28 by kouko

## Problem
目前擴充非 Danbooru 詞彙需要手動同步寫入 `inputs/style-terms.jsonl`、`inputs/design-words.jsonl`、`inputs/selection.jsonl`、`inputs/decisions.jsonl` 與 `inputs/records/research.jsonl`，容易出錯；同時，長時間批次補庫（無論來自網路或掃描圖片書）若直接在主對話連續執行，會造成 context 與視覺 token 快速膨脹退化。

## Proposed outcome
建立兩層開發基礎設施（皆不打包進對外 `plugin/skills/`）：

1. **確定性匯入指令 `uv run python -m pipeline.maintain add-words <candidates.jsonl>`**：
   - 先做完整前置驗證（合法 `subcategory`、必填欄位、參考網址須為 `http(s)://` 或 `urn:isbn:`），不合格時不改動任何檔案。
   - 支援網路來源（預設 `web-page`）與書籍來源（指定已登記的書源 ID 與 `urn:isbn:<ISBN>#page=<頁碼>`）。
   - 自動去重分流：全新 `key` 寫齊 4 處檔案並分配下一個 `ek-` ID；既有 `key` 若缺少該語系 `visual_traits` 則只補寫 `records/research.jsonl`；已有對應 `visual_traits` 則跳過。
   - 預設自動執行 `rebuild`（支援 `--no-rebuild` 供隔離測試），印出新增／補外形／跳過統計。
2. **跨工具開發用 skill `.agents/skills/enrich-lexicon/SKILL.md`**（並建立 `.claude/skills/enrich-lexicon -> ../../.agents/skills/enrich-lexicon` 相對 symlink，單一來源同時支援 `claude`、`agy`、`codex`）：
   - 採「總控主對話＋每輪全新 Subagent」避免 context 與掃描頁圖片 token 退化。
   - 支援「網路模式」與「掃描圖片書模式」（每輪子代理讀 5–10 頁）。
   - 內建三個自動煞車條件：達總目標筆數、連續 2 輪無合格新詞、`add-words` 或 `pytest` 失敗。

預期異動檔案：
- `pipeline/maintain.py`
- `.agents/skills/enrich-lexicon/SKILL.md`
- `.claude/skills/enrich-lexicon`（相對 symlink）
- `tests/test_add_words.py`
- `docs/loom/intent/2026-12-28-enrich-lexicon-dev-skill.md`

## Acceptance
1. `maintain add-words` 在隔離測試副本中能正確新增網路來源與書籍來源（`urn:isbn:`）詞條、替既有缺外形詞條只補 `records/research.jsonl`、跳過重複詞條，並在驗證失敗時不修改任何檔案。
2. `.agents/skills/enrich-lexicon/SKILL.md` 存在且 `.claude/skills/enrich-lexicon` 為指向該目錄的相對 symlink。
3. 開發用 skill 文件明確定義總控＋全新子代理迴圈、網路與掃描圖片書雙模式、`maintain add-words` 格式與三個停止條件。
4. 新增測試與 `tests/test_maintain.py` 全數通過。

## Constraints
- 不修改對外 `plugin/skills/` 內容。
- 不直接寫入正式詞庫資料集（測試皆在暫存副本執行）。

## Out of scope
- 批次執行實際網路爬網或掃描書辨識（本變更只建置指令與 dev skill）。

## Open questions
- none
