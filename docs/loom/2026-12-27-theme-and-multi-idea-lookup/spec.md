# Theme lookup and lookup of several ideas at once — spec
intent: 2026-12-27-theme-and-multi-idea-lookup@0f57272
confirmed-behavior: 2026-12-27 @c264217
pre-build-review: not-required — private repository, one added read-only command and skill instructions, no dataset change and no change to existing output

## Requirements
REQ-1 — Words of a theme
  WHEN the user asks which words belong to a theme, the skill shall answer with dataset words for concrete things directly related to it, including words whose names and texts do not contain the theme → Acceptance #1
REQ-2 — Grouped by category
  WHEN the skill answers a theme question, the skill shall list the words under the Chinese names of their dataset categories → Acceptance #2
REQ-3 — Short by default
  WHEN the user asks a theme question without asking for a number, the skill shall list the best-fitting words of each category, about 20 to 30 in all, and offer more, and WHEN the user then asks for more, the skill shall add further related words → Acceptance #3
REQ-4 — Whose judgement
  WHEN the skill answers a theme question, the skill shall state that the relation to the theme is the AI's judgement → Acceptance #4
REQ-5 — Several ideas at once
  WHEN the user or a skill gives `find` one or more ideas, the command shall print one result for each idea, in the order given, with at most 5 candidates, each with its category, and the total number of matches → Acceptance #5
REQ-6 — Several phrasings of one idea
  WHEN an idea is given with several phrasings separated by `|`, the command shall put the matches of every phrasing in the one result of that idea, each word once, and name the phrasing that found it → Acceptance #6
REQ-7 — Idea without a word
  IF no phrasing of an idea matches, THEN the command shall say so for that idea, and the skill shall not offer an unconfirmed tag in its place → Acceptance #7
REQ-8 — Partly covered idea
  WHEN the word chosen for an idea covers only part of it, the skill shall name the part that has no word → Acceptance #8
REQ-9 — Stored words and tags only
  The skill shall list as words only entries of the dataset, each with its anime tag as stored or a statement that it has none → Acceptance #9
REQ-10 — Faster than one by one
  WHEN 40 ideas are given to `find` in one call, the command shall finish in at most a quarter of the time of 40 separate `search` calls on the same machine → Acceptance #10
REQ-11 — Works from its own folder
  WHEN only the `visual-lexicon` skill folder is copied to another location without network access, `find` shall work from that copy → Acceptance #11
REQ-12 — Reading without running
  WHERE the AI environment cannot run programs, the skill instructions shall give the steps to look up a theme and several ideas by reading the files in the skill folder → Acceptance #12
REQ-13 — Existing lookups stay
  The `search`, `show`, `styles`, `design`, `check` and `sources` commands shall print the same output for the same query as before this change, apart from the usage text, which adds `find` → Acceptance #13
REQ-14 — Directions a theme can vary in
  WHEN the skill answers a theme question, the skill shall end the answer with one line that names the dimensions in which this theme can vary, such as region, period and time of day for a cafe → Acceptance #14
REQ-15 — Variants of a theme
  WHEN the user asks for the variants of a theme, or for those of one dimension, the skill shall list for each dimension the dataset words, name the variants that have no word and mark them as absent from the dataset, and state that the dimensions are the AI's judgement → Acceptance #15

## Design decision
- One new command, `find`, serves both features. A theme question is answered by the AI: it names concrete things of the theme by category, gives them to `find`, and picks from the results. The program does not judge meaning (agent-decided: the dataset stores no relation between a theme and its things).
- Dimensions are chosen by the AI for each theme; there is no fixed list, because a uniform varies in other ways than a cafe (user-decided). The variants are looked up with `find`; no new command or data is needed (agent-decided).
- The skill lists dimensions and variants and does not choose or combine them; `concept-design` does (user-decided).
- `find` is separate from `search`, whose words must all occur in one entry; giving `search` a second meaning would change its output (agent-decided).
- `|` separates phrasings; each idea is one argument in single quotes. A slash occurs in names. A tag that contains `|` is looked up with `check` or `search` (agent-decided).
- Each phrasing is matched as `search` matches it today. Candidates are ordered by match level, then by usage count; a match found only in a description or record text comes last and is marked (agent-decided, reuses the existing ranking).
- Creators are left out, as in `search` without `--domain` (agent-decided).
- `find --json` prints `schema_version` 3 and `results`, one object per idea: `query`, `total` and `candidates`, each with the fields of a search result plus `category` and `subcategory` (`id`, `name`) and `matched_query` (agent-decided).
- Exit codes: 0 when every idea has a match, 1 when any has none, 2 for wrong use or a damaged dataset (agent-decided, as `check`).
- The searched texts of each entry are prepared once per call, not once per phrasing; this gives the speed of REQ-10 (agent-decided).
- The command cannot know which part of an idea is covered, so REQ-8 is a step of the skill instructions; `matched_query` gives the evidence (agent-decided).
- No co-occurrence data and no exclusion list or filter — user-decided. Mood, story and common or rare choices belong to `concept-design` — user-decided.
- The skill does not sexualise minors; this is an instruction for the answer, not a filter in the command.
- PRINCIPLES non-negotiables 1 and 2 pin REQ-4, REQ-7 and REQ-9: AI judgement is marked and no tag comes from memory.

## Alternatives considered
- Tag co-occurrence statistics — one tag at a time, about 59 MB more data, nothing for words without a tag; the user chose against it.
- A command that lists all words of a category for the AI to choose from — long lists are chosen from badly, and the trials found concrete words by search.
- Calling `search` in a loop — about 0.8 s for each call because the dataset is read every time.
- A stored list of dimensions for each kind of theme — the same upkeep, and it would leave out dimensions of new themes.
- Stored lists of words for each theme — must be written and kept up to date for every theme.
- Meaning-based search — needs a model and would break offline use without dependencies.

## Current state evidence
- Forward: `plugin/skills/visual-lexicon/ekotoba/cli.py` `_parse` and `_search` — one query per call, all its words must occur in one entry
- Reverse: `plugin/skills/visual-lexicon/SKILL.md` "Find a word" — one `search` for each word; `README.md` lists the commands
- Error: `search 起霧的玻璃` and `search 空椅子` find nothing, while `search 椅子` finds 71 words; `search 咖啡店` finds 4 words that hold the name and no menu or apron
- Data: `plugin/skills/visual-lexicon/data/catalogue.json` — Chinese names of categories and subcategories; entries hold `category`, `subcategory` and `anime_tag`; a search result does not show the category
- Boundary: no word, record, source or build rule changes; existing commands keep their output

## UI flows
`find` answers within a few seconds and shows no progress.

| Case | What the user does | What they see |
|---|---|---|
| Success | `ekotoba find '留聲機' '空椅子\|椅子\|chair'` (typed without the backslashes) | For each idea, its text and number of matches, then up to 5 words with Chinese and Japanese name, tag, category and the phrasing that found it; exit 0 |
| More than 5 matches | the same command, for 椅子 | 5 words and the total number; `search` with that phrasing and `--all` lists the rest |
| One idea without a word | `ekotoba find '留聲機' '起霧的玻璃'` | The result for 留聲機, then 起霧的玻璃 with 找不到對應的詞; exit 1; the user adds another phrasing |
| Found only in a text | an idea that only a description or background text mentions | The word, marked 只在說明文字中提到 |
| Word without a tag | an idea that matches such a word | The word with 無動漫標籤 |
| Empty | `ekotoba find`, or an idea without text | The usage text with an example; exit 2; the user adds an idea |
| Damaged or missing data | any command | The name of the file and the step that repairs it, as today; exit 2 |

- User asks 「咖啡店有哪些相關的詞」 → about 20 to 30 words under category names such as 服裝與配件 and 物件, each with its tag or 無動漫標籤, the statement that the AI judged the relation, an offer of more, and one line such as 可以往這些方向變化：地區、年代、時段、天氣、店的類型
- User asks 「咖啡店有哪些變種」 → one row for each dimension, with the dataset words such as 大正浪漫 for the period, and the variants without a word, such as 貓咖啡廳, marked 詞彙庫沒有這個詞; the answer says that the dimensions are the AI's judgement
- User asks for one dimension, such as 「列出不同年代的」 → the same for that dimension only
- User asks for more → further related words that were not listed before; when the AI finds no more, it says so
- User asks about a theme for which the dataset has no related word → the AI says so, lists what it looked for, and offers no tag
- User or another skill gives several ideas → each idea has its word, or 找不到對應的詞; for 「空椅子」 the answer gives 椅子 and says that 「空的」 has no word
- User asks in an environment that cannot run programs → the AI reads the files in the skill folder, answers in the same form, and says that the result may be incomplete
- User uses an existing lookup → the answer is the same as before
