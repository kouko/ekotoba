# Styles, checked terms and creators

Read this before you list styles, explain one, or answer about a creator. A
**record** holds what is known beyond the names of an entry. Styles, creators, and
some composition, lighting and technique words have one.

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

## Marks

- **已查證**: AI compared the text with several independent sources. No person did.
- **人工修正**: the user set this value. Do not call it checked against sources.
- **未查證**: taken from one dataset or judged by AI, and not compared with sources. It
  may be wrong.

Another pair of marks concerns other things:

| Marks | What they are about | In the data |
|---|---|---|
| 已查證, 未查證, 人工修正 | the researched text, such as traits and background | `verified_by`: `ai`, null, `user` |
| 已確認（AI）, 未確認 | names, tag and classification of the entry | `confirmed_by` |

One entry can be 未確認 and 已查證 at once. Tell the user what each covers, for example:
「特徵敘述已由 AI 依來源查證；名稱和分類還沒有確認。」

## Sources and their passages

`show` lists each source with its title, address, language and date. Below it stands
one of these, or nothing when no passage was collected:

- 來源原句: the words of the page, never translated. Quote it exactly; add a
  translation only when you mark it as yours.
- 來源改寫（非原文）: a paraphrase, because the page forbids reprinting. Keep this label,
  and never put the text in quotation marks or call it a quote. Quotation marks that
  stand inside it stay as they are.
- （無原句：…）: neither exists, with the reason. The link still counts as a source.

## Creators

Creators are in a domain of their own, `visual-creators`. A general search only counts
them. When it says 「另有 N 位創作者相符」, or `creator_total` is above 0, search again
with `--domain visual-creators`. Zero results together with such a count is not "not found".
The count is of matches, not of entries for that person: 「宮崎駿」 also matches 新海誠,
whose background mentions him.

Give the historical background first, then the traits, each with its mark, as for a
style. The background tells how the work came to look so and belongs in the answer. Do
not add facts about the person's life.

## Reading the files without the command

- `data/catalogue.json` lists the families, and the group of each subcategory.
- `data/records/styles.jsonl`, `data/records/terms.jsonl` and
  `data/records/creators.jsonl` hold the records, one per line. A record has no other
  names than `original_name`: find its `id` in the category files, which for creators
  is `data/visual-creators/creator.jsonl`.
- To list the verified styles of a family, search `data/records/styles.jsonl` for this
  pattern, with the id of the family for `FAMILY`, and print only the matching part,
  because the lines are long. `"common": true` marks a style that must be verified.
  With `false` instead, the pattern finds the unverified ones, so counting the matches
  of each gives both numbers:

```regex
"id": "ek-\d{6}", "common": true, "families": \{"value": \[[^\]]*"FAMILY"
```

- To list a group, take its subcategories from the catalogue and find them in
  `subcategory` and `secondary_categories` in `data/visual-basics/style.jsonl`.
- A trait text is 已查證 only if `verified_by` is `ai`, and 人工修正 if it is `user`. Terms
  and creators have no `common`: look at `verified_by` in their `visual_traits`.
- `conditions` null means 未整理, nobody assessed it. An empty list as the `value` in each
  language means 無, there are none.
- Any other field that is null, and an empty `techniques` or `creators`, is （無資料）.
- 未確認 is `confirmed_by` null; 已確認 is `ai` or `user`. `origin` `ai` is AI 產生, and
  `manual` is 人工修正.
- `source_quotes` holds the quotes, and `source_paraphrase` the paraphrases. Each names
  its `field` and `url`. Where `quote` is null, use the paraphrase with the same `url`; if
  there is none, `reason` is the reason of （無原句：…）. A page in `references` that is in
  neither list has no collected passage.
- `origin_language_note`, when not null, says why no source in the language of origin
  could be used.
- A technique does not list the styles that use it: search for its `id` in
  `data/records/styles.jsonl`.
