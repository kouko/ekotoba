# Expand makeup, eyebrow, eye and face-shape vocabulary from a makeup drawing book and the web — spec
intent: 2026-12-30-expand-makeup-words@7e859fb
confirmed-behavior: 2026-12-30 @47833c3
pre-build-review: not-required — words and texts are added with the existing record shapes and commands; two subcategories are added; no format, contract or existing user data changes

Terms: **the book** is メイクで女の子キャラを描き分けるテクニック (姐川, 玄光社, 2020). A **technique** is a way of
applying make-up or drawing it, such as a gradient lip. A **look** is a whole make-up, such as
韓系妝. A **face word** is a technique, a look, an eyebrow shape, an eye or eyelid shape, a
face-shape category, a natural lip shape or a nose shape. A name is **generic** when a source other than the book uses it for the same
thing. **Verified**, **unverified**, **record**, **entry** and **lookup** mean what the specs of the
earlier changes say.

## Requirements
REQ-1 — The book is covered
  Every named technique, look, eyebrow shape, eye or eyelid shape and face-shape category in the book shall have an outcome in the review list: added, already held with its id, or left out with a reason, where a name only the book uses and a one-off combination are left out; the dataset shall hold every word marked as added → Acceptance #1

REQ-2 — Common words that the book lacks
  WHEN the user searches a common face word that only other sources gave by its recorded Chinese, Japanese or English name, the lookup shall find its entry; a missing name shall be shown as （無資料） and the word shall still be found by its other names, and a sourced Korean name shall be recorded only where the dataset accepts Korean names when the words are imported → Acceptance #2

REQ-3 — Look and mark of each word
  WHEN the user opens a word that this change added or that the book maps to, the lookup shall show its visible traits with the mark 已查證 or 未查證; each unverified word shall have its reason in the research notes; for a make-up technique or look, the traits shall also name the impression it gives and the personality it suits, and an occasion where a source that was read states one, as far as a source supports them → Acceptance #3

REQ-4 — A look tells its parts
  WHEN the user opens a make-up look, the visible traits shall describe the eyebrows, eyes, cheeks, lips and usual colours as far as a source supports each, and say nothing of a part no source supports → Acceptance #4

REQ-5 — The book as a source
  WHEN the user opens a word whose text rests on the book, the lookup shall show the title and page of the book and shall show no passage or picture of it → Acceptance #5

REQ-6 — Existing words stay
  WHEN the expanded dataset is built, every entry id held before the change shall still open the same word, every name, synonym and tag that found it before shall still find it, and no word already held shall gain a second entry → Acceptance #6

## Design decision
- Techniques, looks, eyebrow shapes, eye and eyelid shapes and face-shape categories are all in. user-decided (2026-12-30).
- Impression and personality lead; occasions are recorded in passing and not searched for on their own. user-decided (2026-12-30).
- Impression and personality go into the trait text now; choosing make-up from a character's personality or background is the next change. user-decided (2026-12-30).
- An impression is worded as how the make-up is usually read, never as a fact about the wearer. agent-decided.
- Natural lip shapes and nose shapes are in; lip shapes go to `face/mouth`, nose shapes to a new subcategory `face/nose`. user-decided (2026-12-30); the places are agent-decided.
- A word that is itself different is a different word; no quantity target; no own translations; ready-made datasets first. user-decided.
- Names only the book uses are left out with a reason. user-decided at decision point ①.
- Looks get a new subcategory `face/makeup-look` and face-shape categories a new one `face/face-shape`, so each can be listed on its own. Techniques stay in `face/blush-makeup`, eyebrows in `face/eyebrows`, eye and eyelid shapes in `face/eye-shape`. A held word keeps its place unless it is a look. agent-decided: a list of looks mixed with blush positions and lip colours would not answer "which looks are there".
- Records are of kind `terms`; the parts of a look are told in its trait text, with no link field. agent-decided, as for fashion styles.
- The book is registered as `book-onnanoko-no-make` and cited `urn:isbn:<ISBN-13>#page=<printed page>`, the ISBN taken from the publisher's page. It is one source in one language and never verifies a text alone. agent-decided, pinned by `PRINCIPLES.md` 1 and 2.
- The book forbids reproduction: no quote is stored, texts are in own words, and a second agent compares each book-based statement with the page image. The scans stay outside the repository.
- Colour is left out of technique texts unless it identifies the word; a look names its usual colours as usual, not as required. agent-decided, following the colour rule the user agreed for clothing.
- A face shape or eyelid shape is described as drawn form, with no judgement of attractiveness or of a group of people. No sexualised text about minors.
- Searches run in English, Chinese, Japanese and Korean, the language of a word's origin first. user-decided. A shop page may show that a name is in use, but does not support a statement on origin. agent-decided.
- No new test for a single word; general checks over the dataset are kept. user-decided.

## Alternatives considered
- Every label of the book as an entry — fills the lookup with names nobody searches.
- One subcategory for all make-up words — looks could not be listed alone.
- A link field from a look to its parts — a new record shape for no requirement.

## Current state evidence
- Forward: `plugin/skills/visual-lexicon/ekotoba/cli.py` `_show` — prints names, background, traits, mark and sources of an entry
- Reverse: `plugin/skills/visual-lexicon/SKILL.md` "The words of a theme" — sends agents to `pool --subcategory`
- Error: `plugin/skills/visual-lexicon/ekotoba/cli.py` `_search` — a word not held gives 找不到相符的詞 and exit 1
- Data: `inputs/categories.json` `face/blush-makeup` — 42 entries, mostly colours and blush positions; no subcategory for looks or face shapes
- Boundary: `docs/loom/intent/2026-12-30-expand-makeup-words.md` "Out of scope" — stops before the character-design skill, nail art, hair, clothes, outfit advice and other books

## UI flows

### Asking the agent in chat

| case | what the user does | what they see |
|---|---|---|
| Success, a look | asks "韓系妝長什麼樣子" | how eyebrows, eyes, cheeks, lips and colours look, the impression and personality (supported parts only), 已查證 or 未查證, sources |
| Success, a single word | asks "狐狸腮紅是什麼" | names, how it looks, tag or 無動漫標籤, mark, sources |
| Success, by impression | asks "適合知性、內向角色的妝有哪些" | the words whose text names that impression or personality, with mark and sources; none named is said plainly |
| Success, list | asks "有哪些妝容" or "有哪些眉型" | the words of that group, one line each, with the number of unverified ones |
| Success, book as source | asks where a text comes from | book title and page, or the web address |
| Empty | asks for something not held | "資料集中找不到相符的詞" and the words tried; nothing is made up |
| In progress | waits | a short statement that the dataset is being searched |
| Error, dataset missing or damaged | asks anything | which file, and to rebuild, reinstall or update |

### Looking up directly by command, also offline

| case | what the user does | what they see |
|---|---|---|
| Success, search | `ekotoba search '一字眉'` | the matching words, one per line, with id, names and mark; exit 0 |
| Success, one word | `ekotoba show <id>` | names, 歷史背景, 視覺特徵, mark and sources; a book source reads: title, 第 N 頁, ISBN, language, date read; exit 0 |
| Success, list | `ekotoba pool --subcategory face/makeup-look` | the make-up looks; exit 0 |
| Empty | searches a word not held | 找不到相符的詞, and the advice to try another word or to describe it to the agent; exit 1 |
| In progress | waits | nothing; the answer comes in about a second |
| Error, dataset missing or damaged | any command | which file is at fault, and to rebuild, reinstall or update; exit 2 |

### Paths
Every command stands alone: after any result or error the user is back at the prompt and nothing is stored. `search` and `pool` give the id that `show` takes. No step rewrites or deletes existing data of the user.
