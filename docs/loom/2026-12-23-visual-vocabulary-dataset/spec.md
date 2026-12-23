# Shared visual vocabulary dataset with zh/ja/en lookup — spec
intent: 2026-12-23-visual-vocabulary-dataset@5b5d0e7
confirmed-behavior: 2026-12-23 @4f701b5
pre-build-review: required — every later skill reads this record format and lookup output, so it is a shared contract that is costly to change

Terms: an **entry** is one vocabulary meaning. A **domain** is a professional
field (`visual-basics` is the only one filled in this change). An **anime tag**
is a Danbooru tag. **Lookup** is the direct command; **asking the agent** is a
chat request handled by the vocabulary skill, which uses the same lookup.

## Requirements
REQ-1 — Find by name in three languages
  WHEN the user looks up a Chinese (Traditional or Simplified), Japanese or English name or synonym held by an entry, the lookup shall list that entry; `ジト目` shall list `jitome` → Acceptance #1

REQ-2 — Find by description
  WHEN the user asks the agent with a description that names no vocabulary item, the agent shall return entries whose recorded name, synonyms or description match that meaning, each with the recorded text that supports the match; `很不屑的眼神` shall include `jitome` → Acceptance #2

REQ-3 — Entry details
  WHEN the user opens an entry, the lookup shall show its Chinese, Japanese and English names, synonyms, descriptions, category and domain, and shall show a field without data as empty → Acceptance #3

REQ-4 — Check an English tag
  WHEN the user checks an English tag, the lookup shall answer exactly one of: in the dataset, excluded, or not in the dataset; the last answer shall say that the tag may still exist on Danbooru → Acceptance #4

REQ-5 — Limit to a domain
  WHERE a domain is given, the lookup shall return only entries that belong to or are referenced by that domain → Acceptance #5

REQ-6 — Entries without an anime tag
  The dataset shall accept an entry with no anime tag and no usage count, and the lookup shall find it like any other entry → Acceptance #6

REQ-7 — Adding a domain leaves existing results unchanged
  WHEN a new domain is added and the dataset is rebuilt, the lookup shall return the same entries in the same order for a query limited to an existing domain → Acceptance #7

REQ-8 — Adult tags are excluded
  The dataset shall hold no adult tag as an entry; WHEN the user checks an excluded tag, the lookup shall show that it is excluded and the reason, and searches shall never list it → Acceptance #8

REQ-9 — Repeatable build
  WHEN the dataset is rebuilt from the same source versions, review records and corrections, the build shall produce byte-identical dataset files → Acceptance #9

REQ-10 — Offline lookup
  WHILE there is no network, the lookup shall complete name search, entry details, tag check and source listing from the built dataset → Acceptance #10

REQ-11 — Source and confirmation per field
  WHEN the user opens an entry, the lookup shall show the source of every non-empty field, mark a value as AI-generated or manually corrected where it is, and show whether it is confirmed → Acceptance #11

REQ-12 — Source register
  WHEN the user lists sources, the lookup shall show each source's name, URL, licence and pinned version or retrieval date; a Wikipedia description shall also show its article URL and revision number → Acceptance #12

REQ-13 — Style and texture vocabulary
  The dataset shall hold entries for medium, brushwork, colouring, period style and picture effects; looking up `水彩`, `底片顆粒` and `厚塗` shall each return at least one such entry → Acceptance #13

REQ-14 — Anime tag and usage count
  The lookup shall state for every result whether it has an anime tag, and show the usage count where one is recorded → Acceptance #14

REQ-15 — Corrections survive a rebuild
  WHEN the dataset is rebuilt after a manual correction, the corrected value shall remain and still be marked as manually corrected → Acceptance #15

REQ-16 — Source removal
  WHEN a source is removed and the dataset is rebuilt, the dataset shall contain no value supplied by that source; a value also supplied by another source remains under that other source → Acceptance #16

REQ-17 — Reviewed core
  The dataset shall mark every filled field as confirmed for all style and texture entries and for the 300 most-used tags left after exclusion, and mark all other entries as unconfirmed; the confirmation shall show whether the AI or the user made it → Acceptance #17

## Design decision
- One repository and one plugin: dataset, lookup command, vocabulary skill. The skill is named `visual-vocabulary`. The build code stays outside the shipped plugin folder. agent-decided: users of the plugin need data and lookup only.
- Dataset files are sorted JSON Lines, one file per domain, UTF-8, one entry per line. agent-decided: readable Git diffs, and no database to migrate; about 10,000 entries can be scanned in memory.
- Each entry has an authored stable id that is independent of its anime tag. An id register keeps assigned ids across rebuilds. agent-decided: a rename or a missing tag must not break later skills.
- A field value carries its source id. The source register holds name, URL, licence and version once. agent-decided: removal and attribution need field-level origin.
- An entry has one home domain. Another domain refers to it by id. Ranking within a limited domain uses only entries visible in that domain. user-decided: the user chose the full version including domain limits and cross-domain references.
- The home domain cannot be removed while another domain refers to its entries; the build fails and names the references.
- Selection for `visual-basics`: general tags used at least 1,000 times, a reviewed list of medium tags from the meta category, and a reviewed style and texture list that ignores the count threshold. Artist, character and copyright tags are not taken. agent-decided: matches the confirmed scope.
- Adult exclusion is applied before entries are written. It combines a rule file with a reviewed list, and stores tag name and reason only. A tag that the rules cannot settle is left out and listed for review. agent-decided: failing closed keeps REQ-8 true.
- Source priority. Tag, count and English aliases: `tagcomplete`, with one count source only. Chinese name: `wangjue520`, then `amenorira`. Chinese description: `amenorira`, then `wangjue520`. Japanese name: `boorutan` manual list, `Danbooru-Tag-JP-Assist`, `tagdb-updater`. Style and texture names: Wikidata, then Danbooru sources. Chinese text is converted to Traditional Chinese by a pinned converter and the original is kept as a synonym. agent-decided from coverage measurements made on 2026-12-23.
- A Japanese name that has no kana and equals the source's Chinese name is held back as unconfirmed rather than shown as a confirmed Japanese name. agent-decided: Chinese text was observed in the Japanese sources.
- Wikipedia text is stored in its own CC BY-SA file with revision ids. The `amenorira` text keeps its licence notice in its own file. The lookup joins the files.
- Danbooru wiki English text goes to a Git-ignored local file. The lookup works without it and the field is then empty. pinned by Constraints.
- The build reads pinned snapshots with checksums. Network access happens only in a separate fetch step. AI classification and review results are stored as input files, so the build itself makes no model calls. agent-decided: required by REQ-9.
- Lookup uses the Python standard library only. No vector model. pinned by Out of scope.
- Description search is done by the agent: it rewrites the description into several zh/ja/en terms, runs lookup for each, reads the returned records and picks. The direct command does keyword matching only.
- Not doing: mutual-exclusion rules, quality words, word combinations, prompt output, other domains' content.

## Alternatives considered
- SQLite as the stored format — diffs are unreadable in Git.
- Danbooru tag as the primary key — entries without a tag could not exist.
- One merged file for all licences — CC BY-SA text cannot be combined with the restricted notices.
- One table with a domain column and shared ranking — adding a domain could change existing results.
- Vector search — excluded by the intent; it also adds a model download.
- Keeping adult tags with a hidden flag — contradicts Acceptance #8.
- AI translation of missing descriptions — contradicts the Constraints.

## Current state evidence
- Forward: N/A — nothing exists yet; `README.md` states that no function is available
- Reverse: `docs/loom/intent/2026-12-23-image-prompt-v1.md` Constraints — the next skill takes all picture vocabulary from this dataset
- Error: N/A — nothing exists yet
- Data: N/A — no dataset in the repo; source formats were inspected outside it on 2026-12-23
- Boundary: `docs/loom/intent/2026-12-23-visual-vocabulary-dataset.md` Out of scope — stops before prompt generation

## UI flows

### Asking the agent in chat

| case | what the user does | what they see |
|---|---|---|
| Success, by name | asks "ジト目 是哪個標籤" | `jitome` first, with Chinese and Japanese names, a one-line meaning, usage count and confirmation state |
| Success, by description | asks "很不屑的眼神有哪些詞" | up to 10 matching entries, best first, each with the recorded text that supports the match |
| Empty | asks for something no entry matches | "資料集中找不到相符的詞", the terms that were tried, and a suggestion to describe it another way; no invented tag |
| In progress | waits | a short statement that the dataset is being searched |
| Error, dataset missing or damaged | asks anything | which file is missing or damaged and the rebuild command to run |

### Looking up directly by command, also offline

| case | what the user does | what they see |
|---|---|---|
| Success, search | `ekotoba search ジト目` | up to 10 results, one per line: id, Chinese name, Japanese name, anime tag or "無動漫標籤", usage count, confirmation state; exit 0 |
| Success, limited domain | `ekotoba search 特寫 --domain visual-basics` | only entries in that domain; exit 0 |
| Success, details | `ekotoba show jitome` | every field with its source and confirmation state; empty fields shown as "（無資料）"; exit 0 |
| Success, tag check | `ekotoba check jitome` | "在資料集中"; exit 0 |
| Excluded tag | `ekotoba check <excluded tag>` | "已排除" and the reason; exit 1 |
| Tag not collected | `ekotoba check not_a_real_tag` | "不在資料集中；Danbooru 上仍可能有這個標籤"; exit 1 |
| Success, sources | `ekotoba sources` | name, URL, licence and version or date of each source; exit 0 |
| Empty | `ekotoba search <no match>` | "找不到相符的詞" and a suggestion to use another word or ask the agent with a description; exit 1 |
| In progress | runs any lookup | no progress line; the result is printed directly |
| Error, unknown domain | `--domain <unknown>` | "沒有這個領域" and the list of available domains; exit 2 |
| Error, dataset missing or damaged | runs any lookup | the file concerned and the rebuild command; exit 2 |

### Maintaining the dataset

| case | what the user does | what they see |
|---|---|---|
| Success, rebuild | asks the agent to rebuild | counts of added, changed and removed entries, and the number awaiting review |
| Correction | tells the agent what is wrong with an entry | the old and new values; after the rebuild the field is marked "人工修正" |
| Review | asks what needs their decision | only the doubtful items, each with the candidates and their sources |
| Empty review | asks the same with nothing doubtful | "沒有需要你決定的項目" |
| Source removal | asks to remove a source | how many values will disappear, then a request for a yes; the previous version stays in Git |
| In progress | waits for a rebuild | the name of the step being run |
| Error, source download fails | asks to update sources | the source that failed; the current dataset is unchanged and still usable; retry is offered |
| Error, build check fails | asks to rebuild | the check that failed; the current dataset is unchanged |

Paths: search results lead to details by id; an empty result leads to another
search or to asking the agent; a missing dataset leads to the rebuild command
and then back to the same search; declining a source removal changes nothing.
