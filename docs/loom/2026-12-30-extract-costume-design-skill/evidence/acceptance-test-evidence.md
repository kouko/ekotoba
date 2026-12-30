# Extract Standalone Costume and Garment Design Skill — acceptance test evidence

Tried on feat/2026-12-30-extract-costume-design-skill at 0c00c36 (2026-12-30).
Note: Tested read-only against `/Users/kouko/GitHub/ekotoba` without writing inside the repo or moving HEAD, as instructed (`package-tests` was running concurrently).

## Automated test run (shared across rows 1–5)
- Command: `cd /Users/kouko/GitHub/ekotoba && uv run pytest tests/test_costume_design.py tests/test_character_design.py tests/test_motif_expansion.py tests/test_plugin.py`
- Output:
  ```
  16 workers [94 items]
  ........................................................................ [ 76%]
  ......................                                                   [100%]
  ============================= 94 passed in 10.35s ==============================
  ```
- Exit code: `0`

## 1. 新增獨立的 `costume-design` 技能，可不經 `character-design` 直接獨立完成「整套服裝／制服」或「單一件服裝單品」設計，並可存為 `costumes/<名稱>.md`。
- How I tried it: Inspected `plugin/skills/costume-design/SKILL.md`, `plugin/skills/costume-design/templates/costume-file.md`, `plugin/.claude-plugin/plugin.json`, `README.md`, and ran `tests/test_costume_design.py` and `tests/test_plugin.py`.
- What came back:
  - `SKILL.md` defines 3 entry modes: (1) character-linked outfit/new outfit/redesign, (2) standalone full outfit or uniform, (3) standalone single garment.
  - Save rules specify saving standalone full outfits, uniforms, and single garments to `costumes/<name>.md` after user confirmation (or earlier on 「先存」), with a no-overwrite rule.
  - `templates/costume-file.md` supports `整套服裝 / 通用制服 / 單品` and allows omitting the 4-layer stacking table for single garments.
  - `plugin/.claude-plugin/plugin.json` includes `"costume-design"` in `keywords`; `README.md` documents `costume-design`.
  - All pytest checks passed (94 passed in 10.35s).
- Evidence: `plugin/skills/costume-design/SKILL.md:10-41`, `plugin/skills/costume-design/templates/costume-file.md:1-37`, `plugin/.claude-plugin/plugin.json:8`, `README.md:19-20`, `pytest` exit 0.

## 2. `costume-design` 依「4 層疊穿」與「3 種跨文化製作原型（立體剪裁／平面剪裁／無裁縫懸垂）× 3 條視覺分區原則」運作，不預先替各單品寫死模板，能替單品內不同結構部位（如羽織的身頃／衿／羽裏、西裝的領片／袖口、紗麗的 Field／Border／Pallu）各自標註材質、顏色與紋樣（含尺度），並檢查斜背帶與配件是否切壞主要圖案。
- How I tried it: Inspected `plugin/skills/costume-design/references/costume.md`, `references/fields.md`, `templates/costume-file.md`, and ran `tests/test_costume_design.py`.
- What came back:
  - `costume.md` defines 4-layer outfit stacking (`Layer 0`–`Layer 3`), 3 cross-cultural construction archetypes (`立體剪裁`, `平面剪裁`, `無裁縫懸垂`), and 3 universal visual zones (`Base/Field`, `Contrasting Material/Pattern Callouts`, `Trims, Fastenings & Motion`).
  - Explicitly states not to hardcode a fixed field table for every garment kind, expanding only contrasting parts with material, colour, pattern, and scale (`尺度`).
  - Includes "Strap and accessory conflict check" for Layer 3 crossbody straps/harnesses/belts/scarves against focal patterns or fastenings, and includes it in the outfit check and `costume-file.md` template (`背帶與配件壓線檢查`).
  - All pytest checks passed.
- Evidence: `plugin/skills/costume-design/references/costume.md:15-78`, `plugin/skills/costume-design/references/fields.md:27-59`, `plugin/skills/costume-design/templates/costume-file.md:25-37`, `pytest` exit 0.

## 3. `character-design` 在設計新角色服裝、替既有角色新增另一套服裝或重設計整套服裝時，以技能名稱呼叫 `costume-design`（不跨讀其內部檔案），並傳遞 4 條業界交接護欄（視覺階層與密度預算、世界觀與寫實度對齊、頸肩領口邊界、最後由 `character-design` 做雙向整合總檢）。
- How I tried it: Inspected `plugin/skills/character-design/SKILL.md` ("Methods", "Costume delegation", "Change a saved character") and `plugin/skills/costume-design/SKILL.md` ("Handoff inputs accepted from `character-design`"), plus ran `tests/test_character_design.py` and `tests/test_costume_design.py`.
- What came back:
  - `character-design/SKILL.md` delegates by skill name (`costume-design`) and explicitly forbids cross-reading its internal files.
  - Passes all 4 handoff guardrails: (1) visual hierarchy and density budget (`簡潔 / 適中 / 繁複`), (2) world/realism/body/palette alignment, (3) neck/collar/shoulder boundary constraints, (4) bidirectional integration check run by `character-design` on the returned outfit.
  - `costume-design/SKILL.md` mirrors accepting those exact 4 guardrails.
  - Encapsulation tests passed in pytest.
- Evidence: `plugin/skills/character-design/SKILL.md:173-204`, `plugin/skills/character-design/SKILL.md:315-320`, `plugin/skills/costume-design/SKILL.md:16-22`, `pytest` exit 0.

## 4. 檔案相容與彈性引用：角色專屬服裝維持寫入 `characters/<角色名>.md` 且不破壞既有角色檔；角色檔亦支援連結引用獨立的 `costumes/<名稱>.md` 並只覆寫該角色專屬穿法與磨損。
- How I tried it: Inspected `plugin/skills/character-design/SKILL.md` ("Costume delegation") and `plugin/skills/character-design/references/fields.md` ("服裝"), plus ran `tests/test_character_design.py`.
- What came back:
  - Both `SKILL.md` and `fields.md` specify that character-specific outfits stay embedded in `characters/<name>.md` (preserving existing file compatibility).
  - When a character wears a reusable uniform or standalone garment saved in `costumes/<name>.md`, the character file links to it under `服裝` and records only character-specific wear and styling overrides (`平常的穿法`, `這套的髮型、妝容與固定配件`, and differing details) without duplicating the full table.
  - All pytest checks passed.
- Evidence: `plugin/skills/character-design/SKILL.md:198`, `plugin/skills/character-design/references/fields.md:187`, `pytest` exit 0.

## 5. 刻意普通角色與既有角色僅改單一衣物或顏色的局部修改仍走 `character-design` 既有簡化／局部路徑，不強制啟動完整 `costume-design` 流程；既有的 `visual-lexicon`、`motif-expansion` 與 `concept-design` 呼叫契約維持通過。
- How I tried it: Inspected `plugin/skills/character-design/SKILL.md` ("Costume delegation" Exemptions, "Change a saved character") and ran `tests/test_character_design.py`, `tests/test_motif_expansion.py`, `tests/test_costume_design.py`, and `tests/test_plugin.py`.
- What came back:
  - `SKILL.md` explicitly exempts plain characters (simple clothes with no 設計重點) and local edits to a single garment or colour on a saved character from full `costume-design` delegation.
  - `test_motif_expansion.py`, `test_character_design.py`, `test_costume_design.py`, and `test_plugin.py` all passed (94 passed in 10.35s).
- Evidence: `plugin/skills/character-design/SKILL.md:200`, `plugin/skills/character-design/SKILL.md:315-327`, `pytest` exit 0.
