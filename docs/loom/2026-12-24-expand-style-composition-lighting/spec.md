# Styles, composition and lighting in the shared vocabulary — spec
intent: 2026-12-24-expand-style-composition-lighting@cf6e837
confirmed-behavior: 2026-12-24 @6ba47a3
pre-build-review: required — image-prompt and later skills read the new style and author records, so their shape is a shared contract that is costly to change

Terms: a **style** is an overall look: tone, material texture and way of drawing
space. A **family** is one of the six groups a style is browsed by. A **trait
text** says what is visible in a style or an author's work. A trait text is
**verified** when it was written from at least two independent sources in at least
two languages, the language of the subject's place of origin first, and then
checked against them separately by AI; every other trait text is **unverified**. **Common
styles** are the listed styles whose texts must be verified. An **entry**, a
**domain** and the **lookup** mean what the spec of
`2026-12-23-visual-vocabulary-dataset` says.

## Requirements
REQ-1 — Styles by family
  WHEN the user asks for the styles of 攝影、影視、動畫、手繪與繪畫、印刷與平面 or 3D 與遊戲, the lookup shall list the styles of that family, verified ones first, and shall list a style that belongs to several families under each of them → Acceptance #1

REQ-2 — Traits and era of a style
  WHEN the user opens a style, the lookup shall show its trait text and exactly one of 類比, 數位 or 兩者皆可 → Acceptance #2

REQ-3 — Verified or not, with sources
  WHEN the user opens a style, the lookup shall mark its trait text 已查證 or 未查證, and shall show for a verified text the title, URL, language and retrieval date of each source, and for an unverified text the dataset it came from → Acceptance #3

REQ-4 — Necessary conditions
  WHERE a style has conditions without which the look is lost, the lookup shall show them under 必要條件 with the same 已查證 or 未查證 mark; the disposable-camera style shall show frontal on-camera flash → Acceptance #4

REQ-5 — Composition and lighting terms
  WHEN the user looks up a common composition method or lighting direction by its Chinese, Japanese or English name, the lookup shall find its entry, which shall have a name in all three languages and a verified description; 三分法, 引導線, 對角線構圖, 框架式構圖, 頂光 and 底光, and their Japanese and English names, shall each be found → Acceptance #5

REQ-6 — Arrangement apart from work form
  The dataset shall keep words for how a picture is arranged, such as 負空間 and 三分法, and words for the form of a work, such as 封面 and 四格漫畫, in two different subcategories, and no entry shall have both as its main place → Acceptance #6

REQ-7 — Existing entries stay
  WHEN the expanded dataset is built, every entry id held before the change shall still open the same word, and every name, synonym and tag that found it before shall still find it, except a synonym corrected under REQ-10 → Acceptance #7

REQ-8 — Common styles verified, the rest marked
  The dataset shall hold between 140 and 160 common styles whose filled trait text, era, families and necessary conditions are all verified, and shall mark every other style 未查證; a missing Chinese or Japanese name shall be shown as （無資料） and the style shall still be found by its English name → Acceptance #8

REQ-9 — Authors
  WHEN the user looks up an author by a recorded name in the author domain, the lookup shall find the author and show the trait text of the work with its 已查證 or 未查證 mark and sources; a search without a domain shall not mix authors into its results but shall say how many authors match; every author named in a common style shall be verified → Acceptance #9

REQ-10 — Corrected synonyms
  WHEN the user looks up a synonym that verification found wrong for 鏡頭光暈, 華燈初上 (blue hour), 魔術光 (golden hour), 藍圖, 藍曬法 or 石版印刷, the lookup shall not return that word through it, and each synonym found correct shall still find its word → Acceptance #10

## Design decision
- Two new domains beside `visual-basics`: `visual-styles` and `visual-authors`, one folder each. Existing limited queries keep their results, and authors are separate files, as pinned by Constraints. agent-decided for the domain form.
- One meaning stays one entry. A style that already has an entry, such as 水彩, keeps its id and home domain and is referenced from `visual-styles`; its style record is joined by id. A new style gets a new id. Matches between existing entries and styles come from a reviewed mapping, never from an automatic name match. agent-decided: duplicates would answer the same word twice, and REQ-7 needs stable ids.
- Style record, keyed by entry id: `families` (one or more of `photography`, `film-tv`, `animation`, `drawing-painting`, `print-graphic`, `3d-games`), `era` (`analogue`, `digital`, `both`), `traits` and `conditions` per language, `authors` (entry ids), `common` (boolean). Author record: `traits` per language and `fields`. Every one of these values, except `common`, has the usual `source`, `origin` and `confirmed_by`, plus `verified` and `references`. Schema version 2 adds fields only; every version 1 field keeps its meaning. agent-decided: image-prompt must read the marks without parsing text.
- `references` is a list of `title`, `url`, `language`, `retrieved`. `verified` is true only when at least two independent references in at least two languages exist and a stored check matches the hash of the value; a changed value becomes unverified. The build fails while a common style, an author named by one, or a new composition or lighting entry has an unverified filled value. agent-decided: same rule as the existing confirmations.
- `已查證` means checked by AI against sources; the detail view says so. A person's confirmation remains visible through `confirmed_by`. agent-decided: principle 2 requires the true basis to be visible.
- Trait texts for verified items are original wording in Traditional Chinese and English, written from the sources read, with no copied passages beyond names and terms. Sources in the language of the style's origin or the author's native language come first; a text that cannot meet the two-source, two-language rule stays unverified with the reason recorded, and a common style that fails it is replaced by another. Language versions of one article that translate each other, and pages that copy one another, count as one source. These source rules are pinned by Constraints. English is written too because image prompts use it; this is not a translation of a source text, so the earlier no-translation boundary stands.
- Research and check are separate agent runs. The checker receives the text and the URLs, not the writer's notes, and answers per statement: supported, unsupported or unreadable. A statement that is not supported is removed or rewritten and checked again. Records are stored as input files; the build makes no model call.
- Unverified styles and all unverified authors come from comfyui-stylebook (MIT) at a pinned commit, English text as published. Its data files are parsed as text, never imported or executed. Families, era and conditions for them are judged by AI and marked AI-made and unverified. The Chinese and Japanese names are filled only from a source with a reviewed match, such as Wikidata (CC0). A stylebook style that fits no family, describes an object instead of a look, or duplicates another is left out and listed with its reason; so every one of the source's styles is accounted for. agent-decided within the confirmed scope of about 650.
- Styles whose sources of wording are other open datasets are not mixed in: `handraw-style` requires a displayed credit, and the common styles are researched anyway. agent-decided: less attribution duty for no missing requirement.
- 《画风图鉴》 supplies gap checks and search leads only. No text or prompt of it is stored, including in research records; a lead counts only after another source supports it. pinned by Constraints.
- The list of common styles is an authored input: each family has at least 15, analogue and digital both occur wherever the family has both, and regional looks (Taiwan, Hong Kong, China, Japan, Korea) are represented. agent-decided: reversible, and the user can add or remove a style later.
- Lighting angle, camera angle, layout and colour arrangement are never style traits; where a style depends on one, it is a condition. pinned by Constraints.
- `composition/layout` is split into `composition/arrangement` and `composition/work-form`; its entries are reassigned one by one and the old subcategory id is retired. No main category is added or removed. New lighting directions go to `light-colour/direction`. agent-decided: a subcategory satisfies Acceptance 6 at the lowest cost.
- Search order is unchanged; trait texts are searched as descriptions. Styles without a usage count come after counted entries of the same match level, so exact existing hits keep their place.
- The minors boundary applies to all new texts and names through the existing rule file and a review of what it flags. Author records describe the work only: no biography, health, opinions or private facts.
- The visual-vocabulary skill learns the new command, the two domains, the marks, and the fallback for agents that cannot run scripts.
- Not doing: prompt output, image tests, storyboard, manga or animation-production terms beyond light and composition, a list of works, a review of any other existing synonyms.
- Synonym corrections cover entries `ek-000774`, `ek-006545`, `ek-006489`, `ek-006488`, `ek-006562` and `ek-006599`, through the existing corrections file and under the same source rule. A synonym is removed only when the sources show that it names something else; one that sources use for both words, or that stays unsettled, is kept. The evidence is stored with the research records. user-decided: correct the suspect synonyms in this change; agent-decided: the entries, taken from the suspect terms found.

## Alternatives considered
- Only the verified styles in this change — smaller, but the user chose to include both.
- All styles inside `visual-basics/style` — changes the ranking of existing limited queries and mixes looks with single techniques.
- A tree of family, style and tweak — a style with several families would need copies.
- Copying a verified flag onto the whole entry — hides which text was checked.
- Translating all unverified texts into Chinese in the dataset — about 650 AI translations nobody checked; the agent can explain a text in the chat and mark that as its own explanation.
- Authors in ordinary results — over a thousand names and descriptions would crowd out vocabulary.

## Current state evidence
- Forward: `plugin/ekotoba/cli.py` `_parse` — `search`, `show`, `check` and `sources` are the entry points; none browses a group
- Reverse: `plugin/skills/visual-vocabulary/SKILL.md` "Commands" calls the lookup; `docs/loom/intent/2026-12-23-image-prompt-v1.md` Constraints depends on this change
- Error: `plugin/ekotoba/dataset.py` `_check_entry` rejects a malformed record as a damaged dataset
- Data: `plugin/data/visual-basics/composition.jsonl` holds 72 `composition/layout` entries, mostly work forms; `light-colour.jsonl` holds 5 `light-colour/direction` entries; `style.jsonl` holds 278 entries
- Boundary: `docs/loom/intent/2026-12-24-expand-style-composition-lighting.md` Out of scope — stops before prompt output and image tests

## UI flows

### Asking the agent in chat

| case | what the user does | what they see |
|---|---|---|
| Success, a family | asks "有哪些攝影畫風" | verified styles first, each with name and one line of traits, then how many unverified ones there are |
| Success, one style | asks "即可拍是什麼感覺" | traits, 類比 or 數位, necessary conditions, 已查證 or 未查證, sources |
| Success, unverified style | asks about one | the recorded English text, marked 未查證, with the agent's explanation in the user's language marked as its own |
| Success, an author | asks "新海誠的畫面有什麼特徵" | the visible traits of the work, the mark and the sources |
| Success, composition or light | asks "光從頭頂打下來叫什麼" | 頂光 with its Japanese and English names and meaning |
| Success, agent cannot run scripts | asks any of the above | the same kind of answer read from the files, with a note that results may be incomplete |
| Empty | asks for a style or author that is not held | "資料集中找不到相符的詞" and the words tried; nothing is made up |
| In progress | waits | a short statement that the dataset is being searched |
| Error, dataset missing or damaged | asks anything | which file, and what to do: rebuild in the repository, or reinstall or update the plugin elsewhere |

### Looking up directly by command, also offline

| case | what the user does | what they see |
|---|---|---|
| Success, families | `ekotoba styles` | the six families, each with its number of verified and unverified styles; exit 0 |
| Success, one family | `ekotoba styles 攝影` | the verified styles, one per line: id, Chinese name, Japanese name, English name, era, mark; then "另有 N 種未查證；加上 --all 可看全部"; exit 0 |
| Success, whole family | `ekotoba styles 攝影 --all` | verified styles, then unverified ones; exit 0 |
| Success, one style | `ekotoba show <id>` | all existing fields, then families, era, traits, necessary conditions or "無", authors, "已查證（AI 依來源核對）" or "未查證", and the sources; exit 0 |
| Success, general search | `ekotoba search 水彩` | vocabulary and styles as today; when authors match too, "另有 N 位作者相符；加上 --domain visual-authors 可查看"; exit 0 |
| Success, author | `ekotoba search 新海誠 --domain visual-authors` | the matching authors, one per line, with the mark; exit 0 |
| Only authors match | `ekotoba search 新海誠` | no vocabulary result, and the line that says how to see the matching authors; exit 0 |
| Success, output for other skills | any of these with `--json` | the same facts as structured data; same exit codes |
| Success, corrected synonym | `ekotoba search 漏光`, if verification finds it wrong for 鏡頭光暈 | 鏡頭光暈 is no longer listed through it; other words that 漏光 names are listed if held; exit 0, or 1 when nothing matches |
| Empty | a search with no match at all | "找不到相符的詞" and a suggestion; exit 1 |
| In progress | runs any lookup | no progress line; the result is printed directly |
| Error, unknown family | `ekotoba styles <unknown>` | "沒有這個大類" and the six names; exit 2 |
| Error, dataset missing or damaged | runs any lookup | the file concerned and what to do; exit 2 |

Paths: families lead to a family's list, a list leads to one style by id, and a
style leads to its authors by id; an unknown family leads back to the six names;
a missing or damaged dataset leads to a rebuild or reinstall and then back to the
same lookup. No flow rewrites or deletes the user's own corrections.
