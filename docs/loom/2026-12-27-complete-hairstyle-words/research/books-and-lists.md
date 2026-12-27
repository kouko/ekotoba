# Books and lists behind the hair words

Only titles, page numbers and the names of hairstyles and elements are kept here. No passage or
picture of a book is stored.

## Books

| Book | ISBN | Use |
|---|---|---|
| おんなのこの髪型カタログ (一迅社, 2011-08-05) | 9784758012270 | every named hairstyle and element reviewed; Japanese names taken |
| マンガキャラの髪型資料集 (廣済堂出版, 2017-03-20) | 9784331520864 | the same |
| Paryiが全力で教える「髪」の描き方 ヘアスタイルにこだわる作画流儀 (SBクリエイティブ, 2021-07-21) | 9784815607166 | the same |
| デジタルツールで描く！ キャラクターを引き立てる髪の描き方 (マイナビ出版, 2016-08) | 9784839959654, from the [publisher's page](https://book.mynavi.jp/ec/products/detail/id=55931); the book prints none | the same |
| 这样画发型最好看！ (中国青年出版社, 2018-06), the Chinese edition of the book above | 9787515350455 | read for Chinese names; none is cited from it, so it is no source of the dataset |
| Chinese edition of the Paryi book | none | left out: an unofficial machine translation, so none of its names is used and it is not cited |

## Files

- `word-list.jsonl`: every word added or already held, with its names and their addresses. `empty`
  gives the reason for each name that an added word lacks. For a word of the `anime-tags` list it
  says why no page or book gave the name; the entry may still show the unconfirmed name of a tag list.
- `book-review.jsonl`: every named hairstyle and element of the four Japanese books, by ISBN and
  page, with its outcome: added, held, or left out with a reason.
- `list-review.jsonl`: the same for the hairstyle branch of Getty AAT (`aat`), the hairstyle and
  facial-hair pages of the English, Japanese and Chinese Wikipedia, and pages on men's hairstyles
  (`mens-pages`). `general-pages` holds the well-known styles that none of these lists or books
  has; acceptance testing found them missing. `anime-tags` holds the looks that only the rarer
  Danbooru hair tags name, each under its tag. `web-sweep` holds the common styles that web pages
  on hairstyles name and that none of the above had. A style was taken when at least three sites
  name it, or when acceptance testing found it missing. 105 names are left out: 36 because only
  two sites name them, 46 because only one does, 8 because they only combine looks that are in,
  2 because they are only a size of a style that is in, 5 because the pages agree on no single look,
  3 because they are a process without one look, 3 because they are a form of a held look and have
  none of their own, and 2 because no page that could be opened uses the name. `near-tags` holds
  the 123 anime tags that came close to an added word but were not attached to it: `row` is the tag,
  `key_or_id` the word, and `reason` says how the two differ and which entry has the tag. The first
  tag review found 119 near tags. Three of them were attached later, and seven came with later words.
- `missing-names.jsonl`: the 8 Chinese and 74 Japanese names that hair words lacked before this
  change, each filled or left empty with a reason.
- `priority-outcomes.jsonl`: the result of the text research, one row for each of 633 words: 426
  verified, 189 unverified, 14 held by another entry and 4 left out, each with a reason.
  `identity_note` tells some words from their neighbours.

## The common mark

A word is `common` when a book gives it a heading or a named example of its own (`book`), when it
stands in at least two of the chosen lists (`lists`), or when at least two independent pages on
men's hairstyles list it (`mens-lists`). `common_because` names the first of these that holds. The
mark was set before the research of the texts started.

The styles of `web-sweep` are not common by this definition, but for three: none of the others has
a heading in a book, stands in two of the chosen lists or on two of the men's pages. The exceptions
are `hair:short_wolf`, `hair:shukumo_kyosei` and `hair:digital_perm`, which a book names.

`ek-000726` (hair rings) lost the mark. The book example that gave it, 変則ツインテール, shows tails
folded back into hanging loops, which is the look of `folded_twintails`; that word has the mark now.

One word that two men's pages list is left out of the dataset: `hair:drop_cut` has only a Korean
name, and an entry needs a Chinese, Japanese or English one.

## Totals of the change

The change adds 516 entries. The look of 334 of them is verified, that of 134 is described but
unverified, and 48 have no text yet. 141 of them carry an anime tag, and 74 tags became
aliases of an entry. Of the entries from before the change, 163 differ: 99 gained a
research record, which none of them had before, and 21 only list their synonyms in another order,
because a name from a page or a book now goes before the label of a tag list. The dataset now holds
713 hair entries, 426 of them verified.
