# Antique furniture of Europe and North America: candidate notes

List: `antique-west.jsonl`, 40 rows (31 forms, 8 pieces, 1 technique; 11 marked priority). Collected 2026-12-25.

## 1. Datasets and licences

| Source | Used for | Licence |
|---|---|---|
| Getty AAT (local CSV, web records) | names, scope notes, most zh-Hant terms | records CC0 per the Getty docs page; acknowledgement requested |
| AAT-Taiwan, https://aat.teldap.tw | zh-Hant terms missing from the CSV; pages opened | licence not checked: names used as evidence only |
| Met Open Access API | dates, materials, makers | CC0 |
| Cleveland Museum of Art Open Access API | same | CC0, marked per record |
| Wikipedia (en, fr, it, de, es, ja, zh titles) | shape, history, disputes | CC BY-SA; facts only, rewritten |
| Kotobank | ja names | copyrighted; names and facts only |
| Taiwan NAER term index | cross-check for cassone | open with attribution |
| Wikidata | nothing obtained (refused, see section 5) | CC0 |

The Rijksmuseum was not queried. Cooper Hewitt data was not reused: its types are free text.

## 2. Historical order

1. Greece and Rome: klismos, curule seat.
   https://it.wikipedia.org/wiki/Klismos , https://kotobank.jp/word/%E6%A4%85%E5%AD%90-30732
2. Early medieval and Gothic: Throne of Maximian, Throne of Dagobert, Coronation Chair; the box bed starts late in this period.
   https://www.english-heritage.org.uk/learn/histories/coronations-what-to-look-out-for/
3. Renaissance: cassone, Savonarola chair, sgabello, caquetoire, bargueño, tester bed, Great Bed of Ware, armoire.
   https://clevelandart.org/art/1942.609 , https://www.metmuseum.org/art/collection/search/460830
4. Baroque, Louis XIV: kast, bureau Mazarin, Boulle marquetry, longcase clock, first commodes, bureau plat, Badminton Cabinet.
   https://www.wallacecollection.org/explore/explore-in-depth/boulles-furniture/the-cabinetmaker/the-evolution-of-boulles-furniture/
5. Rococo, Louis XV: bombé commode, bergère, fauteuil, duchesse brisée, bonheur-du-jour, Bureau du Roi.
   https://buffaloah.com/f/glos/b/bombe.html
6. Neoclassical, Louis XVI: bureau à cylindre, secrétaire à abattant, Neuwied Cabinet, Diana and Minerva Commode, shield-back chair.
   https://harewood.org/object/diana-and-minerva-commode/
7. American colonial and Federal: highboy, tallboy, tilt-top tea table, block-and-shell work, ladder-back chair, Boston rocker.
   https://chipstone.org/html/publications/2001AF/jobe/jobetext.html , https://americanheritage.com/boston-rocker
8. Rural and Victorian: Welsh dresser, tête-à-tête sofa.
   https://www.metmuseum.org/art/collection/search/8489

Technical causes that a source states: stacked cutting (Boulle marquetry); a case that encloses weights and pendulum (longcase clock); the difficulty of making curved wooden lids that do not warp (bureau à cylindre); shaping every drawer part to the curve (bombé). Rows with an empty `enabling_technique` have no sourced cause.

## 3. Criteria

- Kept: an established name plus a shape that can be seen in a picture.
- Priority: famous and recognisable by outline or surface alone, with at least two sources. Which items count as "most famous" is a judgement, not a measurement.
- Dropped as an exact duplicate: pietra dura (existing ek-009280, same zh and ja).
- Left out, but researched: kline, court cupboard, wainscot chair, lit à la polonaise, sleigh bed and console table (both in the sibling types list), Dante chair, balloon-back chair, méridienne, Augsburg Art Cabinet, Riesener's lacquer secretary (Met 194622), Oeben's mechanical table (Met 206976).

## 4. Overlaps to decide

- ladder-back chair and Welsh dresser are also in `types.jsonl`; the rows here add zh and ja.
- tester bed against the existing "canopy bed"; armoire against "wardrobe"; Boulle marquetry against "Marquetry / Inlay"; commode against "chest of drawers".

## 5. Gaps and access

- No zh and no ja: Throne of Maximian, Throne of Dagobert, Great Bed of Ware, Badminton Cabinet, bombé commode, Neuwied Cabinet, Diana and Minerva Commode, block-and-shell furniture.
- One source only: Neuwied Cabinet, Diana and Minerva Commode.
- zh terms from AAT are cataloguers' descriptive translations. Common use in Taiwan was not checked.
- Refused with 403: antiquestradegazette.com, historicnewengland.org, museum.wales, westminster-abbey.org, museecognacqjay.paris.fr. Refused with 429: metmuseum.org web pages (the API worked), Wikidata, Wikipedia for a time. britannica.com is closed to the search tool. The Kotobank search page is gated and was not bypassed.
- Met object links were built from API records; the web pages themselves were not opened.
- An early script of mine sent about 45 more requests to Wikipedia after it had begun answering 429. It was replaced by a batched script that waits once and then stops.

## 6. Disputes

- curule seat: folding with low arms (AAT) or armless and rigid (French Wikipedia).
- Throne of Maximian: Constantinople or Alexandria.
- Throne of Dagobert: link to the king unproven; date and place debated.
- cassone: bought by the groom (AAT) or given by the bride's parents (English Wikipedia).
- bargueño: origin of the name.
- longcase clock: mid-17th century or 1670.
- tallboy: raised on legs (AAT), double chest (Kotobank), or chest with wardrobe (English Wikipedia).
- Boston rocker: about 1800 or about 1825-30.
- Badminton Cabinet: begun 1720 or 1726.
- Bureau du Roi: commissioned 1760 or 1761.
- bureau à cylindre: solid lid only, or slats too; the Kaunitz origin is unproven.
- Diana and Minerva Commode: State Bedroom or State Dressing Room.
- block-and-shell: several shops, not one maker.
