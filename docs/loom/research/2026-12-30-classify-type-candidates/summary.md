---
title: What the 20,548 collected character words are
type: loom-research
status: concluded
created: 2026-12-30
updated: 2026-12-30
tags: [loom/research]
---

# What the 20,548 collected character words are

**Question.** Which rows of the
[candidate table](../2026-12-29-start-from-base-image/type-candidates.jsonl) are stock
characters, and what are the others? No row was removed.

**Answer.** 4,619 rows are stock characters. Rows with the same spelling joined, they
are 2,760 words; 2,177 of these are sure, and 1,759 are sure and also suggest a look.
The same type under different names or languages still counts more than once.

| Kind | Rows | Words with rows of identical names joined |
|---|---|---|
| stock-character | 4,619 | 3,192 |
| occupation | 3,864 | 3,692 |
| named (one individual, work or place) | 2,201 | 2,152 |
| creature | 2,172 | 1,964 |
| visible-thing | 1,654 | 1,614 |
| relation | 1,577 | 1,567 |
| other | 1,333 | 1,286 |
| trait | 1,131 | 1,106 |
| event | 1,099 | 880 |
| other-person | 898 | 874 |

2,760 is lower than 3,192 because the first joins any shared spelling in one language,
simplified and traditional Chinese included.

## Stock characters by origin

| Origin | Words | Sure | Sure, with a look |
|---|---|---|---|
| west-modern | 558 | 468 | 365 |
| folklore | 326 | 205 | 171 |
| zh-stage | 317 | 285 | 259 |
| general | 314 | 240 | 163 |
| jp-stage | 246 | 193 | 169 |
| zh-modern | 243 | 178 | 138 |
| jp-acg | 200 | 157 | 126 |
| jp-popular | 166 | 117 | 101 |
| ko-stage | 141 | 126 | 117 |
| ko-modern | 130 | 97 | 61 |
| west-stage | 119 | 111 | 89 |

109 of the 2,760 words name types already in the dataset; 2,651 do not, of which 1,656
are sure and suggest a look. Six of the 93 entries in the dataset have no row in the
table (武術宗師, 奸臣, 惡毒女配, 惡婆婆, 文学少女, gunslinger).

## Files

- `labels.jsonl`: every row with kind, visible, sure, and origin for stock characters.
- `stock-characters.tsv`: the 2,760 words, sorted by origin, sure ones first.
  `look_known` is `no` for the 615 whose name suggests no look (protagonist, mentor).
- `guide.md`: the rules used.

## Method and limits

- Each word was labelled once by a Sonnet agent. An Opus agent then judged again every
  word called a stock character and looked for missed ones among the rest. Of 3,236
  words called stock characters, 2,934 (91%) were confirmed; 231 of 15,091 others (1.5%)
  were added. The second reader saw the first reader's verdict. 124 further labels were
  changed by hand to treat like words alike.
- Kinds other than stock character were read in full only once. In a trial of 300 words
  two readers gave the same kind for 91%.
- Labels rest on the name, the note in the table and the model's knowledge; nothing was
  looked up. `sure: false` marks doubtful ones.
- Origin was given once. Classical Chinese fiction, Korean words for wuxia types, and
  Indian, Turkish or Sundanese types have no code of their own; they stand under
  zh-stage or zh-modern, or under general.
- Three stock characters have no name in the table, only a note (rows 763, 766, 811).
