# Multi-level classifications that span media

Scope: how existing systems organise "kinds of image", and which menu structure to use.
Checked 2026-12-24. "snippet only" = seen in a search result, page not opened. "not sourced" = my own judgement or general knowledge.

## 1. Findings

**Main finding.** The library and museum systems examined (AAT, LCGFT, TGM) keep *what kind of thing it is* apart from *style/period* and from *process*. The image-generator style lists examined mix all of these in one flat or prefix-grouped list. Some list single looks (film noir, fashion editorial), but none of the lists read has a node for a compound look such as "1990s TV drama" or "disposable-camera snapshot"; such a look is a combination of values from several axes.

- AAT has 7 facets, ordered from abstract to concrete: Associated Concepts, Physical Attributes (includes Color, Design Elements), Styles and Periods, Agents, Activities (includes Processes and Techniques), Materials, Objects (includes Visual Works). So "Visual Works" and "Processes and Techniques" are hierarchies inside facets, not facets. https://www.getty.edu/research/tools/vocabularies/aat/aat_about.pdf (document dated 2008)
- LCGFT: every art and moving-image term sits under one broadest term, "Visual works"; Motion pictures, Television programs, Video recordings and Art were moved under it. https://www.loc.gov/aba/publications/FreeLCGFT/2022-LCGFT-intro.pdf
- LCGFT "Visual works" narrower terms include Art, Drawings, Photographs, Pictures, Prints, Motion pictures, Television programs, Video recordings, Maps, Portraits. https://www.loc.gov/aba/publications/FreeLCGFT/GENRE-FORM.pdf
- LCGFT deliberately leaves out time period and place; they go in separate record fields. Each term is one concept and several are assigned together (faceted). Same intro PDF.
- LCGFT records the work's form, not the carrier: a TV series on DVD is a television program. Same intro PDF.
- TGM II "genre" = pictorial type, viewpoint or purpose; it excludes artistic movements and styles. "Physical characteristic" = production process, instrument, markings, shape and size. No facets are required, but place, date and colour may be added as subdivisions. https://webarchive.library.unt.edu/eot2008/20080924095535id_/http:/www.loc.gov/rr/print/tgm2/ii.html and .../iii.html (archived copy)
- IPTC separates *how the pixels were made* (Digital Source Type: digital camera, multi-frame computational capture, scan of negative / positive / print, human digital creation, algorithmic, generative AI, screen capture, composite) from *what the picture shows* (Scene codes: headshot, half-length, group, night scene, aerial view...). https://cv.iptc.org/newscodes/digitalsourcetype/ and https://cv.iptc.org/newscodes/scene/
- Getty Images API: separate parameters for graphical style (photography, illustration, vector, fine_art), composition (18 values), mood (black_and_white, bold, cool, dramatic, natural, vivid, warm), orientation, number of people. Video has its own "image techniques" (animation, slow motion, black and white...). https://api.gettyimages.com/swagger/v3/swagger.json
- Adobe Stock API: content type photo / illustration / vector / video / template / 3D, plus orientation and AI-made yes/no. https://developer.adobe.com/stock/docs/api/11-search-reference
- Shutterstock API: image_type photo / illustration / vector. https://api-reference.shutterstock.com/
- Adobe Firefly: content type Photo or Art; effects grouped as Themes, Techniques, Materials, plus Color and tone, Lighting, Composition. snippet only (page refused access) https://www.adobe.com/learn/firefly/web/generate-gorgeous-images
- Midjourney: prompt basics name medium, environment, lighting among others. snippet only https://docs.midjourney.com/docs/prompts
- Google Imagen guide: two branches. Photography modifiers (camera proximity, position, lighting, camera settings, lens, film type) vs art and illustration styles starting from a medium. https://docs.cloud.google.com/vertex-ai/generative-ai/docs/image/img-gen-prompt-guide
- Google Gemini guide: organised by use case (photorealistic scene, stylised illustration/sticker, product mockup, minimalist, comic/storyboard). https://ai.google.dev/gemini-api/docs/image-generation
- OpenAI guide: no style catalogue; asks you to name medium, materials, light and colour. https://developers.openai.com/cookbook/examples/multimodal/image-gen-models-prompting-guide
- Community SDXL list (twri): 89 styles grouped by name prefix: misc 21, artstyle 18, game 13, futuristic 10, ads 9, papercraft 9, photo 9. The prefixes mix purpose, medium and theme. "film noir" is under photo. https://github.com/twri/sdxl_prompt_styler
- CARI: aesthetics grouped by period of peak popularity, filterable by earliest example, end of popularity and decade; defines them by attitudes and methods more than visual similarity, and says many artefacts fit none or many. https://cari.institute/faq , https://cari.institute/aesthetics
- Aesthetics Wiki: community wiki; its inclusion policy asks for visual motifs and palettes. snippet only https://aesthetics.fandom.com/wiki/Aesthetics_Wiki:Allowed_Pages
- Japan, MADB (media arts database): 4 fields (manga, anime, game, media art), then item vs collection, then type (anime: TV programme, video package, film, other...). The split is by release channel, not by look. https://github.com/mediaarts-db/dataset
- Japan, NDC: single decimal tree. 72 painting (726.1 manga, 726.5 illustration), 727 graphic design, 73 prints, 74 photography (746.7 video recording), 778 film under 77 theatre, with 778.77 animation and 778.8 TV drama. https://www.ndl.go.jp/file/data/catstandards/classification_subject/NDC10code202611.pdf
- Japan, NDLGFT: very small genre/form list; the 2024 guideline table has 9 terms (incl. 漫画, アニメーション, コンピュータゲーム), mapped to LCGFT terms. https://www.ndl.go.jp/file/data/catstandards/classification_subject/genre_manual_202403.pdf

### Usability evidence on levels and option counts
- Web hierarchy study: more depth hurt search; a medium depth/breadth structure beat the broadest shallow one (abstract only read). https://www.microsoft.com/en-us/research/publication/web-page-design-implications-memory-structure-scent-information-retrieval/
- NN/g: flat works when categories are distinct and recognisable; deep trees make labels generic; validate with card sorting and tree testing. https://www.nngroup.com/articles/flat-vs-deep-hierarchy/
- Flamenco image-search study (19 participants): the faceted "Matrix" view was generally preferred over a single tree, especially for browsing; 4 of 19 preferred the single tree, which was preferred for finding one specific image. https://flamenco.berkeley.edu/papers/flamenco02.pdf
- Choice overload: a meta-analysis (63 conditions, N=5,036) found an average effect near zero with large variation. https://econpapers.repec.org/RePEc:oup:jconrs:v:37:y:2010:i:3:p:409-425 . A 2015 meta-analysis reports an effect once complexity, task difficulty, preference uncertainty and goal are considered (snippet only) https://www.kellogg.northwestern.edu/faculty/research/detail/2015/when-product-assortment-leads-to-choice-overload-a-conceptual
- No study of style pickers for image generation was found. Any fixed number ("4-8 per level") is not sourced.

## 2. Independent axes

| Axis | Values (starter) | Independent? |
|---|---|---|
| A. Made with (medium / process) | lens capture: film still, instant film, disposable, early digicam, phone; electronic video: broadcast, VHS; hand: drawing, watercolor, oil; animation: cel, digital 2D, stop motion; print: woodblock, screen, riso, offset; computer: pixel, low-poly 3D, rendered 3D | Core axis. Analogue/digital is a property of each value, not a separate question |
| B. Made for (genre / purpose) | snapshot, portrait, editorial, advertising, documentary, TV drama, film genre, poster, cover, concept art | Largely independent of A (noir as photo, film or comic) |
| C. Era | decade | Partly dependent: A limits C (PS1-style cannot predate 1994, not sourced). C alone says little about looks without A |
| D. Art movement / aesthetic | ukiyo-e, Art Deco, vaporwave, Y2K | Independent of A in prompting; historically tied |
| E. Finish / artefacts | grain, halftone, scan lines, tracking noise, misregistration, paper texture | Mostly follows from A; can be added across media ("faux") |
| F. Light and colour | flash, hard/soft, low-key, palette, monochrome | Independent |
| G. Framing | shot size, angle, aspect ratio | Independent, except aspect ratio follows A and C |

## 3. Comparison of systems

| System | Levels | Top split | Photo / drawing / moving / print | Era; analogue vs digital | Faceted? | Licence / reuse |
|---|---|---|---|---|---|---|
| Getty AAT | facet > hierarchy > deep tree, several parents allowed | 7 facets | by work type (Objects) and process (Activities) | Era in Styles and Periods; analogue/digital only through process and material terms | Yes | CC0 since 2026 per Getty FAQ; older pages say ODC-By 1.0 |
| LCGFT | variable depth; 2,421 terms (2022, all disciplines) | per discipline; art + film/TV/video under Visual works | siblings under Visual works | Period excluded; carrier excluded | Yes (combine terms) | No statement on the PDF page; id.loc.gov calls its linked data set public domain https://id.loc.gov/about/ |
| TGM II | broader/narrower; 660 terms (2004) | alphabetical; genre vs physical characteristic | process terms for photos and prints; still images mainly | Date added as subdivision | Partly | insufficient data (LC page refused access) |
| IPTC | flat lists | separate vocabularies per question | source type: capture, scan, creation, AI | No era; analogue scan vs digital capture explicit | Yes | CC BY 4.0 (stated in the files) |
| Getty Images / Adobe Stock / Shutterstock | 1 level per filter | media type | photo, illustration, vector, video | none seen in the parameters checked | Yes (filters) | No reuse licence seen; treat as proprietary |
| Firefly / Midjourney / Google / OpenAI | 1-2 levels or prose | photo vs art (Firefly, Imagen) | photo branch vs art branch | by prompt words only | Loose facets | No list licence seen |
| SDXL twri list | 2 (prefix > style) | mixed prefixes | partial | style names only | No | MIT |
| CARI | 1 level + date filters | period | across media | Era is the main key | Date facet | © CARI; no open licence seen |
| Aesthetics Wiki | categories | many, overlapping | across media | by category | Loose | CC BY-SA (wiki API); attribution + share-alike |
| MADB | 3-4 | field (manga/anime/game/media art) | by field and release channel | date property | No | Dataset free for secondary use, with requests (mark edits etc.) |
| NDC | decimal tree | subject discipline | separate classes: 72, 73, 74, 778 | by sub-class / history numbers | No | insufficient data (JLA) |
| NDLGFT | flat | - | only manga, animation, game among visual forms | none | Combine | insufficient data |

## 3b. Candidate menu structures

**S1. One tree, medium first (3 levels).**
Photo / Film, TV and video / Animation / Drawing and painting / Print and graphic / 3D and games > family > look.
+ easy to explain; one path. - cross-media things (noir, ukiyo-e, Y2K, decades) get duplicated or hidden; cannot say "this look but in the 1970s".

**S2. Pure facets.**
User sets any of: Made with, Made for, Era, Finish, Light and colour, Framing.
+ maps cleanly onto the data and onto AAT/LCGFT/IPTC practice; any combination. - asks up to six questions; needs vocabulary the user may not have; allows impossible mixes (cel animation + 1920s + smartphone).

**S3. Looks first, facets underneath (recommended; not sourced, a design judgement).**
Level 1: six shelves as in S1. Level 2: named looks with a one-line plain description and "more". Each look is a stored preset of facet values (A-F). Level 3 (optional, skippable): change era, light/colour or framing only.
A look may sit on two shelves (AAT and LCGFT both allow several parents). Free text search goes straight to the look.
+ two picks reach a result; keeps facet data clean; defaults block impossible mixes. - presets must be written and maintained; needs rules for which adjustments each look allows.
If the picker shows only about four options at once (assumption about the host, not checked), merge to four shelves (Camera: photo+video / Animation / Hand and print / 3D and games) or show a plain numbered list.

### The ten looks in each structure
Traits are working descriptions, not sourced; years are approximate.

| Look (en / ja / zh-Hant) | Era | Visible traits | S1 path | S2 facet values (made / for / era / finish) | S3 shelf | Dataset |
|---|---|---|---|---|---|---|
| disposable-camera snapshot / 写ルンですのスナップ / 即可拍相機快照 | analogue, 1986- | hard direct flash, grain, casual framing, soft corners | Photo > snapshot | disposable film / snapshot / 1990s / grain, flash | Photo | missing (parts: film grain ek-001559) |
| 1990s TV drama / 90年代テレビドラマ / 1990年代電視劇 | analogue-transition, 1990s | 4:3, soft video or 16mm/35mm texture, flat warm lighting | Film/TV > TV | video or film, differs by production / TV drama / 1990s / softness | Film/TV | missing |
| film noir / フィルム・ノワール / 黑色電影 | analogue, c.1940-58 | black and white, low-key hard light, deep shadow | Film/TV > cinema | film / crime film / 1940s / grain | Film/TV (also Photo) | missing (low-key lighting not the same term) |
| cel anime 1980s / 80年代セルアニメ / 1980年代賽璐珞動畫 | analogue, 1980s | ink line, flat fills with hard shadow steps, painted background, film grain | Animation > cel | cel animation / animation / 1980s / grain | Animation | missing (cel shading ek-006552 is related) |
| watercolor / 水彩 / 水彩 | analogue (digital imitations) | translucent washes, bleeding edges, paper texture | Drawing and painting > watercolor | watercolor / - / any / paper texture | Hand | exists ek-001533, style/medium |
| risograph poster / リソグラフポスター / 孔版(Riso)海報 | digital-master print, 1980s- | few spot inks, visible dots, layer misregistration, uncoated paper | Print > riso | riso / poster / any / misregistration | Print | missing (poster ek-005217 exists) |
| PS1 low-poly / 初代PS風ローポリ / PS1低多邊形 | digital, c.1994-2000 | few polygons, warped low-resolution textures, jagged edges | 3D and games > low-poly | real-time 3D / game / 1990s / aliasing | 3D and games | missing (low poly ek-006460) |
| VHS home video / VHSホームビデオ / VHS家庭錄影 | analogue video, 1980s-90s | colour bleed, tracking noise, scan lines, 4:3, date stamp | Film/TV > video | VHS camcorder / home movie / 1990s / tracking noise | Film/TV (also Photo) | missing (vhs artifacts ek-006472, scan line ek-006461) |
| fashion editorial / ファッション誌エディトリアル / 時尚雜誌大片 | either | deliberate pose and styling, controlled light, layout space | Photo > editorial | unspecified / editorial / any / - | Photo | missing (magazine cover ek-003225) |
| modern anime film / 現代アニメ映画 / 現代動畫電影 | digital, 2000s- | clean line, gradients, compositing glow, detailed lit backgrounds | Animation > digital | digital 2D / animated film / 2010s / bloom | Animation | missing (anime coloring ek-003118) |

How each structure copes: S1 places all ten but forces one home for film noir and VHS, and "fashion editorial" silently assumes photo. S2 describes all ten but fashion editorial and watercolor leave facets empty, and 1990s TV drama has no single medium. S3 handles all ten; TV drama needs two presets (video-shot, film-shot).

How existing systems cover the ten: LCGFT has Film noir, Anime, Amateur films (home movies/videos point here), Watercolors, Risographs, Television soap operas; "Snapshots" is only a pointer to Photographs. SDXL list has film noir and fashion editorial. AAT coverage: insufficient data (term search failed).

### Dataset check: current subcategories

| Subcategory (count) | S1 | S2 facet | S3 role | Misfits seen |
|---|---|---|---|---|
| style/medium (87) | splits across all shelves | A | seeds looks and shelves | mixes software (blender, zbrush, aseprite), objects (dakimakura, lego, model kit), photo processes |
| style/movement (76) | no home; needs a cross-shelf branch | D | secondary filter | mixes genres (horror, science fiction) (B) and online aesthetics |
| style/period (11) | no home | C | Level 3 | also holds rubber hose animation, Taisho Roman (D) |
| style/effects (48) | leaf modifiers | E | preset ingredients | 16 censoring terms are content, not look |
| style/line (19) | under Drawing / Animation | A detail or E | adjust, drawn looks only | |
| style/colouring (14) | under Drawing / Animation | F or A detail | adjust | |
| style/brushwork (11) | under Painting | A detail | adjust, painted looks only | |
| style/finish (12) | under Painting / Print | E | adjust | |
| composition/framing (35) | outside tree | G | Level 3 or separate step | shot size and subject focus mixed |
| composition/layout (72) | partly Print and graphic | B (cover, poster, ad, comic) + G | some become looks | largest split needed; holds letterboxed, pillarboxed |
| composition/angle (26) | outside tree | G | separate step | |
| composition/lens (8) | under Photo | A detail / E | adjust, camera looks | long-exposure is a technique |
| light-colour/tone (27) | outside tree | F | adjust | theme colours and grading mixed |
| light-colour/effects (30) | outside tree | F, some E (halation, light leak) | preset ingredients | |
| light-colour/source (8) | outside tree | F | adjust | no on-camera flash |
| light-colour/direction (5) | outside tree | F | adjust | |
| light-colour/contrast (11) | outside tree | F | adjust | |
| light-colour/particles (38) | - | not a style facet (scene content) | leave out of style menu | |

Counts: style 278, composition 141, light-colour 119.

Other facet terms checked by script over all jsonl (names, synonyms, search_forms, anime_tag):
- exists: photograph ek-001421, painting ek-001267, drawing (as sketch) ek-000241, print/printmaking ek-006522, 3D computer graphics ek-001365, pixel art ek-001269 (style/medium); analog photography ek-006572, instant film ek-006593 (style/medium); film grain ek-001559, scan line ek-006461, halftone ek-001642, screentone ek-004008 (style/effects); poster ek-005217, ad ek-005581, magazine cover ek-003225, letterboxed ek-000585 (composition/layout).
- missing: illustration (イラスト/插畫), animation (アニメーション/動畫), moving-image frame (film still/screencap), documentary (ドキュメンタリー/紀實), cinematic (映画風/電影感), digital photography, smartphone photo (スマホ写真/手機照片), CCD digicam (コンデジ), on-camera flash (直焚きフラッシュ/機頂直閃), 4:3 frame.

## 4. Commonly confused terms
- Genre vs style: TGM excludes movements from genre; LCGFT does not separate genre from form; AAT keeps Styles and Periods apart. Do not use "genre" as a menu label without saying what it means.
- Form vs carrier: LCGFT calls a TV series on DVD a television program. "VHS home video" is a look from the recording medium; "home movie" is a genre.
- "Film": photographic film, a movie, or film-like grading.
- "Cel shading" (a colouring/rendering style) is not cel animation (a production method).
- "Low poly" today also means a clean modern faceted style; PS1 look adds warped low-resolution textures (not sourced).
- "Anime": LCGFT defines it as animation following Japanese stylistic conventions; MADB splits it by release channel.
- "Aesthetic": CARI means a design movement with commercial uptake; online use also means lifestyle trends.

## 5. Conflicts and gaps
- AAT licence: Getty FAQ says CC0 replaced ODC-By at the 2026 platform move (https://www.getty.edu/research-conservation/tools-databases/vocabularies/faqs); the editorial guidelines preface still says ODC-By 1.0.
- Choice-overload meta-analyses disagree (see section 1).
- Not opened / refused: Firefly help, Midjourney help, LC TGM pages (archived 2004 TGM II intro used instead), Aesthetics Wiki category page.
- AAT term-level lookup failed; AAT facet description comes from a 2008 document, so hierarchy names may have changed with the new platform.
- Stock sites: only API parameters verified, not current web filter panels.
- No usability study of image style pickers; no test with real users of any structure here. A card sort on the look names is the cheapest check.
- No Traditional Chinese classification system examined. Japanese stock-photo category systems not verified.
- Look traits, years and the S3 recommendation are not sourced.
