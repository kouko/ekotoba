---
change-id: 2026-12-29-rename-anime-tag-to-danbooru
kind: product
needs-design: no
status: confirmed
date: 2026-12-29
---

# 變更意圖：將「動漫標籤／`anime_tag`」統一改名為「Danbooru 標籤／`danbooru_tag`」

## Problem

目前指令輸出、說明文件與資料欄位使用「動漫標籤」與 `anime_tag`，但實際上這個欄位只收錄 Danbooru 標籤，容易讓使用者與呼叫端誤以為涵蓋其他圖站或泛指動畫標籤。

## Proposed outcome

採**方案 B**，內外一次統一改名：

1. 所有對外顯示文字（`ekotoba` CLI、`pipeline.maintain`、`plugin/skills/visual-lexicon/SKILL.md`、`README.md`）中的「動漫標籤」改名為「`Danbooru 標籤`」（例如「`無 Danbooru 標籤`」、「`有 Danbooru 標籤`」、「`Danbooru 標籤：`」、「`沒有對應的 Danbooru 標籤`」）。
2. 所有程式碼、資料輸入檔（`inputs/`）與重建後資料檔（`plugin/skills/visual-lexicon/data/`）中的 JSON 欄位名稱 `anime_tag` 統一改名為 `danbooru_tag`。
3. 同步更新所有受影響的測試檔案。

## Acceptance

1. 程式碼（`pipeline/`、`plugin/`）、`inputs/` 與 `plugin/skills/visual-lexicon/data/` 中不再出現 `anime_tag` 鍵名或「動漫標籤」顯示文字。
2. `ekotoba search`、`show`、`find`、`styles`、`design` 的文字輸出顯示「`Danbooru 標籤`」，JSON 輸出欄位為 `danbooru_tag`。
3. 資料集重建（`uv run python -m pipeline.maintain rebuild`）成功，詞條總數不變且無增刪遺失。
4. 全套測試（`uv run pytest -q`）全數通過。

## Out of scope

- 不修改歷史 `docs/loom/` 紀錄檔案。
- 不修改任何詞條的 `ek-` 編號、`key` 或實際標籤值。
