# Styles, composition and lighting in the shared vocabulary — spec
intent: 2026-12-24-expand-style-composition-lighting@70966cc
confirmed-behavior: 2026-12-24 @6505868
pre-build-review: required — image-prompt and later skills read the new style and author records, so their shape is a shared contract that is costly to change

Terms: a **style** is an overall look: tone, material texture and way of drawing
space. Every word of the main category `style` is in one of three **groups**: a
**technique** names how a picture is made, a **style** in the narrow sense names a
recognisable overall look, and a **concept** names a theme, genre, idea or feeling
that can be shown in clearly different looks. Where a rule below speaks of styles
with families, traits and conditions, it holds for all three groups. A **family** is one of the six groups a style is browsed by. A **trait
text** says what is visible in a style, in an author's work, or when a
composition or lighting term is used. A **historical background** says how it came to look
that way: the materials, equipment, process, technical limits or historical
circumstances behind the visible traits. An **original name** is the name in the
language of the place of origin, when that is not Chinese, Japanese or English.
A trait text is **verified** when it was written from
at least two independent sources in at least two languages, the language of the
subject's place of origin first, and then checked against them separately by AI;
every other trait text is **unverified**. **Common styles** and **checked terms**
are two authored lists whose items must be verified. An **entry**, a **domain**
and the **lookup** mean what the spec of `2026-12-23-visual-vocabulary-dataset`
says.

## Requirements
REQ-1 — Styles by family
  WHEN the user asks for the styles of 攝影、影視、動畫、手繪與繪畫、印刷與平面 or 3D 與遊戲, the lookup shall list the verified styles of that family and the number of unverified ones, or on request all of them with verified ones first, and shall list a style that belongs to several families under each of them → Acceptance #1

REQ-2 — Historical background and traits of a style
  WHEN the user opens a style, the lookup shall show its historical background and then its trait text, both in Chinese, Japanese and English for a common style, and its original name where one is recorded → Acceptance #2

REQ-3 — Verified or not, with sources
  WHEN the user opens a style, the lookup shall mark its trait text 已查證 or 未查證, and shall show for a verified text the title, URL, language and retrieval date of each source with the short passage in the original language that supports the text, or a note that no passage could be kept, and for an unverified text the dataset it came from → Acceptance #3

REQ-4 — Necessary conditions
  WHERE a style has conditions without which the look is lost, the lookup shall show them under 必要條件 with the same 已查證 or 未查證 mark, and shall tell a style without such conditions (無) from one that was not assessed (未整理); the disposable-camera style shall show frontal on-camera flash → Acceptance #4

REQ-5 — Composition and lighting terms
  WHEN the user looks up a checked term by its Chinese, Japanese or English name, the lookup shall find its entry, which shall have a name and a verified trait text in all three languages; the checked terms shall include 三分法, 引導線, 對角線構圖, 框架式構圖, 負空間, 頂光, 底光, 逆光, 側光 and 三點式打光 → Acceptance #5

REQ-6 — Arrangement apart from work form
  The dataset shall keep words for how things are placed in the picture and words for the kind of work the picture is in two different subcategories: 三分法, 負空間 and 左右對稱 shall be in the first, and 封面, 四格漫畫 and 海報 in the second → Acceptance #6

REQ-7 — Existing entries stay
  WHEN the expanded dataset is built, every entry id held before the change shall still open the same word, and every name, synonym and tag that found it before shall still find it, except a name or synonym corrected under REQ-10 → Acceptance #7

REQ-8 — Common styles verified, the rest marked
  The dataset shall hold between 140 and 160 common styles whose historical background, trait text, families, necessary conditions and named authors are all verified, and shall mark every other style 未查證; a missing Chinese or Japanese name shall be shown as （無資料） and the style shall still be found by its English name → Acceptance #8

REQ-9 — Authors
  WHEN the user looks up an author by a recorded name in the author domain, the lookup shall find the author and show the trait text of the work with its 已查證 or 未查證 mark and sources; a search without a domain shall not mix authors into its results but shall say how many authors match; every author named in a common style shall be verified → Acceptance #9

REQ-10 — Corrected synonyms
  WHEN verification finds that a name or synonym of lens flare, blue hour, golden hour, blueprint, cyanotype or lithography names something else, the entry shall no longer hold it as a name or synonym, nor hold another one that contains it unless that one was itself found correct; each one found correct shall still find its word, and any other one that stays unsettled shall be kept and marked 未確認; 藍調時刻 shall find blue hour if the sources support it → Acceptance #10

REQ-11 — Techniques, styles and concepts
  WHEN the user asks for the techniques, styles or concepts, of all families or of one, the lookup shall list only the words of that group; WHEN the user opens a style, it shall show the techniques the style habitually uses with the 已查證 or 未查證 mark, and （無資料） when none is recorded; WHEN the user opens a technique, it shall show the styles recorded as using it; every recorded technique of a common style shall be verified → Acceptance #11

## Design decision
- Styles stay in `visual-basics`, as the earlier intent requires, in the subcategories of 畫風與質感, with three new ones: `style/look` for an overall look that is neither a movement nor a period, `style/concept`, and `style/motion` for techniques of animation, shooting and editing that show only when the picture moves. A style that already has an entry, such as 水彩, keeps its id and its place. agent-decided: a consumer limited to `visual-basics` gets every style, and no second domain needs references.
- The group follows from the subcategory: `medium`, `line`, `brushwork`, `colouring`, `effects`, `finish` and `motion` are techniques; `movement`, `period` and `look` are styles; `concept` is the concepts. user-decided (2026-12-24: 「大框架可以沿用美術界使用的做法 細分可能就不用」, 「同意，加上 concept」). Cataloguing standards of the Getty keep technique and style apart; `look`, `concept` and the finer division are this project's own and are described so in the catalogue. A word used in its own right in two senses, such as 像素畫, has one main place and a secondary one, and is listed in both groups; a style that merely uses a technique has none for it.
- Placement is tested in this order: a movement, school or tradition named in art history is a style; a word whose pictures may differ clearly in line, colour and surface and share only a theme or feeling is a concept; a word that names an operation, material or single treatment is a technique; any other overall look is a style. A kind of finished object, such as a menu, goes to `composition/work-form`. The words now in 畫風與質感 are placed by the same test, so 科幻 and 賽博龐克 become concepts; ids and names stay.
- `techniques` holds entry ids of techniques, not texts, so one technique has one name; a missing technique is added as an entry first, however few styles use it (user-decided 2026-12-24: 「我覺得都先全部加進去吧」), unverified and found by its English name until a source gives others. `style/motion` is user-decided too (2026-12-24: 「同意，新增 style/motion」), so that a prompt for a still picture can leave it out; a motion technique that also shows in one still has `style/effects` as a secondary place. Only motion techniques that a style uses are added, no wider set of animation or editing terms. The list of styles using a technique is derived by the lookup, never stored. Defining and merely usual techniques are not told apart: judges disagreed on them. user-decided for both (2026-12-24: 「同意，更新規格並開始套用」). For a common style each link is verified like a named author; for others only techniques named in the source text are linked, unverified. Lighting, framing and setting stay conditions.
- Authors form the new domain `visual-authors` in its own folder, category `author`, with subcategories by field: `fine-art`, `photography`, `film`, `animation`, `comics`, `illustration`, `graphic-digital`. pinned by Constraints for the separate files; agent-decided for the domain form. The earlier promise that adding a domain leaves limited queries unchanged applies to this domain; new entries in `visual-basics` may appear in its results.
- Everything new about a style, an author or a term sits in a **record**, apart from the entry and joined by `id`. Entry fields keep their schema and meaning, and the entry's own descriptions remain source originals. The researched text is a separate field written by AI and labelled so; it therefore replaces no source text and translates none, and the earlier boundary on descriptions stands. agent-decided.
- 已確認 and 已查證 are separate facts. `confirmed` keeps covering entry fields only; `verified_by` exists only on record values and never changes `confirmed`. For an entry with a record, lists show the 已查證 or 未查證 mark of its trait text in place of the confirmation state; the detail view shows both, each beside its own value. A record value that the user corrected has `verified_by` `user`, needs no references or check, passes the build gate, and shows 人工修正 instead of the AI wording.
- Core for the AI confirmation of entry fields: as before, except that entries of the main category `style` that this change adds count only when they are common styles or techniques of one; checked terms and authors named in common styles are added. Other new entries stay unconfirmed. This narrows the earlier rule that all style entries are confirmed, as the new Constraints ask for unverified styles. An unsettled synonym is listed in an authored file, stays unconfirmed, and is exempt from the build failure on unconfirmed core fields.
- A value in a record is verified by AI only when the stored check matches a hash of the value together with its references, and its references include at least two independent sources in at least two languages and one in the origin language. When no usable source in the origin language exists, the check records the reason and the detail view shows it. A changed text or reference makes the value unverified. The `conditions` of a common style may not be null; an empty list needs a stored check but no references. The build fails while a common style, an author it names, or a checked term has an unverified record value.
- The historical background is a field of its own, `historical_background`, shown before the traits. user-decided for the name (2026-12-24: 「用 historical_background」) and that it is given (2026-12-24: 「特徵敘述只是單純敘述視覺 沒有先敘述為何會產生那種視覺效果的歷史因素」); and that it stands apart from the traits, because `image-prompt` writes the visible traits into a prompt and the history would only disturb it, while a person choosing a style reads both. It explains how the look or the technique arose and names the visible result; general history without one is left out. It is never called `background` alone, which means the area behind the subject in this dataset. Common styles must have a verified one. Composition and lighting terms are always researched for one, such as where a rule or a lighting pattern comes from, as the user expects them to have it at times; it stays empty when sources tell nothing. Authors have it where sources explain the look, covering working methods only. Unverified styles have none.
- Whether a style is analogue or digital is no field. user-decided (2026-12-24: 「同意，刪除 analogue_digital 並修改驗收條件」): the historical background and the traits already tell it, and the value was hard to judge for looks made both ways. The list of common styles still covers both.
- Labels: 視覺特徵, 歷史背景, 畫風大類, and 來源說明 for the source descriptions of an entry. user-decided (2026-12-24: 「名稱都改」).
- The disposable-camera condition 近距離的正面閃光 is a user correction and shows 人工修正, because the pages read support close range but not "frontal". user-decided (2026-12-24: 「即可拍保留正面閃光並標人工修正」).
- The original name serves research and checking, is shown, and is found by a search like a synonym. user-decided (2026-12-24: 「原文名稱應該要加（作為查證用）」). It is recorded only from a page in that language which uses it for this subject, never translated back by AI. agent-decided: that one page and a stored check suffice, since pages in a second language rarely show it; a missing one is shown as （無資料） and does not stop the build, an unverified one on a common style, a checked term or a named author does.
- What is checked for each value: `visual_traits`, `historical_background` and `conditions`, every statement, and that the page makes it at the same scope (one work, one region or period, or the whole style); `families`, that sources show the look used in that medium, mapped by a written rule per family; `authors`, that sources connect the author with the style. agent-decided: the six families are this project's grouping, so the sources support the use, not the label.
- Independence: language versions of one article that translate each other, and pages that copy one another, count as one source. A text that cannot meet the rule stays unverified with the reason recorded; a common style that fails is replaced by another. The rule itself is pinned by Constraints; the minimum of two is agent-decided and was told to the user.
- Researched trait texts, historical backgrounds and conditions are written in Traditional Chinese, Japanese and English from the sources read, with no copied passages beyond names and terms, and every language version is checked against the sources. English is included because image prompts use it. user-decided for Japanese (2026-12-24: 「特徵敘述也加上日文版」); agent-decided that conditions follow. Unverified styles and authors keep their English original only.
- `source_quotes` keeps, for each page behind the traits, historical background or conditions, the one or two sentences that support them, in the language of the page and never translated. user-decided (2026-12-24: 「我怕翻譯會造成資訊被扭曲」, 「好 新增 source_quotes」). The written texts stay as they are and are what a prompt uses; a quote is evidence. agent-decided: a quote is at most 300 characters and is stored only when a program finds it word for word in the text of the page, because quotes repeated by a model may be altered; a page that cannot be read so, or forbids reuse, keeps its link with a reason instead, and this does not stop the build. No quote comes from pixiv, the Danbooru wiki or 《画风图鉴》. Quotes stand outside the hash of a check, since they add evidence and change no statement.
- `source_paraphrase` keeps, for a page that explicitly forbids quoting or reprinting, one or two sentences that restate the supporting passage in the language of that page. user-decided (2026-12-24: 「收錄，只排除明文禁止引用的網頁」, 「同意，加進這一輪，新增 source_paraphrase」). A general notice such as "all rights reserved" is no ban; a ban in the site terms, or a notice that reprinting needs permission, is one, unless the terms allow lawful quotation. A paraphrase is evidence of weaker value than a quote, so it has its own field and is always shown as a paraphrase. It keeps numbers, dates, names, causes and hedges, adds nothing, and has its own sentence structure; where that cannot be done without loss, only the link and the reason remain. A site that forbids use by AI gets none. agent-decided: at most 300 characters; it enters the dataset only when a second AI compared this exact text with the page and found it both faithful and not too close in wording; a missing one does not stop the build.
- Research and check are separate agent runs. The checker receives the text and the URLs, not the writer's notes, and answers per statement: supported, unsupported or unreadable. A statement that is not supported is removed or rewritten and checked again. Results are stored as input files; the build makes no model call.
- Unverified styles and authors come from comfyui-stylebook (MIT) at a pinned commit, English text as published. Its files are parsed as text, never imported or executed. Families and conditions for these styles are judged by AI and marked AI-made and unverified. Chinese and Japanese names are filled only from a source with a reviewed match, such as Wikidata (CC0). A stylebook style that names a theme goes to `style/concept`; one that names an object, garment, scene, camera device or light goes to the category that fits it, as an ordinary word with a term record; one that has an entry already is matched to it. Only duplicates and excluded content are left out and listed with the reason, so every style of that source is accounted for. user-decided (2026-12-24: 「有些詞彙比較像是抽象概念 不是直接的畫風區分 但是我認為還是有用處」).
- `handraw-style` is not used: it requires a displayed credit, and the common styles are researched anyway. 《画风图鉴》 supplies gap checks and search leads only; none of its text or prompts is stored, research records included, and a lead counts only after another source supports it. The second is pinned by Constraints.
- The list of common styles is authored: each family has at least 15, analogue and digital looks both occur where the family has both, and Taiwan, Hong Kong, China, Japan and Korea are represented. The list of checked terms is authored too and may include existing entries; each item must have a name in all three languages. agent-decided: reversible.
- Lighting angle, camera angle, layout and colour arrangement are never style traits; where a style depends on one, it is a condition. pinned by Constraints.
- `composition/layout` is retired. `composition/arrangement` holds how things are placed in the picture; `composition/work-form` holds the kind of work or page the picture is. Its 72 entries are reassigned one by one, to these two or to an existing subcategory that fits better, such as `composition/framing` for 頭部被截斷. No main category is added. New lighting directions go to `light-colour/direction`.
- Matches between existing entries and new styles or terms come from a reviewed mapping, never from an automatic name match. agent-decided: one meaning stays one entry.
- Search order is unchanged. Trait texts are searched at the level of descriptions. A name found exactly keeps its place, because entries without a usage count follow counted ones of the same level.
- Source removal: every record input states `derived_from`. Removing a source removes its texts and the AI judgements derived from it, and references to it. A style left without families or traits loses its record and leaves family lists, any other record left without traits is dropped, and links to a removed author are dropped too; the entries follow the existing rule. The researched texts have the register id `ekotoba-research`; their references are pages, not register sources.
- The minors boundary applies to all new names and texts through the existing rules and a review of what they flag. Author records describe the work only: no biography, health, opinions or private facts.
- Synonym corrections cover `ek-000774`, `ek-006545`, `ek-006489`, `ek-006488`, `ek-006562` and `ek-006599`, their names and synonyms in all three languages, and the Chinese synonyms of `ek-000856`, through the existing corrections file and under the same source rule. A word that sources use for two of these entries stays on both. A hit through a description or trait text is allowed: it shows the text that matched. user-decided: correct the suspect synonyms in this change; agent-decided: the entries.
- The visual-vocabulary skill learns the new command, the author domain, the marks, the exit code rule for author-only matches, and the fallback for agents that cannot run scripts.
- Not doing: prompt output, image tests, storyboard, manga or animation-production terms beyond light and composition, a list of works, a review of any other existing synonyms.

### Record, schema version 2

Entry records are unchanged. Records are JSON Lines, sorted by `id`, in
`records/styles.jsonl`, `records/terms.jsonl` and `records/authors.jsonl`; the
catalogue names each file and its kind in `record_files`, and the family ids with
their names in `families`; each subcategory of `style` names its `group`. The manifest covers them.

| field | in | type | null or empty |
|---|---|---|---|
| `id` | all | id of the entry | never null |
| `common` | styles | boolean, true for a common style | never null |
| `families` | styles | one record value holding a list of family ids | never empty |
| `visual_traits.zh`, `.ja`, `.en` | all | record value holding text | null when no text; at least one is filled |
| `historical_background.zh`, `.ja`, `.en` | all | record value holding text | null when no text; filled in all three languages or in none |
| `original_name` | all | record value holding text, with one more field `language`, a code such as `ko` | null when the origin language is Chinese, Japanese or English, or none was found |
| `conditions` | styles | object with `zh`, `ja` and `en`, each a record value holding a list of texts | null: not assessed; an empty list: none |
| `techniques` | styles | list of record values, each holding the entry id of a technique | empty when none is recorded |
| `authors` | styles | list of record values, each holding an author entry id | empty when none is named |
| `source_quotes` | all | list of objects with `field` (`visual_traits`, `historical_background` or `conditions`), `url`, `language`, `quote` and `reason`; `url` is among the references of that field | empty when nothing was collected; exactly one of `quote` and `reason` is null |
| `source_paraphrase` | all | list of objects with `field`, `url`, `language` and `text`; the `source_quotes` of the same entry hold a row with the same `field` and `url` whose `reason` is `reuse not allowed` | empty when nothing was collected |

A **record value** holds `value`, `source`, `origin` (`source`, `ai` or
`manual`), `verified_by` (`ai`, `user` or null; null means unverified),
`references` (filled when `verified_by` is `ai`, except for an empty list) and
`origin_language_note` (text or null). A **reference** holds `title`, `url`,
`language` and `retrieved`. Family ids: `photography`, `film-tv`, `animation`,
`drawing-painting`, `print-graphic`, `3d-games`.

### Output of the lookup with `--json`

| command | added fields |
|---|---|
| all | `schema_version` is 2; every version 1 field keeps its meaning |
| `search` | `author_total`: matching authors left out of `results`, 0 when the search is limited to a domain; in each result `verified_by` of the trait text, and `has_record`, which tells unverified from no record |
| `show` | `record`: the record as stored, or null; in `authors` and `techniques` each item also has the `names` of its entry; `used_by` of a technique: list of `id`, `names`, `verified_by` |
| `styles` without a family | `families`: list of `id`, `name`, `verified_total`, `unverified_total` |
| `styles` with `--group` | `group`, `family` (null without a family), `verified_total`, `unverified_total`, `results`; without a family every word of the group is covered, those without a style record counting as unverified; with one, `without_family` counts the words of the group that have no family |
| `styles` with a family | `family`, `verified_total`, `unverified_total`, `results`: list of `id`, `names`, `families`, `has_record`, `verified_by`; unverified ones only with `--all` |

`search` exits 0 when `total` or `author_total` is above 0, so `total` may be 0
with exit code 0. An unknown family gives the error `unknown_family` with
`families`. A family is accepted by its Chinese name or its id.

## Alternatives considered
- Only the verified styles in this change — smaller, but the user chose to include both.
- A separate domain for styles — contradicts the earlier placement in `visual-basics` and hides new styles from consumers limited to it.
- History inside the trait text — one text to read, but every prompt would have to separate history from what is visible.
- Full Korean, French and other language versions — mostly empty or AI-translated fields; one original name keeps the useful part.
- Trait texts as entry descriptions — mixes AI-written text with source originals and entangles two kinds of check.
- A tree of family, style and tweak — a style with several families would need copies.
- Translating all unverified texts into Chinese in the dataset — about 650 AI translations nobody checked; the agent can explain a text in the chat and mark that as its own.
- Technique, meaning and idea as separate properties of every word — closer to theory, but about 1,500 judgements and harder to browse; a secondary place covers the words that are both.
- Authors in ordinary results — over a thousand names and descriptions would crowd out vocabulary.

## Current state evidence
- Forward: `plugin/ekotoba/cli.py` `_parse` — `search`, `show`, `check` and `sources` are the entry points; none browses a group
- Reverse: `plugin/skills/visual-vocabulary/SKILL.md` "Commands" calls the lookup; `docs/loom/intent/2026-12-23-image-prompt-v1.md` Constraints depends on this change
- Error: `plugin/ekotoba/dataset.py` `_check_entry` rejects a malformed entry as a damaged dataset; `pipeline/build.py` `_confirm` refuses an AI confirmation outside the core
- Data: `plugin/data/visual-basics/composition.jsonl` holds 72 `composition/layout` entries, mostly work forms; `light-colour.jsonl` holds 5 `light-colour/direction` entries; `style.jsonl` holds 278 entries
- Boundary: `docs/loom/intent/2026-12-24-expand-style-composition-lighting.md` Out of scope — stops before prompt output and image tests

## UI flows

### Asking the agent in chat

| case | what the user does | what they see |
|---|---|---|
| Success, a family | asks "有哪些攝影畫風" | verified styles first, each with name and one line of traits, then how many unverified ones there are |
| Success, techniques | asks "普普藝術慣用什麼技法" or "哪些風格會用網點" | the recorded techniques, or the styles recorded as using it, with the marks |
| Success, one style | asks "即可拍是什麼感覺" | why it looks that way, traits, necessary conditions, 已查證 or 未查證, sources |
| Success, unverified style | asks about one | the recorded English text, marked 未查證, with the agent's explanation in the user's language marked as its own |
| Success, an author | asks "新海誠的畫面有什麼特徵" | the visible traits of the work, the mark and the sources |
| Success, composition or light | asks "光從頭頂打下來叫什麼" | 頂光 with its Japanese and English names, what it looks like, the mark and the sources |
| Success, agent cannot run scripts | asks any of the above | the same kind of answer read from the files, with a note that results may be incomplete |
| Empty | asks for a style or author that is not held | "資料集中找不到相符的詞" and the words tried; nothing is made up |
| In progress | waits | a short statement that the dataset is being searched |
| Error, dataset missing or damaged | asks anything | which file, and what to do: rebuild in the repository, or reinstall or update the plugin elsewhere |

### Looking up directly by command, also offline

| case | what the user does | what they see |
|---|---|---|
| Success, families | `ekotoba styles` | the six families, each with its number of verified and unverified styles; exit 0 |
| Success, one family | `ekotoba styles 攝影` | the verified styles, one per line: id, Chinese name, Japanese name, English name, mark; then "另有 N 種未查證；加上 --all 可看全部"; exit 0 |
| Success, whole family | `ekotoba styles 攝影 --all` | verified styles, then unverified ones; exit 0 |
| Success, one group | `ekotoba styles 攝影 --group 技法` | only the techniques of that family; `--group` takes 技法, 風格 or 概念 or their ids, and works without a family too, then covering words without a family; exit 0 |
| Success, a technique | `ekotoba show <id>` | as for a style, and 慣用此技法的風格 with id and name of each; exit 0 |
| Success, one style | `ekotoba show <id>` | all existing fields, then original name with its language, families (畫風大類), historical background (歷史背景), traits (視覺特徵), necessary conditions ("無" when there are none, "未整理" when not assessed), usual techniques (慣用技法), authors, each with "已查證（AI 依來源核對）", "人工修正" or "未查證", the sources, each with its passage under 來源原句, or a paraphrase under 來源改寫（非原文） when the page forbids reprinting, or "（無原句：reason）" when neither exists, and a note when no source in the origin language was usable; exit 0 |
| Success, general search | `ekotoba search 水彩` | vocabulary and styles as today; when authors match too, "另有 N 位作者相符；加上 --domain visual-authors 可查看"; exit 0 |
| Success, author | `ekotoba search 新海誠 --domain visual-authors` | the matching authors, one per line, with the mark; exit 0 |
| Only authors match | `ekotoba search 新海誠` | no vocabulary result, and the line that says how to see the matching authors; exit 0 |
| Success, output for other skills | any of these with `--json` | the same facts as structured data; same exit codes |
| Success, corrected synonym | looks up a name or synonym that verification found wrong | the word is no longer listed under that name; the word it really names is listed if held; exit 0, or 1 when nothing matches |
| Empty | a search with no match at all | "找不到相符的詞" and a suggestion; exit 1 |
| In progress | runs any lookup | no progress line; the result is printed directly |
| Error, unknown family | `ekotoba styles <unknown>` | "沒有這個畫風大類" and the six names; exit 2 |
| Error, unknown group | `ekotoba styles --group <unknown>` | "沒有這個分組" and the three names; exit 2 |
| Error, dataset missing or damaged | runs any lookup | the file concerned and what to do; exit 2 |

Paths: families lead to a family's list, a list leads to one style by id, and a
style leads to its authors by id; an unknown family leads back to the six names;
a missing or damaged dataset leads to a rebuild or reinstall and then back to the
same lookup. No flow rewrites or deletes the user's own corrections.
