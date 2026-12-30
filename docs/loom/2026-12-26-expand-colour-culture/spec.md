# Colour names and traditional colour combinations — spec
intent: 2026-12-26-expand-colour-culture@f3994c4
pre-build-review: required — the record format and lookup output that other skills read are extended, a public contract
confirmed-behavior: 2026-12-30 @e73c2c2

Terms: a **colour name** names one colour. A **combination** is a named or
documented set of colours used together in one culture. A **reference colour** is
a sourced hex value given as an approximation of a colour name. **Region** is a
country or a wider area from a closed table. **Verified**, **unverified**,
**record**, **entry** and **lookup** mean what the specs of the earlier changes say.

## Requirements
REQ-1 — Colour names by name
  WHEN the user searches a common colour name of China, Japan, Korea or Europe by its recorded Chinese, Japanese, English or Korean name or by a sourced romanised reading, the lookup shall find its entry; the basic colours of each of those cultures, 朱紅, 靛藍 and 赭色 shall be found; a romanised reading used as an English word by an English source shall be an English name, and any other sourced reading shall be searchable and shown as a reading, not as a translation → Acceptance #1

REQ-2 — What a colour name shows
  WHEN the user opens a colour name, the lookup shall show its region, periods, historical background, cultural meaning with its time, region and occasion, its hue, lightness and vividness, its difference from a named close colour, and its reference colour marked as a reference value, each with its source; a field no source states shall be empty and no Pantone number shall be held → Acceptance #2

REQ-3 — Combinations
  WHEN the user opens a combination, the lookup shall show its region, periods, uses, origin and member colours, with sources, listing differing accounts of its colours side by side; WHEN the user opens a member colour, the lookup shall list the combinations that use it; a combination shall have no reference colour of its own → Acceptance #3

REQ-4 — Listing by time and region
  WHEN the user asks for the colour names of a region, with or without a year, the lookup shall list every colour name of that region, grouped by what the sourced periods say about that year, showing those without a usable period as unknown and never as unsuitable → Acceptance #4

REQ-5 — Existing words stay
  WHEN the expanded dataset is built, every entry id held before the change shall still open the same word, every name, synonym and tag that found it before shall still find it, and no colour already held in the same culture shall gain a second entry → Acceptance #5

## Design decision
- Two new subcategories under `light-colour`: `light-colour/colour-name` (色名) and `light-colour/colour-combination` (傳統配色). agent-decided: no existing subcategory holds either.
- Both are `terms` records; no new record file. New fields, all empty when unknown: `regions` (list of region ids, each a sourced record value), `periods` (list of sourced record values: period name or null, `from`, `to`, region, kind `in-use` or `fashion`, `years_from` `source` or `period-table`), `cultural_meaning` (sourced text per language, like the background), `reference_colour` (null or `#RRGGBB` with source; colour names only), `readings` (sourced romanised readings with their language), `colour_sets` (combinations only: one item per account, an ordered list of colour entry ids with its source). agent-decided: one record kind keeps verification, sources and search as they are.
- Hue, lightness, vividness and the difference from a close colour are the `visual_traits` text; uses and origin of a combination are its `visual_traits` and `historical_background`. agent-decided: existing fields hold them.
- "Used in" on a colour is computed from all `colour_sets`, not stored.
- The region table (China, Japan, Korea, European countries, the wide region Europe, and `international`) and the period table are closed, written to `catalogue.json`, and checked by the build. The narrowest region a source supports is stored. A question about a wide region includes its countries; a question about a country says that wide-region names also exist. `international` is used only when a source says so and is listed apart from the asked region. agent-decided.
- Listing is a new command, `colours`, with `--region`, `--year` and `--combinations`. With a year, the groups are, first match wins: 當時流行 (inside a `fashion` period with source years and known end), 當時已有 (at or after the end of an `in-use` period, or after the start of a `fashion` period), 可能已有 (inside an `in-use` or period-table range), 年代未知 (no period, or before the end of an `in-use` period with no start), 較晚才有紀錄. agent-decided: a command is testable and works without an agent; the grouping is the one reviewed in the earlier draft.
- Korean names use the existing Korean name support; long texts stay Chinese, Japanese and English.
- Culture rules from the intent Constraints apply as written: one entry per culture for traditional colours, one shared entry for pan-European names, modern names merged only when a source says they are the same, split within a region only when the colours clearly differ. user-decided.
- A name is traditional when a source shows it in use in the region before synthetic dyes spread there; when sources do not settle it, a name a source lists among one region's traditional colours is traditional. agent-decided.
- Reference colour: one value per colour; a source is usable only when its origin and licence are stated; values from JIS Z 8102 tables, NIPPON COLORS copies and unlicensed repositories are not taken. user-decided (2026-12-26). When usable sources differ, take the one from the region with the earliest sourced use of the name, and note the difference in the research notes. agent-decided.
- A word is verified under the current rules of `inputs/records/guide.md`. A region, period or reference colour needs one source that states it, checked by a separate checker, else marked 未查證. agent-decided: a second source in another language is rarely found for these.
- Coverage: before collecting, a word list per culture is made from published reference lists of colour names and combinations, existing datasets first; the acceptance test report gives the counts and names every listed word left out, with the reason. user-decided: no quantity target.
- Research searches each word together with its country or culture, in the origin language first. user-decided.
- No file is rebuilt in a way that renames or removes a field; the new fields are added to every `terms` record and the data is rebuilt in the same change. agent-decided.
- `SKILL.md`, `README.md` and `NOTICES.md` are updated for the new fields, command and counts.

## Alternatives considered
- Periods and regions only in the background text — a story year could not be compared with them.
- One entry for a traditional colour shared by several cultures — the user sees each as a product of its own culture.
- A new record kind for combinations — duplicates source, verification and search handling.
- Listing by year and region only through instructions to the agent — not testable and not usable without an agent.
- Importing colour lists from unlicensed repositories — unknown origin.

## Current state evidence
- Forward: `plugin/skills/visual-lexicon/ekotoba/cli.py` `_show`, `_record_text` — print background, traits and sources of a `terms` record; no colour fields
- Reverse: `plugin/skills/visual-lexicon/SKILL.md` — tells agents how to search and read a record
- Error: `plugin/skills/visual-lexicon/bin/ekotoba` `search 茜色` — prints 找不到相符的詞 today
- Data: `plugin/skills/visual-lexicon/data/catalogue.json` has `light-colour/tone` and no place for colour names; `plugin/skills/visual-lexicon/ekotoba/dataset.py` `_check_record` defines `terms` records
- Boundary: `docs/loom/intent/2026-12-26-expand-colour-culture.md` "Out of scope"

## UI flows

### Looking up by command, offline

| case | what the user does | what they see |
|---|---|---|
| Success, search | `ekotoba search 朱紅` | matching words, one per line, a colour name followed by its region, such as （中國）; entries of different cultures with the same name are all listed; exit 0 |
| Success, a colour | `ekotoba show <id>` | names, 讀音, 地區, 年代, 歷史背景, 文化意義, 視覺特徵, 參考色碼：#RRGGBB（參考值）, 用於配色 with the combinations, sources, 已查證 or 未查證; exit 0 |
| Success, a combination | `ekotoba show <id>` | names, 地區, 年代, 歷史背景, 文化意義, 視覺特徵, 組成顏色 by name and id, each differing account on its own line with its source; no 參考色碼 line; exit 0 |
| Success, a field without source | `ekotoba show <id>` | that line reads （無資料）; exit 0 |
| Success, list by region | `ekotoba colours --region japan` | every colour name of Japan with its mark, and the total; exit 0 |
| Success, list by year and region | `ekotoba colours --region japan --year 1780` | the names in the groups 當時流行, 當時已有, 可能已有, 年代未知 (said not to mean unsuitable), 較晚才有紀錄; exit 0 |
| Success, combinations | adds `--combinations` | the same listing for combinations; exit 0 |
| Success, JSON | adds `--json` | the same content as data; exit 0 |
| Empty | `search` a word not held, or `colours` for a region with no names | 找不到相符的詞 and what to try next; exit 1 |
| In progress | waits | nothing; the answer comes in about a second |
| Error, unknown region | `colours --region mars` | the message names the accepted regions; exit 2 |
| Error, year not a whole number or 0 | `colours --year abc` | the message says how to write a year, with a negative number for before the common era; exit 2 |
| Error, dataset missing or damaged | any command | which file is at fault, and to rebuild, reinstall or update; exit 2 |

### Asking the agent in chat

| case | what the user does | what they see |
|---|---|---|
| Success | asks "1780 年的日本可以用哪些顏色" | the same groups, with marks and periods |
| Success | asks "茜色是什麼顏色" | the fields above, with sources and the mark |
| Empty | asks for a word not held | that the dataset has no such word; anything the agent adds is marked as its own |
| In progress | waits | a short statement that the dataset is being searched |
| Error | dataset missing or damaged | which file, and to rebuild or reinstall |

### Paths
Every command stands alone: after any result or error the user is back at the prompt and nothing is stored. `search` and `colours` give the id that `show` takes. No step rewrites or deletes existing data of the user.
