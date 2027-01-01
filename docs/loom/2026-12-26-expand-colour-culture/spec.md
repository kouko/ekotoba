# Colour names and colour combinations — spec
intent: 2026-12-26-expand-colour-culture@85a0d46
pre-build-review: required — the record format and lookup output that other skills read are extended, a public contract
confirmed-behavior: 2027-01-01 @b2b1259
requirements-change: 2027-01-01 — intent confirmed at 85a0d46 adds three obligations (below, "Verification completeness"); the episode reopens on them

Terms: a **colour name** is an entry whose main or secondary subcategory is under
`colour-name/`; it names one colour. A **combination** is an entry under
`colour-combination/`: a set of colours that has a name of its own in general use
and whose member colours a source states. The name of a flag, coat of arms,
group, craft or movement with fixed colours counts as such a name, and so do
modern fixed sets: one named by its colours, the set of an era, a brand livery
long in use, and a safety set that has a general name (user-decided,
2026-12-31). A film's palette or a year's trend pairing without such a name is
not one, nor is a colour-theory relation, a mood word, a numbered code, a
short-lived social-media look or a software theme. A **reference colour** is a sourced hex
value given as an approximation of a colour name. A **record value** is the
existing sourced shape (value, origin, references, `verified_by`). **Verified**,
**unverified**, **record**, **entry** and **lookup** mean what the specs of the
earlier changes say.

## Requirements
REQ-1 — Colour names by name
  WHEN the user searches a colour name on the per-culture word list (less the words reported as left out with a reason) by its recorded Chinese, Japanese, English or Korean name or by a sourced romanised reading, the lookup shall find its entry; the basic colours of China, Japan, Korea and Europe, 朱紅, 靛藍 and 赭色 shall be found; a romanised reading used as an English word by an English source shall be an English name, and any other sourced reading shall be searchable and shown as a reading, not as a translation → Acceptance #1

REQ-2 — What a colour name shows
  WHEN the user opens a colour name, the lookup shall show the origin of its name, its region, periods, historical background, cultural meaning with its time, region and occasion, its hue, lightness and vividness, its difference from a named close colour, and its reference colour marked as a reference value, each with its source; a field no source states shall be empty and no Pantone number shall be held → Acceptance #2

REQ-3 — Combinations
  WHEN the user opens a combination, the lookup shall show the origin of its name, its region, periods, uses, history and member colours with the role of each where a source states it, with sources, listing differing accounts side by side; WHEN the user opens a member colour, the lookup shall list the combinations that use it; a combination shall have no reference colour of its own → Acceptance #3

REQ-4 — Listing by dynasty or year and region
  WHEN the user asks for the colour names or combinations of a region, with or without a dynasty name or a year, the lookup shall list every one of that region, grouped by what the sourced periods say about that time, showing those without a usable period as unknown and never as unsuitable → Acceptance #4

REQ-5 — Existing words stay
  WHEN the expanded dataset is built, every entry id held before the change shall still open the same word, every name, synonym and tag that found it before shall still find it, and no colour already held in the same culture shall gain a second entry → Acceptance #5

REQ-6 — Browsing by culture
  The dataset shall hold 色名 and 配色組合 as two categories, each with the subcategories 華語, 日本, 韓國, 歐洲 and 跨文化, and WHEN the user browses a subcategory the lookup shall list its entries → Acceptance #6

## Design decision

### Categories
- Two categories in `visual-basics`, `colour-name` (色名, Colour names) and `colour-combination` (配色組合, Colour combinations), each with subcategories `/chinese`, `/japanese`, `/korean`, `/european`, `/cross-cultural`. Era is never a category. user-decided. Browsing uses the existing `pool --subcategory` and `search --subcategory`; no new browsing command. agent-decided.
- `cross-cultural` holds modern names and combinations merged across cultures. One shared by European countries only goes to `european`. agent-decided.
- Whole-picture themes such as 紅色主題 or 藍色主題 are a different sense from the colour; the colour gets its own entry. A held word that is itself a colour or a combination (such as sepia, `ek-002254`) keeps its id and home category and gains the culture subcategory as secondary category, plus the new fields. It matches a new word only when both belong to the same culture. agent-decided.

### Entries per culture
- The default is one entry per culture for the same look, material or written name. A modern name is merged across cultures only when a cited source states that it is the same colour name; pan-European names are one entry listing the countries; one name that stands for two colours within one region is split into two entries only when the colours clearly differ; different names of the same colour are separate entries, also within one region, each researched on its own, and an English name that an entry already holds stays with that entry (decided 2026-12-31). No date or dye technology decides this. user-decided.
- The narrowest region a source supports is stored. A region is given only when a source places the name in the colour tradition of that region. `international` is used only when a source says so. agent-decided.
- An entry holds a name in another language only when a source uses it for this region's colour; several entries may share a name. Texts, periods and hex value of one culture are never copied to another. agent-decided.

### Fields
New fields on every `terms` record, empty or null when unknown; `schema_version` stays 3 because nothing is renamed or removed, and the data is rebuilt in the same change. agent-decided.

| Field | Shape |
|---|---|
| `regions` | list of record values; value is a region id |
| `periods` | list of record values; value is `{name, from, to, region, kind, years_from}` |
| `cultural_meaning` | `{zh, ja, en}`, each a record value or null, all three or none |
| `name_origin` | `{zh, ja, en}`, each a record value or null, all three or none |
| `reference_colour` | record value `#RRGGBB`, or null; colour names only |
| `readings` | list of record values, value the romanised text, plus `language` |
| `colour_sets` | combinations only: list of record values, one per account; value is an ordered list of `{colour, wording, role}` |

- In a member, `colour` is an entry id or null, `wording` is what the source calls it, `role` (such as outer or lining) is text or null. A member without an entry is shown with the source's wording. "Used in" on a colour is computed from members with ids, not stored. agent-decided.
- `periods.name` is the dynasty or era name, or null when the source gives only years. `from` and `to` are whole years, negative before the common era, never 0, `from` not after `to`. `kind` is `in-use` (the time in which the name, dye, pigment or combination **came into use**, not how long it was used) or `fashion` (the time it was in vogue). `in-use` requires `to`; `from` is null when a source only proves use by a year. A single known year is stored as both. `fashion` requires `from`; a null `to` means the end is unknown. `years_from` is `source` or `period-table`; the latter years only bound the true ones (centuries count as period-table). A vague statement such as "since ancient times" gives no value.
- Hue, lightness and vividness, and the difference from a close colour are the `visual_traits` text, in that order. Uses and origin of a combination are its `visual_traits` and `historical_background`. agent-decided.
- The region table (China, Japan, Korea, European countries, the wide region Europe, `international`) and the period table (each row: id, Chinese name, region, years, source) are closed, written to `catalogue.json`, and checked by the build. agent-decided.

### Listing command
`colours --region R [--year Y | --period P] [--combinations]`; `--region` is required, `--year` and `--period` exclude each other, `--period` accepts a period id or its Chinese name, resolved among the period rows of the asked region, the wide region around it and, for a wide region, its countries; the asked region's own row wins, and if several rows still match the command lists their ids and exits 2. Tests cover France with a Europe-wide era and Europe with a country's era. agent-decided: testable and usable without an agent.

- Periods used for a region question: those whose region is the asked region, a wide region around it, or (when a wide region is asked) a country inside it. `international` periods never decide a country's group. A wide-region or `international` entry is not listed for another region's question, and the answer says such names exist; `--region international` lists the latter.
- A time is an interval [a, b]: a year Y is [Y, Y]; a dynasty is its years in the period table. First match wins:

| Group | Condition on any usable period |
|---|---|
| 當時流行 | `fashion`, `years_from` source, `to` known, overlaps [a, b] |
| 當時已有 | b is at or after a certain bound: `to` of `in-use`; `from` of a source-year `fashion`; `to` of a period-table `fashion` |
| 可能已有 | [a, b] overlaps an `in-use` range with known `from`, or a period-table `fashion` range (null `to` counts as open) |
| 較晚才有紀錄 | there is at least one usable period, every one has a known `from`, and b is before all of them |
| 年代未知 | everything else |

- Examples the tests shall cover, for one `in-use` period 1600–1650: year 1500 → 較晚才有紀錄; 1600 → 可能已有; 1650 and 1900 → 當時已有. `in-use` to 927 with no `from`: 900 → 年代未知; 927 → 當時已有. Source-year `fashion` 1700–1750: 1699 → 較晚才有紀錄; 1700 → 當時流行; 1751 → 當時已有. Period-table `fashion` 1700–1800: 1750 → 可能已有; 1800 → 當時已有. A shared entry with a French `fashion` period only: a question about Italy → 年代未知.

### Sources and verification
- `name_origin` says where the name itself comes from; differing accounts are stated side by side, and a folk account without evidence is said to be one. It may carry a supporting quote or paraphrase. user-decided.
- `visual_traits`, `historical_background`, `name_origin` and `cultural_meaning` follow the current two-source, two-language rule of `inputs/records/guide.md`, with one exception for colour names (not combinations, not other words): research always searches the origin language and a second language; when two sources in two languages are not found, a text that one reliable source supports, confirmed by a separate checker, is verified. A reliable source is a dictionary, an encyclopedia (Wikipedia only in the colour name's origin language), an academic or museum institution, or a named specialist publisher; a page of unknown author, a page that may be AI-written, a shop or a repost is not. user-decided. A region, period, reading, reference colour or combination account needs one source that states it, checked by a separate checker, else 未查證. agent-decided: a second source is rarely found for these.
- A colour name or combination is marked 已查證 only when traits and background are both verified, else 未查證; each text keeps its own mark, and an empty field never fails the build. `_verifier` in `cli.py`, which reads only the traits, changes for these two categories. A test shall cover verified traits with an empty background: the build passes and the word shows 未查證. agent-decided.
- `cultural_meaning`, `regions` and `periods` may carry a supporting quote or paraphrase; hex values need none.
- `inputs/records/guide.md` gains a row format and check rule for every new field.

- Reference colour: a source is usable only when its origin and licence are stated; values from JIS Z 8102 tables, NIPPON COLORS copies and unlicensed repositories are not taken. user-decided. The source must give the value for this entry's own culture and colour, else the field is null. Only among regions of one shared entry, differing values are settled by the region with the earliest sourced use, and the difference is noted. agent-decided. A checker compares hex and description; on contradiction an unverified word loses the hex.
- Coverage: before collecting, a word list per culture is made from published reference lists, existing datasets first; the acceptance test report gives the counts and every listed word left out, with the reason. No quantity target. user-decided.
- Research searches each word together with its country or culture, origin language first. user-decided.
- `SKILL.md`, `README.md`, `NOTICES.md` and the guide are updated.

### Verification completeness (requirements change, 2027-01-01)
The round-3 review found the first batch fell short of three obligations the intent
now states, and the change re-opens to meet them:
- Check rows align with research rows one by one wherever a key is partly
  verified: when any row of one key's research data carries a check, every row
  of that key needs its own check (for multi-row fields such as `periods`,
  `regions` or `colour_sets`, one per row), and `checks.jsonl` holds no row
  whose hash matches no research row. A batch that is wholly unverified and
  honestly marked 未查證 stays as it is. The first batch had 9 checked
  `periods`/`regions` rows of its 10 partly-verified keys missing their paired
  rows (the tenth, ek-017536 `britain`, is checked and honestly UNSUPPORTED) and
  4 orphan checks; Build fixed both in 361fed6. Colour fields left wholly
  unverified (235 rows over 191 entries of ek-016990..ek-018014) are the
  pre-existing batch-unverified state the intent preserves, not a gap of this
  obligation.
- The colour-field maintenance behaviour — structured lists `periods` and
  `colour_sets` refuse `--add`/`--set`/`--remove` and accept `--empty`, `readings` filters by
  `--language`, structured values render as JSON — is covered by automated tests in
  `tests/test_maintain.py`.
- The guide's Names rule states the boundary the tests enforce: two entries of one
  culture never share a main name within the same kind of place (two colour names,
  or two combinations); a colour name and a combination may share one;
  `test_no_colour_stands_twice_in_one_culture` checks it.
Evidence that tested the earlier state still holds for what it tested; the
misaligned checks and orphans are new obligations, not regressions the earlier
evidence missed. The enforcing test `test_no_colour_stands_twice_in_one_culture`
pools the original (converted) forms of names as well, because search and
placement find an entry through them (names_in, cli._searched_texts).

## Alternatives considered
- Era as a subcategory level — one colour would sit under several dynasties, and undated names under none.
- Periods and regions only in the background text — a story year could not be compared with them.
- One entry for a traditional colour shared by several cultures — the user sees each as a product of its own culture.
- A new record kind for combinations — duplicates source, verification and search handling.
- Listing by time only through instructions to the agent — not testable and not usable without an agent.

## Current state evidence
- Forward: `plugin/skills/visual-lexicon/ekotoba/cli.py` `_show`, `_record_text` — print background, traits and sources of a `terms` record; no colour fields
- Reverse: `plugin/skills/visual-lexicon/SKILL.md` — tells agents how to search and read a record
- Error: `plugin/skills/visual-lexicon/bin/ekotoba` `search 茜色` — prints 找不到相符的詞 today
- Data: `plugin/skills/visual-lexicon/data/catalogue.json` has `light-colour/tone` and no place for colour names; `plugin/skills/visual-lexicon/ekotoba/dataset.py` `_check_record`, `_check_record_value` (text or list of texts only) and `QUOTED_FIELDS` must accept the new fields
- Boundary: `docs/loom/intent/2026-12-26-expand-colour-culture.md` "Out of scope"

## UI flows

### Looking up by command, offline

| case | what the user does | what they see |
|---|---|---|
| Success, search | `ekotoba search 朱紅` | matching words, one per line; a colour name or combination is followed by its region, such as （中國）, several as （法國、英國）, unverified as （日本，未查證）, none as nothing; same-named entries of different cultures are all listed; exit 0 |
| Success, browse | `ekotoba pool --subcategory colour-name/japanese` | the entries of 色名 › 日本; exit 0 |
| Success, a colour | `ekotoba show <id>` | names, 命名由來, 讀音, 地區, 年代, 歷史背景, 文化意義, 視覺特徵, 參考色碼：#RRGGBB（參考值）, 用於配色, sources, 已查證 or 未查證; exit 0 |
| Success, a combination | `ekotoba show <id>` | names, 命名由來, 地區, 年代, 歷史背景, 文化意義, 視覺特徵, 組成顏色 by name, id and role, each differing account on its own line with its source; no 參考色碼 line; exit 0 |
| Success, a field without source | `ekotoba show <id>` | that line reads （無資料）; these colour lines never appear for other kinds of word; exit 0 |
| Success, list by region | `ekotoba colours --region japan` | every colour name of Japan with its mark, and the total; exit 0 |
| Success, list by time | adds `--year 1780` or `--period 唐` | the names in the groups 當時流行, 當時已有, 可能已有, 年代未知 (said not to mean unsuitable), 較晚才有紀錄; exit 0 |
| Success, combinations | adds `--combinations` | the same listing for combinations; exit 0 |
| Success, JSON | adds `--json` | the same content as data; exit 0 |
| Empty | `search` a word not held, or `colours` for a region with no names | 找不到相符的詞 and what to try next; exit 1 |
| In progress | waits | nothing; the answer comes in about a second |
| Error, region missing or unknown | `colours`, `colours --region mars` | the message names the accepted regions; exit 2 |
| Error, unknown dynasty | `colours --region japan --period 唐` | the message names that region's dynasties and eras; exit 2 |
| Error, ambiguous dynasty | a name matching several periods | the message lists their ids to use with `--period`; exit 2 |
| Error, bad year, or year with period | `colours --region japan --year abc` | how to write a year (negative before the common era), and to give only one of year or period; exit 2 |
| Error, dataset missing or damaged | any command | which file is at fault, and to rebuild, reinstall or update; exit 2 |

### Asking the agent in chat

| case | what the user does | what they see |
|---|---|---|
| Success | asks "唐代的中國可以用哪些顏色" or "1780 年的日本" | the same groups, with marks and periods |
| Success | asks "茜色是什麼顏色" | the fields above, with sources and the mark |
| Empty | asks for a word not held | that the dataset has no such word; anything the agent adds is marked as its own |
| In progress | waits | a short statement that the dataset is being searched |
| Error | dataset missing or damaged | which file, and to rebuild or reinstall |

### Paths
Every command stands alone: after any result or error the user is back at the prompt and nothing is stored. `search`, `pool` and `colours` give the id that `show` takes. No step rewrites or deletes existing data of the user.
