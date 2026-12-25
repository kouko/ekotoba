# ekotoba inventory: architecture, interior, industrial/product, fashion

## Conclusion
The dataset holds many THINGS (garments, furniture, devices, rooms, some buildings) but little DESIGN VOCABULARY (styles, building parts, materials, processes, silhouettes, fabrics, lighting types). Only clothing has its own category. Add design terms, not object nouns.

## How to read the numbers
- Field membership is a hand-picked judgement (lists in `inventory/fields.py`); counts are computed from it. Fields overlap (furniture, household, bags), so do not add them up.
- Test words: exact match on names, synonyms, search forms, anime tag and aliases, with case, hyphen and underscore folded (`inventory/words.py`). Partial = substring or whole-word hit inside a longer form; mostly unrelated words.
- Full per-word results with ids and names: `inventory/words.txt`. Full per-field output: `inventory/fields.txt`.

## 1. Per field

| Field | Entries | No zh | No ja | Missing either | Test words found / partial / not |
|---|---|---|---|---|---|
| Architecture | 100 | 1 | 9 | 9 | 16 / 4 / 30 |
| Interior | 138 | 1 | 16 | 16 | 15 / 2 / 20 |
| Industrial/product | 501 | 31 | 68 | 70 | 14 / 3 / 17 |
| Fashion | 2562 | 74 | 523 | 527 | 23 / 8 / 23 |

Some "found" hits are loose and are really gaps: "roof tiles" hits rooftop; "gothic" hits goth fashion and Gothic art (no Gothic architecture); "floor lamp" hits the generic lamp; "pendant lamp" hits chandelier / hanging light; "exposed brick" hits brick wall; "column" also hits pole.

### Architecture
Subcategories (field / total in subcategory): scene/city 46/73, scene/indoors 37/58, style/movement 14/183, composition/work-form 2/140, style/concept 1/57.

Representatives (id, en / zh / ja):
- ek-001680 torii / 鳥居 / 鳥居
- ek-000559 building / 建築物 / ビル
- ek-001771 house / 房子 / 家
- ek-001774 east asian architecture / 東亞建築 / 東アジアの建築
- ek-001968 bridge / 橋 / 橋
- ek-002111 pillar / 柱子 / 柱
- ek-002284 castle / 城堡 / -
- ek-002612 tower / 塔 / タワー
- ek-002927 shrine / 神社 / 神社
- ek-003402 arch / 拱門 / アーチ
- ek-004269 column / 圓柱 / カラム
- ek-006217 pagoda / 寶塔 / パゴダ
- ek-002969 shouji / 障子 / 障子
- ek-006508 Art Deco / 裝飾風藝術 / アール・デコ
- ek-009071 Googie / 古奇建築 / グーギー建築

Holes (not found or only partial):
- Styles: brutalism, renaissance architecture, modernism, postmodernism, deconstructivism, metabolism, romanesque (only a fresco entry and unrelated words).
- Regional types: sukiya, shoin-zukuri, gassho-zukuri, machiya, siheyuan, shikumen, tulou, dougong.
- Parts and materials: cornice, pediment, capital, vault, dome, flying buttress, gable, eaves, facade, curtain wall, atrium, courtyard, pilotis, cantilever, colonnade, skylight, bay window, rose window, exposed concrete.

### Interior
Subcategories: scene/indoors 58/58, objects/furniture 39/39, objects/household 34/207, objects/decorations 7/131.

Representatives:
- ek-001413 tatami / 榻榻米 / 畳
- ek-001603 bedroom / 臥室 / 寝室
- ek-002440 kitchen / 廚房 / キッチン
- ek-001331 classroom / 教室 / 教室
- ek-004784 fireplace / 壁爐 / 暖炉
- ek-001830 sliding doors / 推拉門 / 引き戸
- ek-000395 chair / 椅子 / -
- ek-000615 couch / 沙發 / ソファー
- ek-002387 kotatsu / 被爐 / こたつ
- ek-006202 canopy bed / 四柱床 / 天蓋ベッド
- ek-000513 curtains / 窗簾 / カーテン
- ek-003976 chandelier / 吊燈 / シャンデリア
- ek-001409 lamp / 室內燈具 / ランプ
- ek-002218 vase / 花瓶 / 花瓶
- ek-006127 wallpaper (object) / 壁紙（房間裝飾） / 壁紙（オブジェクト）

Holes:
- Styles: wabi-sabi, japandi, mid-century modern, Scandinavian, industrial, maximalism, bohemian, rustic, shabby chic (only minimalism exists).
- Spaces: washitsu, tokonoma, loft, open kitchen.
- Surfaces: wainscoting, crown molding, parquet (only marquetry), marble as a surface.
- Lighting and furniture: wall sconce, indirect lighting, recessed light, coffee table, sideboard.

### Industrial / product
Subcategories: objects/household 207/207, objects/electronics 67/67, objects/bags 61/61, objects/vehicles 49/49, objects/furniture 39/39, style/finish 33/33, objects/instruments 27/27, composition/work-form 8/140, style/look 5/119, style/movement 5/183.

Representatives:
- ek-000612 smartphone / 智能手機 / スマートフォン
- ek-001186 camera / 相機 / カメラ
- ek-005088 corded phone / 有線電話 / -
- ek-004636 phonograph / 留聲機 / レコードプレイヤー
- ek-001244 car / 汽車 / スポーツカー
- ek-002045 motorcycle / 摩托車 / バイク
- ek-002428 bicycle / 自行車 / ママチャリ
- ek-000395 chair / 椅子 / -
- ek-004277 desk lamp / 檯燈 / デスクランプ
- ek-001048 handbag / 手提包 / -
- ek-006604 matte finish / 霧面 / マット仕上げ
- ek-009310 Product Design Render / - / -
- ek-009184 Memphis Design / 孟菲斯集團 / メンフィス
- ek-006466 Frutiger Aero / Frutiger Aero / Frutiger Aero
- ek-006573 flat design / 扁平化設計 / フラットデザイン

Holes:
- Styles: streamline, skeuomorphism, neumorphism, glassmorphism, unibody, modular, good design.
- Materials and processes: anodized aluminium, brushed metal, stainless steel, carbon fiber, bakelite, plywood, injection molding, 3D printing, chamfer.
- Other: concept car, toaster. "ergonomic" and "industrial design" appear only inside longer names.

### Fashion
Subcategories (all clothing entries count): tops 370, bottoms-dresses 252, details 248, footwear-hosiery 191, neckwear-gloves 191, hair-ornaments 184, headwear 177, outfits 157, uniforms 134, jewellery 127, pattern-fabric 92, swimwear 90, traditional 86, wearing-state 79, glasses-masks 70, armour 50; plus objects/bags 61, composition/work-form 2, style/concept 1.

Representatives:
- ek-000588 china dress / - / チャイナドレス
- ek-000164 kimono / 和服 / 着物
- ek-002133 hanfu / 漢服 / ハンフー
- ek-005026 hanbok / 韓服 / ハンボク
- ek-001367 gothic lolita / 哥特洛麗塔 / ゴシックロリィタ
- ek-000927 lolita fashion / 洛麗塔時尚 / ロリィタファッション
- ek-005159 streetwear / 街頭風 / ストリート系
- ek-000083 pleated skirt / 百褶裙 / プリーツスカート
- ek-002676 trench coat / 風衣 / トレンチコート
- ek-000478 blazer / 休閒西裝外套 / ブレザー
- ek-003645 tuxedo / 男式晚禮服 / タキシード
- ek-005734 houndstooth / 千鳥格紋 / 千鳥格子
- ek-000769 lace / 蕾絲 / レース
- ek-000481 denim / 牛仔布 / デニム
- ek-001744 raglan sleeves / 插肩袖 / ラグラン

Holes:
- Silhouettes and cuts: New Look, A-line, H-line, empire waist, mermaid dress, bias cut, draping.
- Industry: haute couture, ready-to-wear, runway, lookbook.
- Aesthetics: gorpcore, cottagecore, normcore, grunge, athleisure, techwear, boho chic, preppy, mori girl.
- Fabrics: tweed, paisley, corduroy, chiffon, cashmere, organza, velvet, silk, linen, wool (the last four appear only inside other names).

## 2. Authors who are not picture makers (of 1217)

| Kind | Count |
|---|---|
| Architects | 16 |
| Product/industrial designers | 4 |
| Fashion designers | 0 |
| Interior designers | 0 |
| Companies, groups, duos | 7 |
| Union (Eames is in two rows) | 26 |

- Architects: Alvar Aalto ek-007583, Antoni Gaudi ek-007607, Bjarke Ingels ek-007668, C.F.A. Voysey ek-007717, Charles Rennie Mackintosh ek-007726, Eero Saarinen ek-007833, Frank Gehry ek-007896, Frank Lloyd Wright ek-007897, I.M. Pei ek-008033, Le Corbusier ek-008210, Louis Kahn ek-008242, Mies van der Rohe ek-008316, Oscar Niemeyer ek-008383, Santiago Calatrava ek-008522, Tadao Ando ek-008588, Zaha Hadid ek-008727.
- Product/industrial: Charles and Ray Eames ek-007722, Dieter Rams ek-007803, Syd Mead ek-008584, Isamu Noguchi ek-008042.
- Groups/duos: CLAMP ek-007750, M/M Paris ek-008256, Charles and Ray Eames ek-007722, Alice and Martin Provensen ek-007577, Leo and Diane Dillon ek-008218, Bernd and Hilla Becher ek-007659, Joel and Ethan Coen ek-007758. No commercial company or brand.

Method: classified from my knowledge of each name (the entries have no profession field); a keyword scan of record texts and a name scan were cross-checks. Borderline and NOT counted: Theo van Doesburg, El Lissitzky, Hundertwasser, Bernini, Michelangelo, Piranesi, Sonia Delaunay, Anni Albers, Gunta Stölzl, William Morris, Camille Walala, Shoji Hamada, Massimo Vignelli. Sculptors and installation artists also sit in this domain and were not counted.

## 3. Rename author -> creator, plus a role field

### Code, docs, config: 27 files, 360 lines (`inventory/ren.py`)
Excludes docs/loom, .jsonl, plugin/NOTICES.md (licence text) and the manifest "author" key in plugin/.claude-plugin/plugin.json, which must NOT be renamed. A few plain-English "page authors" lines match too (e.g. inputs/records/guide.md:183), so this is an upper bound.

inputs/ (30 lines)
- inputs/categories.json:215-216,219-220,224-230
- inputs/records/guide.md:1,22,127,145,183,226,269,271,321,418-419,466,471-472,513,518,569,884-885

pipeline/ (57)
- pipeline/build.py:59,104,155,177
- pipeline/maintain.py:19,42-43,82,172,855
- pipeline/records.py:1,18,40,58,64,74-75,110,119,147,162,185-186,201-202,239,242,246,257,444,527,547-549,552,556-557,618,661,668,670-671,673-675,678-680
- pipeline/sources.py:19
- pipeline/stylebook.py:1,15,17,20,25,41,46,113

plugin/ekotoba/ (28)
- plugin/ekotoba/cli.py:19,43-44,71,141,302,307-308,318-319,324-325,682,763,767
- plugin/ekotoba/dataset.py:11,54,91-92,115,183,341-342,382-385,391

plugin/skills/ (24)
- plugin/skills/visual-vocabulary/SKILL.md:26-27,62,64,76-77,86,124,129,134-135
- plugin/skills/visual-vocabulary/references/styles-and-authors.md:1,3-4,32,67,69-71,83-85,99,102

plugin/data/ (19)
- plugin/data/catalogue.json:10,12,14-16,23,31,39,47,55,63,71,81,83,85,1114
- plugin/data/manifest.json:8,13-14

README (9)
- README.md:10,15,57,70,74,82,88,162,166

tests/ (193)
- tests/fixtures/dataset/catalogue.json:115,117-118,122,124-125,127-128,131,148
- tests/fixtures/dataset/manifest.json:8,14-15
- tests/test_cli_search.py:14,94,165,168,170,172-175,178-179,181,185,212,217,219-220,235,329
- tests/test_cli_styles.py:100,168,183,198-199
- tests/test_dataset.py:19,97,156,159-160,233,241
- tests/test_inputs.py:15,27,83-84,98-117,129-130,156-157,409,462,464,466,551,553,555,702-705,707-708,713
- tests/test_maintain.py:527,533-534,539,703,721,758,768,786-787,793
- tests/test_plugin.py:20,74,76,85,103,110-113,118-119,131-132
- tests/test_real_dataset.py:20,124,164-165,171-182,184-187,190,194-195,197
- tests/test_records.py:1,15,20-21,27-29,31-32,49,56,133,138,200,205,415,417,422-423,426,429-430,505,507-508,520,527,545,566,580,590,595,635-636,645-646,654
- tests/test_selection.py:347,350,354-357,359,362,364-365,367,375
- tests/test_sources.py:65,179
- tests/test_stylebook.py:49,52,56,97,103,110,112,114

### Data lines (.jsonl) holding the identifier
| File | Lines |
|---|---|
| inputs/dropped-claims.jsonl | 1876 |
| inputs/decisions.jsonl | 1217 |
| inputs/selection.jsonl | 1217 |
| inputs/style-terms.jsonl | 1217 |
| inputs/stylebook.jsonl | 1212 |
| inputs/records/stylebook-decisions.jsonl | 1212 |
| inputs/mappings.jsonl | 1191 |
| inputs/records/checks.jsonl | 21 |
| inputs/records/research.jsonl | 21 |
| plugin/data/visual-authors/author.jsonl | 1217 |
| plugin/data/records/styles.jsonl | 721 |
| tests/fixtures/dataset/records/styles.jsonl | 3 |
| tests/fixtures/dataset/visual-authors/author.jsonl | 1 |

### Paths to rename
- plugin/data/visual-authors/{author,references}.jsonl
- plugin/data/records/authors.jsonl
- tests/fixtures/dataset/visual-authors/{author,references}.jsonl
- tests/fixtures/dataset/records/authors.jsonl
- plugin/skills/visual-vocabulary/references/styles-and-authors.md (named at tests/test_plugin.py:20)

### Contract points
- Domain id `visual-authors`, category id `author`, 7 subcategory ids `author/*`.
- Record field `authors` (style to creator links) and the `record_files` key `authors`.
- CLI: `--domain visual-authors` and the JSON key `author_total`. `SCHEMA_VERSION = 2` is at pipeline/build.py:154; the rename likely needs a bump.
- `author:` key prefix in inputs. Entry ids (`ek-...`) do not contain the word.
- plugin/data/manifest.json checksums must be regenerated.
- `role`: a word search of pipeline/*.py and plugin/ekotoba/*.py found no existing identifier. Entry fields are assembled around pipeline/build.py:141-146 and 549-583.
