# Antique and traditional furniture of Asia: research notes

Data: `antique-asia.jsonl` (60 candidates), `antique-asia-existing.jsonl` (9 matches). Checked 24-25 December 2026.

## Criteria

- A viewer must be able to tell the piece from its outline or one clear feature.
- The name must be established in a museum, encyclopedia, dictionary or specialist source.
- Priority (15) means best known and recognisable by shape. This ranking is my judgement; no source ranks them.
- zh and ja are filled only where a source uses that name. Korean pages give Chinese characters beside the Korean name; those are kept in `original_name`, not treated as Chinese or Japanese names.
- `zh_converted: true` means the name was changed from Simplified characters, by me or by Chinese Wikipedia's Taiwan display.
- Some English names are descriptive because no museum name was found; the row's `notes` say so for the ones I identified.
- URLs seen only in search results are listed in each row's `notes`.

## Datasets and licences

| Source | Terms seen | Use here |
|---|---|---|
| Getty AAT | CC0 per the local copy's terms | Screens only; it has almost no named East Asian furniture forms |
| Encyclopedia of Korean Culture | Public work under KOGL; cite the entry | Main Korean source |
| National Folk Museum of Korea webzine | Terms not checked | Nong, jang, soban |
| Taiwan Cultural Memory Bank | Set per item: from OGDL / CC BY to "limited viewing on this platform" (food cupboard) | Taiwan entries |
| Palace Museum (dpm.org.cn) | No open licence seen | Main Chinese source; facts only |
| chinese-furniture.com (Curtis Evarts) | All rights reserved | Specialist reference; facts only |
| Agency for Cultural Affairs, Edo-Tokyo Museum | All rights reserved | Facts only |
| Nara National Museum Shosoin glossary | Forbids secondary use | Facts and link only |
| kotobank | Copyrighted dictionaries | Facts and link only |
| V&A, Philadelphia, LACMA, Nelson-Atkins, roots.gov.sg | Images restricted | Facts only |
| Wikipedia | CC BY-SA | Names and gaps |

Not used: NPM Open Data (403), Met pages (429; its v1.1 API returned nothing for `tansu`), Brooklyn pages (429), ColBase (needs JavaScript), e-Museum of Korea and the NAER term bank (not searched for furniture), Wikidata (labels taken only through Wikipedia links). The MLIT Chinese glossary gave only 廚子; its English glossary was not searched for furniture.

## History by country

**China.** People first lived on mats and low platforms. A folding stool arrived from the north or west in the late Han period, and high seating became normal by the Song. Ming hardwood furniture grew with imported tropical timber and the workshops of Suzhou and other cities; it relies on mortise-and-tenon joints and plain surfaces. Qing pieces are heavier, straighter and more carved.
Sources: https://www.dpm.org.cn/classify_detail/259400.html , https://www.chinese-furniture.com/c_furniture/history.html , https://zh.wikipedia.org/zh-tw/中国古典家具 , https://ja.wikipedia.org/wiki/中国の家具

**Japan.** Daily life stayed on the floor, so chairs belonged mostly to court and Zen temples. Heian houses had few walls and were divided with curtains, stands and screens. Clothes were kept in boxes until chests with drawers appeared in 17th-century Osaka. Ship's chests were built small and strong against shipwreck. Wheeled trunks blocked the streets in the 1657 Edo fire and were banned.
Sources: https://kotobank.jp/word/椅子 , https://kotobank.jp/word/几帳 , https://ja.wikipedia.org/wiki/箪笥 , https://kotobank.jp/word/船箪笥 , https://kotobank.jp/word/車長持

**Korea.** Heated floors (ondol) kept people seated low, so furniture is low. Joseon Confucian custom separated the men's room, with plain furniture, from the women's room, with brighter wood, mother-of-pearl and brass. Metal fittings strengthen the wood as well as decorate it. The soban suited single servings carried from a distant kitchen.
Sources: https://encykorea.aks.ac.kr/Article/E0000058 , https://encykorea.aks.ac.kr/Article/E0030068

**Taiwan.** The surviving pieces are in the Han Chinese tradition, from the late Qing to the Japanese era and after. The red bed combines a joined frame, red lacquer and painted panels.
Sources: https://tcmb.culture.tw/zh-tw/detail?indexCode=Culture_Object&id=605726 , https://collections.nmth.gov.tw/CollectionContent.aspx?a=132&rno=2000.001.0036

**Other countries**, each with its own setting:
- Iran: the korsi was the main room heater in winter until stoves spread from the 1930s. https://www.iranicaonline.org/articles/korsi/
- Ottoman lands: book stands were cut from one split plank and inlaid with shell and other materials. https://islamansiklopedisi.org.tr/rahle
- Thailand: cabinets probably held clothes first and scriptures after being given to temples. https://www.silpa-mag.com/?p=13139
- Tibet: folding tables served rituals away from the monastery. https://collections.lacma.org/node/220958
- Malacca and Singapore: Peranakan wedding beds are Chinese in form and were probably made in China. https://roots.gov.sg/Collection-Landing/listing/1028640

## Disputes

- **太師椅**: the name has covered different chairs, and the origin story is contested. Evarts describes the same general shape as "Qing-style armchair"; joining the two is my reading.
- **官帽椅 and 玫瑰椅**: Evarts finds neither name in use before the 20th century.
- **官皮箱**: called a seal chest in the trade and a dressing chest by Liang Yi Museum.
- **階段箪笥**: known in early modern town houses, but widespread only from the late Edo to Meiji period.
- **Peacock Throne**: the Mughal throne and the Qajar throne share the name. Some believe they are one object; the Persian source consulted says they are two.
- **頂下桌**: the museum record says Japanese era, but the inscription year is 1954.
- **香几**: Chinese Wikipedia's automatic conversion gives 香幾, which is wrong for furniture.
- **Dragon throne**: one page (163.com) contradicted itself on dates and was not used.

## Gaps

- Period not found: kimono stand, Coromandel screen, washbasin stand.
- Taiwan has four entries, not five. The long bench 椅條 is already covered by "bench".
- Left out: Ottoman divan, Naderi Throne, Vietnamese sập, hibachi, meditation chair, lamphanger chair, Sendai chest. Sources exist for each.
- Left out for lack of a usable source: Iranian takht, Hindi names for the jhula and charpai, Tibetan name of the folding table.
- Chabudai, zaisu, the Taiwanese food cupboard and altar tables are traditional but mostly 20th century, not antique.
