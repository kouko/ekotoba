---
change-id: 2026-12-28-ekotoba-pool-and-find-limit
kind: product
needs-design: no
status: draft
date: 2026-12-28
---

# Change Intent: `ekotoba pool` 與 `find --limit` 聯想池查詢

## Problem

目前的 `ekotoba` CLI 只能透過字面關鍵字查詢詞條，無法依子分類（包含次要分類）一次撈出整組相關詞彙供其他 skill 當作聯想池使用；同時 `find` 固定只回傳前 5 筆，熱門詞可能擠掉更合適的候選詞。

## Proposed outcome

1. 提供 `ekotoba pool --subcategory <id>` 指令，同時回傳主分類與次要分類屬於該子類的詞條，依 ID 去重並穩定排序，並支援 `--with-tag`、`--limit`、`--json`。
2. `ekotoba find` 支援 `--limit <n>` 調整回傳候選筆數，預設維持 5 筆。
3. `visual-lexicon/SKILL.md` 補充這兩個用法的範例，讓 agent 與其他 skill 知道如何呼叫。

## Acceptance

1. 執行 `ekotoba pool --subcategory clothing/school-uniform --limit 5` 時，能顯示總筆數（主分類 96、次要分類 54）並回傳前 5 筆。
2. 執行 `ekotoba pool --subcategory clothing/school-uniform --with-tag --limit 3` 時，只回傳有動漫標籤的詞條。
3. 執行 `ekotoba find '水手服' --limit 8` 時，能回傳超過預設 5 筆的候選詞（8 筆）。
4. `uv run pytest tests/test_plugin.py -q` 全數通過。

## Out of scope

- 不新增逐詞 `related` 關聯欄位。
- 不導入向量資料庫或 embedding 搜尋。
- 不修改 `inputs/` 或重新產生 `plugin/skills/visual-lexicon/data/`。
