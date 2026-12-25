# Ready-made vocabularies: industrial/product design and fashion design

Checked 2026-12-25. Downloads: `/private/tmp/claude-501/s/516558173366/scratchpad/next-round/product-fashion/` (nothing executed). "Counted" = I counted the file or query; "claimed" = the source's own figure.

## Conclusion
- **Getty changed its licence.** data.getty.edu/vocabularies/docs (dated 2026-12-03) says the data is CC0, with full CSV downloads. The repo's earlier research records ODC-By. AAT + ULAN are now the backbone for zh-Hant terms and designer names.
- **Japanese is the hole.** AAT has almost no ja. ja must come from Wikidata, Japanese Wikipedia titles, or own writing.
- **No open dataset** was found for product form language, CMF as a visual vocabulary, or trilingual fashion aesthetics with visible traits.

## A. Importable (open licence)

| Name / URL | Holds | Count | Languages | Licence: URL and quote | Format | Use | Gaps |
|---|---|---|---|---|---|---|---|
| Getty AAT https://data.getty.edu/vocabularies/docs ; CSV https://www.getty.edu/research/vocabularies/static/aat_full.csv | styles/periods, materials, textiles, patterns, motifs, costume, furnishings, processes, scope notes | counted, 59,414 rows, 25,590 concepts with zh-Hant. Branches (concepts / zh-Hant): styles and periods 5,854/4,490; materials 4,750/2,825; textile materials 213/107; design elements 570/187 (patterns 110/51, motifs 388/125); costume 1,606/442; furniture 990/591; containers 1,475/601; processes 2,274/1,339 | en, zh-Hant (+pinyin), es, nl, fr, de; ja: 5 concepts | docs page: "This dataset is available under CC0 : you can use this data however you like without asking for permission." Acknowledgement requested | CSV, JSON-LD, SPARQL | import | ja; no cottagecore, gorpcore, Y2K, normcore, A-line, brushed, sashiko; many en scope notes only |
| Getty ULAN https://www.getty.edu/research/vocabularies/static/ulan_full.csv | designers, firms; bio, nationality, role | counted 406,099 rows; rows containing the phrase (crude substring): fashion designer 883, costume designer 212, industrial 674, furniture 1,035, textile 324, jewelry 619, fashion house 18 | mostly Latin-script names | same CC0 statement | CSV | names only | weak on brands; CJK names not measured |
| Wikidata https://www.wikidata.org/wiki/Wikidata:Licensing | designers, brands, textiles, aesthetics | counted by SPARQL (all / ja / zh / zh-Hant): fashion designer P106 7,165/936/847/432; industrial designer 1,493/121/86/28; furniture designer 1,123/134/102/42; product designer 168/16/9/3; fashion house 308/49/41/21; fashion brand Q1618899 771/123/44/14; textile subclasses 1,559/376/249/74; style of clothing Q4442611 105/64/44/15; weave 59/6/5/0; textile pattern 13/4/2/0; silhouette 8/2/3/1; Internet aesthetic 29/9/7/1 | multilingual ("zh" = the plain zh tag) | CC0 (licence page as recorded in earlier research; not re-opened) | SPARQL/JSON | import / names | noisy; review each |
| Fashionpedia https://fashionpedia.github.io/home/data_license.html ; val JSON https://s3.amazonaws.com/ifashionist-dataset/annotations/instances_attributes_val2020.json | garment classes and attributes: silhouette, waistline, length, neckline, opening, textile pattern, finishing, materials, leather, animal | counted 46 categories, 294 attributes (silhouette 25, textile pattern 18, finishing 21, nickname 153) | en | "The annotations in the Fashionpedia dataset along with the ontology, and the websites belong to the Fashionpadia and are licensed under a Creative Commons Attribution 4.0 License ." | JSON | import | no styles or designers; no zh/ja. Images are not covered |
| NAER 樂詞網 https://terms.naer.edu.tw/download/1/ (紡織科技, 設計學, 材料科學) | official en-zh-TW terms: weaves, prints, finishes, design terms | counted data rows: 紡織 22,672; 設計學 2,923; 材料科學 15,141 | en, zh-TW | https://terms.naer.edu.tw/mysite/about/2/ (quoted in datasets-zh.md, not re-opened): 「以無償、非專屬，得再授權之方式提供公眾使用…使用時，應註明出處。」 | ODS in zip | import selected | no definitions; mostly engineering; no 服裝 or 工業設計 file seen in title search (工業工程 only) |
| Japanese Wikipedia titles https://ja.wikipedia.org/wiki/Category:ファッションの傾向を表す言葉 | Japanese style names (ギャル, 裏原宿, アイビールック), textiles, patterns, designers | counted direct members: style words 75 pages; 模様 90; 織物 77; 表面処理 68; ファッションデザイナー 24; ファッションブランド 27 (subcats not walked) | ja | CC BY-SA 4.0 (recorded in datasets-ja-ko.md) | API | names only (copied text is share-alike) | includes sensitive/irrelevant entries; filter |
| SILKNOW thesaurus https://github.com/silknow/thesaurus | silk weaving, techniques, motifs (extends AAT) | 667 lines mentioning skos:Concept (approximate) | en, es, fr, it; no zh/ja | repo LICENSE is Apache-2.0; thesaurus.ttl carries no licence line. A CC BY 4.0 Zenodo record (17581012) is the article about it, not the data | TTL | checklist; import after confirming data licence | historical silk only |
| tolgayan/fashion-styles https://huggingface.co/datasets/tolgayan/fashion-styles | style name, description, indicators, silhouettes, colours, origin | 294 styles (claimed by card) | en | card metadata "license: mit" | parquet | import with review | README states no sources; origin of the text unknown (not verified; possibly model-written) |
| jdahlstrom/fash https://github.com/jdahlstrom/fash | fashion wildcards: styles, outerwear, colour | not counted, files not opened | en | Apache-2.0 LICENSE | YAML | checklist | 0 stars, personal list |
| Cooper Hewitt https://github.com/cooperhewitt/collection | object types, people | counted types 5,606; people 12,773 (3,214 with 5+ objects) | en | README: "Cooper Hewitt has licensed this release under a Creative Commons Zero (CC0) license." | CSV/JSON | names only | last push 2018-01; types are free cataloguing strings; people are not marked as designers in people.csv |
| The Met https://github.com/metmuseum/openaccess | object records with artist names, classification, medium | 470,000+ works (claimed); CSV not downloaded | en | "waived all copyright and related or neighboring rights to this dataset using Creative Commons Zero" | CSV (LFS) | names only | needs aggregation |
| French Culture ministry vocabularies https://www.data.gouv.fr/datasets/vocabulaires-du-ministere-de-la-culture-1 | list of thesauri (objects, materials/techniques) | not counted | fr | page shows "Licence Ouverte / Open Licence"; the object-designation thesaurus PDF is reported (search result) as CC-BY-SA, so check per vocabulary | SKOS/CSV | checklist | no fashion/textile set confirmed; not downloaded |
| Already local: comfyui-stylebook (MIT), VividMuse Z-Image (MIT) | stylebook craft_material: embroidery, crochet, quilting etc. | see earlier research | en; zh-CN | see earlier research | py/JSON | import selected | no matching clothing/material field ids surfaced in the Z-Image catalogue scan (not thorough) |

## B. Not importable (non-commercial, share-alike concerns, unlicensed or unverified)

| Name / URL | Holds | Licence evidence | Verdict |
|---|---|---|---|
| Aesthetics Wiki https://aesthetics.fandom.com | 1,159 articles (API count); has Cottagecore, Dark Academia, Gorpcore, Normcore, Y2K, Coquette, Streamline Moderne, Frutiger Aero | API rightsinfo "CC-BY-SA"; https://www.fandom.com/licensing | checklist of names only; text is share-alike |
| CARI https://cari.institute/aesthetics | consumer aesthetics by era (product-relevant) | "© Consumer Aesthetics Research Institute 2026 ... We do not encourage or condone unauthorized redistribution of these materials" | no (checklist by eye) |
| V&A API https://www.vam.ac.uk/info/va-websites-terms-conditions | strong designer/fashion records | s.9.1: "for non-commercial personal and educational purposes"; commercial needs contact | no |
| Kyoto Costume Institute https://www.kci.or.jp/terms_of_use/ | costume archive, designers | 「本ウェブサイトの掲載内容について、無断で転載・複製・改変・頒布・使用することを禁止します。」 | no |
| Europeana Fashion Thesaurus https://cordis.europa.eu/docs/projects/cnect/7/297167/080/deliverables/002-EuropeanaFashionDeliverable23EuropeanaFashionThesaurusv1.pdf | AAT-based fashion thesaurus, "nearly 430 concepts" (v1 text), 10 European languages | no licence found; thesaurus.europeanafashion.eu now returns a bare title page | unavailable / unverified; use AAT |
| ICCD (Italy) vocabularies | garment terms | search summary reports CC BY-SA 4.0; not opened, no export confirmed | unverified |
| Bunka Gakuen digital archive https://digital.bunka.ac.jp/ | rare costume books | terms not found (only one page read) | unverified, treat as no |
| CAMEO (MFA materials) https://cameo.mfa.org | materials database | HTTP 403 bot challenge; not retried | not checked |
| BARTOC API | registry | web page timed out, then one API request also timed out; stopped | not checked |
| Civitai wildcard packs (e.g. Junkyard's Fashion Vault) | aesthetic wildcards | no licence seen (search results only) | no |
| FashionStyle14 (HF Larissantana27/FashionStyle14) | 14 style classes | no licence tag | no |
| neuralwork/fashion-style-instruct (MIT) | GPT-3.5 outfit text | MIT, but generated prose, not a vocabulary | skip |
| FashionSnap dictionary https://www.fashionsnap.com/dictionary/indexes/ | ja fashion terms | no licence seen (not opened) | reference only |

## Cottagecore and similar aesthetics
- AAT: not present for cottagecore, gorpcore, Y2K, normcore. Has punk, grunge, Art Deco, Bauhaus.
- Wikidata: cottagecore Q96375589 has an en label but no ja/zh. dark academia, Y2K, Frutiger Aero have ja and zh; normcore ja; gorpcore zh (户外风) only.
- Aesthetics Wiki covers all tested names (share-alike).
- tolgayan and jdahlstrom lists: coverage of these names not checked.

## Gaps
- Product form language (chamfered, monocoque, pebble-like): no list found.
- CMF finishes as looks: AAT materials/processes and NAER give names; no visual descriptions. brushed/matte have no zh-Hant in AAT under those headwords.
- Japanese: textiles and styles partly (Wikidata, Wikipedia); design/finish terms essentially none.
- Chinese-language fashion style/silhouette lists: none found with a licence (one search plus GitHub queries). zh Wikipedia has 织物 (54 pages) and 纹样 (31); no style/designer categories under the names tried.
- Korean: nothing found (one web search, one GitHub query); 术语在线 terms not checked.
- Italian/French: searched once each; nothing fashion-specific confirmed.
- Kaggle, ModelScope, Gitee, AI Hub not searched in this round.
