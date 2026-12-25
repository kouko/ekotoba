# Museum evidence for Japanese, Korean and other Asian furniture

Checked 2026-12-25. Files: `museum-jk-new.jsonl` (30 rows), `museum-jk-updates.jsonl` (53 field changes on 19 rows).
"Hits" are keyword search hits, not verified object counts.

## Which collections can be used

| Collection | Access | Reuse terms seen | What it gave |
|---|---|---|---|
| Cultural Heritage Online (online.bunka.go.jp) | Open; asks for 10 s between requests | Set by each holding museum; site text (C) Agency for Cultural Affairs | Main Japanese source, about 308,800 works from 1,099 institutions |
| e-Museum (emuseum.nich.go.jp) | Open; ja/en/zh/ko | (C) National Institutes for Cultural Heritage | Only treasures; zh is Simplified |
| Tokugawa Art Museum | Open | All rights reserved | Hatsune set: maker, date, count |
| Imperial Household Agency, Kyoto palace site | Open | Terms page not read | Takamikura |
| ColBase | 403 without a key | Not checked | Nothing usable; stopped |
| Shosoin treasure site | Pages are script-only; data needs a login embedded in the script, not used | All rights reserved | Search summaries only |
| Japan Search | robots.txt closes search and data paths | Not checked | Not used |
| Kyoto NM database | 503 | Not checked | Its objects are partly in Cultural Heritage Online |
| Nara NM image database | 403 | Not checked | Stopped |
| National Museum of Korea | Open | KOGL attribution on the item records; the English highlight page (ritual chair) adds "no changes" | Main Korean source; Hanja labels in ja and zh gallery pages |
| e-Museum Korea (emuseum.go.kr) | Home page only; search 404, API 500 | KOGL set per item | No counts obtained |
| National Folk Museum of Korea | Open | Not checked for objects | 65,535 Korean objects shown; no furniture count |
| Encyclopedia of Korean Culture | Open | KOGL | Mirror stand, grain chest, letter rack |
| National Palace Museum of Korea | robots.txt refuses ClaudeBot | - | Do not use automatically; one page was read before this was noticed and is not cited |
| Cleveland | Open API | CC0 on open items | Japan 4, Korea 2, India 3 hits |
| Minneapolis | Open search | Public Domain or Not Evaluated, per item | Japan 12, Korea 6, India 3, Iran 1, Tibet 15; Turkey, Thailand, Vietnam 0 |
| Art Institute of Chicago | Open API | Not checked | 526 "Furniture" works; India 2, all other Asian places tried 0 |
| Met API | Search answers 410; single records open | Per item | One record tried by number opened, one 404; no counts |
| V&A web pages | robots.txt refuses ClaudeBot | Non-commercial image terms | Four pages were read before this was noticed; links kept only where seen in search results |
| Roots (Singapore) | Open | Not checked | Planter's chair |
| Vernacular Furniture of India (CEPT and SADACC) | Open | Non-commercial with credit | Pidha; five type groups, no totals |
| Vietnam National Museum of History | Open | Not checked | Collection title only, no object text |
| LACMA | Not queried; seen in search results | - | Tibetan trunks |

## Forms found

### Cultural Heritage Online, search hits

| Form | Hits | Form | Hits |
|---|---|---|---|
| 船箪笥 | 3 | 脇息 | 10 |
| 階段箪笥 | 1 | 鏡台 | 38 |
| 帳場箪笥 | 2 | 経机 | 4 |
| 水屋箪笥 | 1 | 唐櫃 | 26 |
| 薬箪笥 | 2 | 衝立 | 47 |
| 仙台箪笥 | 0 | 懸盤 | 7 |
| 車長持 | 1 | 箱膳 | 9 |
| 文机 | 9 | 帳場机 | 8 |
| 黒棚 | 10 | 礼盤 | 11 |
| 厨子棚 | 8 | 長火鉢 | 10 (all Mishima City) |
| 衣桁 | 7 | 卓袱台 | 3 (all Mishima City) |
| 曲彔 | 6 (portraits, no chairs) | 茶箪笥 | 3 |

箪笥 (139) and 几帳 (55) are mostly noise. The ICU Yuasa Museum holds most of the everyday chests and writes real descriptions.

### National Museum of Korea, records opened

bandaji 2, sabang takja 2, soban 2, mungap 4, and one each of letter rack, medicine chest, lidded chest, grain chest, ox-horn cabinet, ritual chair and throne display. These are records opened, not collection totals.

### Minneapolis

Japan: altar tables, writing desk, two kimono racks, chest. Korea: bandaji, book chest, two-tier cabinet, ox-horn hat box. Tibet: folding tables, offering tables, cabinets, throne table.

## Points that affect existing rows

- Step chest: a museum says old pictures show it by the 1700s, earlier than the "common only from late Edo" view. Both can be true.
- Peacock Throne: known paintings are said to show a later replica.
- Tamamushi Shrine height: 233 cm or 226.6 cm, by source.
- Ranjit Singh's throne: 1805-10 or 1820-30, by source.
- 交椅 names a tall ritual chair in Korea and a folding chair in China. Keep separate.
- Korean ja and zh names come from museum labels that reprint the Hanja, so they are not proof of everyday use.

## Gaps

- No Traditional Chinese museum name for any Japanese chest, or for chabudai. Only the Tamamushi Shrine has one, from a Japanese government tourism text.
- No better evidence for charpai, Lion Throne of Burma, Thai scripture cabinet, korsi, kyokuroku, zaisu, kicho or michodai.
- Left out for lack of a sourced shape: 懸盤, 箱膳, 経机, Bayram Throne (Topkapi), Vietnamese sập, Kandyan throne (its one readable shape source is a shop page).
- Also seen but not proposed: Golden Throne of Mysore; three-tier pearl-inlaid cabinet given to Appenzeller by King Gojong; Tibetan painted trunks.
- Sizes and names were read from text. No picture was looked at.
- The first two requests to Cultural Heritage Online were closer together than its 10 s limit; the script was then corrected.
