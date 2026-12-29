# Plan: Rename `anime_tag` / `動漫標籤` to `danbooru_tag` / `Danbooru 標籤`

Intent: [2026-12-29-rename-anime-tag-to-danbooru.md](../intent/2026-12-29-rename-anime-tag-to-danbooru.md)

## Tasks

1. Create branch `feat/rename-anime-tag-to-danbooru` from `origin/main`.
2. Replace `anime_tag` → `danbooru_tag` across `pipeline/`, `plugin/`, `inputs/` (`sources.json`, `confirmations.jsonl`, `mappings.jsonl`, `style-terms.jsonl`), and `tests/`.
3. Replace `動漫標籤` → `Danbooru 標籤` (spacing normalized: `有 Danbooru 標籤`, `無 Danbooru 標籤`, `沒有對應的 Danbooru 標籤`, `Danbooru 標籤：`, `<編號、Danbooru 標籤或別名>`) across `pipeline/maintain.py`, `plugin/skills/visual-lexicon/ekotoba/cli.py`, `plugin/skills/visual-lexicon/SKILL.md`, `README.md`, and `tests/`.
4. Leave historical `docs/loom/` files untouched.
5. Rebuild dataset (`uv run python -m pipeline.maintain rebuild`) and verify full suite (`uv run pytest -q`).
6. Run fresh-context closing review (`reviewer` subagent), commit, push, and open PR.
