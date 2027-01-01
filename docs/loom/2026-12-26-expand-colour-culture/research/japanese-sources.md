# Japanese colour names and combinations: sources

Opened 2026-12-30. Only **names** and member-colour wording were taken. No hex value was copied into `japanese.jsonl`.

| Source | What it gave | Licence / terms | Origin of its values | Hex usable? |
|---|---|---|---|---|
| https://ja.wikipedia.org/wiki/JIS慣用色名 | 269 JIS Z 8102 customary names | CC BY-SA 4.0 | JIS Munsell values, converted | No (JIS table) |
| https://kikakurui.com/z8/Z8102-2001-01.html | JIS Z 8102:2001 text (cross-check, not cited in rows) | JIS text; no open licence | JIS | No |
| https://ja.wikipedia.org/wiki/日本の色の一覧 | names and readings | CC BY-SA 4.0 | page says approximations; origin not stated per value | No: origin unclear |
| https://www.colordic.org/w (和色大辞典) | 465 names and readings | no open licence seen | not stated on the page | No |
| http://www.kariginu.jp/kikata/irome.htm | 有職 colour names | **page footer forbids reproducing any text or image** | site's own reconstruction of plant dyeing | No |
| http://www.kariginu.jp/kikata/kasane-irome.htm | 合わせ色目: name, 表, 裏, period book | same prohibition | rendered swatches | No |
| http://www.kariginu.jp/kikata/5-2.htm | 襲色目 (女房装束, 満佐須計装束抄) | same prohibition | rendered swatches | No |
| https://ja.wikipedia.org/wiki/かさねの色目, /色目 | kasane names and layers | CC BY-SA 4.0 | none | No |
| ja.wikipedia: 定式幕, 紅白, 幕, 五色, 五色幕, 吹流し, こいのぼり, 水引, 縅 | named sets and member colours | CC BY-SA 4.0 | none | No |
| ja.wikipedia: 肌色, ピンク, クリーム色, オフホワイト, キャメル, モカ, 鴇色 | modern names | CC BY-SA 4.0 | none | No |
| https://oggi.jp/6185181 | modern fashion names | copyrighted magazine | none | No |

## Seen in search results only, not opened and not used

- github.com/wsuzume/jpcolor and vavrines/NipponColors.jl: NIPPON COLORS copies according to the search summary (barred).
- github.com/Qotes/Colors: copyright notice and no open licence, per the search summary.
- github.com/meodai/color-names: MIT aggregate list according to the search summary. Licence and Japanese coverage not checked.

## Limits

- No openly licensed dataset with a stated origin for Japanese reference hex values was found. Reference colours need a separate search.
- kariginu.jp forbids reproduction. Under the project's quote rule, do not quote it; find a second source for the texts.
- Variants come only from how a source writes a name. Spelling pairs such as 萌黄/萌葱, 樺色/蒲色 and カナ loanword versus 和名 are kept as separate rows.
- Books named by Wikipedia and kariginu (長崎盛輝, 吉岡幸雄, 福田邦夫) were not consulted.
- 鎧の威 names on kariginu.jp/kikata/iro-odoshi.htm (紫裾濃, 沢瀉威 and others) show colours only as images, so only four sets with colours written out in the Wikipedia 縅 page are listed.
- 織り色目 (warp and weft pairs) on kasane-irome.htm were not added as combinations; this is a possible extra set.
- 狩衣, 指貫 and 直衣 colour sets (kariginu.jp/kikata/irome.htm family) were not parsed as combinations.
