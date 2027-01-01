# Camera, photography and colour vocabulary — spec
intent: 2026-12-26-expand-camera-colour@f4f2915
pre-build-review: required — the record fields and JSON output that image-prompt and later skills read are extended, a public contract

Terms: a **camera word** names a lens, focus, exposure, filter, optical fault, film,
process, camera type or shooting technique whose effect is visible in one still
picture. A **colour name** names one colour. A **scheme word** names a relation
between colours or a colour treatment of the whole picture. A **reference colour** is
a sourced hex value given as an approximation of a colour name. A **priority word** is
a common word marked for checking in `research/word-list.jsonl`. **Verified**,
**unverified**, **record**, **entry** and **lookup** mean what the specs of the
earlier changes say.

## Requirements
REQ-1 — Camera words
  WHEN the user searches a checked priority camera word by its recorded Chinese, Japanese or English name, the lookup shall find its entry; each of the eight groups (lenses and optics, focus and depth of field, exposure and shutter, filters, optical faults, film and processing, camera types, special techniques) shall hold at least five words, and 長焦 and 長曝光 shall each find the word they name → Acceptance #1

REQ-2 — Colour names
  WHEN the user searches a checked priority colour name by its recorded Chinese, Japanese or English name, the lookup shall find its entry; Western colours and pigments, Japanese traditional colours and Chinese traditional colours shall each hold at least twenty words, and 朱紅, 靛藍 and 赭色 shall each find the colour they name → Acceptance #2

REQ-3 — Scheme words
  WHEN the user searches a checked priority scheme word by its recorded Chinese, Japanese or English name, the lookup shall find its entry; 分裂補色, 三角配色 and 青橙色調 shall each find the word they name → Acceptance #3

REQ-4 — About 450 new words
  The dataset shall gain at least 400 words from the word list; a missing Chinese or Japanese name shall be shown as （無資料） and the word shall still be found by its English name → Acceptance #4

REQ-5 — Priority words verified, the rest marked
  The dataset shall hold at least 135 priority words whose visible traits are verified, counting words held before the change that are verified in it, and WHEN the user opens one, the lookup shall show the historical background where one is sourced, then the traits, then the sources with their supporting passages; every other new word shall be marked 未查證 → Acceptance #5

REQ-6 — What a colour name shows
  WHEN the user opens a verified colour name, the lookup shall show in words its hue, its lightness and vividness, how it differs from a named close colour, and its historical background: the period and place of the name, the dye, pigment or other material that gave the colour, and the occasions, objects or people it was used for, each as far as sources state it, with at least the origin of the name or the material, and at least one use; WHEN the user opens any colour name, the lookup shall show each country or region whose colour tradition the name belongs to, with its source, or （無資料） when no source states one, each period recorded for it, with its name if it has one, its first and last year as far as known, its region, whether the name, dye or pigment came into use then or the colour was in fashion, whether the years come from the source or from the period table, and its source, or （無資料） when no source states one, and its reference colour as a hex value marked as a reference value with its source, or （無資料） when no usable source gives one, the hex value agreeing with the description; an unverified colour name may lack any of the texts, and no Pantone number is held → Acceptance #6

REQ-7 — Existing words stay
  WHEN the expanded dataset is built, every entry id held before the change shall still open the same word, every name, synonym and tag that found it before shall still find it, and no word of the word list that the dataset already holds shall gain a second entry → Acceptance #7

## Design decision
- One new subcategory, `light-colour/colour-name` (色名). New scheme words go to `light-colour/tone`; new camera, film and process words to `composition/lens`, whose label already reads 鏡頭、對焦與攝影效果; optical faults made by light, such as ghosting, to `light-colour/effects`. No new word goes under `style`, where the pipeline demands families and conditions. A word the dataset already holds under `style`, such as long exposure, stays there with a `styles` record and is verified under the rules for styles. agent-decided: the existing places fit, and only colour names have none.
- The groups of REQ-1 and REQ-2 are a field of the word list, used for counting. They are not stored in the dataset. agent-decided: no Acceptance line lists words by group.
- Every new word and every colour name has a record of kind `terms`, also when no text is held, so that it is marked 未查證 and its region, periods and reference colour are kept.
- A **colour name** is, for the build and for `show`, an entry whose main or secondary subcategory is `light-colour/colour-name`. Hue, lightness and vividness, and the difference from a close colour are its `visual_traits` text, in that order; period, material and occasions of use are its `historical_background` text, which states the period and region of each custom and gives a cause only when a source does. A colour name without a historical material, such as a modern one, says where the name comes from. agent-decided: existing fields hold these, so no new text fields.
- `reference_colour` is a new field of `terms` records: null, or one record value whose `value` is `#RRGGBB` in capitals, with source and references. `show` prints it as 參考色碼 with （參考值） for colour names only. JSON gives it in `record` for every `terms` record, null when absent. user-decided to have it (2026-12-26); agent-decided form. Writing the value into the trait text was rejected, since the source and licence could not then be stated per value.
- `regions` is a second new field of `terms` records: a list of record values, empty when none is known. The stored `value` is an id from a closed table checked by the build, as roles are; `show` and JSON add its Chinese `label`. `show` prints it as 國家或地區 for colour names only; JSON gives it for every `terms` record. user-decided to have it (2026-12-26); agent-decided form. A region is given only when a source places the name in the colour tradition of that region, not because the name is used there today and not because the material was mined there. A period such as 江戶 belongs in `periods`.
- `periods` is a third new field of `terms` records: a list of record values, empty when none is known. Each `value` holds `name` (the Chinese name of the period, or null when the source gives only years), `from` and `to` (whole years, negative before the common era), `region` (an id of the region table), `kind` (`in-use` 開始使用 or `fashion` 流行), `basis` (`name` 色名, `dye` 染料 or `pigment` 顏料; null for `fashion`) and `years_from` (`source` or `period-table`). `show` prints it as 年代 for colour names only; JSON gives it for every `terms` record. user-decided to have it (2026-12-26), because words will later be picked for a story set in a given time and place; agent-decided form.
- `in-use` bounds the time in which the name, dye or pigment came into use, not the end of its use. `to` is required; `from` is null when a source only proves use by a certain year, such as a text of 927 that lists the name. A single known year is stored as both. `fashion` bounds the time in which the colour was in vogue: `from` is required, and a null `to` means that the end is unknown, not that the fashion goes on.
- Years come from the source. When it gives only a period name, the years come from a closed table of periods, each row with its region and source, and `years_from` says so. A part of a period, such as late Edo, is a row of its own when a source gives its years; otherwise the whole period is stored and the background text keeps the finer wording. A century becomes its first and last year and counts as `period-table`. A vague statement such as "since ancient times" gives no value and stays in the background text. The build checks that `from` is not after `to`, that no year is 0, and that `region` is in the region table. It need not be among the `regions` of the entry, since a dye or pigment may be used where the name is not at home. When sources disagree, each value is stored with its own source.
- `SKILL.md` gives the agent the rule for a question about a year and a region, with a short snippet that sorts the names from the data files; a test runs that same snippet on examples, and the prose serves an agent that cannot run scripts. The rule takes the colour names of the asked region, chosen by the region table rule below, and sorts each into the first class that applies, by its `name` and `fashion` values for that region, for a wide region around it or, when the asked region is itself wide, for a country in it. A **rough** value is one whose `years_from` is `period-table`, centuries included: its years only bound the true ones.
  1. 當時流行: the year lies inside a `fashion` value that is not rough and has a known end.
  2. 當時已有: the year is at or after `to` of an `in-use` value, at or after `from` of a `fashion` value that is not rough, or at or after `to` of a rough one; it may have gone out of use since.
  3. 可能已有: the year lies inside an `in-use` value with a known `from`, or inside a rough `fashion` value, where a null `to` counts as open; the test examples include that case.
  4. 年代未知: there is no such value, or the year is before `to` of an `in-use` value without `from`. Unknown never means unsuitable.
  5. 較晚才有紀錄: the year is before all such values. This speaks against the name at that time, not against the look, which may occur in nature.
  Dye and pigment values are told beside the class and never decide it, since a pigment can be older than the name. Every colour name of the region falls into one class, so none disappears from the answer. When sources disagree so that their values lead to different classes, the answer says so.
- `periods` is filled for priority colour names as far as sources allow, and for others when a source at hand states it. The acceptance test report gives the number of colour names with a period and lists the verified ones without. Listing colour names by year and region is part of this change; choosing among them for a story, and periods for clothing, buildings, furniture and objects, are later changes.
- The region table and the period table are written to `catalogue.json`, with ids, labels, wide regions and years, so that an agent that reads only the files can use them; a test keeps them in step with the build. The region table holds countries and a few wide regions such as Europe, each country with the wide region it lies in. The narrowest region a source supports is stored. A question about a wide region includes its countries; a question about a country does not include names recorded only for the wide region, and the answer says that such names exist.
- A traditional colour name has one entry per country or region, also when the look, the material or the written name is the same elsewhere, because each is a product of its own culture. A modern name that spread between countries with synthetic dyes, industrial paint or standards is one entry. user-decided (2026-12-26). Examples: Chinese 朱紅, Japanese 朱色 and Western vermilion are three entries; mauve is one.
- A name is traditional when a source shows it in use in the region before synthetic dyes spread there, also when it is still used today or was once borrowed from another region. It is modern when a source places its making after that. When sources do not settle it, a name that a source places in one region's traditional colours counts as traditional, any other as modern. No single year is the limit, since the spread differs by region. agent-decided.
- A traditional entry has one country in `regions`, or one wide region when sources name nothing narrower. A modern entry holds the regions its sources name, or `international` 國際通用, a row of the region table that is a wide region around all others. agent-decided.
- The entry of one region holds a name in another language only when a source uses that name for this region's colour; one name may so belong to several entries, and a search for it finds them all. The traits of an entry name its counterparts elsewhere, with region, as close colours, and say what differs or that sources describe the same look. Texts, periods and hex value of one region are never copied to another. Entries for different regions are not duplicates under REQ-7, and each counts toward REQ-4, since each is researched by itself. agent-decided.
- The agent answers "which colours are Japanese" by reading `regions` in the data files, as `SKILL.md` explains. How `search` finds and orders words stays unchanged; its result line for a colour name ends with the regions in brackets, and each JSON result gains `regions`, a list of `value` and `label`, empty for other words. agent-decided: entries of several regions may share a name and must be told apart in the list.
- One value per colour. When usable sources differ, take the one from the region with the earliest sourced use of the name, else Wikidata; the difference is recorded in the research notes. A Wikidata value is taken only when its statement cites a reference that is itself usable. agent-decided.
- A source of hex values is usable when its origin and licence are stated: its id in `inputs/sources.json` has a licence, and it is not the generic web page source. Values from JIS Z 8102 tables, NIPPON COLORS copies, and repositories without a licence or stated origin are not taken, also not through another source. user-decided (2026-12-26).
- Checking the three new fields: for a reference colour one usable source suffices, for a region or a period one source that knows the field, since a second in another language is rarely found. The value is marked 已查證 when a separate checker finds it on the cited page, otherwise 未查證; source and references are kept and shown in both cases. A region or a period may carry a supporting quote or paraphrase, a hex value needs none. agent-decided.
- For every colour name that has both a description and a hex value, a separate checker compares the two. On a contradiction a verified word goes back to research and an unverified one loses its hex value. When there is no description, the research notes record that agreement could not be checked. The build checks the format of every value.
- A colour name is verified only when its traits and its background are both verified, because REQ-6 owes both. The build fails when a colour name has verified traits without a verified background in all three languages, so the mark in `search` and `show` never says more than is true, and only such colour names count toward REQ-5. Other priority words of kind `terms` may lack a background; the acceptance test report lists them.
- The acceptance test report lists every priority word without a Chinese or Japanese name, with the reason.
- `schema_version` stays 3: three fields are added and nothing is renamed or removed. The loader requires them, so the data is rebuilt in the same change. agent-decided.
- Apart from the regions shown by `search`, the commands `search`, `styles` and `design` do not change. No listing command for colours or camera words. agent-decided: not asked for.
- Before a word is added, it is matched against existing names, synonyms and tags in all languages; a match gains sourced names or a record and keeps its id. Known ones: `ek-006600` long exposure, `ek-006645` tilt-shift, `ek-000774` lens flare, `ek-006593` instant film. An object (a camera, `ek-001186`), a cloth or a pigment as material is a different sense from the look or the colour and does not count as the same word. Neither does a whole-picture theme such as `ek-000997` blue theme: the colour blue gets its own entry. A word held already that is itself a colour, such as `ek-002254` sepia, keeps its place and gains `light-colour/colour-name` as secondary category.
- Camera types are described by the pictures they give, not by their mechanism. Shot-to-shot terms are out. A film stock or brand name is allowed as an unverified or verified word like any other.
- Sources first, then own research. user-decided. Names: NAER 視覺藝術名詞, 設計學 and 新聞傳播學名詞, Getty AAT, Wikidata. English definitions: MovieLabs v1.1 (CC BY 4.0). Canon, Nikon and Wikipedia lists are for checking word by word only. The licence page of each source not yet in `inputs/sources.json`, such as MovieLabs, is opened and recorded before import.
- Research and checking follow the earlier changes: two independent sources in two languages, origin language first, all Wikipedia editions count as one source, a separate checker, quotes found word for word, paraphrases for pages that forbid reprinting, no text from sites that ban AI use, retold foreign material traced to the original. user-decided.
- A word with no source for its name is left out. Text of unverified words comes only from a source under a usable licence; AI knowledge is never imported. pinned by `PRINCIPLES.md`.
- The floors are 400 new and 135 verified for the user's "about 450" and "about 150". There are no ceilings. agent-decided.
- `SKILL.md` explains `regions`, `periods` and `reference_colour`: names and description come first in a prompt, and the hex value is an addition for models that accept one. README counts are updated.

## Alternatives considered
- A new main category for photography — would split lens and focus words that already have a place.
- Separate fields for hue, lightness and vividness — four fields for what one short text says, and no Acceptance line searches by them.
- One entry for a traditional colour shared by several regions, split only when the look differs — the user sees each as a product of its own culture.
- Periods only in the background text — a story year could not be compared with them, and a search for one period name misses other wordings.
- Several reference colours per name — more to read, without saying which to use.
- Pantone numbers — no evidence that they help, terms unread; the user agreed to leave them out.
- Importing colour lists from Wikipedia or unlicensed repositories in bulk — share-alike terms or unknown origin.

## Current state evidence
- Forward: `plugin/ekotoba/cli.py` `_show` and `_record_text` — print names, background, traits and sources of a `terms` record; no colour value
- Reverse: `plugin/skills/visual-vocabulary/SKILL.md` — tells agents how to search and read a record
- Error: `plugin/ekotoba/cli.py` `_search` — 長焦 and 三角配色 have no entry; the search prints 找不到相符的詞 and exits 1
- Data: `plugin/data/catalogue.json` has `composition/lens` (8 words) and `light-colour/tone` (28), and no place for colour names; `plugin/ekotoba/dataset.py` `_check_record` and `pipeline/records.py` `_term` define `terms` records
- Boundary: `docs/loom/intent/2026-12-26-expand-camera-colour.md` "Out of scope" — stops before faces and make-up, storyboards, Pantone, the Taiwan wording table, prompt output and image tests

## UI flows

### Asking the agent in chat

| case | what the user does | what they see |
|---|---|---|
| Success, a camera word | asks "長焦拍出來是什麼樣子" | what it looks like in the picture, background if known, 已查證 or 未查證, sources |
| Success, a colour | asks "利休鼠是什麼顏色" | hue, lightness and vividness, difference from a close colour, period, material and occasions of use, the reference hex value with its source, the mark |
| Success, by description | asks "帶一點綠的灰色有哪些名稱" | matching colour names, each with one line of description and the mark |
| Success, by region | asks "有哪些日本的色名" | colour names whose recorded region is Japan, verified ones first, each with one line of description and the mark, and how many there are in all |
| Success, by time and place | asks "1780 年的日本可以用哪些色名" | colour names of Japan in three groups, 當時流行, 當時已有 and 可能已有, each name with its period and mark; then how many are 年代未知, said not to be unsuitable, and how many are 較晚才有紀錄; both can be listed on request |
| Success, unverified word | asks about one | names and any source description, marked 未查證; an explanation by the agent is marked as its own |
| Success, no reference colour | asks about such a colour | the texts, and that no usable hex value was found; the agent does not supply one as if it were from the dataset |
| Empty | asks for something not held | "資料集中找不到相符的詞" and the words tried; nothing is made up |
| In progress | waits | a short statement that the dataset is being searched |
| Error, dataset missing or damaged | asks anything | which file, and to rebuild, reinstall or update |

### Looking up directly by command, also offline

| case | what the user does | what they see |
|---|---|---|
| Success, search | `ekotoba search 朱紅` | the matching words, one per line, with id, names and mark, and for colour names the country or region, such as （中國）; entries of different regions that share the name are all listed; exit 0 |
| Success, a colour | `ekotoba show <id>` | as for other words today: names, 歷史背景 (period, material, occasions of use), 視覺特徵 (hue, lightness and vividness, difference); in addition 國家或地區 with its source, 年代 with one line per period, such as 江戶時代（1603–1868，年份依年代表），日本，開始使用（色名）, each with its source, an unknown first or last year shown as 不詳, and 參考色碼：#RRGGBB（參考值） with its source; then the sources with passages; exit 0 |
| Success, no reference colour, region or period | `ekotoba show <id>` | 參考色碼：（無資料）, 國家或地區：（無資料） or 年代：（無資料）; exit 0 |
| Success, a camera or scheme word | `ekotoba show <id>` | as for other words today, without the lines 國家或地區, 年代 and 參考色碼; exit 0 |
| Success, JSON | adds `--json` | the same content with `reference_colour`, null when there is none, and `regions` and `periods`, empty when there are none; exit 0 |
| Empty | searches a word not held | 找不到相符的詞, and the advice to try another word or to describe it to the agent; exit 1 |
| In progress | waits | nothing; the answer comes in about a second |
| Error, dataset missing or damaged | any command | which file is at fault, and to rebuild, reinstall or update; exit 2 |

### Paths
Every command stands alone: after any result or error the user is back at the prompt and nothing is stored. `search` gives the id that `show` takes. No step rewrites or deletes existing data of the user.
