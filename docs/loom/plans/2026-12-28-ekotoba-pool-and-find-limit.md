# Plan: `ekotoba pool` and `find --limit`

Intent: [2026-12-28-ekotoba-pool-and-find-limit.md](../intent/2026-12-28-ekotoba-pool-and-find-limit.md)

## Tasks

1. Add `pool --subcategory <id> [--with-tag] [--limit <n>] [--json]` and `find --limit <n>` to `plugin/skills/visual-lexicon/ekotoba/cli.py`.
2. Update `plugin/skills/visual-lexicon/SKILL.md` with example commands for `find --limit` and `pool --subcategory`.
3. Update `tests/test_plugin.py` example-command assertion to include `pool`.
4. Verify with live CLI smoke checks and `uv run pytest tests/test_plugin.py -q`.
5. Run fresh-context closing review and ship via PR.
