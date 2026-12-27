# Complete modern clothing vocabulary from a fashion book and the web — spec
intent: 2026-12-28-complete-modern-clothing-words@c1f1b5f
confirmed-behavior: 2026-12-28 @e32d9d5
pre-build-review: not-required — words and texts are added in existing categories, commands and record shapes; no format, contract or existing user data changes

Terms: **the book** is イラストレーターのための 現代ファッション大図鑑 (KADOKAWA, 2023). A **style** is one of
its 54 ways of dressing, such as アメカジ, or one of the same kind from another source. An **item**
is a garment, bag, shoe, small accessory or piece of jewellery. A **clothing word** is a style,
an item, a pattern, a material or a silhouette. A name is **generic** when a source other than the
book uses it for the same thing; a **one-off name**, such as 2連バックルベルトスカート, only joins
features of one drawing. The **chosen lists** are ready-made datasets and lists of modern
clothing, fixed in the research notes before words are taken from them. A **common word** is a
generic clothing word that stands in at least two of the chosen lists. **Verified**,
**unverified**, **record**, **entry** and **lookup** mean what the specs of the earlier changes say.

## Requirements
REQ-1 — The book is covered
  Every style and every named item, pattern, material and silhouette in the book shall have an outcome in the review list: added, already held with its id, or left out with a reason, where a one-off name also lists the held words it consists of; the dataset shall hold every word marked as added → Acceptance #1

REQ-2 — Common words that the book lacks
  WHEN the user searches a common word or style that only the other sources gave by its recorded Chinese, Japanese or English name, the lookup shall find its entry; a missing name shall be shown as （無資料） and the word shall still be found by its other names → Acceptance #2

REQ-3 — Look and mark of each word
  WHEN the user opens a word that this change added or that the book maps to, the lookup shall show its visible traits with the mark 已查證 or 未查證; each unverified word shall have its reason in the research notes → Acceptance #3

REQ-4 — A style tells its items and colours
  WHEN the user opens a style of the book, the visible traits shall name its usual items and its usual colours, and the historical background shall be shown where one is sourced → Acceptance #4

REQ-5 — The book as a source
  WHEN the user opens a word whose text rests on the book, the lookup shall show the title and page of the book, also when the text is unverified, and shall show no passage or picture of the book → Acceptance #5

REQ-6 — Missing names are looked for
  Every held word that the book maps to and that had no Chinese or no Japanese name before the change shall have an outcome for that name: filled from a source that uses it for this word, or left empty with a reason → Acceptance #6

REQ-7 — Existing words stay
  WHEN the expanded dataset is built, every entry id held before the change shall still open the same word, every name, synonym and tag that found it before shall still find it, and no clothing word already held shall gain a second entry → Acceptance #7

REQ-8 — Prepared notes on the 54 styles
  The change shall contain one note for each of the 54 styles of the book, giving its overall impression, silhouette, typical items, colours, the page numbers and the id of its entry where one exists → Acceptance #8

## Design decision
- Vocabulary now, the character-design skill in the next change. user-decided (2026-12-28).
- Existing words are completed, only missing generic words are added; bags and small accessories are in. user-decided.
- The link between style and items is told in the trait text; no link field; colours are no entries of their own. user-decided.
- Styles go to `design/fashion-style`, items to the existing `clothing/*` and `objects/bags` places, silhouettes to `design/form`; records are of kind `terms`. A style already held elsewhere, such as in `clothing/outfits`, stays there. agent-decided: the places fit and no reader-facing structure changes.
- The book is cited as the hairstyle books are: `urn:isbn:<ISBN-13>#page=<printed page>`. Its imprint page prints no ISBN, so it is taken from the publisher's page. All its pages are one source and one language, so it never verifies a text alone. agent-decided, pinned by `PRINCIPLES.md` 1 and 2.
- The imprint forbids reproduction and alteration, so no quote is stored and texts are written in own words. A second agent, not the writer, compares each book-based statement with the page image.
- The remarks beside the items are styling tips, not descriptions of the look. The look is written from the drawing and from web sources.
- English headings of the book are used as names only when another source uses them so. Names come only from sources; none is translated by the agent. user-decided.
- Matching against held words uses every name, synonym and tag in all languages, also partly and by meaning. agent-decided: exact matching alone missed アメカジ, held as American casual.
- Datasets first, then the web. The fashion world is the main field of research: fashion magazines and trade press, fashion dictionaries and schools, museum costume collections, brand and maker histories, and street-style records. user-decided (2026-12-28). Film, games, animation and manga are searched as well, for styles that come from or live in them. Searches run in English, Chinese, Japanese and Korean; the language of a word's origin comes first. user-decided. A shop page may show that a name is in use, but does not by itself support a statement on origin. agent-decided: shop texts are written to sell.
- Statements about people are left out when they judge a group; a style is described by its clothes. No sexualised text about minors, also for styles worn by the young.
- Brands get no entries. No target number. No new test for a single word; general checks over the dataset are kept. user-decided.
- The notes of REQ-8 live in this change's research folder. agent-decided: they are input for the next change, not part of the lookup.

## Alternatives considered
- Every item name of the book as an entry — fills the lookup with one-off names that nobody searches.
- A link field from style to items — declined by the user for this change.
- Completing all 3,421 held clothing entries — mostly colour variants and anime items; far outside the book.
- Vocabulary and skill in one change — the skill's table would be redone whenever a word changes.

## Current state evidence
- Forward: `plugin/skills/visual-lexicon/ekotoba/cli.py` `_show` — prints names, background, traits, mark and sources of an entry
- Reverse: `plugin/skills/visual-lexicon/SKILL.md` "The design styles of a field" — sends agents to `design` and `show` for fashion styles
- Error: `plugin/skills/visual-lexicon/ekotoba/cli.py` `_search` — a word not held gives 找不到相符的詞 and exit 1
- Data: `plugin/skills/visual-lexicon/data/visual-basics-clothing.jsonl` — 3,421 entries, 874 without a Japanese and 84 without a Chinese name; 96 fashion styles in `visual-basics-design.jsonl`
- Boundary: `docs/loom/intent/2026-12-28-complete-modern-clothing-words.md` "Out of scope" — stops before the character-design skill, traditional and historical dress, uniforms, armour, brands, hair and make-up

## UI flows

### Asking the agent in chat

| case | what the user does | what they see |
|---|---|---|
| Success, a style | asks "量產型穿搭長什麼樣子" | how it looks, its usual items and colours, background if known, 已查證 or 未查證, sources |
| Success, an item | asks "切爾西靴是什麼" | names, how it looks, tag or 無動漫標籤, mark, sources |
| Success, list | asks "有哪些現代穿搭風格" | the verified styles with one line each, and the number of unverified ones |
| Success, book as source | asks where a text comes from | book title and page, or the web address; for the book, a statement that no passage is stored |
| Success, unverified word | asks about one | names and any description, marked 未查證, with book and page if it rests on the book |
| Empty | asks for something not held | "資料集中找不到相符的詞" and the words tried; nothing is made up |
| In progress | waits | a short statement that the dataset is being searched |
| Error, dataset missing or damaged | asks anything | which file, and to rebuild, reinstall or update |

### Looking up directly by command, also offline

| case | what the user does | what they see |
|---|---|---|
| Success, search | `ekotoba search 'トートバッグ'` | the matching words, one per line, with id, names and mark; exit 0 |
| Success, one word | `ekotoba show <id>` | names, 歷史背景, 視覺特徵, mark and sources; a book source reads: title, 第 N 頁, ISBN, language, date read; exit 0 |
| Success, styles | `ekotoba design fashion-style` | the fashion styles, verified ones first; exit 0 |
| Empty | searches a word not held | 找不到相符的詞, and the advice to try another word or to describe it to the agent; exit 1 |
| In progress | waits | nothing; the answer comes in about a second |
| Error, dataset missing or damaged | any command | which file is at fault, and to rebuild, reinstall or update; exit 2 |

### Paths
Every command stands alone: after any result or error the user is back at the prompt and nothing is stored. `search` and `design` give the id that `show` takes. No step rewrites or deletes existing data of the user.
