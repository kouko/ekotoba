# Classic designed furniture of Europe and North America

Companion to `western.jsonl` (60 pieces, 22 marked priority). Compiled 2026-12-25.

## 1. Main findings

- No ready-made open list of iconic furniture with zh and ja names was found. The list here is assembled by hand from museum data, museum pages and maker pages.
- The MoMA dataset is the only source used here that can be imported freely (CC0) and covers most pieces. It has no zh or ja names and no text on shape.
- Names are the weak point: 26 of 60 rows have neither a zh nor a ja name that a source uses. They were left empty, not translated.

## 2. Datasets and licences

| Source | Licence | What it gives | Limits |
|---|---|---|---|
| [MoMA collection data](https://github.com/MuseumofModernArt/collection) | CC0 1.0 (README) | title, artist, date, medium, object ID; 12,042 rows with classification "Design" counted in the downloaded file | no maker, no shape text, no zh/ja; credits Mies alone where others add Reich |
| [Vitra Design Museum online collection](https://collection.design-museum.de) | copyright; no open licence seen | designer, date, producer, material, en and de; sitemap lists 2,248 items | reference only, do not import |
| V&A API (`api.vam.ac.uk`) | non-commercial terms (from an earlier check, not re-read) | the best shape and technique texts | reference only: take facts, not text |
| [Design Museum London, chairs by decade](https://designmuseum.org/design/chairs-1920s) | no licence seen; treat as copyright | one short history per decade, 1920s to 1990s | reference only |
| [Design Museum Brussels](https://collection.designmuseum.brussels/en/node/79510) | all rights reserved | item facts, plastics | reference only |
| [NTCRI quarterly PDF, Taiwan](https://themefile.culture.tw/ntcri/quarterly/files/182PQ8q_f.pdf) | not checked | zh-Hant names for a loan show of 100 chairs | names only |
| [bijutsutecho report](https://bijutsutecho.com/magazine/news/report/26005), [Matsuyama city PDF](https://www.city.matsuyama.ehime.jp/shisetsu/bunka/bunkacenter/nakabunkagu.files/designers-ichiran20220607.pdf), [Musashino Art University PDF](https://mauml.musabi.ac.jp/wp-content/uploads/2016/04/chair_A3.pdf) | not checked | ja names | names only |
| Cooper Hewitt (GitHub), The Met open access | CC0 (from an earlier check) | object data | not used: the Met site answered 429, Cooper Hewitt data is old (2018) |
| Wikidata | CC0 | possible zh/ja labels | not contacted, because of recent 429 answers |

`moma.org` links in the JSONL are built from object IDs in the CC0 file; the site itself refused automated reading (403), so those pages were not opened. V&A links were read through the API record of the same ID.

## 3. How design history groups the pieces

The `movement` field uses these groups. The assignment of each piece is the compiler's, guided by the pages below.

| Group | What marks it in a picture | Source |
|---|---|---|
| 19th-century bentwood | thin round rods bent in loops, cane seats | [Vitra on No. 14](https://collection.design-museum.de/en/collection/item/40829/) |
| Arts and Crafts | visible wood construction; a reaction against industrial goods | [V&A introduction](https://www.vam.ac.uk/articles/arts-and-crafts-an-introduction) |
| Viennese modernism | bentwood with grids and squares; Hoffmann's work grew out of British Arts and Crafts | [Vitra on the Sitzmaschine](https://collection.design-museum.de/en/collection/item/40190/) |
| De Stijl | flat planes and bars in primary colours | [Design Museum, 1920s](https://designmuseum.org/design/chairs-1920s) |
| Bauhaus and German modernism | bent steel tube, no back legs | [V&A, three chairs](https://www.vam.ac.uk/articles/take-a-seat-a-story-of-modernism-in-three-chairs) |
| French modernism | steel tube with leather or hide; Le Corbusier's studio with Perriand | [Design Museum, 1920s](https://designmuseum.org/design/chairs-1920s) |
| Scandinavian modern | bent and moulded wood, soft curves; Aalto and Mathsson tested wood in the 1930s | [Design Museum, 1930s](https://designmuseum.org/design/chairs-1930s) |
| American mid-century | moulded plywood and plastic shells, using wartime materials | [1940s](https://designmuseum.org/design/chairs-1940s), [1950s](https://designmuseum.org/design/chairs-1950s) |
| Italian design | light wood, then ready-made parts, plastic and foam | [1950s](https://designmuseum.org/design/chairs-1950s), [1960s](https://designmuseum.org/design/chairs-1960s) |
| Pop and Space Age | glossy plastic, bright colours, fluid shapes | [Design Museum, 1960s](https://designmuseum.org/design/chairs-1960s) |
| Postmodern and Memphis | clashing colour, laminate, quoted historic forms | [1980s](https://designmuseum.org/design/chairs-1980s), [V&A on postmodernism](https://www.vam.ac.uk/articles/what-is-postmodernism) |
| Contemporary (1990s on) | mesh, clear plastic, new composites | [Design Museum, 1990s](https://designmuseum.org/design/chairs-1990s) |

Two rows sit outside these groups: Anglepoise ("British modern") and USM Haller ("Swiss modernism"). The "what marks it" column is a summary by the compiler, not a quotation.

## 4. How pieces were chosen

1. The outline can be recognised in a picture without a label.
2. At least one page or open data row names it, with a designer or maker.
3. Priority means most famous and most recognisable by outline, with at least two sources. This is a judgement, not a measurement: no ranking dataset was found.
4. Spread over type, period and country. Seating still dominates, because museums and design histories centre on chairs.

Kept out but ready as reserves: Ant Chair, Chieftain Chair, PK22, Spanish Chair, La Chaise (zh 雲朵臥椅 or 雲朵椅), Coconut Chair, Bubble Chair, Djinn, Tongue and Ribbon chairs, S Chair, Landi Chair, Antelope Chair, Boby trolley, Tizio lamp, Eclisse lamp, Universale, Well Tempered Chair, MR10.

Out of scope by region: B.K.F. "butterfly" chair (Argentina), Butterfly Stool (Japan).

## 5. Women designers and credit

- Lilly Reich: Design Museum London credits her with Mies on [MR10 and the Barcelona Chair](https://designmuseum.org/design/chairs-1920s). [AnOther](https://www.anothermag.com/design-living/11873/female-bauhaus-modernist-designer-lilly-reich-barcelona-brno-weibenhof-chair) calls her share largely uncredited. Knoll, MoMA, V&A and Vitra Design Museum name Mies alone.
- Charlotte Perriand: credited by Cassina, MoMA and V&A with Le Corbusier and Pierre Jeanneret on LC2/LC3 and LC4.
- Ray Eames: credited with Charles by the Eames Office, V&A and Vitra Design Museum.
- Eileen Gray and Anna Castelli Ferrieri are sole designers of their pieces.
- A similar case, not about a woman: Irving Harper and the Marshmallow Sofa. Herman Miller names George Nelson; museum records seen in search results name Harper.

## 6. Disputed facts

Both versions are in each row's `notes`.

| Piece | Disagreement |
|---|---|
| No. 14 | c. 1855-59 (Vitra Design Museum) or 1859 (V&A) |
| Red and Blue | 1917, 1918 or 1918-23; colours from 1921 or 1923 |
| Barcelona, Brno | Mies alone, or Mies and Reich |
| Wagenfeld lamp | Wagenfeld alone, or with Jucker; 1923-24 or 1924 |
| Tolix A | 1935 in the maker's text, 1947 in a field of the same page; dealers say 1927 or 1934 |
| Standard Chair | c. 1930, "1930s", or later model dates (1948, 1952) |
| Series 7 | 1955 (V&A, Design Museum) or c. 1952 (MoMA) |
| Egg | 1957 (lex.dk) or 1958 (Vitra Design Museum, MoMA) |
| Womb | 1946, 1947 or 1948 |
| Eames shells | 1948 (Design Museum) or 1950 (V&A, Herman Miller) |
| Noguchi table | 1944 (MoMA) or 1947 (V&A) |
| Panton | design 1956-67; other dates 1959-60; production 1967 or 1968 |
| Louis Ghost | 2000 or 2002; based on Louis XV or Louis XVI |
| Aeron | 1992 (MoMA) or 1994 (Herman Miller) |

One zh trap: on the [marieclaire.com.tw page](https://www.marieclaire.com.tw/lifestyle/living/97292) 鬱金香椅 means Kjærholm's PK9, not Saarinen's Tulip Chair.

## 7. Gaps and what is not verified

- Shape sentences mix source facts with the compiler's own wording. Rows whose notes say "compiler's own wording" have no source for the whole shape; smaller details elsewhere may also be untraced. No picture was checked. Check each sentence against a photograph before use.
- Facts marked "seen in a search result" were not read on the page itself.
- Seven original-language names, and fields such as `enabling_technique`, are empty where no page was found.
- Some zh names are descriptive shop or magazine names (三腳圓凳, 標準單椅), not settled titles. The Taiwanese technology site techbang is a weak secondary source.
- 14號椅 was read on Wikipedia, but the page copy was lost when a script failed, so it could not be re-checked.
- Tables (3) and storage (4) are thin. A second round could look at tables and sofas.

## 8. Sites that refused or failed

- Refused (403 or 429), then left alone: vitra.com, moma.org, metmuseum.org, krollermuller.nl, dwell.com, dezeen.com, nts.org.uk, sammlung.kunstpalast.de, en.wikipedia.org API.
- Bot challenge, left alone: kartell.com, hauspublikationen.mak.at.
- Failed: vitsoe.com (503), artemide.com (500), magisdesign.com (certificate), bauhauskooperation.com (DNS), tolix.fr (connection reset).
- Wikipedia: the script waited at most 30 seconds, which may be shorter than the server asked, and two runs overlapped before the second 429. Use stopped after that.
