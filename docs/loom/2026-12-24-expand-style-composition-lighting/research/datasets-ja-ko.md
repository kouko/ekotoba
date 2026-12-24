# Japanese / Korean native sources for the visual-style vocabulary

Surveyed 2026-12-24. Downloads: `/private/tmp/claude-501/s/516558173366/scratchpad/style-research/datasets-cjk/ja-ko/`.

**Bottom line.** No Japanese or Korean counterpart to comfyui-stylebook was found (a large, openly licensed style list with descriptions of visible traits). What exists: one tiny Korean CC BY style set, two Korean government term dictionaries (mostly traditional art), and Japanese/Korean Wikipedia. No anime-by-decade or showa-print source was found.

Access marks: **F** = raw file downloaded and parsed; **P** = page opened with WebFetch (a small model relays the page, so quotes and samples are as relayed); **A** = public API response read; **S** = search snippet only.

## Candidate table

| # | Source | Access | Count | Language | Traits? | Licence | Verdict |
|---|---|---|---|---|---|---|---|
| 1 | nokryong-image-styles | F | 9 styles (files counted) | ko native | yes, detailed | CC BY 4.0 (style files) | import |
| 2 | Korea Foundation heritage glossary | F | 2,823 rows (page says 2,482) | ko + en gloss | yes, short | unrestricted | import, filtered |
| 3 | Korea Heritage Service term list | F | 6,700 rows, 6,348 unique names, 5,287 with >20 chars of text | ko native | partly | portal: unrestricted; upstream conflict | reference; import only after licence check |
| 4 | Japanese Wikipedia categories | A | see below | ja native | yes, article prose | CC BY-SA 4.0 | import, hand-picked (share-alike) |
| 5 | Korean Wikipedia categories | A | see below | ko (some translated) | yes | CC BY-SA 4.0 assumed, not opened for ko | reference / hand-pick |
| 6 | KMDb film keywords (Korean Film Archive) | F | 22,223 keywords | ko native | names only | unrestricted | reference (genre names) |
| 7 | Encyclopedia of Korean Culture index | F | 73,587 rows; 2,151 painting, 922 craft, 281 film | ko native | names + URL only | unrestricted (the CSV) | reference |
| 8 | Urimalsaem open dictionary | P (licence page only) | not counted | ko native | definitions | CC BY-SA 2.0 KR | not evaluated (full download needs sign-up) |
| 9 | AIKIZI style book (ja) | P | 154 (page's claim) | ja names, en prompts | no prose | none stated | reference only |
| 10 | Pulse AI Navi list | P | 104 (page's claim) | ja + en | not checked | none stated | reference only |
| 11 | artscape Artword | P | 1,631 (page's claim) | ja native | yes | reproduction prohibited | reference only |
| 12 | Musashino Art Univ. Zokei File | P | 320 (page's figure) | ja native | materials/technique | (c) only | reference only |
| 13 | Inoue Jet camera-work glossary | P | ~350-400 (estimate) | ja native | short | none stated | reference only |
| 14 | TOONIQ anime production glossary | P | 52 | ja native | short, production terms | (c) only | reference only |
| 15 | mittun-zakki anime terms | P | 183 (claim) | ja native | mostly process | All Rights Reserved | reference only |
| 16 | GOKAMS Korean art multilingual glossary | P | 206 art terms (claim) | ko/en/zh/ja | yes | All Rights Reserved | reference only (useful to check zh/ja equivalents) |
| 17 | visual-element-study | F | 100 (5 groups x 20) | ko + en keyword | yes, one sentence | no licence | reject (not reusable) |
| 18 | claude-animation-shorts STYLES.md | F | 66 | ko adaptation of an English-named library | short | MIT | reject as native source |
| 19 | DooJ/image-prompt-atlas | F (README) | 818 prompts (claim) | ko translated from source cases | prompts | no licence | reject |
| 20 | jalnanco/rion-styles | F (not analysed) | 26 (claim) | ko | prompts | no licence | reject |
| 21 | NDL genre/form terms (NDLGFT) | F | 9 terms | ja + en variants | usage notes | terms not confirmed | reject (too small) |
| 22 | MADB dataset | F (README) | not counted | ja | no style vocabulary | free reuse with requests | reject for this purpose |
| 23 | Korea Design Promotion design dictionary | F | 227 | ko | UX/design process | unrestricted | reject (off topic) |
| 24 | sdweb-easy-prompt-selector | F/A | people tags only in sample | ja labels on en tags | no | MIT | reject |

## Details

### 1. nokryong-image-styles
- URL: https://github.com/nokryong/nokryong-image-styles (last push 2026-12-04, 12 stars).
- Holds: 9 style prompts (아마추어웹툰, 인디망가, 일상웹툰, 팬아트애니, 카툰애니, 무테애니, 러프칼라망가, 치비애니, 디시콘). A search snippet claimed 11; the tree has 9.
- Fields: Markdown with identity, form/deformation, line, colour/shading, background density.
- Native Korean. The author's method (hand or model-assisted) is not stated; the README says the prompts are tuned to one image model version.
- Licence, `skills/nokryong-art-style/styles/LICENSE`: "The original Markdown art-style prompts in this directory (*.md) are licensed under the Creative Commons Attribution 4.0 International Public License." (https://github.com/nokryong/nokryong-image-styles/blob/main/skills/nokryong-art-style/styles/LICENSE). Code is MIT.
- Samples (일상웹툰.md): "일상적인 한국 웹툰의 한 장면처럼 자연스럽게 행동하고 연기하는 캐릭터 일러스트." / "거의 자연스러운 신체 비율에 가벼운 만화풍 양식화만 더한다." / "채도를 낮춘 차분하고 약간 탁한 색조를 사용한다."
- Verdict: **import**. Supplies Korean webtoon and fan-art drawing styles.

### 2. Korea Foundation heritage glossary (한국문화재 용어사전, 국영문)
- URL: https://www.data.go.kr/data/3073111/fileData.do (dateModified 2025-05-23).
- Parsed: 2,823 rows, CP949; columns 시작자음 (holds the headword), 한자, 독음 (romanisation), 설명 (Korean then English). 2,823 descriptions contain Hangul, 2,806 also contain English. The page text claims 2,482 (395 architecture, 884 archaeology, 1,203 art history); the file has no field column.
- Licence, page: "이용허락범위 제한 없음" (policy: https://www.data.go.kr/ugs/selectPortalPolicyView.do).
- Samples:
  - `민화,民畵,minhwa` "무명의 화가가 그린 그림. 세화, 치레 그림, 액막이 그림 등이 대표적임 (folk paintings); folk paintings painted by anonymous painters for commoners; includes scenes depicting daily life, decorative, and apotropaic paintings"
  - `수묵화,水墨畵,sumukhwa` "물감을 쓰지 않고 먹색의 효과를 이용하는 한국화의 한 종류 (Chinese ink painting); a style of painting in which only Chinese ink and no color is used"
  - `미법산수,米法山水,mibeop-sansu` "타원형의 점을 반복적으로 찍어 여름산을 표현하는 기법. 중국 북송 때의 문인화가 미불, 미우인 부자가 창시한 화풍 (Mi-style painting); ..."
- Verdict: **import after filtering** to painting/print/craft-surface entries. The romanisation and English gloss help alignment.

### 3. Korea Heritage Service glossary list (국가유산 용어사전)
- URL: https://www.data.go.kr/data/15176308/fileData.do (created 2026-10-25, modified 2026-12-21).
- Columns: 한글명, 한자명, 내용, 하이퍼링크, 일련번호, 서버명(출처). CP949 with one damaged row.
- Licence, page: "이용허락범위 제한 없음". **Conflict:** the source column shows 5,681 rows from 표준국어대사전 (NIKL, whose open dictionary is CC BY-SA) and 936 from the AKS encyclopedia. Confirm before redistributing.
- Samples: "진채 | 眞彩 | 진하고 강하게 쓰는 채색. 또는 그것으로 그린 그림." / "몰골법 | 沒骨法 | 동양화에서, 윤곽선을 그리지 않고 먹이나 물감을 찍어서 한 붓에 그리는 화법." / "부벽준 | 斧劈 | 나무를 도끼로 찍었을 때 생기는 모습처럼 보이게 만드는 방법."
- Verdict: **reference**; upgrade to import after the licence check.

### 4. Japanese Wikipedia
- Licence (API siteinfo): "Creative Commons Attribution-Share Alike 4.0" (https://creativecommons.org/licenses/by-sa/4.0/deed.ja).
- Direct article members (subcategories not walked; lists include people, companies and non-style topics): 撮影技術 116, アニメーションの技法 49, 映画のジャンル 129, テレビドラマのジャンル 24, 漫画のジャンル 46, アニメのジャンル 23, 版画 71, 美術の技法 115, 特撮 75. Some contain sexual genres; filter them out.
- Samples:
  - "アニメ絵（アニメえ）とは、イラストにおける着色表現方法の一つ。アニメ塗り（アニメぬり）とも呼ばれる。"
  - "トレンディドラマ（Trendy Drama）は、主に1980年代後半から1990年代前半すなわち昭和後期から平成初期にかけて制作された、都会に生きる男女の生活や恋愛を描いた日本のテレビドラマジャンル。..." (same article: no fixed definition)
  - "劇画（げきが）は、漫画の表現技法、もしくは漫画のジャンルの一つである。"
- Also resolves: 特撮, セル画, プリント倶楽部 (purikura; the intro is machine history, not look). 昭和レトロ only redirects to 昭和文化.
- Verdict: **hand-pick**. Best source for Japanese names (TV drama genres, tokusatsu, manga/anime genres, print techniques). Copied text carries share-alike; taking names only and writing your own descriptions avoids mixing it in.

### 5. Korean Wikipedia
- Direct article members: 영화 기법 43, 영화 장르 97, 미술 기법 40, 애니메이션 기법 18; 텔레비전 드라마 장르 returned 0 (category name probably differs).
- Sample intros: "막장 드라마는 대한민국에서 복잡하게 꼬여있는 삼각 관계, ... 매우 자극적인 장면을 이용해서 줄거리를 전개해가는 텔레비전 드라마를 의미한다." / "사극(史劇)은 역사나 역사적 인물을 소재로 한 극의 일종이다." / "민화(民畵)는 전근대 한국에서 개인이 전통적으로 이어온 생활 습속에 따라 제작한 대중적인 실용화이다."
- These describe story or social traits more than visible ones. 인생네컷 has an article about the brand.

### 6. KMDb film keywords
- https://www.data.go.kr/data/15148796/fileData.do ; columns 관리번호, 키워드명, 사용건수, 등록일자; 22,223 rows; "이용허락범위 제한 없음"; dated 2026-08-07.
- Samples: "007미팅", "1.4후퇴", "8미리영화". Useful entries include 청춘영화, 멜로사극, 궁중사극, 신파, 네오누아르, 하이틴영화, 문예영화.
- Verdict: reference. Free-form plot keywords, no descriptions.

### 7. Encyclopedia of Korean Culture index
- https://www.data.go.kr/data/3059498/fileData.do ; columns 항목명, 분야, URL; 73,587 rows.
- Samples: "ㄱ,언어/언어·문자,.../E0000002", "민화,예술·체육/회화,.../E0020370", "진경산수화,예술·체육/회화,.../E0054575".
- Article text is on encykorea.aks.ac.kr; its reuse rules vary per item (S). Reference only.

### 8. Urimalsaem
- https://opendict.korean.go.kr/service/copyrightPolicy : CC BY-SA 2.0 KR ("동일조건변경허락"). Data.go.kr offers lookup APIs that need a key; the full XML needs membership (S). Not downloaded, so no count or samples.

### 9-10. Japanese prompt style lists
- https://aikizi.com/ja/style-book : 154 styles in 16 categories; Japanese name, English name, ~5 English keywords, example works. No licence in the part read (first 100,000 of 119,208 characters); /ja/terms returned 404. Samples: "ukiyo-e woodblock print / flat color planes / bold black outlines", "Nihonga painting / mineral pigments on silk", "manga style / black ink linework / screentone shading".
- https://pulse-ai-navi.hatenablog.com/entry/2026/07/20/221200 : 104 styles (claim), no terms. The relay did not return entry text, so no samples.
- Verdict: reference only; good for checking which Japanese names people actually type.

### 11-16. Glossaries without reuse rights
- https://artscape.jp/artword/ : "掲載画像・その他の無断転載・転用を禁じます。" Samples: 「ア・ニュー・スピリット・イン・ペインティング」展, アーキグラム, アーキテクチャ.
- https://zokeifile.musabi.ac.jp/ : "© 2026 Musashino Art University Correspondence Course." Samples: アート紙, アクリル絵具, 油絵具.
- https://www.inouejet.com/camera/ : no notice. Samples: あおり "被写体を下から見上げるカメラアングル。ローアングル。"; アイリス "カメラの絞り。"; カットアウト "Ｃ・Ｏ。画面の転換方法の一つ。一瞬で先の画を消す。"
- https://tooniq.co.jp/tools/anime-glossary/ : "© 2026 株式会社TOONIQ". Samples: 原画 "アニメーションの動きの要となるポーズを描いた絵。"; 動画; 絵コンテ.
- https://mittun-zakki.com/anime-production-terms : All Rights Reserved. Samples: 原画, タイムシート, グロス請け.
- https://www.gokams.or.kr/visual-art/art-terms/border/feedback_list.asp : "Copyright ⓒ한국미술 다국어 용어사전 All Rights Reserved." Samples: 단색화 = Dansaekhwa, 구상 = 具象, 당초문 = 唐草文.

### 17-24. Rejected (samples where read)
- visual-element-study (https://github.com/cocabumiz859-cloud/visual-element-study, pushed 2026-12-24): "렘브란트 조명 / Rembrandt lighting / 그림자 쪽 볼에 작은 광삼각이 생겨...", "실사 사진", "유화". No licence.
- claude-animation-shorts (https://github.com/heekeunlee/claude-animation-shorts, 2026-10-29, MIT): "80년대 셀 애니", "수묵화", "리소그래프". Derived from Lemo-Opuscar.
- NDLGFT (https://id.ndl.go.jp/information/download/): all 9 terms include 漫画, アニメーション, コンピュータゲーム.
- KIDP (https://www.data.go.kr/data/15168230/fileData.do): "가설", "가설 검증", "서비스 청사진".
- MADB (https://github.com/mediaarts-db/dataset): work metadata. README: "自由な二次利用が可能です".

## Queries used
Web search: 画風 一覧 プロンプト GitHub CSV 日本語 スタイル集 / ComfyUI styles.csv 日本語 スタイル 一覧 / 그림체 화풍 프롬프트 목록 github 스타일 csv 한국어 / 화풍 스타일 데이터셋 huggingface AI Hub / AI Hub 미술 그림체 화풍 웹툰 / メディア芸術データベース データセット 利用規約 / 美術用語 シソーラス オープンデータ CC BY / 映像用語 写真用語 印刷用語 オープンデータ / NDLGFT ダウンロード 利用条件 / 우리말샘 미술 용어 CC BY-SA / 공공데이터포털 미술 용어사전 CSV / 呪文 画風 一覧 github 90年代 セル画 特撮 プリクラ 昭和 / huggingface 画風 日本語 データセット / nano banana 프롬프트 한국어 K-드라마 웹툰 / awesome 画像生成 プロンプト 日本語 画風 / 写真用語辞典 CC BY-SA / ジャパンサーチ 統制語彙 / 한국민족문화대백과 공공데이터 / アニメ用語集 CC BY / 昭和レトロ プリクラ 写ルンです プロンプト github / 인생네컷 필름 웹툰 화풍 프롬프트.
GitHub API: 画風, 画風 プロンプト, 그림체, 화풍, 스타일 프롬프트, スタイル プロンプト (呪文 スタイル was rate-limited).
data.go.kr file search: 미술용어, 영상용어, 사진용어, 영화용어, 디자인용어, 만화용어, 인쇄용어, 화풍.
Hugging Face dataset API: 画風, 화풍, 그림체, art-style korean/japanese, webtoon style, anime style decade (only minkyu00/webtoon_style_dataset surfaced; its README was "Entry not found", not assessed).

## Gaps
- **Not found:** anime look by decade; showa printing; purikura as a visual style; K-drama cinematography; Japanese TV drama as a visual look (only genre articles); an open Japanese photography/film/printing glossary.
- **Not opened:** AI Hub (image data behind application, not a vocabulary; snippets only); JFPI printing glossary (page redirected to a maintenance notice); Japan Search and Cultural Heritage Online vocabularies (snippets only); National Film Archive of Japan; Tokyo Photographic Art Museum; Kaggle (no search run that surfaced it); Pixiv encyclopedia (link only: https://dic.pixiv.net/).
- **Licences to confirm before use:** Heritage Service list (NIKL-derived rows); Korean Wikipedia rights statement.
- GitHub search covered only the queries listed, sorted by stars, without code search (needs login).
- One shell command (download piped into Python) was blocked by the `dcg` guard once; I switched to saving responses to files and reading them with `jq` or an isolated script.
