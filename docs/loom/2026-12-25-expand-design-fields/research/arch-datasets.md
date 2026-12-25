# Architecture / interior design vocabulary sources

Checked 2026-12-25. Work files: /private/tmp/claude-501/s/516558173366/scratchpad/next-round/arch/ (scripts arch_*.py one level up).
"Counted" = I queried or parsed it. "Claimed" = the source's figure. "NV" = not verified.

## Main findings

1. Getty now says the vocabularies are CC0, no longer ODC-By. Read on Getty's FAQ.
2. AAT itself has almost no Japanese. Wikidata items carrying an AAT ID (property P1014) supply ja/zh labels for a minority to a third of concepts.
3. No downloadable NAER architecture or interior list was found among the 158 academic archives. 土木工程 (with 建築 sub-groups) and 設計學 are the nearest.
4. No openly licensed Japanese architecture/interior vocabulary with a bulk file was found (search was limited).

## Importable

| Name / URL | Holds | Count | Languages | Licence, URL, quoted sentence | Format | Use | Gaps |
|---|---|---|---|---|---|---|---|
| Getty AAT https://data.getty.edu/vocab/sparql ; records https://vocab.getty.edu/aat/ID.json | Styles and periods, built works, rooms, architectural elements, furniture, materials; scope notes; hierarchy | Counted, table below | en, zh-Hant (AAT-Taiwan), es, nl, others; ja almost none | https://www.getty.edu/research-conservation/tools-databases/vocabularies/faqs/ : "Licensing for the Getty Vocabularies has changed from Open Data Commons Attribution (ODC-By) to a CC0 designation." and "Although attribution is no longer required, citing the Getty Vocabularies is still encouraged." | SPARQL, Linked Art JSON-LD, SKOS RDF (AAT) | import | ja; records are art-historical and need picking |
| Wikidata https://query.wikidata.org/ | Styles, building/element/furniture/room/material classes, people | Counted, table below | ja, zh variants | CC0, https://www.wikidata.org/wiki/Wikidata:Licensing (quoted sentence not re-read today; recorded in earlier research) | SPARQL JSON | import, reviewed by hand | class trees are noisy |
| NAER 樂詞網 https://terms.naer.edu.tw/download/1/ | 土木工程 28,899 rows incl. 建築 / 建築_環控 / 都計 groups; 設計學 2,924; 視覺藝術 9,864 (known); 工程圖學 4,764; 林學 5,105 (wood) | Counted rows incl. header. 土木 is 3 ODS sheets/files with a 組別 column; most rows have it blank | en, zh-TW | https://terms.naer.edu.tw/mysite/about/2/ : 「以無償、非專屬，得再授權之方式提供公眾使用，使用者得不限時間及地域，重製、改作、編輯、公開傳輸或為其他方式之利用…然使用時，應註明出處。」 | zip of ODS | import (names) | no definitions, no ja; mostly engineering terms; no interior list |
| NDL authorities https://id.ndl.go.jp/auth/ndla/sparql | Japanese subject headings | Counted transitive narrower: 建築 47, 家具 7; 建築様式, 室内装飾, 建築家 returned none by this query | ja | https://id.ndl.go.jp/information/use/ : 「どなたでも申請なしで…典拠データをご利用いただけます。」 and must state the data came from Web NDL Authorities | SPARQL, bulk | names only (ja check) | very small; 室内装飾 exists as a heading (search result) |
| Places365 categories https://github.com/CSAILVision/places365 | Scene / room / building-type labels | 364 lines counted (wc) | en | Repo LICENSE: "MIT License" (c) 2017 Bolei Zhou and MIT CSAIL. Images have other terms; take label list only | txt | checklist / names | en only; mixes outdoor scenes |
| ADE20K object labels https://github.com/CSAILVision/sceneparsing | 150 object classes incl. furniture, building parts | 150 (file name objectInfo150; rows not counted) | en | GitHub reports BSD-3-Clause. Dataset images are non-commercial research only (https://groups.csail.mit.edu/vision/datasets/ADE20K/terms/) | csv | checklist | en only, coarse |
| Korea Foundation heritage glossary (already known, datasets-ja-ko.md) | includes 395 architecture terms (claimed) | known | ko, en | see that file | CSV | import, filtered | Korea only |
| chriscsc/sd-wildcards https://github.com/chriscsc/sd-wildcards | adj-architecture, furniture lists | 157 and 21 lines counted | en | GitHub licence CC0-1.0 | txt | checklist | README says lists made with ChatGPT |
| Muserato/stylemuse https://github.com/Muserato/stylemuse | materials, motifs, colour YAML | NV | en | GitHub reports MIT | yaml | checklist | no architecture/furniture files seen |
| Avaray/stable-diffusion-simple-wildcards (known) | materials.txt | 48 lines, textile-flavoured | en | MIT, check NOTICE.md | txt | no / checklist | wrong kind of materials |
| goodesign-io/interior-design-prompts https://github.com/goodesign-io/interior-design-prompts | Prompt templates, ja/zh/ko etc. | NV | 8 languages claimed | GitHub reports MIT | md | checklist | vendor marketing, not a vocabulary |
| DesignITlab/Yonsei_DesignITLAB_Int.DesignStyle (HF) | Interior style name + one-line description | about 25 rows | en | card tag license:cc0-1.0 | csv | checklist | tiny; descriptions look generated (inference) |

## Share-alike (names by hand only; copying text carries the licence)

| Name | Count (API categoryinfo, direct pages, counted) | Licence |
|---|---|---|
| ja.wikipedia categories | 建築様式 68 pages/11 subcats; 家具 46/10; 部屋 137/11; インテリア 60/8; 建築材料 155/16; 建築家 9/12 | CC BY-SA 4.0 (per earlier research) |
| OpenStreetMap wiki building:architecture values | NV (search result only) | wiki CC BY-SA, NV |

## NOT importable (non-commercial, unlicensed or restricted)

| Name | Why |
|---|---|
| JAANUS https://www.aisf.or.jp/~jaanus/toppage.html | "No reproduction or republication without written permission." Best ja/en traditional-architecture dictionary; reference only. Columbia host page showed no licence in the part read |
| AAT-Taiwan website https://aat.teldap.tw/ | "All rights reserved." Take the Chinese labels from Getty's CC0 data instead |
| Xu et al. 25 architectural styles, https://vision.csi.miamioh.edu/data/FacadeStyleDataset/ReadMe | asks for citation, no licence. Style names usable only as a memory aid |
| ADE20K images | non-commercial research and education |
| lxliu/Categorized-Interior-Design-Styles (HF) | no licence tag |
| Falah/*_prompts_SDXL (HF) | no licence tag |
| Interior Atlas https://interior-styles.vercel.app/about | "(c) 2026 Interior Atlas", no open licence; 41 styles claimed |
| 学術用語集 建築学編 (1955; enlarged 1990, Architectural Institute of Japan) | printed book on sale; no open licence found |
| Roboflow ArchiStyles https://universe.roboflow.com/mipt4/archistyles | site returned 403 to automated access; not retried. CC BY 4.0 and 25 classes only from a search snippet (NV) |

## Counts: AAT (counted by SPARQL, skos:broader+ under the root)

"AAT ja" = concepts with a Japanese-script or romanised ja term. "WD ja/zh" = AAT concepts that a Wikidata item (P1014) gives a ja / zh label.

| Root | AAT concepts | zh-Hant in AAT | AAT ja | WD ja | WD zh |
|---|---|---|---|---|---|
| Styles and Periods 300015646 | 6,205 | 4,762 | 9 | 1,523 | 1,393 |
| architectural elements 300000885 | 2,482 | 1,222 | 6 | 328 | 327 |
| single built works 300004790 | 2,722 | 1,439 | 10 | 819 | 783 |
| rooms and spaces 300133704 | 599 | 276 | 3 | 183 | 166 |
| furniture 300037680 | 1,305 | 782 | 4 | 120 | 142 |
| Materials 300010357 | 5,163 | 3,191 | 19 | 1,888 | 1,875 |

Caveats: Styles and Periods includes all cultural periods, not only architecture. Materials is far broader than building materials. WD matches were not checked for sense or label quality. Furniture-specific AAT concepts may also sit outside 300037680.

## Counts: Wikidata (counted)

| Query | Items | zh (any) | zh-TW/Hant | ja |
|---|---|---|---|---|
| instances of architectural style Q32880 | 1,928 | 409 | 159 | 443 |
| subclasses of building Q41176 | 7,987 | 1,927 | 786 | 2,312 |
| subclasses of architectural element Q391414 | 6,236 | 1,117 | 388 | 1,590 |
| subclasses of furniture Q14745 | 2,137 | 389 | 126 | 458 |
| subclasses of room Q180516 | 806 | 196 | 80 | 265 |
| subclasses of building material Q206615 | 1,840 | 377 | 96 | 463 |
| occupation architect Q42973 | 107,645 | 3,478 (zh, zh-tw, hant only) | - | 5,141 |
| occupation interior designer Q2133309 | 1,872 | 123 | 59 | 143 |

Architects/designers with a ULAN ID (P245): 22,999 (counted). ULAN is in the same Getty CC0 statement; use it or sitelink count to rank names. Style instances include art movements (Romanticism, cubism, pop art).

## Not covered / not verified

- Civitai, French (RAMEAU for architecture), Korean searches, German, Italian: not done for this domain.
- Chinese-language open prompt lists for architecture/interior: GitHub search found only two tiny repos (ajgukopi31/promptlibrary, pengxiaoan/interior-design-prompt-optimizer), no licence reported.
- Japanese GitHub search (建築 プロンプト, インテリア プロンプト): no results; weak evidence of absence.
- NAER: a query for 建築 on the download page listed no file; the online term search (not download) may hold 建築學 entries. NV.
- data.gov.tw: API call returned "Method not allowed"; not pursued. A search snippet showed NAER CSV sets for 土木工程 and 工程圖學.
- MIT Indoor67, SUN, WikiChurches, MMIS licences: not checked. Zenodo record 5166987 did not respond.
- Getty's older pages and search snippets still say ODC-By; the FAQ says CC0 supersedes it. No separate legal-code page was found; keep a dated copy of the FAQ and keep citing Getty.
