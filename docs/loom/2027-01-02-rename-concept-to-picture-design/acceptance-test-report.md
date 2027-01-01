# Acceptance test report: rename concept-design to picture-design

Branch: `refactor/2027-01-02-rename-concept-to-picture-design` (branched from `main` @ `4b982d7`).

如果你希望由其他審查模型再補跑一次額外審查，請告訴我。

Reviewer model: skill-reviewer — unconfirmed: no execution log that matches this review was found; reported as google gemini, not checked

Reviewer model: code-reviewer — unconfirmed: no execution log that matches this review was found; reported as google gemini, not checked

## 驗收結果

| Acceptance | 結果 |
|---|---|
| 1 更名與零殘留 | 通過：`git mv` 完成目錄與測試更名；`grep` 確認 `plugin/` 與 `tests/` 零殘留 `concept-design` 或 `scene-design`；`plugin.json` 與三語 README 已同步；`docs/loom/2026-12-28-*` 未動 |
| 2 `避免誤讀` 欄位與定義 | 通過：`templates/picture-setting.md`、`references/fields.md`、`SKILL.md` 同步完成；`test_picture_design.py` 驗證欄位定義完整且 `association.md` 無撞字 |
| 3 明度層次與 `color-design` 委派 | 通過：`references/light-and-colour.md` 與 `SKILL.md` 已補明度檢查與 `color-design` 委派（附書頁與 URL 來源）；`test_motif_expansion.py` 驗證有委派且無 `../color-design/` 跨讀 |
| 4 `prompt-compile` 與反向抽出角色銜接 | 通過：`prompt-compile/SKILL.md` Input contract 已明列 `scenes/<title>.md`；`picture-design/SKILL.md` 已補從畫面反向抽出固定角色的交接指引 |
| 5 測試驗證 | 通過：本機 `uv run pytest -q` 全套件 **1265 passed, 1 warning in 71.02s**（含 `test_plugin.py` 與 55 項技能測試）；並完成一次 `picture-design` → `prompt-compile` 端到端實測與生圖驗證（順手修正 `../visual-lexicon/SKILL.md` 跨讀與 `prompt-compile` 原則性敘述） |

## 後續待辦（外部環境）
- 外部宿主（Gemini / Claude Code）已安裝 skill 的同步與舊版 `concept-design` 移除。
