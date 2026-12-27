# Complete hairstyle vocabulary from books and the web — spec
intent: 2026-12-27-complete-hairstyle-words@c049f80
confirmed-behavior: 2026-12-27 @8ab7748
pre-build-review: not-required — words are added in existing categories and commands; the one format change, a book as a reference, only adds a case in a private repository

Terms: the **five books** are マンガキャラの髪型資料集, デジタルツールで描く!キャラクターを引き立てる髪の描き方,
its Chinese edition 这样画发型最好看, 女の子の髪型カタログ, and Paryiが全力で教える「髪」の描き方. A **hairstyle**
is a whole way of wearing the hair, such as the hime cut. An **element** is a part that combines
with others: parting, fringe, sidelocks, ends, curl or perm, tying, braiding, length, facial
hair. A **hair word** is either. The **chosen lists** are the hairstyle branch of Getty AAT and
the hairstyle lists of the English, Japanese and Chinese Wikipedia. A **common word** has a
heading or a named example of its own in one of the five books, or stands in at least two of
the chosen lists; the word list marks it before its research starts. **Verified**,
**unverified**, **record**, **entry** and **lookup** mean what the specs of the earlier changes say.

## Requirements
REQ-1 — The five books are covered
  Every named hairstyle and element in the five books shall have an outcome in the word list: added, already held with its id, or left out with a reason; the dataset shall hold every word marked as added → Acceptance #1

REQ-2 — Common words that the books lack
  WHEN the user searches a common word that only the web sources gave by its recorded Chinese, Japanese or English name, the lookup shall find its entry; French braid, cornrow, pixie cut and mullet shall each find the word they name; a missing name shall be shown as （無資料） and the word shall still be found by its other names → Acceptance #2

REQ-3 — Common words checked on books and web together
  WHEN the user opens a common word, or any other hair word added by this change, the lookup shall show its verified visible traits, and its historical background where one is sourced, or mark it 未查證 with the reason listed in the acceptance test report; the traits of a verified hairstyle among them shall say in words which elements it consists of → Acceptance #3

REQ-4 — Books as sources
  WHEN the user opens a word whose text rests on a book, the lookup shall show the title and page of the book, also when the text is unverified, and shall show no passage or picture of the book → Acceptance #4

REQ-5 — Missing names are looked for
  Every hair word that had no Japanese or no Chinese name before the change shall have an outcome for that name: filled from a source that uses it for this word, or left empty with a reason → Acceptance #5

REQ-6 — Existing words stay
  WHEN the expanded dataset is built, every entry id held before the change shall still open the same word, every name, synonym and tag that found it before shall still find it, and no hair word already held shall gain a second entry → Acceptance #6

## Design decision
- Books first, web as well, common words verified. user-decided (2026-12-27).
- Elements are collected in full and the composition of a hairstyle is told in the trait text; no new subcategory and no link field. user-decided (2026-12-27).
- New words go to the existing `hair/*` subcategories; records are of kind `terms`. agent-decided: the places fit and no reader-facing structure changes.
- A book is cited in the existing reference shape: `url` holds `urn:isbn:<ISBN-13>#page=<printed page>`, the title is that of the book. agent-decided: every consumer keys references by `url`, so no field is added. If a book prints no ISBN, stop and settle its identifier from its imprint; never invent one.
- For the two-source rule, all pages of one book are one source, and 这样画发型最好看 counts as the same source as its Japanese original. Two languages remain necessary, so Japanese books alone never verify a text. agent-decided: pinned by `PRINCIPLES.md` 1 and the independence rule of `inputs/records/guide.md`.
- An unverified text that rests on a book keeps its book references; today unverified texts are published without any. References to web pages of unverified texts stay hidden as before. agent-decided: needed for REQ-4 with the least change to existing output.
- Book quotes are never stored; the reason is `reuse not allowed`. Texts are written in own words. user-decided at the intent.
- The books are scans without a text layer, so agents read page images. A second agent, which did not write the text, compares each book-based statement with the page image.
- Page images stay in the session's scratch folder and are never committed.
- Before a word is added it is matched against names, synonyms and tags in all languages. Different names of one style become synonyms only when a source equates them.
- Names come only from sources that use them for this word; the Chinese edition may supply Chinese names, converted by the existing conversion step. Mainland terms are kept as sourced; the Taiwan wording table is a later change.
- Datasets first: Getty AAT (CC0) and Wikidata (CC0) supply names; Wikipedia lists are for checking word by word.
- Conduct rules of the guide hold: describe hair only, no sexualised text about minors.
- No target number; counts are reported as they came out. user-decided.

## Alternatives considered
- New reference fields `isbn` and `page` — every reader, hash and display path would need a second case.
- Books only as search leads — no code, but the texts could not name the page they rest on.
- Verifying on two Japanese books alone — weakens the two-language rule for one category only.
- Splitting `hair/hairstyle` and linking elements — declined by the user for this change.

## Current state evidence
- Forward: `plugin/skills/visual-lexicon/ekotoba/cli.py` `_record_text` — prints each reference as title, address, language and date
- Reverse: `plugin/skills/visual-lexicon/SKILL.md` "Answer" — tells agents to give the URL and access date of a source
- Error: `pipeline/records.py` `_check_address` — refuses every address that is not http or https, so a book cannot be cited
- Data: `plugin/skills/visual-lexicon/data/visual-basics-hair.jsonl` — 197 entries, none with a record; 74 without a Japanese and 8 without a Chinese name
- Boundary: `docs/loom/intent/2026-12-27-complete-hairstyle-words.md` "Out of scope" — stops before eyes, make-up, ornaments, drawing methods, finer categories, element links and image tests

## UI flows

### Asking the agent in chat

| case | what the user does | what they see |
|---|---|---|
| Success, a hairstyle | asks "公主切長什麼樣子" | how it looks, which elements it consists of, background if known, 已查證 or 未查證, sources |
| Success, an element | asks "瀏海有哪些種類" | the matching words with names and tags or 無動漫標籤 |
| Success, a book as source | asks where the text comes from | book title and page, or the web address; for a book, a statement that no passage is stored |
| Success, unverified word | asks about one | names and any description, marked 未查證, with book and page if it rests on a book |
| Empty | asks for something not held | "資料集中找不到相符的詞" and the words tried; nothing is made up |
| In progress | waits | a short statement that the dataset is being searched |
| Error, dataset missing or damaged | asks anything | which file, and to rebuild, reinstall or update |

### Looking up directly by command, also offline

| case | what the user does | what they see |
|---|---|---|
| Success, search | `ekotoba search 'French braid'` | the matching words, one per line, with id, names and mark; exit 0 |
| Success, one word | `ekotoba show <id>` | names, 歷史背景, 視覺特徵, mark and sources; a book source reads: title, 第 N 頁, ISBN, language, date read; exit 0 |
| Empty | searches a word not held | 找不到相符的詞, and the advice to try another word or to describe it to the agent; exit 1 |
| In progress | waits | nothing; the answer comes in about a second |
| Error, dataset missing or damaged | any command | which file is at fault, and to rebuild, reinstall or update; exit 2 |

### Paths
Every command stands alone: after any result or error the user is back at the prompt and nothing is stored. `search` gives the id that `show` takes. No step rewrites or deletes existing data of the user.
