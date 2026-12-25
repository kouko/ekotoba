# Candidate word list: shared rules

Goal: the candidate list for the next vocabulary expansion (about 1,000 NEW design words, about 200 marked for priority checking). The user reads the list before any checking begins, so it must be clean, free of duplicates and honest about where each name comes from.

Read first: `/Users/kouko/GitHub/ekotoba/docs/loom/intent/2026-12-25-expand-design-fields.md`, `../arch-datasets.md`, `../product-fashion-datasets.md`, `../ja-datasets.md`, `../inventory.md` (all in `/private/tmp/claude-501/s/516558173366/scratchpad/next-round/`).

## Which words
- Only what can be SEEN in a picture and what a person might plausibly ask for. No theory, processes without a visible result, or legal/engineering terms.
- No bare names of furniture, appliances or garments (sofa, kettle, blouse). Building types and parts are allowed.
- One entry per meaning. Drop near-duplicates.
- Check every word against the existing dataset (`plugin/data/visual-basics/*.jsonl`: names, synonyms, tags, aliases in zh/ja/en). If the same meaning exists, do not count it as new: put it in the `existing` file with its ek id. Check the meaning, not only the spelling (Gothic art is not Gothic architecture).
- Represent Japan, Taiwan, China, Korea, other regions of the world and the West, traditional and contemporary.
- Nothing that sexualises minors.

## Where names come from
- Take names from the usable sources only: Getty AAT (CC0), Wikidata (CC0), the Japan Tourism Agency glossaries, NAER term lists, Fashionpedia (CC BY 4.0), or an existing repository source. Look the word up in the data; record source and id.
- Never write a zh or ja name from your own knowledge or by translation. If no source gives it, leave it empty.
- zh is Traditional Chinese. If the source holds Simplified, convert it and set `zh_converted: true`.
- A well-known word that no source holds (such as gorpcore) may be listed with `source: "none"` and its English name; it will need sources during checking. Do not copy from JAANUS, Aesthetics Wiki, CARI, KCI, V&A or JMdict.

## Priority
`priority: true` for words that are common, easy to tell apart in a picture, and spread over the subcategories and regions. Meet the quota given in your task.

## Technical rules
- Do not edit the repository. Do not execute downloaded files; parse with `python3 -I`. Reuse downloads already under `next-round/`. A site that refuses automated access is not retried. No personal or project name in any request. Do not contact danbooru.donmai.us.
- Keep every script run under about a minute. Write scripts in your own folder `list/<part>/`.

## Output
`list/<part>.jsonl`, one object per line:
`{"en": "...", "zh": "" , "ja": "", "subcategory": "design/architecture-style", "priority": true, "region": "Japan", "source": "aat", "source_id": "300...", "zh_source": "aat", "ja_source": "wikidata:Q...", "zh_converted": false, "note": ""}`
`note` is a short English hint of what is seen, only where the name is not self-explanatory; at most 12 words, your own wording.
`list/<part>.existing.jsonl`: `{"en": "...", "id": "ek-...", "why": "same meaning"}`.

Subcategories: new `design/architecture-style`, `design/interior-style`, `design/product-style`, `design/fashion-style`, `design/form`, `design/material`, `design/finish`; existing `scene/city` (building types and outside parts), `scene/indoors` (rooms and their parts), `objects/household` (lamps), `clothing/pattern-fabric` (textiles and patterns).

Report in at most 20 lines: counts per subcategory (total / priority / without zh / without ja / source none), the count of existing words found, doubtful cases, and paths. Every count from a run.
