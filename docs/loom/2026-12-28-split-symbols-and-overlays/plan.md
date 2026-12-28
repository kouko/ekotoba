# Plan: Split `symbols` into `symbols` and `overlays`

Intent: [2026-12-28-split-symbols-and-overlays.md](../intent/2026-12-28-split-symbols-and-overlays.md)

## Tasks

1. Update `inputs/categories.json`:
   - Narrow `symbols` (符號與紋章 / Symbols and emblems) to hold `symbols/general`.
   - Add `overlays` (畫面疊層與漫畫效果 / Overlays and manga marks) holding `overlays/manga`, `overlays/speech-text`, `overlays/motion-lines`, and `overlays/interface`.
2. Update `inputs/decisions.jsonl`:
   - Move all 159 primary entries from `symbols/{manga,speech-text,motion-lines,interface}` to `overlays/{manga,speech-text,motion-lines,interface}` (setting `category: "overlays"`).
   - Update all 3 `secondary_categories` references from `symbols/speech-text` to `overlays/speech-text`.
3. Update `tests/test_inputs.py`:
   - Add `"overlays"` to `MAIN_CATEGORIES`.
   - Update `REINCLUDED["kono_lolicon_domome"]` to `"overlays/speech-text"`.
4. Confirm any changed core entries via `pipeline.maintain confirm`, rebuild dataset (`uv run python -m pipeline.maintain rebuild`), and run full `uv run pytest`.
5. Run fresh-context closing review (`reviewer` subagent), fix any findings, commit, push, and open PR.
