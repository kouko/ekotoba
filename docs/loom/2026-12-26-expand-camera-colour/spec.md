# Camera, photography and colour-scheme vocabulary — spec
intent: 2026-12-26-expand-camera-colour@3fcb239
confirmed-behavior: 2026-12-26 @ec4cb8d
pre-build-review: not-required — only words are added, in existing categories, fields and commands; no output or record format changes

Terms: a **camera word** names a lens, focus, exposure, filter, optical fault, film,
process, camera type or shooting technique whose effect is visible in one still
picture. A **scheme word** names a method of choosing colours that go together, or a
colour treatment of the whole picture. A **priority word** is a common word marked for
checking in `research/word-list.jsonl`. The **chosen term lists** are the photography, lens,
light, film and colour-scheme rows of the NAER lists 新聞傳播學名詞, 視覺藝術名詞 and
設計學, the photography and colour branches of Getty AAT, and the camera, lens, image and
colour terms of the MovieLabs vocabulary v1.1. **Verified**, **unverified**, **record**,
**entry** and **lookup** mean what the specs of the earlier changes say.

## Requirements
REQ-1 — Camera words
  WHEN the user searches a checked priority camera word by its recorded Chinese, Japanese or English name, the lookup shall find its entry; each of the eight groups (lenses and optics, focus and depth of field, exposure and shutter, filters, optical faults, film and processing, camera types, special techniques) shall hold words, and 長焦 and 長曝光 shall each find the word they name → Acceptance #1

REQ-2 — Scheme words
  WHEN the user searches a checked priority scheme word by its recorded Chinese, Japanese or English name, the lookup shall find its entry; 分裂補色, 三角配色 and 青橙色調 shall each find the word they name → Acceptance #2

REQ-3 — The chosen term lists are covered
  Every row of the chosen term lists shall have an outcome in `research/list-review.jsonl`: added, already held with its id, or left out with a reason; the dataset shall hold every word marked as added; a missing Chinese or Japanese name shall be shown as （無資料） and the word shall still be found by its English name → Acceptance #3

REQ-4 — Priority words verified, the rest marked
  Every priority word shall either have verified visible traits or be listed with the reason why its sources do not suffice, and WHEN the user opens a verified one, the lookup shall show the historical background where one is sourced, then the traits, then the sources with their supporting passages; every other new word shall be marked 未查證 → Acceptance #4

REQ-5 — Existing words stay
  WHEN the expanded dataset is built, every entry id held before the change shall still open the same word, every name, synonym and tag that found it before shall still find it, and no word of the word list that the dataset already holds shall gain a second entry → Acceptance #5

## Design decision
- No new category. New camera, film and process words go to `composition/lens`, whose label already reads 鏡頭、對焦與攝影效果; optical faults made by light, such as ghosting, to `light-colour/effects`; scheme and grading words to `light-colour/tone`. No new word goes under `style`, where the pipeline demands families and conditions. A word held already under `style`, such as long exposure, stays there with a `styles` record and is verified under the rules for styles. agent-decided: the existing places fit.
- The groups of REQ-1 are a field of the word list, used for counting, and are not stored in the dataset. agent-decided: no Acceptance line lists words by group.
- Every new word has a record of kind `terms`, also when no text is held, so that it is marked 未查證.
- `schema_version`, record fields, JSON output and commands do not change. agent-decided: nothing in the Acceptance needs it.
- Before a word is added, it is matched against existing names, synonyms and tags in all languages; a match gains sourced names or a record and keeps its id. Known ones: `ek-006600` long exposure, `ek-006645` tilt-shift, `ek-000774` lens flare, `ek-006593` instant film. A camera as an object (`ek-001186`) is a different sense from the look of its pictures and does not count as the same word.
- Camera types are described by the pictures they give, not by their mechanism. A scheme word says how the colours relate and how that looks, with no fixed set of colours. Shot-to-shot terms are out.
- Visible effects come first. A few common film stocks and camera types with a clear picture quality, such as disposable cameras, are entries; camera body models are not; focal lengths and apertures appear in the text of an effect, not as entries. user-decided (2026-12-26): current models read gear names as a general look and do not follow the numbers (`research/camera-names-in-prompts.md`).
- Effects that ordinary photography also has, such as diffusion, star filters, flare, double exposure, graduated filters and patterned glass, are in, named and described from photography sources. Words of the photography stage of cel animation, such as 透過光, パラ and 密着マルチ, wait for the animation round. user-decided (2026-12-26); findings in `research/cel-animation-photography.md`.
- A Chinese, Japanese or English name is recorded only when a source uses it for that word. No name is translated by us or by an agent; without a suitable one the field stays empty. user-decided (2026-12-26).
- Single colours, traditional combinations, regions, periods, cultural meaning and hex values belong to the next change, `2026-12-26-expand-colour-culture`. user-decided (2026-12-26).
- Sources first, then own research. user-decided. Names: NAER 新聞傳播學名詞, 視覺藝術名詞 and 設計學, Getty AAT, Wikidata. English definitions: MovieLabs v1.1 (CC BY 4.0). Canon, Nikon and Wikipedia lists are for checking word by word only. The licence page of each source not yet in `inputs/sources.json` is opened and recorded before import.
- Research and checking follow the earlier changes: two independent sources in two languages, origin language first, all Wikipedia editions count as one source, a separate checker, quotes found word for word, paraphrases for pages that forbid reprinting, no text from sites that ban AI use, retold foreign material traced to the original. user-decided.
- A word with no source for its name is left out. Text of unverified words comes only from a source under a usable licence; AI knowledge is never imported. pinned by `PRINCIPLES.md`.
- The acceptance test report lists verified words without a historical background, and priority words without a Chinese or Japanese name, each with the reason.
- There is no target for the number of new or verified words. A row of a list is added when its effect shows in one still picture, a person would ask for it, a source uses its name and no entry holds its meaning. Words found outside the lists follow the same rule. The acceptance test report states the counts as they came out. user-decided (2026-12-26): the first draft's 180 and 72 were estimates and pushed the search towards padding.
- README counts and examples are updated. `SKILL.md` changes only if a trial shows that an agent does not find the new words.

## Alternatives considered
- A new main category for photography — would split lens and focus words that already have a place.
- Camera and colour culture in one change — colour needs new fields, links and much more research; the user chose two rounds.
- Importing the photography glossaries of camera makers — their texts are under copyright.

## Current state evidence
- Forward: `plugin/ekotoba/cli.py` `_show` and `_record_text` — print names, background, traits and sources of a `terms` record
- Reverse: `plugin/skills/visual-vocabulary/SKILL.md` — tells agents how to search and read a record
- Error: `plugin/ekotoba/cli.py` `_search` — 長焦 and 三角配色 have no entry; the search prints 找不到相符的詞 and exits 1
- Data: `plugin/data/catalogue.json` has `composition/lens` (8 words) and `light-colour/tone` (28); `pipeline/records.py` `_term` builds `terms` records
- Boundary: `docs/loom/intent/2026-12-26-expand-camera-colour.md` "Out of scope" — stops before single colours, combinations, faces, storyboards, prompt output and image tests

## UI flows

### Asking the agent in chat

| case | what the user does | what they see |
|---|---|---|
| Success, a camera word | asks "長焦拍出來是什麼樣子" | what it looks like in the picture, background if known, 已查證 or 未查證, sources |
| Success, a scheme word | asks "三角配色是什麼" | how the colours relate, how it looks, the mark and sources |
| Success, by description | asks "背景被拉近、看起來很擠的拍法叫什麼" | matching words, each with one line of description and the mark |
| Success, unverified word | asks about one | names and any source description, marked 未查證; an explanation by the agent is marked as its own |
| Empty | asks for something not held | "資料集中找不到相符的詞" and the words tried; nothing is made up |
| In progress | waits | a short statement that the dataset is being searched |
| Error, dataset missing or damaged | asks anything | which file, and to rebuild, reinstall or update |

### Looking up directly by command, also offline

| case | what the user does | what they see |
|---|---|---|
| Success, search | `ekotoba search 長焦` | the matching words, one per line, with id, names and mark; exit 0 |
| Success, one word | `ekotoba show <id>` | as for other words today: names, 歷史背景, 視覺特徵, mark, sources with passages; exit 0 |
| Empty | searches a word not held | 找不到相符的詞, and the advice to try another word or to describe it to the agent; exit 1 |
| In progress | waits | nothing; the answer comes in about a second |
| Error, dataset missing or damaged | any command | which file is at fault, and to rebuild, reinstall or update; exit 2 |

### Paths
Every command stands alone: after any result or error the user is back at the prompt and nothing is stored. `search` gives the id that `show` takes. No step rewrites or deletes existing data of the user.
