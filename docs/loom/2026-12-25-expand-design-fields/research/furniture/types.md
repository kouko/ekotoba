# Everyday furniture types: candidate list

Checked 2026-12-25. Rows: `types.jsonl` (40, 8 priority). Matches already in the dataset: `types-existing.jsonl` (20).

## Scope
Everyday types still made or commonly seen, Western and modern East Asian. Traditional Asian forms and European period antiques were moved to other agents during the work; none are listed here. Named designer pieces are excluded.

## Selection
- Recognisable by outline or construction in a picture.
- Not held in `plugin/data/visual-basics/*.jsonl`: en, original, zh and ja names were compared with all names, synonyms, tag aliases and search forms (0 exact matches). Meanings were compared by eye.
- Priority: common and clearly recognisable, with at least two sources.
- Dropped as too close to another entry or too plain: loveseat, footstool, step stool, daybed, trundle bed, trestle table, pedestal table, drafting table, tea trolley, TV stand. Dropped because the source text gave no shape: Chiavari chair.

## Sources
| Source | Licence | Use |
|---|---|---|
| Getty AAT, local full CSV | CC0 | names, zh-Hant, scope notes. Cited as record URLs; the record pages themselves were not opened |
| NAER 設計學 / 視覺藝術 lists, local | free reuse with attribution | zh names; the URL is the download page, not a term page |
| Japanese WordNet 1.1, local | permissive, keep the notice | ja names; the URL is the project page |
| Wikipedia en / ja / zh (intro text) | CC BY-SA | facts in own words, titles as names |
| kotobank, retailer, guide and news pages | all rights reserved | facts and names only, no text copied |
| langeek.co word lists | no licence seen | ja loanwords only; the site's Japanese looks partly machine-made |

## Gaps
- No zh (9): wing chair, ladder-back chair, deckchair, recliner, high chair, cantilever chair, papasan chair, peacock chair, Welsh dresser.
- No ja (15): Chesterfield sofa, club chair, ladder-back chair, Adirondack chair, monobloc chair, plastic stacking stool, cantilever chair, papasan chair, peacock chair, console table, rolltop desk, nightstand, Welsh dresser, Murphy bed, sleigh bed.
- Region empty for 3 rows, period empty for 25: no page read stated it.
- One source only: papasan chair, peacock chair.
- No screens or partitions: folding screens belong to the traditional list, and folding partition (隔屏) is already in `word-list.jsonl`.

## Doubtful names
- Chesterfield 柴斯特非沙發, Murphy bed 墨菲床, sleigh bed 雪橇式床, gateleg 活腿桌, rolltop 捲蓋式書桌, nesting tables 套桌: from a source, but everyday use in Taiwan not checked.
- ottoman 奧圖曼腳凳: 沙發腳凳 may be more natural.
- chaise longue 貴妃椅: also the name of a traditional Chinese-style couch in other lists.
- sectional sofa: L型沙發 and コーナーソファ cover only the L-shaped form.
- gateleg ゲートレッグテーブル, coffee table コーヒーテーブル, picnic table ピクニックテーブル, folding stool 折りたたみスツール: ja source is langeek only.
- plastic stacking stool: English name is descriptive; 塑膠凳 rests on a personal essay, while the news page says 塑膠椅.
- shoe cabinet: English name is descriptive; the source word is 下駄箱.

## Decisions for the dataset
- 衣櫃 is held as a synonym of chest of drawers (ek-004851). It normally means wardrobe, so the new row uses 衣櫥.
- 沙發床 is held as a synonym of couch (ek-000615). Sofa bed is therefore in the existing file, but deserves its own entry.
- 躺椅 is held under lounge chair (ek-004658), so recliner has no zh.

## Access problems
- Wikidata: 429 on the second request; not used.
- Wikipedia: 429 on three parallel first requests and once more; after the stated wait, slow single requests worked.
- kaunet.com 403, scmp.com bot challenge, yunhai.shop 429: not retried, not used.
- mirumu.jp 404. kotobank: most loanword pages returned 404 at the simple address.
