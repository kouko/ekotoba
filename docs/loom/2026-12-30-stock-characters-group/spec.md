# Stock characters group — spec
intent: 2026-12-30-stock-characters-group@785e834
pre-build-review: required — the dataset format and the lookup command are contracts that the skills and later data rounds build on
confirmed-behavior: 2026-12-30 @7e175b8

## Requirements
REQ-1 — A group of its own
  The dataset shall hold a domain named 角色典型 / Stock characters beside 基礎視覺 and 視覺創作者, whose subcategories are the eleven cultural origins listed under UI flows, each with at least one entry → Acceptance #1

REQ-2 — A type without one fixed look
  WHEN the user looks up a type that has no single fixed look, such as 武術宗師, the lookup shall find it and show its personality and conduct, two or more usual looks each with its period or kind of work, what may be changed, and its story role with what an audience expects → Acceptance #2

REQ-3 — One entry, found from both sides
  WHEN the user browses occupations or browses stock characters, the lookup shall list 女僕 and 偵探 in both, each under one and the same entry id → Acceptance #3

REQ-4 — Broader and similar types
  WHERE a type has a recorded broader type or similar type, the lookup shall show those types by name and id, and shall show a similar type from both of the two entries → Acceptance #4

REQ-5 — Sources and unverified marks
  The lookup shall show, for every description of a new type, the pages it rests on, and shall mark each description that was not checked against sources as 未查證 → Acceptance #5

REQ-6 — The admission rule
  The judging guide shall state that a word is a stock character when the word itself carries a fixed audience expectation, that a fixed look is not needed, and that plain occupations and kinship terms are not admitted to this group, and shall name types as an exception to its rule that rejects a situation, story fact or habit without a fixed visible form → Acceptance #6

REQ-7 — Existing entries stay
  The dataset shall keep every entry id that existed before the change, with its names, tag and home category unchanged, and existing lookups by name, tag or subcategory shall still find it → Acceptance #7

REQ-8 — The candidate table stays
  The repository shall hold the candidate table with all 20,548 rows as text, one row per line → Acceptance #8

REQ-9 — Browsing by origin, role and genre
  WHEN the user filters types by cultural origin, story role, common genre, or any combination of them, the lookup shall list exactly the types that meet every given condition → Acceptance #9

## Design decision
- user-decided: the group stands on its own; subcategories are cultural origins; story role and common genre are multi-valued marks that may be empty.
- agent-decided: the group is a domain, because the two existing top-level groups are domains. Domain `stock-characters`, one category `stock-character` (角色典型), subcategories `stock-character/<origin id>`; the origin, role and genre ids are listed under UI flows.
- agent-decided: a type's texts, marks and links live in one new kind of record, `types`, joined by entry id and allowed beside the record an entry already has. 女僕, 偵探 and 太妹 keep their names, tag and home category; they gain a type record and an origin as a secondary category.
- agent-decided: a new type gets no `terms` record unless it has a value of that record. For an entry whose home is this domain, `has_record` and `verified_by` come from the type record. For an entry whose home is another domain, `has_record`, `verified_by`, `confirmed` and the sort order stay as they are without the type record and its origin.
- agent-decided: a type is verified only when every filled text, look, role, genre and link of it is verified; its `verified_by` is then that of the first text, otherwise null. The origin is a classification without a check of its own, so it does not count.
- agent-decided: origin is stored as the subcategory. A second origin, and the origin of an entry whose home is another domain, are stored in `secondary_categories`. The check that a secondary category belongs to the home domain is relaxed for this domain only, so `pool --subcategory` works for both sides without a second mechanism. Such an entry is also a member of this domain for `search --domain stock-characters`.
- agent-decided: `schema_version` stays 3. `record_files.types` may be absent, which means no types, so existing version 3 folders still load. The data and the command ship together, so no older command reads the new data.
- agent-decided: JSON. `show` gains `type`: null, or the type record with `names` for each link and a computed `narrower`. Results of `find`, `search` and `pool` gain `stock_character`: null, or {"origins", "verified_by"}. `types` without a filter gives "origins", "roles", "genres", each a list of {"id", "name", "total"}, then "total" and "unmarked_total"; with a filter, "total" and "results", a list of {"id", "names", "origins", "roles", "genres", "verified_by"}. Existing fields keep their meaning.
- agent-decided: usual looks are a list of {period or kind of work, text} in the type record, not `visual_traits`, because that field holds one look that is always true of the word.
- agent-decided: ally and mentor are merged into 夥伴與導師. In a trial of 133 rows two AI labellers never agreed on ally (kappa 0) and weakly on mentor (0.49). 家庭與職場 is narrowed to types whose home or job is itself the setting (kappa 0.56 before narrowing). 歷史與戰爭 is added because both labellers reported it missing; 科幻 becomes 科幻與超級英雄, which one of them reported missing. The changed options have not been tried again.
- agent-decided: performance roles that are also folklore take the stage origin; 跨文化或來源不明 is used only when no place of origin can be sourced.
- agent-decided: the Chinese text is required for each filled type field; Japanese and English are optional. Names without an established translation stay empty.
- agent-decided: a similar link is stored once and shown from both sides; a broader link is stored on the narrower type and the reverse is computed. The target is another entry with a type record; broader links form no cycle; one pair has one relation; a link to a merged id is stored as its successor, and one to a retired id without a successor is refused. The build stops on any breach.
- agent-decided: 不良少女 / スケバン attaches to the existing entry ek-013748 instead of a duplicate, and スケバン is added as a Japanese synonym because only スケ番 is found today. Its broad synonyms are left as they are; splitting them is outside this change.
- agent-decided: verification follows the existing rule for researched values, with one exception: an unverified value of a type record keeps all its references, web pages included, and stays marked 未查證. The existing rule would drop the web pages and leave the text without a source. PRINCIPLES.md non-negotiables 1 and 2 (正確, 來源清楚) pin this.

## Alternatives considered
- Twelve story-type subcategories: they mixed role, status, personality and stage tradition, so many types fit several.
- No subcategories, marks only: origin agreed in 82% of the trial rows (kappa 0.79), so dropping it would lose a usable filter.
- One subcategory under 人物與主體: smaller, but not the separate group the user chose.
- A duplicate entry for 女僕 in the new domain: two ids for one word, and results would show it twice.
- Extending the `terms` record: it would put type-only fields on every design word.

## Current state evidence
- Forward: plugin/skills/visual-lexicon/ekotoba/cli.py, `_search`, `_find`, `_pool`, `_details_text` and `_record_text` produce the lookups and displays.
- Reverse: plugin/skills/visual-lexicon/SKILL.md tells the agent which lookup commands to run.
- Error: `_check_subcategory` in cli.py reports `unknown_subcategory`; `pool` prints 找不到相符的子分類詞彙 with exit code 1.
- Data: plugin/skills/visual-lexicon/ekotoba/dataset.py, `_check_entry` refuses a secondary category of another domain and `load` allows one record for each entry; `_details` in cli.py names secondary categories from the home domain only and fails on any other, and `_is_confirmed` counts every secondary category; `_check_place` in pipeline/selection.py refuses one of another domain too; inputs/categories.json holds the domains.
- Boundary: pipeline/maintain.py `_add_words`, pipeline/records.py and pipeline/build.py take in and build the new record; plugin/skills/character-design is not changed.

## UI flows
Everything runs offline in one step, so there is no loading state.

**Overview**
- `ekotoba types` → lists the eleven origins, the six roles and the eight genres, each with its id and its number of types, then the number of types without any role or genre; exit 0. A type with several origins, roles or genres counts under each of them.

| origin | id |
|---|---|
| 日本傳統戲劇與表演 | ja-stage |
| 日本動畫漫畫遊戲 | ja-acg |
| 日本影視與流行文化 | ja-popular |
| 華語傳統戲劇與表演 | zh-stage |
| 華語現代作品與大眾文化 | zh-modern |
| 韓國傳統戲劇與表演 | ko-stage |
| 韓國現代作品與大眾文化 | ko-modern |
| 歐美傳統戲劇 | west-stage |
| 歐美現代作品與大眾文化 | west-modern |
| 神話與民間傳說 | folklore |
| 跨文化或來源不明 | general |

| role | id |
|---|---|
| 主角 | lead |
| 夥伴與導師 | ally |
| 對手 | opponent |
| 戀愛對象 | love |
| 搞笑 | comic |
| 旁人 | bystander |

| genre | id |
|---|---|
| 校園 | school |
| 家庭與職場 | everyday |
| 犯罪 | crime |
| 江湖武俠 | wuxia |
| 宮廷權貴 | court |
| 奇幻神怪 | fantasy |
| 科幻與超級英雄 | scifi |
| 歷史與戰爭 | history |

**Filtering**

Each option takes the Chinese name or the id and is given at most once. A type matches an origin when any of its origins is that one.

| case | what the user does | what they see |
|---|---|---|
| one or more conditions | `ekotoba types --origin 歐美現代作品與大眾文化 --role 對手 --genre 犯罪` | the number of matches, then one line for each type: id, names, origins, roles, genres, and 已查證 only when every part of the type except its origin was checked, else 未查證; exit 0 |
| random picks | the same with `--sample 5` | up to five of the matches |
| no marks | `ekotoba types --unmarked`, also with `--origin` | the types with neither role nor genre |
| nothing matches | a combination without a type | 沒有符合全部條件的典型，請減少一個條件; exit 1 |
| unknown option | `ekotoba types --role 反派` | 沒有這個故事作用：反派, followed by the available ones; exit 2 |
| conflicting use | `--unmarked` with `--role` or `--genre`, one option twice, or `--sample 0` | how the command is used; exit 2 |

**Finding a word**
- `ekotoba find 武術宗師` → the type, with 角色典型／its origin as its place; exit 0.
- `ekotoba find 女僕` → the same entry as today, with the same mark, rank and place 人物與主體／職業與身分, and also 也是角色典型 with 已查證 or 未查證 for that part; exit 0.
- `ekotoba find スケバン` → 太妹 (ek-013748), which this spelling does not find today; exit 0.
- `ekotoba find <words that occur only in the texts of a type>` → the type, after the matches by name, marked 只在說明文字中提到 as other texts are; `search` finds it too; exit 0.
- `ekotoba find <a word that is absent>` → 找不到對應的詞, as today; exit 1.
- `ekotoba pool --subcategory subject/occupation` → lists 女僕 as today; `ekotoba pool --subcategory stock-character/<its origin id>` lists the same id.

**Reading a type**
- `ekotoba show <id>` → after the usual entry fields, a part 角色典型 with 故事作用, 常見題材, 個性與行為, 常見樣子 (one line for each look, with its period or kind of work), 可以改的部分, 故事作用與觀眾預期, 上層典型, 下層典型 and 相近典型, then the pages. A field without content shows 無資料; an unchecked one shows 未查證 and still shows its pages; exit 0.
- `ekotoba show <id of a word that is no type>` → what it shows today.

**Paths**
- From the overview the user picks options to filter by; from a filtered list or a find result the id opens the type; from a type the ids of broader, narrower and similar types open those. After an error or an empty result the user runs the command again with other options.
