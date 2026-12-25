# Design vocabulary and creators — spec
intent: 2026-12-25-expand-design-fields@a043052
confirmed-behavior: 2026-12-25 @b32b7d5
pre-build-review: required — the domain id, record fields and JSON output that image-prompt and later skills read are renamed and extended, a public contract

Terms: a **design word** is a word of the new main category `design`. A **design
style** names a recognisable look of built or made things, in one of four fields:
architecture, interior, product or fashion. A **picture style** is a word of the
main category `style`: how the whole picture is rendered. A **creator** is a
person, company or group that created a work, a style or a technique; its **role**
says in what capacity. A **priority word** is one of the words marked for checking
in `research/word-list.jsonl` or `research/furniture/list.jsonl`. A **furniture word**
is one of the 258 forms, named pieces and techniques of the latter list. A **merged id** is the id of an entry that was joined
to another. A **generic word** names a type of building, interior or furniture found
in several regions; a **regional form** is the version of one region whose look or
history clearly differs. **Verified**, **unverified**, **record**, **entry**, **domain** and
**lookup** mean what the specs of the two earlier changes say.

## Requirements
REQ-1 — Design styles by field
  WHEN the user asks for the design styles of architecture, interior, product or fashion, the lookup shall list the verified styles of that field and the number of unverified ones, or on request all of them with verified ones first → Acceptance #1

REQ-2 — Parts, forms, fabrics, materials and finishes
  WHEN the user searches a checked priority word for a building part, interior element, product form, garment silhouette, fabric, pattern, material or finish by its Chinese, Japanese or English name, the lookup shall find its entry; the searches 簷口, 床之間, 一體成型機身, A 字輪廓, 粗花呢, 千鳥格 and 陽極氧化鋁 shall each find the word they name → Acceptance #2

REQ-3 — Design styles apart from picture styles
  The lookup shall list design styles and picture styles separately, and shall list a word that is both, such as Art Deco, in both lists under one id → Acceptance #3

REQ-4 — Priority words verified, the rest marked
  The dataset shall hold at least 270 priority words, at least 80 of them furniture words, whose historical background and visible traits are verified, where a priority word without a sourced background shall count when its visible traits are verified and the acceptance test report lists it, and WHEN the user opens one, the lookup shall show the background, then the traits, then the sources with their supporting passages; every other new word shall be marked 未查證, except generic words and regional forms verified under REQ-13 → Acceptance #4

REQ-5 — About 1,250 new words
  The dataset shall gain at least 1,150 words, from the two reviewed lists, `sofa bed` and dress styles the user asked for later (Lolita sub-styles), leaving out a word marked † in the first list when no reliable source uses it and listing it with the reason; a missing Chinese or Japanese name shall be shown as （無資料） and the word shall still be found by its English name → Acceptance #5

REQ-6 — Creators with a role
  WHEN the user looks up a creator by a recorded name in the creator domain, the lookup shall find the creator and show at least one role; every author held before the change shall be found there by the same names under the same id → Acceptance #6

REQ-7 — Creators named last round
  The creator domain shall hold every person, company and group that the texts of the common styles of the previous change name, or describe without a name and a source identifies, as having made, invented, published, produced or shaped the look, and shall leave out only those that this spec lists as mentioned in passing → Acceptance #7

REQ-8 — Inventors and what they created
  WHEN the user opens a creator with the role 發明者, the lookup shall show each technique the creator originated and the visible effect of that technique, and WHEN the user opens such a technique, it shall show its originator → Acceptance #8

REQ-9 — Designers
  The creator domain shall hold at least ten verified creators each with the role 建築師, 室內設計師, 產品設計師 and 時尚設計師, found by name, and a search for one of these four role names in that domain shall list the creators with that role → Acceptance #9

REQ-10 — Existing words stay
  WHEN the expanded dataset is built, every entry id held before the change shall still open the same word, and every name, synonym and tag that found it before shall still find it, except that 衣櫃 shall find wardrobe instead of `ek-004851` and 沙發床 shall find sofa bed instead of `ek-000615` → Acceptance #10

REQ-11 — Merged ids
  WHEN the user opens a merged id, the lookup shall say that it was merged and name the id and name of the word that replaced it → Acceptance #11

REQ-12 — Furniture and its designers
  WHEN the user searches a furniture word by a recorded name, the lookup shall find its entry, and WHERE a source names the designer of a named piece, opening the piece shall show that designer and opening the designer shall show the piece → Acceptance #12

REQ-13 — Generic words and regional forms
  WHEN the user opens a generic word listed under "Regional forms", the lookup shall show the look shared by all regions, the regional differences that sources name, and each regional form held with its id and name, and WHEN the user opens a regional form, the lookup shall name its generic word → Acceptance #13

## Design decision
- One new main category `design` in `visual-basics` with `architecture-style`, `interior-style`, `product-style`, `fashion-style`, `form`, `material` and `finish`. user-decided (2026-12-25). Building types and parts go to `scene/city`, rooms and interior parts to `scene/indoors`, lamps to `objects/household`, fabrics and patterns to `clothing/pattern-fabric`.
- All 258 furniture words are included and the 90 marked ones checked first. user-decided (2026-12-25). They go to `objects/furniture`, except the seven lamps (`objects/household`) and Boulle marquetry (`design/finish`). agent-decided: screens, clocks, braziers and stands are furnishings too, and one place keeps the list together. They use record kind `terms`. Shape sentences in the list are research notes: those of priority words are rewritten and checked against sources and, where a page shows one, a picture; the others are never imported as verified text.
- A furniture word that a source contradicts, or whose only source fails, is handled as a † word. Disputed names (太師椅, 官帽椅, 玫瑰椅, 多寶格), dates and credits are stated in the record with both versions. The hanja labels of nong, jang, gyeongsang and mungap are kept as original names only, not as Chinese or Japanese names.
- 衣櫃 moves from `ek-004851` to the new wardrobe entry, and 沙發床 from `ek-000615` to a new unverified entry `sofa bed`; 架子床 is its own entry beside `ek-006202`. user-decided (2026-12-25). 躺椅 stays with `ek-004658`.
- Designers of named pieces enter as creators with the fitting role, linked by `created`; joint designers are all named, a maker or workshop is linked only when a source says it designed the piece and is otherwise named in the background, and a disputed credit such as Lilly Reich is noted. A designer of furniture counts toward REQ-9 when verified.
- A word in two places is one entry with a secondary category. About twenty picture styles held already, such as Art Deco, Bauhaus, Art Nouveau and Rococo, gain secondary design places. Such a place is given only when the record says how the look appears in that field; where the text lacks it, the statement is researched, added and checked like any other. agent-decided: otherwise a design list would show a text about painting.
- Design words use the existing record kind `terms`: background, traits, original name, quotes and paraphrases. They have no families, conditions or technique links; `regional_form_of` is their only stored link. agent-decided: no Acceptance line needs more.
- New command `design`, parallel to `styles`. agent-decided: `styles` keeps its meaning, and its families do not fit the four fields. It reuses the listing of `styles`. It also lists `form`, `material` and `finish`, which are siblings and need no further code. Building parts and fabrics are found by search, since their subcategories mix design words with ordinary ones.
- Every word this change adds has a record of kind `terms`, even when no text is held; a `terms` record may have all texts null. `search`, `show` and `design` then mark it 未查證, in text and in JSON, by the rule that already applies to words with a record. For a record without texts `show` prints 未查證 on its own line. Words held before without a record keep 未確認. agent-decided.
- Words not chosen for checking get the source's own description where it has one under a usable licence (Getty AAT scope notes, Wikidata), and no text otherwise. The short notes in the word list are AI knowledge and are never imported. pinned by `PRINCIPLES.md`: no content without a stated source.
- The numbers of verified and of new words have floors and no ceilings; the ceilings were only the sizes of the lists. user-decided (2026-12-25: 「數量上限拿掉吧」). Every word still needs its source.
- A † word needs one page by a party that knows the field and uses the term in this sense; without one it is left out. user-decided (2026-12-25: 「可以」 to that proposal). A priority word that cannot be verified becomes unverified, with the reason stored; the floor of 270 guards against too many.
- A priority word without a sourced background can still count as verified; the acceptance test report lists every such word. user-decided (2026-12-25).
- H-line, I-line, plain weave and twill are left out. user-decided (2026-12-25).
- Names in the list are raw. Those of priority words are checked in all three languages. A name that names something else is corrected or left empty: 壁龕 for tokonoma stays only if sources use it, and 床之間 is added from a source. Spellings that differ from the user's seven examples enter as synonyms only from a source; if none has one, the wording goes back to the user before the build ends.
- Two earlier matches are taken back: `balloon silhouette` is not the bubble skirt `ek-002408`, and `sportswear style` is not the garment `ek-001085`. Each may enter as an unverified word beyond the list, under the same source rule; they are not counted in REQ-5. Possible overlaps with `ek-006568`, `ek-009499`, `ek-009010` and `ek-008866` are judged one by one through the reviewed mapping.
- Rename: domain `visual-authors` to `visual-creators`, category `author` to `creator` with its subcategories, record kind and field `authors` to `creators`, `author_total` to `creator_total`, label 作者 to 創作者. `SKILL.md` and `references/styles-and-authors.md`, with the part on reading files without the command, move to the new names and describe `design`, `role`, `created` and `regional_form_of`, with how to find the forms of a generic word by reading the files. `schema_version` becomes 3 for the output and the dataset. user-decided for `creator` and `role` (2026-12-24, 2026-12-25). The old names are not kept as aliases. agent-decided: nothing outside this repository reads them yet, and two names would have to be kept in step. Plugin metadata keeps its own `author` field.
- New subcategories `creator/architecture`, `creator/interior`, `creator/product` and `creator/fashion`. The 16 architects and 4 product designers now filed elsewhere move there; ids stay. An inventor is filed under the field where the technique is used. agent-decided.
- `role` is a list, since one person can be artist and inventor. Ids and labels: `artist` 藝術家, `architect` 建築師, `interior-designer` 室內設計師, `product-designer` 產品設計師, `fashion-designer` 時尚設計師, `studio` 工作室, `group` 團體, `inventor` 發明者, `theorist` 理論家, `publisher` 出版者, `producer` 製作者, `company` 公司. `artist` covers photographers, directors, comic artists and graphic designers, whom the subcategory tells apart. `theorist` and `company` are added to the roles proposed earlier, because Chevreul and Apple fit none of them. In the creator domain a query equal to a role label or id returns exactly the creators holding that role, verified ones first, and no one whose texts merely contain the word. Role labels do not count toward `creator_total`.
- `created` holds the ids of techniques and named pieces that a creator originated or designed, each link a record value checked like a named creator. The effect shown is the trait text of the linked entry, never a second copy. The originator of a technique is derived by the lookup, as `used_by` is. Every creator with the role `inventor` has at least one. The label of an originator is 發明者 when that creator is an inventor and the entry is a technique, otherwise 設計者. Boulle marquetry counts as a technique here.
- `visual_traits` of a creator may be null in all languages when `created` is not empty or no role of the creator makes pictures or objects; otherwise one language stays required. Without trait texts a creator is 已查證 only when all its roles, all its `created` links and its background, if it has one, are verified; `verified_by` in JSON follows the same rule.
- Roles of the 1,217 existing authors are judged by AI in bulk and marked unverified, except for verified creators and those added here, whose roles are checked against sources.
- Creators from last round, from `research/named-people.md`. In: everyone in its tables of picture makers, groups and studios, with the photographers of Provoke as a group and the makers of the Pili series as a studio; Wood, Asano, Run Run Shaw, Conté, Chevreul, Herschel, Senefelder, Watanabe, Freud, Martin, Archer, Daguerre and Frutiger; and Lumière, Ballets Russes, Apple, Microsoft, CalArts, the Bauhaus school, Cinecittà, LOMO, Kodak, Polaroid and Fujifilm. Mentioned in passing and left out: Netflix (distributor), Facebook (client), IBM (hardware maker), KOCCA and Clip Studio (cited sources), and the Chinese Communist Party (commissioner).
- The makers in the section "Makers described but not named" of that file are looked up and added when a source names them, and the text that describes them gets the name. One that no source names is listed with the reason in the acceptance test report.
- Creators that a verified text of this change names as makers are added too, so the gap of last round does not return. They need a name, a role and one source; only those counted in REQ-9 need verified traits. agent-decided.
- Research and checking follow the rules of the previous change: two independent sources in two languages, origin language first, history before traits, a separate checker, quotes found word for word, paraphrases for pages that forbid reprinting, no text from sites that ban AI use. New from the start: each statement is mapped to its source sentence while writing, and retold foreign material is traced to the original. user-decided.
- `search` also matches when the whole query equals a whole name or synonym once the dots and spaces of names are left out on both sides, so 札哈哈蒂 finds 札哈·哈蒂. Such a match ranks after exact matches and before partial ones. agent-decided: people type these names with and without the dot.
- `retired.jsonl` gains `merged_into`, null when nothing replaced the entry. Both ids now retired get theirs from the recorded merge.
- Creator texts cover the work only: no private facts. The minors boundary applies to all new words.
- Sources: Getty AAT and ULAN, Wikidata, the glossaries of 観光庁, 樂詞網 and Fashionpedia, each under the terms recorded in `research/`. A site that refused access earlier is not asked again.
- Not doing: prompt output, image tests, model recognition, bulk appliance or garment names, furniture other than the reviewed list, `sofa bed` and the words added under REQ-13; links from design styles to creators.

### Output and data, schema version 3

| place | change |
|---|---|
| `search` | `author_total` becomes `creator_total`; `matched_field` gains `role` |
| `show` | every record gains a word-level `verified_by`, null when unverified; `record.authors` becomes `record.creators`; a creator record adds `role`, a list of values each with `value`, the Chinese `label` and `verified_by`, and `created`, the latter with `names` and `visual_traits` of each entry; `originators`: list of `id`, `names`, `verified_by`, empty when none is recorded; `regional_forms` and `regional_form_of`: lists of `id`, `names`, `verified_by`, empty when none is recorded, where `verified_by` is that of the listed word itself; `record.regional_form_of` holds the stored links with their references, empty when there are none; `merged_into`: null, or `id` and `names` |
| `design` alone | `places`: list of `id`, `name`, `verified_total`, `unverified_total` |
| `design` with a place | `place`, `verified_total`, `unverified_total`, `results`: list of `id`, `names`, `has_record`, `verified_by`; unverified ones only with `--all` |
| errors | `unknown_place` adds `places`, list of `id` and `name` |

### Regional forms

- All four points are in: one shared entry per generic word with its regional differences, an own entry with own sources for each clearly different regional form, a link between them, and only generic words among the priority words or needed to group several of them. user-decided (2026-12-25).
- A generic text states only what holds in every region its sources cover. What holds in one region is told as a difference that names the region, or moves to the regional form.
- A regional form becomes an entry when a source describes a look or history of its own. It has record kind `terms`, passes the same research and check as a priority word, and otherwise stays unverified. Every generic word in the table passes them too, those that are no priority words included; `ek-006202` gains a `terms` record and keeps its id and names. A generic word whose shared look cannot be sourced is shown as 未查證 without that text and listed with the reason in the acceptance test report. A word that is no priority word never counts toward the 270 to 305 of REQ-4, also when it becomes verified. At most 20 words are added for this, generic ones included. They are counted apart from REQ-4 and REQ-5.
- The link is stored once, on the regional form, as `regional_form_of`: a list of ids of generic words, each a record value checked like a link in `created`. A source must describe the form as a kind of that generic thing. Only a checked link is stored, so the mark shown beside a linked word is always the mark of that word. The generic side is derived, as `originators` is. A regional form cannot have forms of its own, so no chains arise. agent-decided.
- `screen (furniture)`, `mirror stand` and `medicine chest` enter as generic words, because several priority words are their regional forms and no entry holds the generic sense. agent-decided.
- A generic word and a form may share a Chinese or Japanese name, such as 屏風. Each keeps the names its sources give; both are found by the name, and `show` tells them apart. agent-decided.
- The table is not exhaustive: every word of the two reviewed lists that a checked source describes as a regional kind of a generic word in the table is linked. A variant of a form, such as the single-column soban, is not linked again.
- The candidates below are proposals from general knowledge. Sources decide; a candidate or link without one is left out and listed with the reason in the acceptance test report. agent-decided.
- Regional questions about words held before, such as 屋頂 with the Japanese name 屋上 (`ek-002951`), are listed in the research notes and not changed. user-decided (2026-12-25).

| generic word | regional forms held or already planned | candidates to add |
|---|---|---|
| thatched roof | Gassho-zukuri | English thatched roof |
| stilt house | none | diaojiaolou, Malay stilt house |
| shophouse | machiya, arcade walkway qilou | Peranakan shophouse |
| living room | none | chanoma |
| coffee table | chabudai, kang table, soban | zataku |
| chaise longue | none | guifei ta |
| table lamp, floor lamp | andon | none |
| sideboard | Welsh dresser | none |
| canopy bed (`ek-006202`) | canopy bed (jiazichuang), alcove bed, moon-gate canopy bed, Taiwanese red canopy bed, Peranakan wedding bed, tester bed | none |
| screen (furniture), new | byobu, tsuitate, kicho, weiping, chaping, Coromandel screen, Irworobongdo | none |
| mirror stand, new | kyodai, gyeongdae, five-panel mirror stand, Taiwanese mirror box | none |
| medicine chest, new | kusuri-dansu, yakjang, Wanli medicine cabinet | none |
| rocking chair | Boston rocker | none |
| dome, bay window, bunk bed | none | none; differences noted where sources name them |

## Alternatives considered
- One entry per generic word holding the text of every region — a search for one region would show the look of the others.
- A link stored on both sides — two values to keep in step.
- Five new main categories — overlapped scene, objects and clothing; the user chose one.
- Design styles as families of `styles` — would mix how things look with how a picture is rendered, against Acceptance 3.
- Keeping `authors` beside a new domain for companies and inventors — the same name could sit in two places.
- Accepting the old names as aliases — no reader needs them.
- Copying a technique's effect into the inventor's record — two texts to keep in step.
- Importing all of AAT — the user chose about 1,250 words visible in a picture.

## Current state evidence
- Forward: `plugin/ekotoba/cli.py` `_parse` — `search`, `show`, `styles`, `sources` and `check` are the entry points; none lists design words
- Reverse: `plugin/skills/visual-vocabulary/SKILL.md` "Styles and authors" and its `references/styles-and-authors.md` tell agents to use `visual-authors`
- Error: `plugin/ekotoba/cli.py` `_show` answers a retired id with 這筆詞彙已移除 and no successor; an unknown domain gives `unknown_domain`
- Data: `plugin/data/visual-authors/author.jsonl` holds 1,217 authors with a record each in `plugin/data/records/authors.jsonl`; `plugin/data/retired.jsonl` holds two ids and nothing else
- Boundary: `docs/loom/intent/2026-12-25-expand-design-fields.md` "Out of scope" — stops before prompt output, image tests and bulk object names

## UI flows

### Asking the agent in chat

| case | what the user does | what they see |
|---|---|---|
| Success, a field | asks "有哪些室內設計風格" | verified styles, each with name and one line of traits, then how many unverified ones there are |
| Success, one word | asks "粗花呢長什麼樣子" | background, visible traits, 已查證 or 未查證, sources |
| Success, by description | asks "屋頂邊緣突出的那一圈叫什麼" | 簷口 with its other names, what it looks like and the mark |
| Success, unverified word | asks about one | the names and any source description, marked 未查證; an explanation by the agent is marked as its own |
| Success, furniture | asks "明代的圈椅長什麼樣子" | background, visible traits, mark and sources |
| Success, a generic word | asks "茅草屋頂長什麼樣子" | the shared look, the regional differences, then the regional forms by name |
| Success, a creator | asks "塞納菲爾德是誰" | role 發明者, the technique created and its visible effect, the mark and sources |
| Success, agent cannot run scripts | asks any of the above | the same kind of answer read from the files, with a note that it may be incomplete |
| Empty | asks for something not held | "資料集中找不到相符的詞" and the words tried; nothing is made up |
| In progress | waits | a short statement that the dataset is being searched |
| Error, dataset missing or damaged | asks anything | which file, and to rebuild, reinstall or update |

### Looking up directly by command, also offline

| case | what the user does | what they see |
|---|---|---|
| Success, overview | `ekotoba design` | 建築風格, 室內風格, 產品風格, 時尚風格, 造型與輪廓, 材質 and 表面處理, each with its number of verified and unverified words; exit 0 |
| Success, one field | `ekotoba design 建築風格`, or its id `architecture-style` | verified words, one per line: id, Chinese, Japanese and English name, mark; then "另有 N 個未查證；加上 --all 可看全部"; exit 0 |
| Success, whole field | `ekotoba design 建築風格 --all` | verified words, then unverified ones; exit 0 |
| Success, picture styles | `ekotoba styles` | as before; design styles that are no picture style do not appear; Art Deco appears in its family here and under `design` with the same id; exit 0 |
| Success, one word | `ekotoba show <id>` | names, places, 歷史背景, 視覺特徵, mark, sources with passages, as for a lighting term today; exit 0 |
| Success, creator | `ekotoba search 安藤忠雄 --domain visual-creators` | the matching creators, one per line, with the mark; exit 0 |
| Success, by role | `ekotoba search 建築師 --domain visual-creators` | the creators with that role, first 10, all with `--all`; exit 0 |
| Success, creator details | `ekotoba show <id>` | 角色, each role with 已查證 or 未查證, then the existing fields; for an inventor also 創造的技術 with name, id and visible effect; exit 0 |
| Success, a technique | `ekotoba show <id>` | as before, and 發明者 with name and id when one is recorded; exit 0 |
| Success, furniture | `ekotoba search 圈椅` | the entry with its names and mark; exit 0 |
| Success, a generic word | `ekotoba show <id>` of thatched roof | as for one word, then 地區版本, one per line with name, id and the mark of that word; exit 0 |
| Success, a regional form | `ekotoba show <id>` of Gassho-zukuri | as for one word, then 通用詞 with name, id and the mark of that word; exit 0 |
| Success, a named piece | `ekotoba show <id>` of the Wassily Chair | names, 歷史背景, 視覺特徵, mark, 設計者 with name and id, sources; exit 0 |
| Success, a designer | `ekotoba show <id>` of Marcel Breuer | 角色, then 設計的作品 with name, id and visible traits; exit 0 |
| Success, general search | `ekotoba search 達蓋爾` | words as before, then "另有 N 位創作者相符；加上 --domain visual-creators 可查看"; exit 0 |
| Merged id | `ekotoba show ek-008921` | "這筆詞彙已併入：<name>（<id>）；用 ekotoba show <id> 查看"; exit 1, as nothing is held under the old id |
| Empty | a search with no match | "找不到相符的詞" and a suggestion; exit 1 |
| In progress | runs any lookup | no progress line; the result is printed directly |
| Error, unknown field | `ekotoba design <unknown>` | "沒有這個設計分類" and the seven names; exit 2 |
| Error, old domain name | `--domain visual-authors` | "沒有這個領域" and the available ones, `visual-creators` among them; exit 2 |
| Error, dataset missing or damaged | runs any lookup | the file concerned and what to do; exit 2 |

Paths: the overview leads to a field, a field to a word by id, an inventor to the
technique and back, a designer to the piece and back, a generic word to its regional forms and back, and a merged id to its successor. Each error names the valid
values or the recovery step and leads back to the same lookup. No flow rewrites or
deletes the user's own corrections.
