# 將 concept-design 更名為 picture-design — 實測與結果

Tried on 2027-01-02, in a clean copy of the project at cd6012f. How I tried each line and what came back: `docs/loom/2027-01-02-rename-concept-to-picture-design/evidence/acceptance-test-evidence.md`.

這次審查的模型未能從本機日誌確認，如果你希望再補跑一次額外審查，請告訴我。

Reviewer model: skill-reviewer — unconfirmed: no execution log that matches this review was found; reported as google gemini, not checked

Reviewer model: code-reviewer — unconfirmed: no execution log that matches this review was found; reported as google gemini, not checked

## 你要求的事情，逐條檢查

| # | 你要求的事情 | Verdict | 實際結果 | 重測 |
|---|---|---|---|---|
| 1 | `plugin/skills/picture-design/` replaces `plugin/skills/concept-design/` with zero remaining `concept-design` or `scene-design` references in `plugin/`, `tests/`, and the three READMEs (historical `docs/loom/` records preserved untouched). | works | 目錄與測試已用 `git mv` 更名，全量掃描 `plugin/`、`tests/` 與三語 README 皆為 0 殘留，歷史 `docs/loom/2026-12-28-*` 未動。 | — |
| 2 | `templates/picture-setting.md` includes `避免誤讀（可省略）` under `這張圖`, `references/fields.md` defines all 4 required columns for it, and `references/association.md` remains free of template field names. | works | 範本、四欄定義與入口步驟已補齊，結構測試全部通過且 `association.md` 無任何範本欄位名。 | — |
| 3 | `references/light-and-colour.md` specifies grayscale value-hierarchy checking and delegates deeper palette work to `color-design` by skill name without cross-reading (`../color-design/` absent). | works | 已補灰階明度層次檢查與 `color-design`（Mode 4 Context Lock）名稱委派，測試確認無跨檔讀取。 | — |
| 4 | `prompt-compile/SKILL.md` lists `scenes/<title>.md` in its input contract, and `picture-design/SKILL.md` notes bottom-up character promotion to `character-design`. | works | `prompt-compile` 輸入契約已納入 `scenes/<title>.md` 與原則性歸類；`picture-design` 已補由下而上角色升格流程，並完成一次端到端生圖實測。 | — |
| 5 | Structural and delegation tests (`test_picture_design.py`, `test_motif_expansion.py`, `test_color_design.py`, `test_design_flow.py`, `test_prompt_compile.py`) pass. | works | 5 支技能測試 55 passed，本機完整套件 `uv run pytest -q` 1265 passed、0 failed。 | — |

## 對你既有的資料做了什麼

沒動到你既有的詞彙資料集、ETL 管線或 2026-12-28 的歷史紀錄——只改動了這次更名與補強範圍內的技能文字檔、測試、說明文件與專案原則檔。

## 我替你做的決定

沒有——所有核心選擇（技能定名 `picture-design`、補 `避免誤讀` 與明度／配色委派、將鬆耦合原則寫入 `PRINCIPLES.md` 且移除個人名字）都已經你確認。

## 這次改動之前就存在的問題

- 完整測試中有 1 筆既有的研究待查證提示（`test_real_dataset.py` 顯示 789 筆傳統色待查證）— 每次執行完整套件時都會出現，與本次更動無關。

## 沒有自動化測試跑到的改動程式

沒有——本次改動的程式與規則檔都有對應的自動化測試涵蓋。

## 你交代略過的步驟

沒有——未略過任何步驟。

## 不確定你是不是想要的事

無。
