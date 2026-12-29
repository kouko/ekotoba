# Enforce Motif Expansion and Lexicon Sampling in Character Design — acceptance test evidence

Tried on 2026-12-30, in a clean copy of the project at a56a02e.

## Shared test run
- Command: `cd /Users/kouko/.herdr/worktrees/ekotoba/enforce-motif-expansion-in-character-design && git rev-parse --short HEAD && uv run pytest tests/test_character_design.py tests/test_motif_expansion.py`
- Output:
  ```
  a56a02e
  51 passed in 0.81s
  ```

## 1. 針對非刻意普通、且外觀尚未定案的角色設計請求（包含已有明確時代與職業的一句話點子），在進入外觀造型探索時，角色設計會明確啟動母題展開，不再略過。
- How I tried it: Ran `uv run pytest tests/test_character_design.py tests/test_motif_expansion.py` and inspected `plugin/skills/character-design/SKILL.md` ("Look words up") and `plugin/skills/character-design/references/stage-02-exploration.md` ("Output").
- What came back: Both files explicitly require invoking `motif-expansion` by name (`scope: whole-character`, Stream A) whenever a non-plain character enters visual form exploration with open appearance choices, even when the brief already names a specific era, role, or premise. All 51 tests passed.
- Evidence: `plugin/skills/character-design/SKILL.md`, `plugin/skills/character-design/references/stage-02-exploration.md`, shared test run (51 passed).

## 2. 母題展開在整體角色提案模式下，對未定型外觀探索會基於典型做變化（不禁用典型底座，但避免照搬單一常見標準套組），並實際運用本地詞庫查詢與隨機抽樣產生具差異的整合造型提案，同時保留「不拼裝雜亂部位、不強制反差、提案與已確認標籤分離」的原則。
- How I tried it: Ran shared test run and inspected `plugin/skills/motif-expansion/SKILL.md` ("Integrated whole-character proposals").
- What came back: The section forbids banning recognizable era/role anchors outright or collapsing into a single stock cliché template, requires `--sort record` and `--sample` lookup during open visual exploration, removes the old "retrieve vocabulary only when useful" waiver, keeps contrast optional, warns against disconnected part-by-part chimera assembly, and separates design proposals from verified tags. All tests in `tests/test_motif_expansion.py` passed.
- Evidence: `plugin/skills/motif-expansion/SKILL.md`, `tests/test_motif_expansion.py` (`test_whole_character_requires_sampling_and_archetype_variation`, `test_whole_character_keeps_contrast_optional`, `test_no_fabricated_tags`), shared test run (51 passed).

## 3. 刻意普通角色、外觀已由使用者完整定案、以及既有角色的局部修改，仍維持原有簡化或局部路徑，不額外強制啟動整體抽樣。
- How I tried it: Ran shared test run and inspected `plugin/skills/character-design/SKILL.md` ("Look words up") and `plugin/skills/character-design/references/stage-02-exploration.md` ("Output").
- What came back: Both explicitly state that plain characters, already fully-fixed looks, and local edits to saved characters do not trigger whole-character motif expansion or sampling.
- Evidence: `plugin/skills/character-design/SKILL.md`, `plugin/skills/character-design/references/stage-02-exploration.md`, shared test run (51 passed).

## 4. 當本地詞庫無法使用時，流程仍可完成候選提案，並明確告知未執行詞庫查詢與抽樣、不虛構任何標籤。
- How I tried it: Ran shared test run and inspected the fallback clauses in `plugin/skills/character-design/SKILL.md` and `plugin/skills/motif-expansion/SKILL.md`.
- What came back: Both skills specify that when `motif-expansion` or `visual-lexicon` cannot be used, the workflow still produces archetype-varied candidate proposals, states plainly that lexicon lookup and sampling did not run, and leaves terms/tags unconfirmed without fabricating tags.
- Evidence: `plugin/skills/character-design/SKILL.md`, `plugin/skills/motif-expansion/SKILL.md`, `tests/test_motif_expansion.py` (`test_whole_character_unavailable_fallback`), shared test run (51 passed).

## 5. 既有的 `concept-design` 或單一分類母題展開呼叫行為維持不受破壞。
- How I tried it: Ran shared test run, checked `git diff --stat origin/main..a56a02e`, and inspected `plugin/skills/motif-expansion/SKILL.md` ("Choose the requested scope" and "Default category workflow").
- What came back: Only the 9 intended files changed (`concept-design` is untouched); `motif-expansion` preserves the default 3-lane category workflow when `whole-character` scope is not requested, and `test_callers_delegate_to_motif_expansion_without_cross_reading` passed.
- Evidence: `git diff --stat origin/main..a56a02e`, `plugin/skills/motif-expansion/SKILL.md`, `tests/test_motif_expansion.py` (`test_callers_delegate_to_motif_expansion_without_cross_reading`), shared test run (51 passed).
