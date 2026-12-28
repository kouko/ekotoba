# Spec: lexicon-ranking-and-filters

Change ID: `2026-12-28-lexicon-ranking-and-filters`
Status: confirmed 2026-12-28

## Requirements

### REQ-1: Word-boundary match level
For ASCII/tag queries in `search` and `find`, whole-word/token matches (delimited by whitespace, `_`, `-`, punctuation, or string boundaries) MUST rank strictly ahead of intra-word substring matches.
- Example: querying `chair` ranks `chair`, `school_chair`, and `armchair` (token match) or partial name matches ahead of `pubic_hair` (intra-word match on `hair`).
- CJK queries keep their existing substring matching levels.

### REQ-2: Sort modes (`--sort balanced | record | tag`)
Both `search` and `find` accept `--sort <mode>` with values:
- `balanced` (default): Within the same match level, entries with research records (`verified_by` is not `null`, or `has_record` is `true`) are no longer pushed behind all Danbooru-tagged entries solely because `usage_count is None`. Verified/recorded design entries and high-usage tagged entries are ranked so both surface within default result limits.
- `record`: Within the same match level, entries with research records (`verified_by` first, then `has_record`) sort strictly ahead of entries without records.
- `tag`: Legacy Danbooru usage-count ranking (`count is None`, `-(count or 0)`, `entry["id"]`).
- Any other `--sort` value exits with status `2` and prints a clear usage/error message (`invalid_sort` in JSON error mode).

### REQ-3: Subcategory filter (`--subcategory <id>`)
Both `search` and `find` accept `--subcategory <id>`:
- Keeps only entries whose primary `subcategory` OR `secondary_categories` includes `<id>` (matching `pool --subcategory` semantics).
- An unknown subcategory id exits with status `2` and prints a clear error message (`unknown_subcategory` in JSON error mode).

### REQ-4: Backward compatibility
- Existing invocations without `--sort` or `--subcategory` keep JSON `schema_version: 3` and all existing fields unchanged.
- Existing `pool`, `show`, `check`, `styles`, `design`, and `sources` commands remain unchanged.
