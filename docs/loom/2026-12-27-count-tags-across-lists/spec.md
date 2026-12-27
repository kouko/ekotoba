# Admit general tags by their highest count across the tag lists — spec
intent: 2026-12-27-count-tags-across-lists@9e68f42
confirmed-behavior: 2026-12-27 @d1f9ad7
pre-build-review: not-required — additive, reversible dataset content and one selection rule; no privacy, public contract or irreversible data

"The four lists" are the pinned tag lists that hold counts: a1111-sd-webui-tagcomplete,
tagdb-updater, danbooru-tags-data-zh and danbooru-zh-dict. "Newly added" means added by this change.

## Requirements
REQ-1 — Every common general tag has an outcome
  WHEN any of the four lists counts a general tag at 1,000 or more, the dataset shall hold one outcome for it: an entry, a place in an existing entry with the same meaning, a rejection with a reason, or a question left to the user with a reason → Acceptance #1
REQ-2 — The missing common words are found
  WHEN the user searches for duo, white streaks or newsboy cap, the lookup shall list the entry that holds that tag → Acceptance #2
REQ-3 — The highest count and its list are shown
  WHEN the user shows an entry that got its anime tag from this change, the lookup shall show the highest count of the four lists and the name of the list it comes from → Acceptance #3
REQ-4 — Existing entries stay as they are
  The dataset shall keep every existing entry with the same id, names, descriptions and usage count, and an existing entry that takes in a tag shall gain only the facts of that tag: its names join as synonyms, or fill a language that had no name → Acceptance #4
REQ-5 — Rare general tags stay out
  IF all four lists count a general tag below 1,000 THEN this change shall not add it → Acceptance #5
REQ-6 — Chosen topics and medium tags ignore counts
  The selection shall keep admitting the separately chosen terms, such as hair words, and the medium tags whatever their count → Acceptance #6
REQ-7 — Non-vocabulary stays out
  The dataset shall not gain quality words, site or file information, or the tags of artists, characters and works → Acceptance #7
REQ-8 — The README states the rule
  The README shall say that the usage count is the highest count of the lists → Acceptance #8

## Design decision
- The four lists are read for general tags; the highest count decides admission. A list with a tag in another category than general adds no count. agent-decided: the lists disagree on category for a few tags, and those must not enter by a misread row.
- Existing entries keep the count they show. Only tags that this change admits, or adds to an entry that had no anime tag, take the highest count. agent-decided: the confirmed Acceptance #4 requires it.
- An existing entry that already has an anime tag takes a same-meaning tag as a tag alias. agent-decided: an entry holds one anime tag; most such cases are renamed tags, whose old name the entry has.
- Equal highest counts take the first list in the order named above. agent-decided: gives a stable result.
- No rule for keeping tags in or out is added: `inputs/judging-guide.md` step 2 to 4 and `inputs/exclusion-rules.json` apply unchanged. user-decided: 「這次只改出現次數的計算方式 不要額外追加其他的過濾邏輯」.
- A tag joins an existing entry when a list itself names the two tags as the same one, through its alias column: one is an alias of the other, or both have an alias in common and the texts show the same meaning. It also joins when the entry has the same English name and the texts show the same meaning. An alias pair does not join when the alias is also a tag of its own in a list, or already a word from another source, and the texts show another meaning, as with striped_headwear and striped_hat, or the Y2K aesthetic and y2k_fashion; both keep their entries. Other tags that look alike get their own entries, as today. agent-decided: Acceptance #1 and the flow of the intent ask that a tag with the same meaning joins; with the alias column alone, one thing had two entries. This adds no rule for keeping tags in or out.
- Names, synonyms and descriptions come from the pinned lists; an empty name stays empty. No page is fetched. Pinned by the intent's Constraints.
- When a list was removed from the register, the highest count is that of the lists that are left. agent-decided: follows how removed sources work today.

## Alternatives considered
- Only the newest list: 12 admitted tags fewer, but the result would rest on one list and existing entries could drop out.
- Lower the threshold of the old list: the tags it lacks altogether, such as duo, would still be missing.
- No threshold: about 31,900 tags to judge, most of them rare.
- Refresh every shown count: rewrites the existing entries, which the intent leaves out.

## Current state evidence
- Forward: `pipeline/selection.py` `list_candidates` compares the count of `COUNT_SOURCE` with `THRESHOLD`.
- Reverse: `pipeline/selection.py` `record` retires a selected key that is no longer a candidate; `pipeline/maintain.py` calls both.
- Error: `plugin/skills/visual-lexicon/bin/ekotoba show duo` prints 「找不到這筆詞彙」 and exits 1.
- Data: `pipeline/sources.py` `_tag_facts` gives counts for tagcomplete and mapped tags only; the readers of the other three lists drop their counts. Measured on the pinned files: 2,596 tags without an entry reach 1,000 in at least one list, 430 of them absent from tagcomplete; for 62, another name of the tag is already a tag of an entry.
- Boundary: no change to the lookup's output format in `plugin/skills/visual-lexicon/ekotoba/cli.py`.

## UI flows
The command answers at once, so there is no progress output.

| case | what the user does | what they see |
|---|---|---|
| new word, by tag or name | `ekotoba search duo` | the entry is listed with its Chinese and Japanese names, tag and usage count; exit 0 |
| new word in full | `ekotoba show duo` | the usual fields; the usage count is 1375818 with the list it comes from; values are marked 未確認, like other general tags outside the fixed core of 300; exit 0 |
| new tag with the meaning of an existing entry | `ekotoba search "newsboy cap"` | the existing entry; `show` lists the new tag under 標籤別名, its Chinese name fills the empty 中文名稱, and the entry's count stays 19856; exit 0 |
| a language without a name in the lists | `ekotoba show <tag>` | （無資料） for that name; exit 0 |
| existing word | `ekotoba show long_hair` | the same as before; exit 0 |
| rejected, undecided or rare tag | `ekotoba show masterpiece` | 「找不到這筆詞彙」; exit 1; `ekotoba search` with another word or a description is the way on |

Undecided tags are recorded with their reasons and reported to the user at acceptance.
