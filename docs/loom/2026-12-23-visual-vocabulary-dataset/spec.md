# Shared visual vocabulary dataset with zh/ja/en lookup — spec
intent: 2026-12-23-visual-vocabulary-dataset@754c760
confirmed-behavior: 2026-12-23 @376f8b2
pre-build-review: required — every later skill reads this record format and lookup output, so it is a shared contract that is costly to change

Terms: an **entry** is one vocabulary meaning. A **domain** is a professional
field (`visual-basics` is the only one filled in this change). An **anime tag**
is a Danbooru tag; a **tag alias** is another spelling that Danbooru resolves to
it. **Lookup** is the direct command; **asking the agent** is a
chat request handled by the vocabulary skill, which uses the same lookup.

## Requirements
REQ-1 — Find by name in three languages
  WHEN the user looks up a Chinese (Traditional or Simplified), Japanese or English name or synonym held by an entry, the lookup shall count that entry in the stated total and list it within the first 10 results or, on request, in the full list; `ジト目` shall list `jitome` → Acceptance #1

REQ-2 — Find by description
  WHEN the user asks the agent with a description that names no vocabulary item, the agent shall return entries whose recorded name, synonyms or description match that meaning, each with the recorded text that supports the match; `很不屑的眼神` shall include `jitome`; where the agent cannot run the lookup but can search or read files, it shall use the dataset files directly and say so → Acceptance #2

REQ-3 — Entry details
  WHEN the user opens an entry, the lookup shall show its Chinese, Japanese and English names, synonyms, descriptions, category, subcategory, any secondary categories and domain, and shall show a field without data as empty; Chinese text converted from Simplified shall be marked as converted, with the source's original text also shown → Acceptance #3

REQ-4 — Check an English tag
  WHEN the user checks an English tag, the lookup shall answer exactly one of: in the dataset, excluded, or not in the dataset; the last answer shall say that the tag may still exist on Danbooru. Only anime tags and tag aliases count: an alias answers with the tag it stands for, and an English name without an anime tag answers not in the dataset and names the entry that has no tag → Acceptance #4

REQ-5 — Limit to a domain
  WHERE a domain is given, the lookup shall return only entries that belong to or are referenced by that domain → Acceptance #5

REQ-6 — Entries without an anime tag
  The dataset shall accept an entry with no anime tag and no usage count, and the lookup shall find it like any other entry → Acceptance #6

REQ-7 — Adding a domain leaves existing results unchanged
  WHEN a new domain is added and the dataset is rebuilt, the lookup shall return the same entries in the same order for a query limited to an existing domain → Acceptance #7

REQ-8 — Tags that sexualise minors are excluded
  The dataset shall hold adult tags as ordinary entries, and no tag that sexualises minors as an entry; WHEN the user checks an excluded tag, the lookup shall show that it is excluded and the reason, and searches shall never list it; an alias of an excluded tag counts as excluded, and neither is stored as a synonym → Acceptance #8

REQ-9 — Repeatable build
  WHEN the dataset is rebuilt from the same source versions, tool versions and stored decisions, the build shall produce byte-identical dataset files → Acceptance #9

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
  WHEN the dataset is rebuilt after a manual correction, the corrected value shall remain and still be marked as manually corrected; a correction whose entry no longer exists shall be listed for the user's decision, never dropped silently → Acceptance #15

REQ-16 — Source removal
  WHEN a source is removed and the dataset is rebuilt, the dataset shall contain no value supplied by that source; a value also supplied by another source remains under that other source, the user's own corrections remain, and an entry left with no name is removed → Acceptance #16

REQ-17 — Reviewed core
  The dataset shall mark every filled field as confirmed for all style and texture entries and for the 300 most-used tags left after exclusion, and mark all other entries as unconfirmed unless the user confirms them; the confirmation shall show whether the AI or the user made it, and a value that changes after its confirmation shall become unconfirmed until checked again → Acceptance #17

## Design decision
- One repository and one plugin: dataset, lookup command, vocabulary skill. The skill is named `visual-vocabulary`. The build code stays outside the shipped plugin folder. A checksum manifest ships with the dataset; lookup reports a missing file or a checksum mismatch. The shipped dataset includes the retired ids, the exclusion list and the names of tags awaiting exclusion review, all covered by the manifest. The recovery text is the rebuild command when run inside the repository, and reinstalling or updating the plugin otherwise. agent-decided: users of the plugin need data and lookup only.
- Dataset files are sorted JSON Lines, UTF-8, one entry per line, in one folder per domain with one file per main category. A catalogue file lists every category and subcategory id, its names, what it holds and its file, and also lists the separate description files. A subcategory id is stable and qualified by its main category, such as `scene/nature`; `show` displays the Chinese names. Skills refer to entries by id or through the lookup, never by file name. agent-decided: readable Git diffs, no database to migrate, and an agent without scripts can open only the relevant category.
- Each entry has an authored stable id such as `ek-000123`, independent of its anime tag and domain. An id register keeps assigned ids across rebuilds; a retired id is never reused. New ids are assigned in the selection step, so the build only reads the register. `show` accepts an id, an exact anime tag or a tag alias. agent-decided: a rename or a missing tag must not break later skills.
- A field value carries its source id; the record table below fixes the shape. The source register holds name, URL, licence, version and `derived_from` once. agent-decided: removal and attribution need field-level origin.
- An entry has one home domain. Another domain refers to it by id. Ranking within a limited domain uses only entries visible in that domain. user-decided: the user chose the full version including domain limits and cross-domain references.
- The home domain cannot be removed while another domain refers to its entries; the build fails and names the references.
- Selection for `visual-basics` is a step before the build that writes a selection record of ids. Candidates: general tags used at least 1,000 times, medium tags from the meta category, and a style and texture list that ignores the threshold. The threshold only proposes candidates. A candidate is kept when its category is on the authored category list, where each category names the skill use it serves (first consumer: `image-prompt`), and it is not a quality word, a site or file artefact (user names, logos, watermarks, years, source notes), a comparison with the original work, a story situation with no visible form, or an artist, character, copyright, faction or organisation name. Clothing and props that belong to one work, such as `sailor_senshi_uniform`, are kept: they are exempt from the name exclusion only, and the threshold, category and exclusion rules still apply. user-decided: the user chose to collect them. A candidate that fits no subcategory, or fits several with no rule to decide, goes to the review list with the reason, and the number is reported after the trial classification. The record also fixes the 300 most-used tags. agent-decided: the intent forbids selection by count alone.
- Exclusion covers only tags and texts that sexualise minors. user-decided: the user first excluded all adult content, then found that too strict and chose on 2026-12-23 to include the rest. Sexual acts, sexual fluids and sex toys each have their own subcategory, so that they stay recognisable; agent-decided. Exclusion is applied before entries are written. It combines a rule file with a reviewed list, and stores tag name and reason only; each excluded alias is its own row. The rules read the source descriptions as well as the tag name, because a tag may show its meaning only there. A tag that the rules cannot settle is left out and listed for review; `check` answers not in the dataset and adds that it awaits exclusion review. agent-decided: failing closed keeps REQ-8 true.
- Source priority. Tag, count and English aliases: `tagcomplete`, with one count source only. Chinese name: `wangjue520`, then `amenorira`. Chinese description: `amenorira`, `wangjue520`, then Wikipedia. Japanese name: `boorutan` manual list, then `tagdb-updater`; `Danbooru-Tag-JP-Assist` is not used, because its licence notice does not cover the translations. Japanese description: Wikipedia. English description: Wikipedia, then the local Danbooru wiki file. Style and texture names: Wikidata, then Danbooru sources. One description is kept per language. Category: classified by AI for every candidate and marked as such, because each one is read for exclusion anyway; `ComfyUI-danbooru-selector` is used only to check the result and supplies no value. agent-decided from coverage measurements made on 2026-12-23.
- Classification principle: the part of the picture that the word determines. Each entry has one main category and one subcategory; secondary categories are normally at most two, and an exception records its reason in the classification input file. Words that would replace each other in a prompt share a subcategory. user-decided: the user confirmed the principle, the 13 main categories and the list below. Subcategories may be adjusted after the trial classification and the changes are reported; adding, merging or removing a main category needs the user's decision.
- When the agent cannot run scripts it reads the catalogue, then searches the likely category files, the separate description files, and then the other category files; a hit in a description file is joined to its entry by `id`. For a tag it tries the case and space or underscore variants, and checks the exclusion list, the list awaiting review, and then `anime_tag` and `tag_aliases` in every category file, exact matches only. It never infers that a tag exists. user-decided: the user asked for this fallback.
- `amenorira` is pinned to commit `1dbec95e66`, published under MIT. The pinned licence text is kept, and its later MITNC-1.0 notice, including the NO CLAUDE clause, is reproduced in the notices file as the intent requires. agent-decided: later versions are not taken.
- Chinese script. A pinned converter runs in the build. The displayed name and description are Traditional; when the source text was Simplified the value is marked converted and its original is kept in `original`. Every Chinese name and synonym also gets Traditional and Simplified search forms. agent-decided: lookup has no converter of its own.
- Joining sources. An entry has at most one anime tag and a tag belongs to exactly one entry. Records join automatically only on the exact normalised tag. Every other match, such as a Wikidata item to a tag, comes from a reviewed mapping file; an unmatched candidate stays separate and is listed for review. agent-decided: a wrong automatic merge would show a wrong meaning.
- A Japanese name that has no kana and equals the source's Chinese name is shown as unconfirmed until reviewed; review may confirm it, as for `水彩`. agent-decided: Chinese text was observed in the Japanese sources.
- Confirmation is stored per entry id and field with a hash of the value and who confirmed it, never the text. A changed hash makes the field unconfirmed. An entry shows as confirmed only when every filled field is confirmed. The build fails while an entry covered by REQ-17 has an unconfirmed filled field. A user correction counts as confirmed by the user. agent-decided: a confirmation must not outlive the value that was checked.
- Source removal. Counts become empty when the count source goes; the stored selection record and core list still apply. AI results derived from the source are removed through their recorded source ids. An entry left with no name is removed and its id retired. The preview gives the number of values and entries that disappear and names sources derived from the removed one; those stay unless the user names them too. agent-decided: removal must work for every source.
- Wikipedia text is stored in its own CC BY-SA file with revision ids. The `amenorira` text keeps its licence notice in its own file. The lookup joins the files.
- Danbooru wiki English text goes to a Git-ignored local file. The lookup works without it and the field is then empty; when present it is also searched as a description. pinned by Constraints.
- The build reads pinned snapshots with checksums. Network access happens only in a separate fetch step. Selection, id register, exclusion rules, mappings, AI classification, confirmations and corrections are stored input files, so the build itself makes no model calls. A build writes to a temporary folder and replaces the dataset only after all checks pass. agent-decided: required by REQ-9.
- Lookup uses the Python standard library only. No vector model. pinned by Out of scope.
- Matching. Query and stored text are compared after NFKC, lower case, trimming, joining repeated spaces, and treating underscores as spaces. `search` covers names, synonyms, anime tags, tag aliases and descriptions; with several words, each must occur in the entry. Order: exact name or tag, exact synonym or alias, partial name, tag, synonym or alias, description only; then higher usage count, entries without a count last; then id. `check` uses the same normalisation on tags and aliases, exact only. When no entry matches, excluded and held names are also compared with hyphens as spaces, so that the reason is shown. agent-decided: a fixed order is needed for REQ-7.
- Every lookup command accepts `--json` for other skills. The object has `schema_version` and fixed English values: `in_dataset`, `excluded`, `not_in_dataset`. Search results add `total`, `matched_field` and `matched_text`. A tag check has `status`, `canonical_tag`, `reason`, `entry_id` and `note` (`no_anime_tag`, `awaiting_exclusion_review` or null). Exit codes are the same as for text output. agent-decided: skills must not parse display text.
- Description search is done by the agent: it rewrites the description into several zh/ja/en terms, runs lookup for each, reads the returned records and picks. The direct command does keyword matching only.
- Not doing: mutual-exclusion rules, quality words, word combinations, prompt output, other domains' content.

### Entry record, schema version 1

| field | type | required |
|---|---|---|
| `id` | string | yes |
| `domain` | home domain id | yes |
| `category`, `subcategory` | value holding a catalogue id | yes |
| `secondary_categories` | list of values holding catalogue ids | yes, may be empty |
| `names.zh`, `names.ja`, `names.en` | value or null | at least one |
| `synonyms.zh`, `synonyms.ja`, `synonyms.en` | list of values | yes, may be empty |
| `descriptions.zh`, `descriptions.ja`, `descriptions.en` | value or null | yes |
| `anime_tag` | value or null | yes |
| `tag_aliases` | list of values | yes, may be empty |
| `usage_count` | value or null | yes |
| `search_forms` | list of strings, derived | yes |

A **value** holds `value`, `source` (source id), `origin` (`source`, `ai` or
`manual`), `confirmed_by` (`ai`, `user` or null), and, where they apply,
`original` (text before script conversion), `article_url` and `revision`.
Descriptions kept in separate licence files use the same shape, keyed by `id`.
References from another domain are rows of `domain` and `id` in that domain's
reference file.

### Categories of `visual-basics`

| id | main category | subcategories |
|---|---|---|
| `subject` | 人物與主體 | count; gender and age group; occupation and role; species and non-human characters; relationships |
| `body` | 身體特徵 | build; skin and fur colour; non-human features (ears, tail, wings, horns, halo); body parts; marks and injuries (scars, tattoos, moles, bruises, dirt, bandages); sexual fluids |
| `hair` | 頭髮 | length; hairstyle; bangs; colour; texture and state; facial hair |
| `face` | 臉部與表情 | eye colour; eye shape, pupils and lashes; look in the eyes; mouth and teeth; eyebrows; expression and emotion; blush and makeup |
| `pose` | 姿勢與動作 | whole-body pose; hand gesture (finger shapes); limb and hand placement; gaze direction; action; holding; interaction between people; sexual acts |
| `clothing` | 服裝與配件 | tops and outerwear; skirts, trousers and dresses; uniforms and work clothes; traditional dress; swimwear; full-body outfits and costumes; garment details (sleeves, collars, straps, trims, insignia); footwear and hosiery; armour; hats and headwear; hair ornaments and bows; glasses and masks; jewellery; neckwear and gloves; pattern and fabric; wearing state and damage |
| `objects` | 物品 | weapons; food and tableware; vehicles; instruments; electronics; furniture; books and stationery; bags and carried items; games, sports and toys; household items; decorations and props; sex toys |
| `nature` | 動植物 | land animals; birds; aquatic life; insects; fantasy creatures; flowers; trees and leaves |
| `scene` | 場景 | indoors; nature; city and buildings; weather and atmosphere; time of day; season and holiday; background type |
| `composition` | 構圖與視角 | framing; angle and direction; lens, focus and camera effects; layout and cropping |
| `light-colour` | 光線與色彩 | light source; light direction; light effects; tone and main colour; contrast and saturation; particles and magic effects |
| `style` | 畫風與質感 | medium; brushwork; colouring method; line; period style; art movement; picture effects; surface finish |
| `symbols` | 符號與文字 | general symbols; manga symbols; speech bubbles and text; motion lines; interface and frames |

Precedence for words that combine two parts:

| word | main | secondary | example |
|---|---|---|---|
| garment and its state | garment | wearing state and damage | `torn_shorts` |
| colour and object | the object, unless a colour subcategory exists for it (hair, eyes, skin and fur) | none | `grey_shirt`, `blonde_hair` |
| build and gender | build | gender and age group | `muscular_female` |
| emoticon face | the feature it draws when one stands out, else expression | expression | `:3`, `^_^` |
| holding an object | holding | the object's subcategory | `holding_sword` |
| object worn or carried, not held | the object | wearing state and damage | `sword_on_back` |
| action aimed at another person | interaction between people | none | `lifting_person` |
| natural feature, or an imitation that is worn | non-human features, or hair ornaments | none | `cat_ears` |
| occupation | occupation and role | uniforms and work clothes | `nurse` |
| optical light, or medium and processing | light effects, or picture effects | none | `lens_flare`, `film_grain` |

## Alternatives considered
- SQLite as the stored format — diffs are unreadable in Git.
- Danbooru tag as the primary key — entries without a tag could not exist.
- One merged file for all licences — CC BY-SA text cannot be combined with the restricted notices.
- The main source's categories — all 9,851 candidates sit in one group.
- The second source's roughly 100 categories as they are — they cover about 44%, overlap, and vary in detail.
- A separate main category for accessories — the sources checked usually keep them with clothing.
- One table with a domain column and shared ranking — adding a domain could change existing results.
- Vector search — excluded by the intent; it also adds a model download.
- Marking adult entries with a separate flag — not asked for; their subcategories identify the explicit ones.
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
| Success, agent cannot run scripts | asks any of the above | the same kind of answer from the dataset files, with a note that the fallback was used, that results may be incomplete and that file damage was not checked |
| Not possible, agent cannot read files | asks any of the above | a statement that this environment cannot read the dataset; no answer from memory |
| Empty | asks for something no entry matches | "資料集中找不到相符的詞", the terms that were tried, and a suggestion to describe it another way; no invented tag |
| In progress | waits | a short statement that the dataset is being searched |
| Error, dataset missing or damaged | asks anything | which file is missing or damaged, and what to do: run the rebuild command in the repository, or reinstall or update the plugin elsewhere |

### Looking up directly by command, also offline

| case | what the user does | what they see |
|---|---|---|
| Success, search | `ekotoba search ジト目` | up to 10 results, best match first, one per line: id, Chinese name, Japanese name, anime tag or "無動漫標籤", usage count, confirmation state; exit 0 |
| Success, more than 10 matches | `ekotoba search 眼` | the first 10, then "共 N 筆，顯示前 10 筆；加上 --all 可看全部"; with `--all`, every match; exit 0 |
| Success, output for other skills | any lookup with `--json` | the same facts as structured data; same exit codes |
| Success, limited domain | `ekotoba search 特寫 --domain visual-basics` | only entries in that domain; exit 0 |
| Success, details | `ekotoba show jitome`, or the id from a search result | every field with its source and confirmation state; converted Chinese marked "由簡體轉換" with the original; empty fields shown as "（無資料）"; exit 0 |
| Details, nothing to show | `ekotoba show <unknown id or tag>` | "找不到這筆詞彙"; exit 1 |
| Details, removed entry | `ekotoba show <retired id>` | "這筆詞彙已移除"; exit 1 |
| Details, excluded tag | `ekotoba show <excluded tag>` | "已排除" and the reason; exit 1 |
| Success, tag check | `ekotoba check jitome` | "在資料集中"; exit 0 |
| Success, alias check | `ekotoba check <tag alias>` | "在資料集中" and the tag it stands for; exit 0 |
| Name without an anime tag | `ekotoba check <English name>` | "不在資料集中；Danbooru 上仍可能有這個標籤。這個名稱有收錄，但沒有對應的動漫標籤" and the entry id; exit 1 |
| Tag awaiting exclusion review | `ekotoba check <held tag>` | "不在資料集中；Danbooru 上仍可能有這個標籤。等待排除審查"; exit 1 |
| Excluded tag | `ekotoba check <excluded tag>` | "已排除" and the reason; exit 1 |
| Tag not collected | `ekotoba check not_a_real_tag` | "不在資料集中；Danbooru 上仍可能有這個標籤"; exit 1 |
| Success, sources | `ekotoba sources` | name, URL, licence and version or date of each source; exit 0 |
| Empty | `ekotoba search <no match>` | "找不到相符的詞" and a suggestion to use another word or ask the agent with a description; exit 1 |
| In progress | runs any lookup | no progress line; the result is printed directly |
| Error, unknown domain | `--domain <unknown>` | "沒有這個領域" and the list of available domains; exit 2 |
| Error, incomplete command | an empty query, a missing argument or an unknown command | a short usage text, nothing is searched; exit 2 |
| Error, dataset missing or damaged | runs any lookup | the file concerned, and what to do: run the rebuild command in the repository, or reinstall or update the plugin elsewhere; exit 2 |

### Maintaining the dataset

| case | what the user does | what they see |
|---|---|---|
| Success, rebuild | asks the agent to rebuild | counts of added, changed and removed entries, and the number awaiting review |
| Correction | tells the agent what is wrong with an entry | the old and new values; after the rebuild the field is marked "人工修正" |
| Review | asks what needs their decision | only the doubtful items, including corrections whose entry no longer exists, each with the candidates and their sources |
| Empty review | asks the same with nothing doubtful | "沒有需要你決定的項目" |
| Source removal | asks to remove a source | how many values and entries will disappear and which remaining sources were derived from it, then a request for a yes; the previous version stays in Git |
| In progress | waits for a rebuild | the name of the step being run |
| Error, source download fails | asks to update sources | the source that failed; the current dataset is unchanged and still usable; retry is offered |
| Error, build check fails | asks to rebuild | the check that failed; the current dataset is unchanged |

Paths: search results lead to details by id; an empty result leads to another
search or to asking the agent; a missing or damaged dataset leads to a rebuild
or a plugin reinstall and then back to the same search; declining a source removal changes nothing.
