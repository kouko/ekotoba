---
name: enrich-lexicon
description: Project-local development workflow to expand the ekotoba dataset safely using an Orchestrator + fresh-worker-subagent loop and `python -m pipeline.maintain add-words`. Supports both web research mode and scanned-book image mode (`urn:isbn:<ISBN>#page=<N>`). Works in Claude Code, Antigravity CLI (agy), and Codex.
---

# enrich-lexicon (Development Skill)

Expand `ekotoba` with concrete, drawable visual entries without bloating the main conversation or manually editing `inputs/*.jsonl`.

This is a **project-local developer skill** (lives in `.agents/skills/enrich-lexicon/`, symlinked from `.claude/skills/enrich-lexicon`) and is **not** shipped in `plugin/skills/`.

## Architecture: Orchestrator + Fresh Worker Subagents

Long-running enrichment loops degrade if one conversation accumulates dozens of web pages or scanned book images. Split the work:

- **Orchestrator (main conversation)**: stays lightweight. Tracks only the target topic/pages, completed count, tried sub-topics, and batch index. Never dumps raw search pages or scanned images into the main context.
- **Worker subagent (fresh context per batch, discarded after returning)**: runs one bounded batch (e.g., 20 candidates from web OR 5–10 scanned book pages), deduplicates against `ekotoba`, writes `/tmp/enrich-batch-<N>.jsonl`, and returns only the file path and a short count summary.
  - If the current host cannot spawn subagents, run one single batch directly and stop.

## Input JSONL Schema (`pipeline.maintain add-words`)

Each line of `/tmp/enrich-batch-<N>.jsonl` must be a valid JSON object:

```json
{
  "key": "furniture:karimoku_k_chair",
  "subcategory": "objects/furniture",
  "source": "web-page",
  "names": {"zh": "Karimoku K 椅", "ja": "カリモク60 Kチェア", "en": "Karimoku K-Chair"},
  "visual_traits": {"zh": "細窄木質扶手配深綠莫凱特絨面拉釦靠背的單人沙發椅"},
  "historical_background": {
    "zh": "1960 年代日本量產家具的代表作，以細窄扶手與低座高聞名",
    "ja": "1960年代の日本の量産家具を代表する一脚で、細い肘掛けと低い座面で知られる",
    "en": "A representative piece of 1960s Japanese mass-produced furniture, known for its slim armrests and low seat height"
  },
  "references": [{"title": "Karimoku 60", "url": "https://www.karimoku60.com/", "language": "ja"}]
}
```

- `source` (optional): defaults to `"web-page"`. For books, use the registered source ID in `inputs/sources.json` (e.g. `"book-seiyou-fashion-nenpyo"`).
- `references[].url`: must start with `http://`, `https://`, or `urn:isbn:` (for books: `urn:isbn:<ISBN>#page=<N>`). URLs on `donmai.us` or `pixiv.net` (including subdomains) are rejected by `pipeline/records.py`.
- `names`: at least one non-empty language entry. Only a row with `type` takes `synonyms`; a plain row's `synonyms` are not read, so add a plain word's synonym afterwards with `uv run python -m pipeline.maintain correct <id> synonyms --language <code> --add <word> --by ai|user`. Names and synonyms may use any language of `NAME_LANGUAGES` in `plugin/skills/visual-lexicon/ekotoba/dataset.py` (`zh`, `ja`, `en`, `ko`); use only a name that a cited page gives, never a translation of your own.
- `visual_traits`: at least one non-empty language entry (`zh`, `ja`, or `en`). Long texts (`visual_traits`, `historical_background`, `conditions` and the texts of a type) stay in these three languages.
- `historical_background` (optional): when present, must provide all three languages `zh`, `ja`, and `en` together, each a non-empty string, with no other language keys. Fill it only when a citable source supports the text — never guess. Existing values are never overwritten; only missing languages are appended.
- `subcategory`: must exist in `inputs/categories.json`. A new word cannot take one of the domain `stock-characters` here; see the next part.

### Stock characters

A row with `origins` and `type` makes a word a stock character. It has none of `subcategory`, `secondary_categories`, `visual_traits` and `historical_background`:

```json
{
  "key": "type:sample_hermit",
  "origins": ["zh-stage"],
  "names": {"zh": "隱士"},
  "references": [{"title": "Sample page", "url": "https://zh.example/hermit", "language": "zh", "retrieved": "2026-12-30"}],
  "type": {
    "roles": [], "genres": [],
    "personality": {
      "zh": {
        "value": "寡言。",
        "origin_language": "zh",
        "references": [{"title": "Sample page", "url": "https://zh.example/hermit", "language": "zh", "retrieved": "2026-12-30"}],
        "origin_language_note": null,
        "check": {"result": "supported", "independent": [], "reason": null}
      },
      "ja": null, "en": null
    },
    "looks": [],
    "variations": {"zh": null, "ja": null, "en": null},
    "expectation": {"zh": null, "ja": null, "en": null},
    "broader": [], "similar": []
  }
}
```

The docstring of `pipeline/maintain.py` says what each field means, how a row adds a type to a word that has an id, and how rows link to each other. The section "Stock characters" of `inputs/records/guide.md` says what to write in the texts.

## Two Modes

### Mode 1: Web Research Mode
For stock characters, the admission rule in the section "Stock characters" of `inputs/judging-guide.md` replaces steps 1 and 2. In step 3, skip an existing word only when `show --json` gives a `type` that is not null and its origin is that of the culture at hand. When the word has a type of another culture, return a row with a new `key` and no `id` for this culture. When it has no type, return a row with its `id`, `origins` and `type`.

1. Worker searches primary sources (encyclopedias, design histories, museums, official makers) for concrete, drawable items in the assigned sub-topic, and their `historical_background` where a citable source states it.
2. Drop abstract concepts, ungrounded guesses, and hyper-specific commercial SKUs.
3. For each candidate, reverse-lookup in `plugin/skills/visual-lexicon/bin/ekotoba find` with at least **two phrasings or languages**:
   - Exists with complete `visual_traits` -> skip (unless `plugin/skills/visual-lexicon/bin/ekotoba show <id | anime tag | tag alias> --json` reports it lacks `historical_background` — `record` is null, or `record.historical_background` is null in all three languages — and a citable source exists).
   - Exists but lacks `visual_traits` -> keep (marks as enrich-only).
   - Not found -> keep as a new word candidate.
4. Write `/tmp/enrich-batch-<N>.jsonl`.

### Mode 2: Scanned Book Image Mode
1. Confirm the book's source ID is registered in `inputs/sources.json` and note its ISBN.
2. Orchestrator assigns **5–10 scanned page image paths** per fresh worker subagent (never load dozens of images into one context).
3. Worker reads the assigned pages, extracts concrete visual terms and their drawable traits (and `historical_background` where the pages state it), deduplicates against `ekotoba` with two phrasings, sets `source` to the book's ID, and cites `urn:isbn:<ISBN>#page=<N>`.
4. Write `/tmp/enrich-batch-<N>.jsonl` and finish so the image context is freed.

## Orchestrator Loop & Stop Conditions

1. Create or reuse a dedicated feature branch (never edit `main` directly).
2. For each batch:
   - Dispatch a fresh worker subagent to produce `/tmp/enrich-batch-<N>.jsonl`.
   - Run the deterministic importer:
     ```sh
     uv run python -m pipeline.maintain add-words /tmp/enrich-batch-<N>.jsonl
     ```
     This validates all rows upfront, deduplicates, writes `inputs/style-terms.jsonl`, `inputs/design-words.jsonl`, `inputs/selection.jsonl`, `inputs/decisions.jsonl`, and `inputs/records/research.jsonl` (for stock characters `types.jsonl` and `synonym-evidence.jsonl` of `inputs/records/`), runs `rebuild`, and prints `added / enriched / skipped`.
   - Run `uv run pytest` to verify dataset integrity.
   - Create a checkpoint commit with the batch counts.
3. **Stop conditions** (halt the loop immediately when any triggers):
   - Target total count (or end of assigned book pages) is reached.
   - **2 consecutive batches** yield zero valid new/enriched items (topic saturated).
   - `add-words` or `uv run pytest` fails and cannot be resolved cleanly.
4. Open a PR for human review before merging into `main`.
