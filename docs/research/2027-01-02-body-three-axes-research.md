# Body three axes: industry and academic basis (six-language survey)

Date: 2027-01-02. Languages searched and read: English, French,
Japanese, Korean, Simplified Chinese, Traditional Chinese. Purpose:
fix the enum values for apparent age, proportion and rendering before
implementing them in appearance-design / prompt-compile.

## Headline findings

1. **Three independent axes are correct.** Every language tradition
   states proportion is not age: SD/chibi applies to all ages
   (CLIP STUDIO Korean tutorial), deformation is a drawing method, not
   an age reduction (Japanese prompt community), a short adult can be
   7.5 heads tall (English teaching sources).
2. **Proportion has hard numeric consensus** in heads tall
   (`heads tall` / 頭身 / 등신 / `nombre de têtes`). Bands agree across
   languages within about half a head.
3. **Apparent age has no industry enum.** It is defined by facial cues
   (baby schema: eye height, forehead, chin, nose bridge, sagging),
   and game production uses body-module names instead
   （萝莉／少女／成女 three skeleton sets, Simplified Chinese reporting).
4. **Rendering simplification has no discrete industry/academic
   enum.** Sources give a continuum (McCloud's amplification through
   simplification) and technique vocabulary (flat/cel/painterly/
   semi-realistic/realistic; ligne claire vs école de Marcinelle).
   Any cut is our own and must be labelled as such.
5. **Somatotype is not a character-design classification.** Sheldon /
   Heath-Carter scores are continuous (three numbers), temperament
   claims are discredited in English, French and Chinese sources
   alike. Industry uses shape language (circle/square/triangle) and
   silhouette tests. Ecto/meso/endo may serve only as silhouette
   descriptors, never bound to personality.

## Proportion bands (cross-language consensus)

| Band | Heads | Evidence |
|---|---|---|
| Chibi / SD / Q版 | 2–3 (Q版 usage extends to 4 in Chinese) | Adobe JP/EN, pixiv, CLIP STUDIO KO, zh Wikipedia Q版 |
| Mini / semi-deformed | 3–4.5 mini, 4.5–5.5 semi-deformed | Japanese prompt community tiers; BD humoristique 2.5–4 |
| Stylized standard (manga/anime/webtoon) | 5.5–6.5 | EN cute/slice-of-life 5.5–6.5, manga teen–young adult ~6, BD semi-réaliste 5–6, KO webtoon 6–7, 少年漫 5–6 |
| Realistic adult | 7–7.5 | Loomis realistic 7.5, Richer measured mean 7.5, 立七/立七半 Chinese academy, KO/JA adult 7–7.5 |
| Idealized / heroic | 8–8.5 | Vitruvian/Loomis 8-head canon, heroic game character 8 |
| Fashion | 9–10 | Fashion croquis 9–10, 時尚插畫 9 |

Age-to-heads tables exist (newborn ~4, 5y ~5.5–6, teen 6.5–7, adult
7–7.5; elderly 6.5–7 with posture change) — this coupling is exactly
the mechanism that makes low proportion read as young. Stylized
tables run about one head lower than realistic ones; the two
conventions must not be mixed into one truth.

## Apparent age

- Defined by facial parameters: eye line below face midpoint, wide
  forehead, round short chin, low/absent nose bridge, large eyes
  (young) versus eye line near midpoint, defined jaw/nose/neck
  (adult) versus sagging eyelids/corners/jawline and wrinkles
  (elderly). Korean and Japanese teaching sources give the same
  parameter table.
- Danbooru semantics trap: `mature female` means looks middle-aged,
  not adult; `loli` judges appearance, not stated age. Tag bleed:
  petite / small breasts / school uniform pull age down in
  Illustrious-family models; community fix is negative `loli, child`
  plus explicit adult cues.
- Chinese game production: three female skeleton modules
  （少女／成女／萝莉） as the practical enum; players add finer grades
  （大成女／小少女）, showing a continuum cut into modules.

## Rendering

- Technique continuum, orthogonal to proportion: flat colour /
  ligne claire (constant line, aplats, no shadow gradient) → cel
  (2–3 value steps, hard edges) → soft/brush anime → painterly
  （厚塗り, volumetric, weak line) → semi-realistic （半寫實/세미실사/
  semi-réaliste) → realistic/photorealistic.
- Korean academy deformation ladder （세미실사→세미캐주얼→캐주얼→SD)
  mixes SD into rendering; SD belongs to proportion, otherwise the
  axes recouple.
- Chibi-ness is proportion (2–3 heads) plus baby-schema face cues
  plus simplified detail — not a rendering grade by itself.

## Prompt-community facts that affect compilation

- Exact head counts are weakly obeyed by image models (JA/KO/zh
  community tests: requesting 3 heads yielded ~4.2). Supplement the
  number with structure words (head fraction of total height,
  shoulder width in head widths, long legs / small head).
- Adult chibi: keep `adult` and `chibi` together, add negative
  child terms; deformation must not lower stated age.
- `chibi` tag is very strong and overrides normal proportions;
  `deformed` may work better on Illustrious-family models.
- Age words alone are unreliable; visible cues (mature face, smile
  lines, eye position) carry the signal.

## Proposed enum revision (for Chang to decide)

Original draft was apparent_age 4 values, proportion 4 values
(chibi 2–3 / stylized 4–5 / realistic-adult 6.5–7.5 / fashion 8+),
rendering 3 values (realistic/stylized/chibi). Research shows three
problems: the 5.5–6.5 stylized-standard band (the most common anime
proportion) is missing; fashion 8+ conflates heroic 8–8.5 with
fashion 9–10; rendering=chibi recouples the axes.

| Axis | Proposed values |
|---|---|
| apparent_age | child / teen / young-adult / adult / middle-aged / elder |
| proportion | chibi (2–3) / compact (4–5.5) / stylized (5.5–6.5) / realistic-adult (6.5–7.5) / elongated (8+, heroic vs fashion in prose supplement) |
| rendering | flat / cel / painterly / semi-realistic / realistic |

Alternatives: keep apparent_age at 4 values with prose supplements;
split elongated into heroic (8–8.5) and fashion (9+); keep a
rendering value for icon-level simplification below flat.

## Gaps (searched, not found)

- No first-hand game-studio body-module specifications (miHoYo etc.);
  Chinese evidence is trade-press and player vocabulary.
- No public Gobelins proportion table; French BD bands come from one
  modern teaching site, corroborated by English numbers.
- No Disney official head-count standard; SEO numbers conflict.
- Danbooru wiki definitions via mirrors/community guides, not the
  site itself.
- いずっち book's own proportion numbers not publicly available.
- No Korean studio production specs; Korean numbers are tutorials
  and content sites, partly translated from Japanese tradition.
- Traditional Chinese sources thin: Q版 teaching and a 2010 CG
  textbook; no Taiwan academy/industry proportion standard found.
- No controlled cross-model benchmark for head-count prompt control;
  community tests are single-vendor or anecdotal.

## Key sources

English: Seedream heads-tall survey https://seedream.cc/blog/how-many-heads-tall-is-a-character ; Preston Blair text https://archive.org/stream/HowToAnimateFilmCartoonsByPrestonBlair/How%20to%20Animate%20Film%20Cartoons%20by%20Preston%20Blair_djvu.txt ; Loomis canon summary https://gridmakerpro.com/grids/artist-guides/figure-proportion/ ; baby schema https://en.wikipedia.org/wiki/Cuteness ; somatotype critique https://www.therapy-aligned.com/clinical-wiki/article/sheldon-s-somatotype-constitutional-theory ; McCloud summary https://www.supersummary.com/understanding-comics/introduction-chapter-2-summary/ ; Illustrious tag-bleed guide https://bextoper.github.io/bex-s-Stable-Diffusion-and-Illustrious-Guide/advanced/ ; adult-chibi prompting https://book.st-hakky.com/en/data-science/deform-character-stable-diffusion

French: BD proportion tiers https://soulintoart.com/blog/dessin/personnage-bd/ ; ligne claire (Cairn) https://shs.cairn.info/revue-le-francais-aujourd-hui-2008-2-page-59 ; gros nez https://fr.wikipedia.org/wiki/Gros_nez_(bande_dessin%C3%A9e) ; Richer canon https://www.couleursdesarts.com/dessiner-le-corps-humain/ ; Gobelins morphologie https://ateliers.gobelins.fr/Cours-du-soir-presentiel-:-Morphologie-p-37-c-17.html

Japanese: Adobe chibi https://www.adobe.com/jp/creativecloud/roc/blog/illustration/how-to-draw-chibi.html ; pixiv SD https://dic.pixiv.net/a/SD ; CLIP STUDIO age drawing https://tips.clip-studio.com/ja-jp/articles/7069 ; baby schema https://ja.wikipedia.org/wiki/%E3%81%8B%E3%82%8F%E3%81%84%E3%81%95 ; prompt tiers https://ai-nante.com/chibi-prompt-guide/ ; deform prompt guide https://www.prompta.jp/guides/chibi-deformed-prompt-guide

Korean: CLIP STUDIO SD https://www.clipstudio.net/drawing/archives/154311 ; proportion guide https://www.multic.com/ko/guides/character-proportions-guide/ ; facial age parameters https://www.moducoding.co.kr/연습장/손-발-얼굴/075-나이에-따라-얼굴-비율이-바뀌는-위치-정리/ ; chibi prompt measurements https://ottermind.ai/ko-KR/blog/chibi-style

Simplified Chinese: game body modules https://news.yxrb.net/2024/0706/4319.html ; academy anatomy （立七坐五） https://www.52sumiao.com/smrm/374.html ; somatotype terms http://cnctst.cn/news/tzgg/202511/P020251107595462379191.pdf ; style taxonomy （平塗/厚塗/半寫實） https://loopra.work/comic/appendix/art-styles

Traditional Chinese: Q版 definition https://zh.wikipedia.org/wiki/Q%E7%89%88 ; Taiwan Q版 teaching https://uptogo.com.tw/%e8%97%9d%e8%a1%93/%e5%8f%b0%e7%81%a3%e6%80%8e%e9%ba%bc%e7%95%abq%e7%89%88%ef%bc%9f/ ; chibi prompt measurements https://ottermind.ai/zh-TW/blog/chibi-style

## Addendum 2027-01-02: body_shape and final decision

Male tailoring body shapes are a mature five-class system defined by
shoulder/waist/hip relations: trapezoid, inverted-triangle,
rectangle, triangle, oval (multiple consistent sources, e.g.
https://antoniabarath.com/style-advice/mens-body-types/ and
https://bodytypecalcs.com/male-body-types/). Combined with the female
hourglass class this gives one sex-shared outline enum.

Final decision (Chang 2027-01-02): axes are apparent_age
(child/teen/young-adult/adult/middle-aged/elder), proportion
(chibi 2-3 / compact 4-5.5 / stylized 5.5-6.5 / realistic-adult
6.5-7.5 / elongated 8+), body_shape (trapezoid / inverted-triangle /
rectangle / triangle / oval / hourglass). Rendering is style, not
body data, and is excluded. Mass and muscle stay in the prose
supplement. Age baseline bands: child 4-5, teen 6-6.5, adult 7-7.5,
elder 6.5-7 heads; deviations recorded as deliberate or corrected.

## Addendum: baseline revision and facial adjustment (2027-01-02)

Dogfood: mature face at 7 heads read cramped, 8 heads read right.
Teaching/community sources (no studio standard found): head count
carries age, below 7 reads young regardless of face, mature adult
7.5-8, idealized 8, heroic 8-8.5; age ladder child 4-5.5, teen
6-6.5, adult 7-8, elder 6.5-7; face and head count adjusted
together (high count with smaller eyes and pointed chin, low count
with large eyes and round chin); teachers differ by half a head.
Sources: pixeli.pebbly.space proportions-by-size,
animeartacademy.com anime proportions, seedream.cc heads-tall chart,
multic.com character proportions guide, superprof.jp anime drawing.
Decision: adult baseline 7.5-8; facial adjustment +-0.5 within
band, labelled convention guardrail.
