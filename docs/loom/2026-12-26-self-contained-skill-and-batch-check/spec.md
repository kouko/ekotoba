# Self-contained lookup skill and batch tag check — spec
intent: 2026-12-26-self-contained-skill-and-batch-check@fcc0bf9
confirmed-behavior: 2026-12-26 @49ac12e
pre-build-review: not-required — private repository, no other consumer of the command output exists yet, dataset files move unchanged and git can restore them

## Requirements
REQ-1 — Works from its own folder
  WHEN only the `visual-lexicon` skill folder is copied to another location without network access, the skill shall carry out `search`, `show`, `styles`, `design`, `check` and `sources` from that copy → Acceptance #1
REQ-2 — Same words, same answers
  The skill shall hold every dataset file with the same bytes as before the move, under a one-level file name, except `catalogue.json` and `manifest.json`, which list the new names, and `search`, `show`, `styles`, `design` and `sources` shall print the same output for the same query as before the move → Acceptance #2
REQ-3 — Several tags at once
  WHEN the user gives `check` one or more tags, the command shall print one result for each given tag, in the order given, repeated tags included → Acceptance #3
REQ-4 — Three results
  The `check` command shall give each tag exactly one of the results 確認, 候選 or 找不到 → Acceptance #4
REQ-5 — Confirmed
  WHEN a given tag equals an anime tag or tag alias of the dataset, ignoring case and treating spaces, underscores and hyphens as `check` does today, the command shall report 確認 with the tag as stored in the dataset; 確認 says that the tag is in the dataset, not that every field of its entry is confirmed → Acceptance #5
REQ-6 — Candidate
  IF a given tag is not in the dataset and similar words are, THEN the command shall report 候選, list at most 5 of these words, nearest first, each with its anime tag or a statement that it has none, and state that they are unconfirmed and only similar in form or name → Acceptance #6
REQ-7 — Not found
  IF a given tag is not in the dataset and no similar word is, THEN the command shall report 找不到 and state that the tag is absent from this dataset and may still exist elsewhere → Acceptance #7
REQ-8 — One tag still works
  WHEN the user gives `check` a single tag, the command shall answer in the same form as for several tags, with exit code 0 when it is 確認 and 1 otherwise → Acceptance #8
REQ-9 — Reading without running
  WHERE the AI environment cannot run programs, the skill instructions shall give the steps to find a word and to check tags with the same three results by reading the files inside the skill folder → Acceptance #9
REQ-10 — Documented steps work in the new place
  WHEN the user follows the documented lookup and rebuild steps, the lookup shall run from the skill folder and the rebuild shall write the dataset there → Acceptance #10

## Design decision
- Everything a lookup needs lives in `plugin/skills/visual-lexicon/`: `SKILL.md`, `references/`, `data/`, `ekotoba/`, `bin/ekotoba`, `NOTICES.md` — user-decided for name, data, code and command. `NOTICES.md` moves too, so that a copied folder keeps the attributions of its data (agent-decided).
- `data/` has one level: `data/<folder>/<file>` becomes `data/<folder>-<file>`, for example `data/visual-basics-face.jsonl` — user-decided 2026-12-26, because the user's folder rule for skills reports an error at every edit when a subfolder holds a folder. Tests and the build leave no `__pycache__` in the skill folder for the same reason (agent-decided).
- No copy, link or forwarding command stays at the old paths; the intent asks for one dataset, and nothing else uses the old paths (agent-decided). The colour-culture branch has no dataset change to carry over.
- `SKILL.md` calls the command by the skill's own folder, not `CLAUDE_PLUGIN_ROOT`, so a copied folder works (agent-decided).
- `check` is extended; there is no new command (agent-decided, one way to check a tag).
- `check --json` prints `schema_version` 4 and `results`, one object per tag: `query`, `status` (`confirmed`, `candidate`, `not_found`), `canonical_tag`, `entry_id`, `reason`, `note` and `candidates` (`id`, `names`, `anime_tag`). Other commands keep version 3, so their output stays identical (REQ-2) (agent-decided).
- Exit codes: 0 when all are confirmed, 1 when any is not, 2 for wrong use or a damaged dataset (agent-decided, matches today's single check).
- Similar words, in order: an entry whose name or synonym in any of the three languages equals the query; spellings close by the standard library's `difflib` at 0.85; entries whose names contain all words of a query of two or more words. Each entry is listed once. A trial on 82,428 stored spellings took about 0.04 s per tag. At 0.80 it paired `masterpiece` with `mantelpiece`, so 0.85 is the starting value and is checked against real tags in Build (agent-decided).
- A name in the dataset whose entry has no anime tag is a candidate, not confirmed: the query is not a tag there. This keeps PRINCIPLES non-negotiable 1.
- The excluded and held lists are empty today. Their handling stays: such a tag is 找不到 with its reason and no candidates (agent-decided).
- The local wiki file stays in the repository's `.local/`; a copied folder works without it, as an installed plugin does today.

## Alternatives considered
- A second command such as `check-many` — two ways to check one tag, and callers must choose.
- Keep the data at plugin level and only point to it — a copied skill folder would not work.
- Links or a forwarding command at the old paths — extra files to maintain for users that do not exist.
- Meaning-based candidates — needs a model, and would break offline use without dependencies.
- Splitting input on commas — not asked for; the caller can pass separate tags.

## Current state evidence
- Forward: `plugin/ekotoba/cli.py` `_parse` and `_check` — `check` takes one `query` and prints one answer; `plugin/bin/ekotoba` starts it
- Reverse: `plugin/skills/visual-vocabulary/SKILL.md` "Commands" and "When you cannot run the command"; `README.md`, `inputs/records/guide.md`, `pipeline/maintain.py` `OUT`, `pyproject.toml` `pythonpath`, and `tests/` name the current paths
- Error: `plugin/ekotoba/cli.py` `_Parser.error` — two tags print the usage with exit code 2; `_check` gives no similar words; `_load` picks the recovery advice from the folder layout
- Data: `plugin/data/` — 11,185 entries with `anime_tag`, `tag_aliases`, `names` and `synonyms`; `excluded.jsonl` and `held.jsonl` are empty
- Boundary: no word, record or source changes; `inputs/` and the build rules stay, only the place the build writes to changes; related-word recommendation is out of scope

## UI flows
The command is used from the skill folder. `check` answers at once, so it shows no progress.

| Case | What the user does | What they see |
|---|---|---|
| Success, all confirmed | `ekotoba check dappled_sunlight "cat ears"` | One line per tag: `確認`, the given tag, and the tag as stored; exit 0 |
| Alias | `ekotoba check <an alias>` | `確認` with the stored tag that the alias stands for; exit 0 |
| Mixed | `ekotoba check dappled_sunlight neon_light xqzzy` | Three results in this order: `確認`; `候選` with `neon_lights` below it, marked 未獲確認，只是寫法或名稱相近; `找不到`, with 這只代表資料集中沒有，不代表標籤不存在; exit 1 |
| Name without a tag | `ekotoba check <a name whose entry has no anime tag>` | `候選`, with that word and 沒有對應的動漫標籤; exit 1 |
| Empty | `ekotoba check` | The usage text, which shows that several tags can be given; exit 2; the user adds a tag |
| Tag with spaces, no quotes | `ekotoba check cat ears` | Two results, for `cat` and for `ears`; the usage text says to use quotes or underscores |
| Damaged or missing data | any command | The name of the file and the step that repairs it, as today; exit 2 |

- User asks the AI whether one or several tags exist → the AI gives each tag its result, and never presents a candidate as confirmed
- User asks for a word, style, design word or creator → the answer is the same as before
- User calls the skill by name → it is `visual-lexicon`; `visual-vocabulary` is no longer offered
- User types the old command path `plugin/bin/ekotoba` → the shell reports that the file does not exist; the README gives the new path
- User asks in an environment that cannot run programs → the AI reads the files in the skill folder, gives the same three results, and says that it read the files directly and the result may be incomplete
- User rebuilds the dataset with the documented command → the files in the skill folder are rewritten from `inputs/`, with the same content while `inputs/` is unchanged
