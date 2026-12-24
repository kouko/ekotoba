# Ready-made datasets for visual-style vocabulary

Checked 2026-12-24. Data and samples: `/private/tmp/claude-501/s/516558173366/scratchpad/style-research/datasets/`. Scripts: `.../style-research/myscripts/`.

Test set: the 128 "missing" rows of the three research files (photography 48, film-tv 48, animation-print-cg 32).
Two numbers are given. **Raw** = a label or alias matches after normalisation. **Right sense** = raw minus wrong matches I found by eye.
Right sense is still an upper bound: broad or near senses remain in it.

Artist, character and work names do not count against a source (per the revised requirement). Their share is reported instead.

## 1. Ranked recommendation

| Rank | Source | Use it for | Main catch |
|---|---|---|---|
| 1 | Getty AAT | Canonical terms, scope notes, hierarchy, Traditional Chinese | Attribution required; no Japanese for almost all hits; bulk endpoint did not answer |
| 2 | Wikidata | ja / zh-Hant / zh-Hans / en labels, CC0 | Noisy; every match needs review; no trait text |
| 3 | comfyui-stylebook | Ready visible-trait text (814 styles), prompt phrasing | English only; no sources given for the text |
| 4 | LC Thesaurus for Graphic Materials (TGM) | Photo process and format terms with scope notes, public domain | Small coverage; English only |
| 5 | NDL authorities (Japanese), RAMEAU (French) | Origin-language authority labels | Few hits; no visual traits |

A workable combination is AAT + Wikidata + comfyui-stylebook: 100 of 128 right sense (all sources together: 104).
AAT + stylebook without Wikidata gives 70.

## 2. Comparison table

### 2a. Identity, licence, maintenance

| Source | URL; version | Licence (licence text) | Maintenance | Importable as stated |
|---|---|---|---|---|
| AAT | vocab.getty.edu; live service 2026-12-24 (reconcile + XML web service) | "Open Data Commons Attribution License (ODC-By) 1.0" (https://opendatacommons.org/licenses/by/1-0/); statement seen in search results of https://www.getty.edu/research/tools/vocabularies/obtain/index.html, page not opened | Institutional | Yes, with attribution |
| Wikidata | query.wikidata.org; live 2026-12-24 | CC0 (https://www.wikidata.org/wiki/Wikidata:Licensing) | Community, continuous | Yes |
| LC TGM, LCGFT | https://id.loc.gov/download/ (skosrdf.nt.gz, 2026-12-24) | "public domain data set" (https://id.loc.gov/about/) | Institutional | Yes |
| NDL authorities (NDLSH, NDLGFT) | https://id.ndl.go.jp/auth/ndla/sparql ; live | Use without application; state that the data came from Web NDL Authorities (https://id.ndl.go.jp/information/use/). The page also says NDL holds copyright unless noted | Daily for subject headings | Yes, with attribution; read the terms |
| RAMEAU (data.bnf.fr) | https://data.bnf.fr/sparql ; live | "Licence Ouverte", keep source and date (https://data.bnf.fr/licence) | Institutional | Yes, with attribution |
| comfyui-stylebook | https://github.com/EnragedAntelope/comfyui-stylebook ; d7dad2ca, 2026-12-23 | MIT, whole repo (LICENSE at that commit); no separate data licence | Active; repo created 2026-08-02, 71 commits, 17 stars | Yes (MIT notice) |
| Fooocus sdxl_styles | https://github.com/lllyasviel/Fooocus ; ae05379c | GPL-3.0 code repo, no separate data licence | Last push 2025-12 | Copyleft; avoid. Includes files taken from other packs |
| sdxl_prompt_styler | https://github.com/twri/sdxl_prompt_styler ; 51068179 | MIT | Last push 2024-05 | Yes |
| MK-Styles | https://github.com/K3nt3L/MK-Styles ; ec4941af, 2024-02 | CC0-1.0; the CSVs aggregate other authors' packs | Dormant | Own `mk.csv` only; provenance of the rest unclear |
| ComfyUI-Z-Image-Prompt-Builder | https://github.com/VividMuse-AGI/ComfyUI-Z-Image-Prompt-Builder ; b3e2df36, 2026-11 | MIT | Active; created 2026-08 | Yes |
| ComfyUI-PerfectLab | https://github.com/perfectmodelslab/ComfyUI-PerfectLab ; 4969e9cf, 2026-11 | MIT | Active | Yes |
| comfyui-portrait-master | https://github.com/florestefano1975/comfyui-portrait-master ; c8d50f01, 2026-12 | GPL-3.0 | Active | Copyleft; avoid |
| stable-diffusion-simple-wildcards | https://github.com/Avaray/stable-diffusion-simple-wildcards ; 0084bf84, 2026-12 | MIT for own content; NOTICE.md says third-party lists are not covered | Active | Check NOTICE per file |
| film-stock-intelligence | https://github.com/yuehonam0729-del/film-stock-intelligence ; 4656fcad, 2026-08 | CC BY 4.0 for data (DATA_LICENSE.md), https://creativecommons.org/licenses/by/4.0/ | Small project | Yes, with attribution (film stocks only) |
| ai-card-style-guide-zhtw | https://github.com/allen-0777/ai-card-style-guide-zhtw ; bd4b01ef | CC BY 4.0 for documents (LICENSE) | Active | Yes, but social-card layouts, 0 hits |
| cinematic-video-prompt-skill | https://github.com/Rylaispirit/cinematic-video-prompt-skill ; 389c193c | MIT | 2026-09 | Yes; free-form Markdown tables |
| Krea2 PromptStyler | https://github.com/Gothdir/ComfyUI-Krea2-PromptStyler ; c9529cb5 | **No licence stated** | 2026-08 | No |
| Douleb SDXL-A1111-Styles | https://github.com/Douleb/SDXL-A1111-Styles ; b4584242 | **No licence stated** | 2023 | No |
| Aesthetics Wiki | https://aesthetics.fandom.com ; API 2026-12-24 | CC-BY-SA per site API (licence page https://www.fandom.com/licensing returned 403) | Community | Share-alike |
| CARI | https://cari.institute/aesthetics | "(c) Consumer Aesthetics Research Institute 2026"; no reuse licence seen | Active | No |
| CameraBench | https://huggingface.co/datasets/syCen/CameraBench ; 659f73c8 | CC BY 4.0 (dataset card) | 2025-07 | Yes (camera motion only) |
| CineTechBench | https://huggingface.co/datasets/Xinran0906/CineTechBench ; e2d0eaf9 | CC BY-NC-ND 4.0 (dataset card) | 2025-08 | No |
| WikiArt (huggan) | https://huggingface.co/datasets/huggan/wikiart ; d559852d | "only for non-commercial research purpose"; tag `unknown` | 2023 | No |
| AVA style list; Flickr Style names | GitHub mtobeiyf/ava_downloader; BVLC/caffe | No data licence checked / stated for the lists | Dormant | No (14 and 20 words, not worth it) |

### 2b. Content and coverage

| Source | Entries | Label languages | Descriptions originally written in | Hierarchy | Visible traits | Names | Raw | Right sense (photo / film-tv / anim-print-cg) |
|---|---|---|---|---|---|---|---|---|
| Wikidata | 514 items kept from 740 label hits | en ja zh-Hant zh-Hans | Multilingual community; the descriptions read here were English | Class links (`P31`, `P279`), uneven | No (one-line definitions) | Persons exist as separate items; separable by type | 98 | 95 (37/37/21) |
| AAT | 109 matched concepts read; total not measured | en; zh-Hant and pinyin on 49 covered terms; few ja | English scope notes (some Spanish, Dutch); Chinese terms are a translation | Yes, deep | Partly (scope notes on 108 of 109) | None found; people are in a separate file (ULAN) | 66 | 58 (28/16/14) |
| stylebook | 814 styles + 146 modifiers + 1,212 artists | en | English | 12 categories; modifiers by axis | **Yes**: `tags`, `prose`, `negative` on every style | See 3c | 46 | 42 (19/12/11) |
| RAMEAU | probed with about 40 hand-picked French headings | fr | French | Yes (not downloaded) | No | Not checked | 27 | upper bound only (hand-picked headings) |
| TGM | 8,144 preferred labels | en | English | Yes (broader) | Partly (scope notes) | Not measured | 20 | 19 (12/2/5) |
| NDL | 22 label hits; total not measured | ja | Japanese | Yes (not examined) | No | Name authorities are separate | 15 | 13 (2/5/6) |
| LCGFT | 2,685 preferred labels | en | English | Yes (broader) | No (genre definitions) | Genre terms only | 13 | 11 (1/6/4) |
| cineskill | prose tables, not counted | en prompts, vi notes | Vietnamese / English | Headings | Short glosses | Not measured | 27 (text mention) | not reviewed |
| Aesthetics Wiki | 1,159 articles + 1,310 redirects (titles only) | en | English | Not used | In article text, not fetched | Some franchise titles; not measured | 7 | 7 |
| avaray | 4 files, about 197 lines | en | English | No | No | Artist files are separate | 5 | 5 |
| Fooocus | 277 names | en | English | File / name prefix | Yes (prompt strings) | about 16 names (6%) carry artist or game names; only a `game-` prefix separates some | 4 | 4 |
| Z-Image builder | about 2,776 label strings; 92 fields | zh-Hans (UI has en keys) | Simplified Chinese | Category > field > option | Short phrases | Not measured | 3 | 3 |
| sdxl_prompt_styler | 107 names | en | English | Prefix | Prompt strings | Game names present | 2 | 2 |
| MK-Styles | 204 names | en | English | No | Prompt strings | Separate `famous_artists.csv` | 2 | 2 |
| portrait-master | 278 lines | en | English | One file per axis | No | None seen | 1 | 1 |
| Krea2 | 130 camera strings; 392 artist entries | en | English | Keys | No | Separate `artists.json` | 3 | n/a (no licence) |
| CARI | 90 unique names (of pages fetched) | en | English | Era fields | Images only | None seen | 0 | n/a |
| CameraBench | 34 motion labels | en | English | Prefix | Labels only | None | 0 | 0 |
| CineTechBench | 610 images, 39 values in 6 categories | en | English | Category > value | Labels only | Film stills from named films | 0 | n/a |
| zhtw-cards | 103 styles | zh-Hant | Traditional Chinese | Tags | Yes (layout, palette) | Not measured | 0 | 0 |
| PerfectLab | 381 short strings | en | English | n/a (code) | Some | Not measured | 0 | 0 |

WikiArt: 27 style classes, 11 genre classes, 129 artist classes in a separate column (dataset card). Not run in the coverage test.

## 3. Coverage results

### 3a. Method

- Normalisation: NFKC, lower case, colour = color, `_` `-` and punctuation as spaces.
- Keys: the row's own en / ja / zh names plus hand-written same-sense variants (`myscripts/aliases.py`). The variants raise hit rates, so these are not exact-row-name numbers.
- List sources: label or alias equals a key, or key + `s` / `photography` / `style` / `look`.
- The parser first split "CG / gal-game coloring" wrongly; fixed and re-run.

### 3b. Unions (right sense)

| Union | Total /128 | photo /48 | film-tv /48 | anim-print-cg /32 |
|---|---|---|---|---|
| Authority files (AAT, LC, Wikidata, NDL, RAMEAU) | 100 | 39 | 39 | 22 |
| AAT + stylebook + Wikidata | 100 | 40 | 38 | 22 |
| AAT + stylebook | 70 | 33 | 21 | 16 |
| LCGFT + TGM | 28 | 13 | 8 | 7 |
| All sources | 104 | 42 | 40 | 22 |

Japanese and Chinese: right-sense Wikidata hits matched a Japanese key on 74 terms and a Chinese key on 62. Of the 98 raw Wikidata terms, 91 have some Japanese label, 63 zh-Hant, 58 zh-Hans (an item label exists, not necessarily checked for sense). AAT gives zh-Hant for 49 of its 66 raw terms.

### 3c. comfyui-stylebook in detail

- Where the text lives: `data/styles/*.py` (12 files), plus `data/modifiers.py` and `data/artists.py`. All read at d7dad2ca with `ast` parsing; nothing imported or run.
- Styles: 814. anime_manga 55, art_movements 74, collage_mixed 33, comics 33, craft_material 124, film_cinema 74, illustration 50, object_artifact 70, painting 76, photography 86, print_graphic 71, three_d_digital 68.
- Fields: `id, label, category, aliases, tags, prose, negative, preview, blocks` on all; `emphasis` 67, `namesake` 33, `scene` 33, `depicts` 21. 2,378 aliases. `tags` averages 260 characters.
- Modifiers: 146 (lighting, colour grade, era, era dress, artefact, mood), with the same trait fields.
- Coverage: 46 terms raw (28 by label, the rest by alias only), 42 after removing wrong senses.
- Wrong senses removed: "Low-Poly" is not the PS1 look; alias `zine` points to underground comix; alias `filmed television` points to kinescope recording; alias `35mm` sits on a modifier, not on the film format. Also near only: "cel animation" points to 90s cel anime; "dye transfer" to a photographic print.
- Trait quality, sample read: wet plate, Y2K digicam, CCTV, Super 8 and film noir entries name concrete visible features. Some mix in non-visible or era cues ("Victorian era aesthetic").
- **Where the descriptions come from: the repo does not say**, in the README, `AGENTS.md`, `ARCHITECTURE.md`, `docs/custom-styles.md` or the file headers I searched. `artists.py` calls its records "hand-curated"; the README says negatives are "hand-written". No references or source URLs. 11 commit messages carry `Co-Authored-By: Claude Opus 5`. Treat the trait text as unsourced, possibly AI-drafted, and check it against authority sources before presenting it as sourced.
- Names: 33 of 814 styles (4.1%) carry a `namesake` field (directors, manga artists). 17 labels have a parenthesis, several naming a creator or studio. Franchise-named styles exist (Peanuts, Dragon Ball and others).
- **Licensed name list tied to style:** `data/artists.py`, 1,212 records (fine-art 568, photography 192, illustration 184, comics 122, film 105, digital 41), each with `label`, `aliases`, `category` and a 12-25 word style descriptor. MIT, and already separate from the style files. It is the best-structured name list found. Descriptor provenance is as unsourced as above. Living artists are likely included; share not measured.

### 3d. Spot checks

A seeded random sample of 30 matches plus a read of the Wikidata and AAT match lists. Wrong senses found:

| Match | What it really was |
|---|---|
| AAT `35mm` | motion-picture film, not the still format |
| AAT `neon lights` | lamps, not a lighting look |
| AAT `染色` | textile dyeing / staining, not film tinting |
| AAT `dye transfer` | photographic print process |
| AAT `shutter bars` | window-shutter hardware |
| AAT `transmitted light` | physics term, not anime 透過光 |
| AAT `CGs` | character generators |
| AAT `rosettes` (also TGM, Wikidata) | ornaments, not print rosettes |
| AAT `大判` | Japanese gold coin (that row has other right matches) |
| Wikidata `Para` | wards, ships, dictionary entries |
| Wikidata / NDL `ハーモニー` | music, places |
| Wikidata `DV`, `Kinescope`, `VHS`, `ジン` | a newspaper, a video company, an astronomy survey, game characters (some rows also have right items) |
| LCGFT `Facsimiles`, `Photographs` | too broad |

Broad but kept: AAT "medium format" and "large format" (generic size terms), Amateur films for home movies, Portraits for studio portrait.

## 4. Terms no source covers

No match at all (18): editorial photography; New Color Photography; pull processing; expired film; phone portrait mode; social-media filter look; Two-colour Technicolor; muted/dark streaming grade; Ozu style; videotaped studio drama ("video look"); 1990s TV drama; film scratches and dust; VHS head-switching noise; 1970s anime; modern anime compositing (撮影処理); watercolor coloring; light-novel illustration; stylised 3D.

Matched only in a wrong sense (6): shutter bar; transmitted light (透過光); para gradient (パラ); harmony still (ハーモニー); CG / gal-game coloring; CMYK rosette.

So 24 of 128 need own wording or a new source. Anime production terms (撮影処理, 透過光, パラ, ハーモニー, ギャルゲ塗り) are the clearest hole: I found no downloadable Japanese glossary.

## 5. Rejected or low value

| Source | Why |
|---|---|
| Krea2 PromptStyler, Douleb styles | No licence stated |
| CineTechBench | Non-commercial, no derivatives; only shot/angle/colour/light labels |
| WikiArt | Non-commercial research only; painting movements, which the vocabulary already leans to |
| CARI | No reuse licence |
| Aesthetics Wiki | Share-alike; internet aesthetics, 7 hits |
| Fooocus, portrait-master | GPL-3.0; 4 and 1 hits |
| CameraBench, ShotBench, CineScale | Camera motion / shot scale, not looks. ShotBench card says Apache-2.0; its data files were not listed. CineScale repo LICENSE is MIT for the website; data licence not checked |
| AVA, Flickr Style | Tiny lists (HDR only hit) |
| Media Arts Database (https://github.com/mediaarts-db/dataset) | Bibliographic records of manga, anime, games; free reuse stated in README, but no style vocabulary seen. Data not downloaded |
| zhtw-cards | Layout styles for social cards |
| Wikidata class "internet aesthetic" (Q108300140) as queried | Returned occupations and unrelated items; do not use the class dump unfiltered |

## 6. Not verified

- **Sites I could not use:** GND (lobid.org) did not respond; ICCD (Italian) and Opentheso did not respond; BnCF Nuovo soggettario returned 403 (not retried); Japanese Wikipedia returned 429 during the glossary search (stopped). So **German and Italian origin-language sources were not covered**, and French only through RAMEAU probes.
- **Japan Search:** its robots.txt disallows `/rdf/`. I sent one SPARQL query there before reading that line, got nothing usable, and made no further calls. No vocabulary download found. Cultural Heritage Online was not queried.
- **Japanese GitHub / Hugging Face search** (アニメ撮影用語, 画風, 浮世絵, 写真用語, 映画用語) returned no repositories or datasets in the output. This is weak evidence of absence.
- **AAT:** `vocab.getty.edu` SPARQL gave 404/504 and the bulk download host did not answer. Matching used top-5 reconciliation results per key, so some AAT hits may be missed. Total size not measured. Licence statement not read on a Getty page.
- **Not found or not downloaded:** MovieNet, ShotDeck tags, BAM, LAION/Midjourney style lists, Civitai wildcard packs, WikiArt class names, AVA/Flickr licences.
- **Uncounted:** artist/name share for most sources; visible-trait quality beyond a small sample.
- Coverage depends on my hand-written variants. Right-sense review was by eye and not independently checked.
- A local safety hook twice stopped a command because its analysis timed out. One coverage script was written to a file and run; the second job (licence pages) was redone with plain `curl` and `WebFetch`.
