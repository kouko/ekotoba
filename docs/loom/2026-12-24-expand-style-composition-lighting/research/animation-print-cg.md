# Animation, comics/illustration, printing, game/3D looks

Research date 2026-12-24. Evidence marks:
- no mark = page opened; **[S]** = search result snippet/summary only ("snippet only"); **[U]** = no source found, general knowledge, verify before shipping.
- Trait text in the table is evidenced only as far as its mark; anything after "[U]" in a cell is unsourced.
- zh-Hant and most ja names are my renderings, not attested in the cited pages.
- Source quality is uneven: several are encyclopedias, vendor or tutorial pages. No reusable licensed word list was taken.

## 1. Findings: how the field classifies looks

1. Printing classifies by **plate type**: relief, planographic, intaglio, plus stencil (凸版/平版/凹版/孔版) [S] https://www.ndl.go.jp/file/event/exhibitions/kansai_202509/06_kaisetsu_202509.pdf ; https://www.jfpi.or.jp/printpia4/part2_03-07.html (relief/intaglio/planographic, offset).
2. Print identification (conservation) is by **what magnification shows**: dot/waffle pattern, rosette, reticulation, ink on the surface vs soaked in. https://psap.library.illinois.edu/collection-id-guide/photomechanical
3. Animation classifies by **what is manipulated** (drawings on cels, puppets, clay, cut paper) [S] https://ugc.futurelearn.com/uploads/files/26/1e/261e85c8-3b25-41eb-895e-c76b4ddc4eba/GLOSSARY.pdf , and separately by **frame economy** (full vs limited). https://en.wikipedia.org/wiki/Limited_animation
4. Japanese production treats the "photography" stage (撮影: compositing and effects) as its own layer: 透過光, パラ, フレア, グロー, ぼかし, colour tone. https://tooniq.co.jp/tools/anime-glossary/ ; https://www.inouejet.com/camera/ ; https://cgworld.jp/feature/201512-prisma-illya-cgw208t2-2.html (page truncated)
5. 3DCG splits photorealistic vs toon rendering (セルルック). https://cgworld.jp/terms/%E3%83%88%E3%82%A5%E3%83%BC%E3%83%B3%E3%83%AC%E3%83%B3%E3%83%80%E3%83%AA%E3%83%B3%E3%82%B0.html
6. Digital illustration classifies by **painting method** (アニメ / CG・ギャルゲ / 水彩 / 厚塗り). https://www.clipstudio.net/oekaki/archives/168849
7. Comics: gekiga is a **movement/genre**, not a technique; even its definition is loose. https://www.nippon.com/en/articles/-/16097

## 2. Independent axes

| Axis | Values | Independence |
|---|---|---|
| A Making process | hand drawing/paint; cel; digital 2D; 3D render; photographed object (puppet, clay, cut paper); pixel grid; voxel | Primary. Constrains B-E |
| B Surface rendering | flat fill; hard two-tone cel; soft airbrush gradient; watercolor; opaque thick paint; photoreal material | Fairly independent of A (cel-look 3D, stylised PBR) |
| C Line | none; uniform; variable brush; coloured (色トレス); heavy hatching; 3D outline | Independent |
| D Colour system | mono; 1-4 spot inks; CMYK process; limited digital palette; full RGB | Independent within digital; fixed by process in print |
| E Reproduction layer | none; woodblock; litho; letterpress; offset; screen; riso; photocopy; newsprint; CRT/VHS; film grain | **Truly independent, stackable** on any drawing style |
| F Lighting / post (撮影) | none; 透過光; パラ gradient; glow/diffusion; flare | Independent of A (cel and digital both have it) |
| G Carrier / format | TV frame 4:3; 16:9; comic page; book spread; magazine cover; poster; game screen with UI | Independent; sets aspect ratio and layout |
| H Genre / movement | gekiga, picture book, light-novel art, American comics, ukiyo-e | Not independent: a bundle of B+C+D defaults |
| I Era | 1920s ... 2020s | **Not independent**: a shorthand preset over A-F |
| J Motion economy | full, limited, on twos/threes | **Invisible in one still**; leave out of the menu (limited animation survives only as a flat, simple design/held pose) |

Menu suggestion (my inference): level 1 = "how does it look made?" (cartoon on TV/film, comic/illustration, printed thing, game/3D, handmade objects); level 2 = named preset (era/genre); level 3 = optional overlays from E and F.

## 3. Looks

Status = dataset check by script over names, synonyms, search_forms, anime_tag, subcategory in plugin/data/visual-basics/*.jsonl (casefold, NFKC, `_`/`-` as space, exact-string match only). "has ek-N" = exists (subcategory).

### Animation

| en / ja / zh-Hant | era (A=analogue, D=digital) | visible traits | dataset | source |
|---|---|---|---|---|
| rubber hose / ラバーホース / 橡皮管動畫 | A, 1920s-30s | jointless tube limbs, round shapes; [U] black-and-white, pie-cut eyes | has ek-006534 (style/period) | https://en.wikipedia.org/wiki/Rubber_hose_animation |
| cel animation / セルアニメ / 賽璐璐動畫 | A, 1910s-c.2000 | flat paint on clear sheet over painted background; [U] line and flat figure visibly differ from brushy backdrop, slight cel shadow/dust | missing | https://tooniq.co.jp/tools/anime-glossary/ |
| 1970s anime / 70年代アニメ / 70年代動畫 | A | [U] thick rough lines, earthy colours, ハーモニー stills, 4:3, film grain | missing as anime (only generic "1970s" ek-006447) | [U] |
| 1980s anime / 80年代アニメ / 80年代動畫 | A | [U] hard-edged multi-tone shadows and highlights, 透過光 glints, airbrush, saturated, 4:3 | has ek-002709 (style/period) | [U] |
| 1990s anime / 90年代アニメ / 90年代動畫 | A, late D transition | [U] softer/muted shadows, 35mm grain, 4:3 ([S] blog only for grain) | has ek-002030 (style/period) | [S] https://ani-emo.com/archives/1996 (blog-level results) |
| digital ink-and-paint anime (2000s) / デジタル彩色 / 數位上色動畫 | D, c.1998- | [S] much wider palette than cel paint; [U] perfectly even lines and fills, no grain, thin gradients | missing (ek-002435 "2000s" is generic) | [S] https://history.siggraph.org/?p=63522 |
| modern anime compositing / 撮影処理 / 後製攝影風 | D, 2010s- | flare, para gradients, glow, blur, colour tone layered over cel art | missing | https://cgworld.jp/feature/201512-prisma-illya-cgw208t2-2.html |
| transmitted light / 透過光 / 透過光 | A, imitated in D | light that spills and glows: magic, explosions, sun | missing | https://tooniq.co.jp/tools/anime-glossary/ |
| para gradient / パラ / 漸層色罩 | A, imitated in D | gradient tint over part of frame (shadow, sunset) instead of flat fill | missing | https://www.inouejet.com/camera/ |
| harmony still / ハーモニー / 止繪質感重繪 | A-D, famous 1970s-80s | a frozen frame repainted thick and painterly | missing | https://www.inouejet.com/camera/ |
| cel-shaded 3D / セルルック / 卡通渲染 | D, 2000s- | 3D forms with flat stepped shade, outlines, hand-tuned face shadows | has ek-006552 (style/colouring) | https://game.watch.impress.co.jp/docs/news/20150307_691725.html |
| 3DCG animation / 3DCG / 3D動畫 | D | rendered volume and materials | has ek-001365 (style/medium) | https://cgworld.jp/terms/ |
| stop motion / コマ撮り / 定格動畫 | A-D | real miniature objects, real light, shallow depth of field [U] | missing | [S] https://www.adobe.com/creativecloud/animation/discover/stop-motion-animation.html |
| clay animation / クレイアニメ / 黏土動畫 | A-D | malleable clay figures and sets; [U] fingerprints | has ek-006555 (style/medium) | https://www.adobe.com/uk/creativecloud/animation/discover/claymation.html |
| puppet animation / 人形アニメ / 偶動畫 | A-D | jointed puppets; [U] fabric/wood texture, miniature sets | missing | [S] same Adobe stop-motion page |
| cut-out animation / 切り絵アニメ / 剪紙動畫 | A-D | flat paper pieces, cut edges, layered | missing (static 切り絵 ek-006501 exists) | [S] FutureLearn glossary (above) |
| silhouette animation / 影絵アニメ / 剪影動畫 | A | black figures on lit coloured ground | missing (ek "silhouette" ek-001378 is generic) | [S] https://wikipedia.com/wiki/Cutout_animation |

### Comics and illustration

| en / ja / zh-Hant | era | visible traits | dataset | source |
|---|---|---|---|---|
| manga page / 漫画 / 漫畫 | A-D | mono line, black fills, panels [U] | has ek-000075 (composition/layout) | [U] |
| screentone / スクリーントーン / 網點(紙) | A sheet, D brush | naked-eye dot/line pattern; set by line count, density, angle | has ek-004008 | [S] https://ja.wikid.org/%E3%82%B9%E3%82%AF%E3%83%AA%E3%83%BC%E3%83%B3%E3%83%88%E3%83%BC%E3%83%B3 |
| gekiga / 劇画 / 劇畫 | A, late 1950s-70s | realism, cinematic close-ups/wides, line-built form; [S] dark hatching, rough angles | has ek-006578 | https://www.nippon.com/en/articles/-/16097 ; [S] https://en.wikipedia.org/wiki/Gekiga |
| American comics (vintage) / アメコミ風 / 美式漫畫 | A, 1930s-70s | uniform dots from overlay sheets, pink/green mixed from dot spacing and overlap; [U] black outline, off-white newsprint | has ek-006111 | https://en.wikipedia.org/wiki/Ben_Day_process |
| Ben-Day dots / ベンデイ・ドット / 班戴點 | A, 1879- | equal-size, evenly spaced dots in a flat area | missing | same |
| anime coloring / アニメ塗り / 賽璐璐上色 | D (imitates cel) | flat base and shadow, crisp boundary | has ek-003118 | https://www.clipstudio.net/oekaki/archives/168849 |
| CG / gal-game coloring / ギャルゲ塗り・ブラシ塗り / 遊戲立繪上色 | D, 2000s- | anime fills with airbrushed soft gradients on skin and hair | missing | same |
| watercolor coloring / 水彩塗り / 水彩上色 | A-D | translucent, paper texture, pooled edges, white left, splatter | missing as this term (watercolor ek-001533 and "watercolor effect" ek-006467 exist) | same |
| thick paint / 厚塗り / 厚塗 | D (imitates oil) | opaque, visible strokes, often no line art, heavy volume | has ek-004024, ek-006481 | same |
| light-novel illustration / ラノベ挿絵風 / 輕小說插畫 | D, 2000s- | [U] bright anime face, glossy highlights, colour cover + mono inserts | missing | insufficient data |
| picture book / 絵本 / 繪本 | A-D | not one look: watercolor, opaque gouache, cut/torn collage, mixed media | missing | [S] https://courses.worldcampus.psu.edu/welcome/lled462/samplecontent/02_overview_14.html |

### Printing

| en / ja / zh-Hant | era | visible traits | dataset | source |
|---|---|---|---|---|
| woodblock (Japanese) / 木版画 / 木版畫 | A | smooth wiped gradation (ぼかし), water-based colour [S]; [U] flat areas, carved outline, washi fibre | has ek-006651, ek-006522 | https://projects.mcah.columbia.edu/jaanus/node/5065 |
| woodcut (Western) / 木版（西洋） / 木刻版畫 | A | relief cut lines, wood grain may show | has ek-006652 | https://www.tate.org.uk/art/art-terms/w/woodcut |
| lithograph / リトグラフ / 石版畫 | A, 1800s- | crayon/wash marks, wide tonal gradation, colour per stone | has ek-006599 | https://www.tate.org.uk/art/art-terms/l/lithography |
| letterpress / 活版印刷 / 活版印刷 | A, revived | ink on surface, crisp hard edges, large dots/waffle; deep impression is mostly a revival habit [S] | missing | https://psap.library.illinois.edu/collection-id-guide/photomechanical ; [S] https://en.wikipedia.org/wiki/Letterpress |
| offset print / オフセット印刷 / 膠印 | A-D, 20th c.- | fine rosette dots, softer edges, fuzzy colour fringes if off register | **missing** (ek-006599 lithography carries 平版印刷, not offset) | same PSAP |
| halftone / 網点 / 半色調網點 | A-D | dot size varies with tone | has ek-001642, ek-006484 (colour) | https://en.wikipedia.org/wiki/Ben_Day_process |
| CMYK rosette / ロゼッタパターン / 玫瑰網花 | A-D | flower-like dot clusters under magnification | missing | PSAP |
| screen print / シルクスクリーン / 絹印 | A | stencil-edged flat shapes, ink pushed through mesh; [S] coarse dots; [U] thick opaque layer | has ek-006626 | https://www.tate.org.uk/art/art-terms/s/screenprint |
| risograph / リソグラフ / 孔版印刷(RISO) | D stencil, 1980s- | translucent spot and fluorescent inks, overlap colours, grain, slight blur, misregistration, roller marks, uneven fill | missing | https://en.wikipedia.org/wiki/Risograph |
| photocopy / コピー / 影印 | A-D | black, high contrast, toner sits on paper, edge shadows of original | missing | https://psap.library.illinois.edu/collection-id-guide/summary-officeprintcopy |
| mimeograph / ガリ版(謄写版) / 油印 | A | rough porous paper, clotted/spotty characters, oily halo | missing | same ("stencil copy") |
| zine / ZINE / 獨立小誌 | A-D | [U] photocopy/riso, cut-and-paste collage, staples; a format, not a process | partial: 同人誌 ek-003854 (objects) only; zine missing | [U] |
| newsprint / 新聞紙印刷 / 報紙印刷 | A-D | coarse ~85 lpi screen, dot spread, muddy detail on porous paper | object only: newspaper ek-003187; no print look | [S] https://en.wikipedia.org/wiki/Lines_per_inch |
| magazine page/cover / 雑誌(表紙) / 雜誌(封面) | A-D | finer 133-150 lpi on coated paper [S]; [U] masthead and cover lines | has 雑誌 ek-003630, magazine cover ek-003225 | [S] https://en.wikipedia.org/wiki/Dot_gain |
| poster / ポスター / 海報 | A-D | a carrier; process varies; [U] large flat shapes, display type | has ek-002379, ek-005217; "movie poster" missing | [U] |
| misregistration / 版ずれ・見当ずれ / 套色偏移 | A-D | colour fringes, gaps between plates | missing | PSAP; Risograph page |

### Games and 3D

| en / ja / zh-Hant | era | visible traits | dataset | source |
|---|---|---|---|---|
| pixel art / ドット絵 / 像素畫 | D | hard square pixels, limited palette | has ek-001269 | [S] https://en.wikipedia.org/wiki/Pixel_art |
| 8-bit console / 8ビット風 / 8位元風 | D, 1980s | NES: 64-colour master set, 4-entry palettes, about 25 on screen; flat, tiny sprites | missing | http://www.nesdev.org/wiki/PPU_palettes (25 is derived) |
| 16-bit console / 16ビット風 / 16位元風 | D, late 1980s-90s | 16-colour palettes per tile/sprite, up to 256 of 32,768 on SNES; more shading, dither | missing | [S] https://snes.nesdev.org/wiki/CGRAM |
| PS1 low-poly / 初代PS風 / PS1風 | D, mid-1990s | warped sliding textures, wobbling integer-snapped geometry, blocky unfiltered texels; [S] dithering. Wobble is mostly motion; in a still: warp and blocky texels | generic "low poly" ek-006460; PS1 look missing | https://hackaday.com/2026/02/06/why-playstation-graphics-wobble-flicker-and-twitch |
| pre-rendered sprites / プリレンダ / 預渲染 | D, 1990s | glossy 3D renders flattened to 2D sprites, fixed viewpoint | missing | [S] https://en.wikipedia.org/wiki/Donkey_Kong_Country ; term: https://cgworld.jp/terms/%E3%83%97%E3%83%AA%E3%83%AC%E3%83%B3%E3%83%80%E3%83%BC.html [S] |
| PBR realistic / PBR・フォトリアル / 寫實PBR | D, 2010s- | material response driven by base colour, metallic, roughness | "photorealistic" ek-006187 (filed as art movement photorealism); PBR missing | [S] https://www.khronos.org/gltf/pbr/ |
| stylised 3D / スタイライズ / 風格化3D | D | hand-painted maps, baked shading, higher saturation and roughness | missing | [S] https://gamedeveloper.com/art/physically-based-rendering-and-stylization |
| voxel art / ボクセルアート / 體素藝術 | D, 2010s- | cube-built forms | missing | [S] https://cgworld.jp/terms/%E3%83%9C%E3%82%AF%E3%82%BB%E3%83%AB.html |

### Overlay terms also checked
Exists: bloom/glow (ek-003293, ek-000774, ek-006585), diffusion/soft light 柔光 (ek-003293, ek-006631; ディフュージョン as a filter not confirmed), lens flare (ek-000774), film grain (ek-001559), VHS artifacts (ek-006472), scan lines (ek-006461), CRT ブラウン管 (ek-005567, an object), dithering (ek-005458), moire (ek-006605), line art (ek-001802), flat colour (ek-002115), paper texture (ek-006462), speed lines (ek-000484, ek-000888, ek-001969), ukiyo-e (ek-006463).
Missing: dot gain, 4:3 aspect ratio, xerography/トレスマシン line.

## 4. Commonly confused or misused terms

- **Ben-Day vs halftone**: equal dots (flat tint) vs varying dots (continuous tone). https://en.wikipedia.org/wiki/Ben_Day_process
- **Screentone vs halftone**: screentone is a much coarser, deliberately visible sheet/brush pattern [S].
- **Lithography vs offset**: both planographic; offset transfers via a rubber cylinder and is the modern commercial look. https://www.jfpi.or.jp/printpia4/part2_03-07.html . The dataset's 平版印刷 synonym on lithography can mislead.
- **孔版** covers screen print, riso and mimeograph; they look different. Do not map 孔版印刷 to riso alone.
- **Woodblock vs woodcut vs linocut**: Japanese water-based, gradated vs Western relief with grain; dataset has 版画 spread over ek-006522/651/652.
- **8-bit / 16-bit**: hardware-era style labels, not colour depth [S] https://www.adobe.com/uk/products/firefly/discover/pixel-art-styles.html
- **Limited animation** is not "cheap-looking" and not visible in one frame.
- **セル** today also means a digital character layer. https://tooniq.co.jp/tools/anime-glossary/
- **アニメ塗り / cel shading / セルルック**: 2D painting method vs 3D render technique; same visual family.
- **ハーモニー** (anime paint technique) is not the Toon Boom "Harmony" software.
- **厚塗り vs impasto**: digital 厚塗り has no physical thickness; dataset carries 厚塗り twice (ek-004024, ek-006481).
- **gekiga** is not just "realistic manga"; many authors kept cartoony character design. nippon.com link above.
- **PBR is not a synonym for photoreal**; stylised art also uses it [S].

## 5. Conflicts and gaps

Conflicts
- 8-bit: one reading is 256 colours; console usage is a few per sprite. NES on-screen 25 vs SNES 256.
- Letterpress impression: traditional "kiss" vs revivalist deep deboss [S] https://briarpress.org/13607
- Gekiga coinage: Wikipedia-derived summary credits Tatsumi (c.1957) [S]; the nippon.com page summary credited Saito. Irrelevant to the look; do not repeat either without checking.

Gaps (insufficient data)
- **Weakest: per-decade Japanese cel anime traits (1970s, 80s, 90s) and the 2000s digital look.** No archive, textbook or association source found; only blogs and Q&A. These are the most user-facing presets; verify with real stills or a production-history book before writing menu text.
- Light-novel / pixiv-style and picture-book traits; pixiv encyclopedia and nicovideo dictionary returned 403 and were not used further (pixiv points above do not rely on them).
- Puppet, cut-out, silhouette, stop motion: vendor/encyclopedia definitions only, little about still-image tells.
- Screen print and newsprint magnified traits; no poster/magazine layout source; zine page at Tate returned 404.
- 4:3 to 16:9 anime transition date: not sourced.
- Traditional Chinese (Taiwan) terminology: one search, little usable; zh-Hant names need a native pass.
