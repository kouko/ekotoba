# Styles, design words, checked terms and creators

Read this before you list styles or design words, explain one, or answer about a
creator. A **record** holds what is known beyond the names of an entry. Styles,
creators, design words, and some composition, lighting and technique words have one.

## Families and groups

A style belongs to one or more of six families: 攝影 `photography`, 影視 `film-tv`,
動畫 `animation`, 手繪與繪畫 `drawing-painting`, 印刷與平面 `print-graphic`,
3D 與遊戲 `3d-games`. `styles` takes the Chinese name or the id. It lists verified
styles and counts the others; `--all` lists those too.

Every word of 畫風與質感 is also in at least one of three groups, for `--group`:

- **技法** `technique`: how a picture is made, such as a medium, a line or an effect;
- **風格** `style`: a recognisable overall look, such as a movement or a period;
- **概念** `concept`: a theme or idea whose pictures may look quite different.

With both a family and a group, the command also counts the words of the group that
have no family. They are missing from that list, so mention them.

## Design words

The category `design` is about how built and made things look. `design` takes the
Chinese name or the id of one of its seven places, and lists and counts like `styles`:

| Place | Id | Holds |
|---|---|---|
| 建築風格 | `architecture-style` | looks of buildings, such as brutalism |
| 室內風格 | `interior-style` | looks of furnished rooms |
| 產品風格 | `product-style` | looks of manufactured objects |
| 時尚風格 | `fashion-style` | looks of dress |
| 造型與輪廓 | `form` | shapes and outlines, such as an A-line |
| 材質 | `material` | what a thing is made of, such as terrazzo |
| 表面處理 | `finish` | how a surface is treated, such as anodising |

A word can be in a design place and also be a picture style, under one id. Its
`styles` family then tells how it is used in pictures.

Other design words stand with the ordinary words of their kind. `design` does not list
them, so search for them by name or description:

| What | Category |
|---|---|
| building types and outside parts | `scene/city` |
| rooms and interior parts | `scene/indoors` |
| furniture | `objects/furniture` |
| lamps | `objects/household` |
| fabrics and patterns | `clothing/pattern-fabric` |

A design word that is not also a picture style has a background, traits and an original
name, but no families, conditions or techniques. Many have no text yet: `show` then prints
未查證 on a line of its own. Give the names and any 來源說明, and say that the dataset does
not describe the look.

Variants of a dress style, such as those of Lolita, are not linked to it, and their
Chinese names may be written differently. Search the English name of the style too.

## Regional forms

A **generic word** names a building, interior or furniture type found in several
regions. A **regional form** is the version of one region whose look or history clearly
differs.

- The texts of a generic word tell the look that all regions share, and name the region
  where they tell a difference. `show` lists its forms as 地區版本.
- `show` of a form names its generic word as 通用詞 (`regional_form_of`).
- The mark on such a line, 已查證 or 未查證, is that of the linked word itself, not of the
  link. Only checked links are stored.
- Two entries may share a name, such as a generic word and its form. Tell them apart by
  id and by their other names.
- A form may have no Chinese or Japanese name. Search for its generic word, and open the
  form from there by its id.
- No 地區版本 line means that no form is recorded. Say so when the user asks. Do not add
  one, or a regional difference, from memory.

## Fields

- 歷史背景 `historical_background`: why the look or technique came about. Use it to
  explain. Do not present it as something seen in the picture.
- 視覺特徵 `visual_traits`: what can be seen. This describes the style.
- 必要條件 `conditions`: without these the look is lost. 「無」 means that there are
  none; 「未整理」 means that nobody assessed it.
- 慣用技法 `techniques`: what the style habitually uses. Showing a technique lists the
  styles that use it, 慣用此技法的風格.
- 相關創作者 `creators`: creators that the texts of the style name.
- 原文名稱 `original_name`: the name in the language of origin when that is not Chinese,
  Japanese or English. Give it as a help for searching, never as a translation.

（無資料） means that nothing is recorded. Do not fill the gap yourself.

Only colour names and combinations have fields for periods and regions, which `colours`
lists. When the user asks for other words of a period or a region, choose them by what the
names and texts say, and tell the user that you did so and that words
whose texts do not mention it may be missing.

## Marks

- **已查證**: AI compared the value with independent sources in at least two languages. No
  person did. For the region, period, reading, reference colour or member colours of a colour
  name or combination, one source is enough. For the traits, background, name origin and
  cultural meaning of a colour name, one reliable source, such as a dictionary, can be enough;
  the sources shown tell which it was.
- **人工修正**: the user set this value. Do not call it checked against sources.
- **未查證**: not compared with other sources, or the sources found do not settle it, for
  example because the independent ones are all in one language and not known to be reliable. It may be wrong. Most such
  values come from one dataset or from AI.

Another pair of marks concerns other things:

| Marks | What they are about | In the data |
|---|---|---|
| 已查證, 未查證, 人工修正 | what was researched, such as traits, background, roles and links | `verified_by`: `ai`, null, `user` |
| 已確認（AI）, 未確認 | names, tag and classification of the entry | `confirmed_by` |

One entry can be 未確認 and 已查證 at once. Tell the user what each covers, for example:
「特徵敘述已由 AI 依來源查證；名稱和分類還沒有確認。」

The commands print these marks in different places:

| Where | Mark | What it stands for |
|---|---|---|
| last column of `styles` and `design` | 已查證, 未查證 | the traits; the entry may still be 未確認 |
| last column of `search`, entry with a record | 已查證, 未查證 | the same; for a creator without traits, the roles, creations and background; for a colour name or combination, the traits and the background together |
| last column of `search`, entry without a record | 已確認, 未確認 | the entry as a whole |
| first line of `show` | 已確認, 未確認 | the entry as a whole |
| behind each value in `show` | either pair | that value alone |

An entry as a whole is 已確認 only when its names, synonyms, tags, descriptions,
classification and usage count all are. One unconfirmed synonym makes it 未確認. Then give
the mark behind the main name, for example: 「中文名稱已確認，但有一個同義詞未確認。」
In these columns 已查證 also covers 人工修正; `show` tells which it is.

## Sources and their passages

`show` lists each source with its title, address, language and date. A book has its page
and ISBN in place of an address: give the user title and page, not the date. An unverified
text lists only the books that it rests on. Below each source stands
one of these, or nothing when no passage was collected:

- 來源原句: the words of the page, never translated. Quote it exactly; add a
  translation only when you mark it as yours.
- 來源改寫（非原文）: a paraphrase, because the page forbids reprinting. Keep this label,
  and never put the text in quotation marks or call it a quote. Quotation marks that
  stand inside it stay as they are.
- （無原句：…）: neither exists, with the reason. The link or book still counts as a source.

## Creators

Creators are in a domain of their own, `visual-creators`. A general search only counts
them. When it says 「另有 N 位創作者相符」, or `creator_total` is above 0, search again
with `--domain visual-creators`. Zero results together with such a count is not "not found".
The count is of matches, not of entries for that person: 「宮崎駿」 also matches 新海誠,
whose background mentions him.

Give the historical background first, then the traits, each with its mark, as for a
style. The background tells how the work came to look so and belongs in the answer. Do
not add facts about the person's life.

When `show` prints 未查證 on a line of its own, neither the background nor the traits of
this creator are recorded. Give the names and each role with its own mark, and what the
creator made if it is listed. Say that the dataset does not describe the work.

### Roles

角色 `role` says in what capacity somebody is held. One creator can have several:
藝術家 `artist`, 建築師 `architect`, 室內設計師 `interior-designer`, 產品設計師
`product-designer`, 時尚設計師 `fashion-designer`, 工作室 `studio`, 團體 `group`,
發明者 `inventor`, 理論家 `theorist`, 出版者 `publisher`, 製作者 `producer` and 公司
`company`. 藝術家 includes photographers, directors, comic artists and graphic designers.

A search for exactly one of these names or ids with `--domain visual-creators` lists the
creators with that role, verified creators first; add `--all` to see more than 10. The
mark in that list is about the creator as a whole. For a question about a role, use the
mark of the role itself in `show`: most roles were judged by AI and are 未查證, so say
that such a role is unverified. If the role asked about is not
recorded, say so; do not infer it.

### What a creator made

- `show` of a creator lists `created`: 創造的技術 with its 視覺效果, or 設計的作品 with its
  視覺特徵. These texts belong to the linked entry, with their own marks.
- `show` of a technique, style, material or piece names its maker: 發明者 when the creator
  is an inventor and the entry is a technique, picture style, material or finish,
  otherwise 設計者, as for every named piece. No such line means that no maker is recorded.
- 歸屬說明 `credit_note` says who shares, limits or disputes the credit. Always pass it on,
  and never name one maker alone when it names more.

## Reading the files without the command

The patterns below are for one line at a time and need extended regular expressions, as
in `grep -E`. Print only the matching part (`-o`), because the lines are long.

- `data/catalogue.json` lists the families, the design places among the subcategories of
  `design`, and the group of each subcategory.
- `data/records-styles.jsonl`, `data/records-terms.jsonl` and
  `data/records-creators.jsonl` hold the records, one per line. A record has no other
  names than `original_name`: find its `id` in the category files, which for creators
  is `data/visual-creators-creator.jsonl`.
- To list the verified styles of a family, search `data/records-styles.jsonl` for this
  pattern, with the id of the family for `FAMILY`. A style is verified when its visual
  traits are. With `"zh": null` instead of everything after `"visual_traits": \{`, the
  pattern finds the unverified ones, so counting the matches of each gives both numbers.
  The place of a verified style in a family can itself be unverified: `show` then marks
  畫風大類 as 未查證, and the `families` of the record have `"verified_by": null`:

```regex
"id": "ek-[0-9]{6}", "common": (true|false), "families": \{"value": \[("[a-z0-9-]+", )*"FAMILY".*"visual_traits": \{[^}]*"verified_by": "(ai|user)"
```

- To list a group, take its subcategories from the catalogue and find them in
  `subcategory` and `secondary_categories` in `data/visual-basics-style.jsonl`.
- To list the words of a design place, search every category file for this pattern, with
  the id of the place for `PLACE`. The words can be in any category:

```regex
"id": "ek-[0-9]{6}".*"value": "design/PLACE"
```

- To find which of these words are verified, search `data/records-terms.jsonl` and
  `data/records-styles.jsonl` for this pattern, with their ids for `IDS`, separated by `|`.
  The others are unverified. The trait texts follow in the same line:

```regex
"id": "(IDS)".*"visual_traits": \{[^}]*"verified_by": "(ai|user)"
```

- To list the creators with a role, search `data/records-creators.jsonl` for this pattern,
  with the id of the role for `ROLE`. The end of the match is the mark of that role: `null`
  is 未查證.

```regex
"id": "ek-[0-9]{6}".*"value": "ROLE", "source": "[^"]*", "origin": "[^"]*", "verified_by": ("ai"|"user"|null)
```

- What a creator made is in `created` of its record, and the generic words of a regional
  form in `regional_form_of`: each `value` is an id. The other direction is not stored.
  Search for this pattern, with the id of the word for `LINKED`: in
  `data/records-creators.jsonl` for its makers, in `data/records-terms.jsonl` for its
  regional forms. No match means that none is recorded.

```regex
"id": "ek-[0-9]{6}".*"(created|regional_form_of)": \[.*"value": "LINKED"
```

- `credit_note` beside a `value` in `created` is the 歸屬說明. Open the linked entry and
  its record for the names, the visible effect and the mark of the word.
- A trait text is 已查證 only if `verified_by` is `ai`, and 人工修正 if it is `user`. Terms
  and creators have no `common`: look at `verified_by` in their `visual_traits`. A term
  without trait texts is 未查證. A creator without them is 已查證 only if every role, every
  link in `created` and the background, if any, are verified, and an artist, architect,
  designer, studio or group also has a link in `created`.
- `conditions` null means 未整理, nobody assessed it. An empty list as the `value` in each
  language means 無, there are none.
- Any other field that is null, and an empty `techniques`, `creators` or `role`, is
  （無資料）. An empty `created` or `regional_form_of` means that no link is recorded.
- 未確認 is `confirmed_by` null; 已確認 is `ai` or `user`. `origin` `ai` is AI 產生, and
  `manual` is 人工修正.
- `source_quotes` holds the quotes, and `source_paraphrase` the paraphrases. Each names
  its `field` and `url`. Where `quote` is null, use the paraphrase with the same `url`; if
  there is none, `reason` is the reason of （無原句：…）. A page in `references` that is in
  neither list has no collected passage.
- A `url` like `urn:isbn:9780000000002#page=12` is page 12 of the printed book with that
  ISBN; `title` is the title of the book.
- `origin_language_note`, when not null, says why no source in the language of origin
  could be used.
- A technique does not list the styles that use it: search for its `id` in
  `data/records-styles.jsonl`.
