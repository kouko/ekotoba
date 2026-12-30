# 拆分獨立配色設計技能並建立跨技能配色交接契約 — acceptance test evidence

Tried on feat/2026-12-30-extract-color-design-skill at decd8d9.

## Automated test run (shared across rows 1–4)
- Command: `cd /Users/kouko/GitHub/ekotoba && uv run pytest -q tests/test_color_design.py tests/test_costume_design.py tests/test_character_design.py tests/test_motif_expansion.py tests/test_plugin.py`
- Output:
  ```text
  ........................................................................ [ 71%]
  .............................                                            [100%]
  101 passed in 8.78s
  ```

## 1. 新增獨立的 `color-design` 技能，可直接獨立完成「既有單品／服裝多組換色（Colorways）」、「角色配色方案」或「多人小隊不撞色色票」，並可於使用者確認後存為 `palettes/<名稱>.md`（不覆寫既有他物檔案）。
- How I tried it: Inspected `plugin/skills/color-design/SKILL.md` and `plugin/skills/color-design/templates/palette-file.md`, and ran `tests/test_color_design.py` and `tests/test_plugin.py`.
- What came back: `color-design` defines the 4-tier progressive input table (mood-only, early-stage rough target, locked target colourways, sibling-skill Context Lock), the 5-step operational workflow, standalone save rules (`palettes/<name>.md` single file, no companion `.svg`, no overwrite of another item's file), and the Traditional Chinese 4-section template with compact inline HTML proportional colour bar + Rec. 709 grayscale luminance bar.
- Evidence: `plugin/skills/color-design/SKILL.md:10-62`, `plugin/skills/color-design/templates/palette-file.md:1-48`, `tests/test_color_design.py` + `tests/test_plugin.py` (included in 101 passed).

## 2. `color-design` 具備完整的明度階層（相鄰部位明度差）、PCCS 色調統一與單點破調、色相／色域策略（含面積比例）、以及四項必要檢查（相鄰明度差、重點色必須於正面靜止可見不可藏於內襯、焦點／臉部主導、`visual-lexicon` 查證與離線降級不捏造標籤）。
- How I tried it: Inspected `plugin/skills/color-design/SKILL.md` and `plugin/skills/color-design/references/checks-and-fields.md`, and ran `tests/test_color_design.py`.
- What came back: All four mandatory checks are documented with pass conditions and fixes (1. adjacent value separation & halation / `セパレーション` trim, 2. exterior-visible accent — hidden linings such as `羽裏` never count as sole `重點色`, 3. focal/face dominance & colour volume `色量`, 4. `visual-lexicon` SSOT verification with honest `未確認` fallback and zero fabricated tags). Value hierarchy, PCCS tone unification + single-tone break, Yellow/Blue Base, Gamut Masking, area shares excluding achromatics, and anime Normal Color / `1影` / `2影` / lighting variants are wired via `references/theory.md`.
- Evidence: `plugin/skills/color-design/SKILL.md:20-56`, `plugin/skills/color-design/references/checks-and-fields.md:1-29`, `tests/test_color_design.py` (included in 101 passed).

## 3. `costume-design` 修復原本對 `colour.md` 的懸空引用，在設計服裝與單品配色時改以技能名稱呼叫 `color-design`（不跨讀其內部檔案）並傳遞部位面積、材質光澤與外層／內襯約束。
- How I tried it: Ran `grep -rn "colour\.md" plugin/skills/costume-design/`, inspected `plugin/skills/costume-design/references/outfit-styling.md:140-223`, and ran `tests/test_costume_design.py`.
- What came back: `grep` returned `NO_DANGLING_REF`. Line 167 of `outfit-styling.md` now reads: "Exact places, value separation, tone strategy, and shares follow by delegating to `color-design` by skill name (never cross-read sibling files)."
- Evidence: `grep -rn "colour\.md" plugin/skills/costume-design/` → `NO_DANGLING_REF`; `plugin/skills/costume-design/references/outfit-styling.md:167`; `tests/test_costume_design.py` (included in 101 passed).

## 4. `character-design` 保留角色專屬的特殊色由來、髮瞳膚色與臉部主導總檢，並改以技能名稱呼叫 `color-design` 處理色票組合與多組換色比較；刻意普通角色與局部單色小改維持原有簡化路徑，既有 `visual-lexicon`、`motif-expansion`、`concept-design` 與 `costume-design` 契約維持通過。
- How I tried it: Inspected `plugin/skills/character-design/references/colour.md:1-104` and ran `tests/test_character_design.py`, `tests/test_motif_expansion.py`, `tests/test_costume_design.py`, and `tests/test_plugin.py`.
- What came back: `character-design/references/colour.md` retains "A special colour", "Hair, eye and skin colour", and "The accent check" (including face dominance), delegates hue-scheme/colourway exploration and value/accent checks to `color-design` by skill name without cross-reading sibling files, and explicitly keeps plain characters and single-garment/colour local edits on the simplified local path. All 101 targeted contract tests pass.
- Evidence: `plugin/skills/character-design/references/colour.md:7-104`, `tests/test_character_design.py`, `tests/test_motif_expansion.py`, `tests/test_costume_design.py`, `tests/test_plugin.py` (included in 101 passed).
