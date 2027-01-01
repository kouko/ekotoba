# Acceptance test report: rename concept-design to picture-design

Branch: `refactor/2027-01-02-rename-concept-to-picture-design` (branched from `main` @ `4b982d7`).

| Acceptance | 結果 |
|---|---|
| 1 更名與零殘留 | 通過：`git mv` 完成目錄與測試更名；`grep` 確認 `plugin/` 與 `tests/` 零殘留 `concept-design` 或 `scene-design`；`plugin.json` 與三語 README 已同步；`docs/loom/2026-12-28-*` 未動 |
| 2 `避免誤讀` 欄位與定義 | 通過：`templates/picture-setting.md`、`references/fields.md`、`SKILL.md` 同步完成；`test_picture_design.py` 驗證欄位定義完整且 `association.md` 無撞字 |
| 3 明度層次與 `color-design` 委派 | 通過：`references/light-and-colour.md` 與 `SKILL.md` 已補明度檢查與 `color-design` 委派（附書頁與 URL 來源）；`test_motif_expansion.py` 驗證有委派且無 `../color-design/` 跨讀 |
| 4 `prompt-compile` 與反向抽出角色銜接 | 通過：`prompt-compile/SKILL.md` Input contract 已明列 `scenes/<title>.md`；`picture-design/SKILL.md` 已補從畫面反向抽出固定角色的交接指引 |
| 5 測試驗證 | 55 passed（`test_picture_design.py`、`test_motif_expansion.py`、`test_color_design.py`、`test_design_flow.py`、`test_prompt_compile.py`） |

未驗證：
- `tests/test_plugin.py` 與完整 `uv run pytest`：沙盒內 Python 為 3.13，無法載入 `.venv` 的 Python 3.14 `opencc_clib` 擴充模組；請於本機終端補跑 `uv run pytest`。
- 外部宿主（Gemini / Claude Code）已安裝 skill 的同步與舊版 `concept-design` 移除。
