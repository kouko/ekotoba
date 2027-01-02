# European colour names: datasets and reference lists

Row URLs in european.jsonl are pages fetched in this run. A row URL supports that the name exists on that page (text match), not definitions, hex values or combination members. No hex value was copied. No Pantone list was used.

## Opened

| Source | Licence | Origin of values | Usable |
|---|---|---|---|
| Wikidata colour items, SPARQL (query.wikidata.org), 1362 results | CC0 | Community entries, often without a cited source | Multilingual labels yes; hex only where a statement is referenced. Fetched, not merged into rows |
| fr.wikipedia "Liste de noms de couleur" | CC BY-SA 4.0 | The page says codes are contributors' own choices | Names only |
| en.wikipedia "List of colors" A–F, G–M, N–Z | CC BY-SA 4.0 | Mixed per row: Maerz & Paul, ISCC-NBS, X11/Web, Crayola, Pantone, commercial sites | Names; values only per checked original source; skip Pantone rows |
| it.wikipedia "Lista dei colori" | CC BY-SA 4.0 | Mostly unstated | Names only |
| es.wikipedia "Anexo:Colores" | CC BY-SA 4.0 | Mostly unstated | Names only |
| ru.wikipedia list of obsolete colour names | CC BY-SA 4.0 | Based on a "Колорит" group catalogue (Василевич 2005) | Names; further mining possible |
| fr.wiktionary "Thésaurus:couleur/français" | CC BY-SA 4.0 | None | Names only |
| de.wikipedia "Kategorie:Farbname" (member list) | CC BY-SA 4.0 | None | Names only |
| meodai/color-names (GitHub, README and LICENSE) | MIT | About 32,000 names merged from many lists plus user submissions; values adjusted to remove duplicates | Lead list only; not a sourced value |
| Wikipedia articles cited in rows (en, de, fr, it, es, ru, nl, pt, el, hu, pl, sv, da, uk) | CC BY-SA 4.0 | Varies | Names; check each article's references |

## Seen in search results only (not opened; licence not verified)

| Source | What it is |
|---|---|
| Ridgway, Color Standards and Color Nomenclature (1912), Gutenberg 63087 | 1,115 named colours; public domain by age; values only from printed plates. Large rare-name source, not mined |
| Werner / Syme, Nomenclature of Colours (1821), Darwin Online or archive.org | 110 names; public domain text. Not mined |
| coloripedia-data (GitHub pacel1) | 312 colours, stated CC BY 4.0 |
| xkcd colour names (datahub.io) | 949 survey names, stated CC0; modern English |
| Maerz & Paul, A Dictionary of Color (1930) | No digitised dataset found |

## Not taken
RAL (proprietary system), Pantone (excluded), JIS tables and NIPPON COLORS (excluded by the spec).
