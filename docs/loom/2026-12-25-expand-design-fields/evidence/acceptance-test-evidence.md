# Design vocabulary and creators — acceptance test evidence

Tried on 2026-12-25, in a clean copy of the project at f2729d7.

- This file holds three runs. Sections 1 to 13, the flows and the disclosure lists record the first run, at 9e6fca1. The two re-run sections at the end record the runs after the fixes, at 10cb72f and at f2729d7. Where they differ, the latest run counts; its verdicts are those of the report.
- Copy of the first run: `git clone` of the local repository into an empty folder, checked out at 9e6fca1. Setup as in the README, "run the commands in the repository folder": `plugin/bin/ekotoba` ran at once with Python 3 and no installation. The marketplace installation of the plugin was not tried.
- Lines 1 to 5, the flows and the disclosure lists were tried by the author of the report. Lines 6 to 9 and 12, and lines 10, 11 and 13, were tried by two other fresh testers in their own clones of 9e6fca1; their sections are taken over below. The author repeated one or more commands of each line and settled the verdicts.
- Not tried: a real conversation with an agent; any web page; the complete test suite, which runs before the change is accepted and blocks it on failure (`uv run pytest`).

## 1. 可以分別取得建築、室內、產品與時尚的設計風格。
- How I tried it: `ekotoba design`, then `ekotoba design <field>` for the four fields, one with `--all`, and an unknown field.
- What came back:

```
$ ekotoba design
建築風格	已查證 38 個	未查證 84 個
室內風格	已查證 36 個	未查證 30 個
產品風格	已查證 27 個	未查證 39 個
時尚風格	已查證 39 個	未查證 64 個
造型與輪廓 19 / 71   材質 24 / 109   表面處理 19 / 52
$ ekotoba design 建築風格
ek-005348	新藝術運動	アール・ヌーヴォー	Art Nouveau	已查證
... 38 lines, then: 另有 84 個未查證；加上 --all 可看全部          exit 0
$ ekotoba design foo
沒有這個設計分類 / 可用的設計分類：建築風格、室內風格、…            exit 2
```
- Evidence: captured output above. Verdict: works.

## 2. 用中文、日文或英文都能查到常用的建築構件、室內元素、產品造型、服裝輪廓、布料、花紋、材質與表面處理，例如簷口、床之間、一體成型機身、A 字輪廓、粗花呢、千鳥格與陽極氧化鋁。
- How I tried it: searched the seven examples in Chinese, then in Japanese and English. In one process, with the search function of the command, searched all 3,372 names and synonyms of the new and priority words.
- What came back:

```
簷口 ek-009839 | 床之間 ek-010686 | 一體成型機身 ek-010720 | A 字輪廓, A字輪廓 ek-009595
粗花呢 ek-010714 | 千鳥格 ek-005734 | 陽極氧化鋁 ek-009629        each is the first result
床の間, ツイード, 千鳥格子, アルマイト, Aライン, ユニボディ, cornice, tokonoma, unibody, A-line, tweed, houndstooth: found
$ ekotoba search anodized aluminum      找不到相符的詞   exit 1
$ ekotoba search anodised aluminium     ek-009629        exit 0
$ ekotoba search 軒蛇腹                 找不到相符的詞   exit 1
names tried 3372   miss []   beyond first 10 []
```
- 132 priority words are building parts, interior elements, lamps, forms, fabrics, patterns, materials or finishes. Without a Chinese name (10): exposed beams, andon, cabriole leg, shikkui plaster, raden, kumiko, mermaid line, saekdong, bojagi patchwork, Aran knit. Without a Japanese name (12): swallowtail ridge, caisson ceiling, coffered ceiling, faceted, tubular, scalloped, cabriole leg, huanghuali, tool marks, yunjin, Taiwanese floral cloth, saekdong.
- 千鳥格 (`ek-005734`) is an old word marked 未確認, with no record, so no traits are shown.
- Fault: American spelling "anodized aluminum" finds nothing (`ek-009629` holds anodized, anodised). Verdict: partly.

## 3. 設計風格與整張畫的畫風可以分開取得；兩邊都適用的詞在兩邊都找得到，而且只有一筆。
- How I tried it: `ekotoba styles`, `ekotoba styles <family> --all` for all six families, `ekotoba design <field>`; compared ids.
- What came back:

```
styles 印刷與平面:  ek-006508 裝飾風藝術 アール・デコ Art Deco 已查證
design 產品風格:    ek-006508 裝飾風藝術 アール・デコ Art Deco 已查證
Brutalist architecture (ek-009730), tweed, A-line in any styles list: 0 matches
picture styles that also stand in design: 19, in 30 places, each one entry
```
- For 13 of the 19 the family of the picture style is unverified. Verdict: works.

## 4. 約 300 個常用詞彙（含約 90 個家具）的說明都已查證，可以查看歷史背景、看得見的特徵與來源依據；其餘標為未查證。
- How I tried it: took the words with `priority: true` from the two reviewed lists, mapped them to ids, applied the rule of the command for the mark; `show` of tweed, cornice, thatched roof and wamodan fashion.
- What came back:

```
priority words 305 (215 + 90), one not held: Korean street fashion
verified 295, furniture 84; without historical_background 51, furniture 15
verified words with fewer than two sources, one language only, or a source without quote, paraphrase or reason: none
new words 1237, verified 308; the others print 未查證
```
- `show ek-009839` prints 歷史背景, 視覺特徵, 依據 1 to 6, each with 來源原句 or （無原句：網頁禁止轉載）.
- Unverified (9 held): ek-010172, ek-010743, ek-010810, ek-010085, ek-010195, ek-010758, ek-010288, ek-010744, ek-009620.
- Whether a page says what the record claims was not checked. Verdict: works; the user decided on 2026-12-25 that a priority word without a sourced background still counts and must be listed.

## 5. 新增約 1,250 個詞彙（含約 258 個家具）；沒有中文或日文名稱時留空，仍可用英文查到。
- How I tried it: counted entries with an id above `ek-009593` in `plugin/data/visual-basics/`; searched every English name; `show` of words without names.
- What came back:

```
new words 1237 (1230 without the 7 added for regional forms); creators 156
furniture list 258 of 258 held
no Chinese name 330, no Japanese name 526, neither 175, no English name 0
no description and no traits: 517 words, 125 creators (43 of these marked 已查證)
English name worded by AI: 150 words (33 of them verified), 0 creators
English spelling of both lists not finding its held word: 0
$ ekotoba show ek-010743   中文名稱：（無資料） 日文名稱：（無資料） 英文名稱：wamodan fashion … 未查證
```
- † words: 238 in the list, 58 left out: 44 without a page naming them, 14 with a page that could not be used. `left_out` in `inputs/design-words.jsonl` has 59 rows; the 59th is asanoha, held before as ek-004992. Verdict: works.

## 6. 可以用名稱查到創作者，並看到角色；原有的作者都還查得到，編號不變。

How: took the 1,217 authors from `origin/main` (`plugin/data/visual-authors/author.jsonl`). Ran `search <name> --domain visual-creators` for every name and synonym in Chinese, Japanese and English, then `show <id>`. Repeated for all 1,373 creators held now.

```
former authors 1217
names tried 9735 not found/wrong 0        beyond first 10: 0
no role []
creators now 1373 added 156
all current names 10138 fail []  without role []  wrongly verified []
creator 已查證 but a role 未查證: 0       role mark missing in text 0
```

Real commands:

```
$ ekotoba search 安藤忠雄 --domain visual-creators        ek-008588 安藤忠雄 ... 已查證
$ ekotoba search ル・コルビュジエ --domain visual-creators  ek-008210 勒·柯布西耶 ... 已查證
$ ekotoba search "Marcel Breuer" --domain visual-creators  ek-010897 馬塞爾·布勞耶 ... 已查證
$ ekotoba show ek-010897   角色：建築師［…已查證…］ 角色：產品設計師［…已查證…］
$ ekotoba search 達蓋爾     ... 另有 1 位創作者相符；加上 --domain visual-creators 可查看
```

Notes:
- Of the 1,257 roles of former authors, 1,210 are 未查證 and 47 已查證; `show` marks each one so.
- FAULT (important, new, not in misses.jsonl): 柯比意 and 勒・柯比意, the usual name of Le Corbusier in Taiwan, find nothing: 找不到相符的詞. The dataset's own texts use 柯比意 (`ek-010203`, `ek-010407`). `ek-008210` has only 勒·柯布西耶 in Chinese. This name was not recorded before either, so nothing was lost.

verdict at 9e6fca1: works (at 10cb72f: partly, see the re-run)
原有 1,217 位作者用原本的每個名稱都查得到、編號沒變，也都看得到角色；但用台灣通稱「柯比意」查不到柯布西耶。


## 7. 上一輪畫風說明中提到、但沒有收錄的創作者都能查到，包括發明家、公司、出版與製作單位及團體；只是順帶提到的公司除外。

How: parsed every row of `research/named-people.md` (65 distinct names, 6 of them the ones the spec leaves out). Searched each English name and each of the 198 written forms in Chinese, Japanese and English among the creators. Then read the ten entries under "Makers described but not named". Then scanned the English texts of last round's styles, old and new, for capitalised names that match no creator.

```
all 59 names to be held have an entry; the 6 left out (Netflix, Facebook, IBM, KOCCA, Clip Studio, Chinese Communist Party) have none
written forms that find nothing:  マルタン (known), インスタックス, Instax
written form that finds only somebody else's entry:  謝弗勒爾 -> 秀拉 (known)
capitalised-name scan: no further person or maker missing
```

Makers formerly unnamed, now named and held: 宮川一夫, Arnaldo Ginna, Bruno Corra, Max Fleischer, 特偉, 錢家駿, 徐景達, 段孝萱, 唐澄, 萬古蟾, Will Vinton, Jan Švankmajer, Gisèle and Nag Ansorge, Caroline Leaf, Ernst Keller, Armin Hofmann, Wes Wilson and four other poster designers. Not found by the project: the Korean art director of `ek-009550` (listed in creator-outcomes.jsonl).

Faults:
- IMPORTANT, new: Nicolas-Jacques Conté (`ek-010908`) is listed in named-people.md as inventor. `ek-001876` says that he mixed graphite with clay, the basis of the modern pencil. His entry says only 角色：藝術家（未查證）, with no 發明者 and nothing created. creator-outcomes.jsonl gives no reason for the missing inventor role.
- IMPORTANT, known limit: some Chinese names, exactly as the style texts write them, lead nowhere or to somebody else:
  - `search 孔德` gives only 喬賽亞・孔德, an architect.
  - `search 謝弗勒爾` gives only 秀拉.
  - `search 馬丁` gives other people named Martin, not Adolphe Alexandre Martin.
- MINOR, new: `search "Alois Senefelder"`, the spelling in named-people.md, gives 找不到相符的詞; the entry has only "Aloys Senefelder". `Senefelder`, 塞納菲爾德 and ゼネフェルダー work.
- MINOR, new: `Lomography` and `Instax` find no creator; LOMO and Fujifilm do.

verdict: partly
該收錄的人與單位都有資料，但孔德只標成未查證的藝術家、沒有標為發明者，而且照中文說明裡的寫法查「孔德」「謝弗勒爾」「馬丁」找不到本人。


## 8. 查到技術的發明者時，可以看到他們創造的技術與它帶來的視覺效果。

How: `search 發明者 --domain visual-creators --all`, then `show` for each of the 22 results, then `show` of every linked technique to check the link back. Also searched the texts for inventions told without a linked maker.

```
inventor: listed 22, holders 22, role verified 21, creator verified 20
23 inventor links: each has a visible effect, printed in Chinese, and a link back; 0 mismatches
all 100 `created` links of all creators: 0 unverified, 0 without the same mark and note on the other side
```

```
$ ekotoba show ek-010819
角色：發明者［…已查證…］
創造的技術：石版印刷（ek-006599）［…已查證…］
  中文視覺效果：保有直接手繪的筆觸：蠟筆畫法呈現石面的細顆粒…
$ ekotoba show ek-006599
發明者：塞納菲爾德（ek-010819）［已查證（AI 依來源核對）］
```

Shared or disputed credits (水墨動畫, 錫版照相法, 不鏽鋼, 銀版攝影法 and others) show a 歸屬說明 on both sides.

Faults:
- IMPORTANT: Conté, as under line 7. `show ek-010908` shows no technique and no effect; `show ek-001876` (鉛筆) shows no 發明者, although its text tells his invention.
- MINOR: John Heathcoat (`ek-010883`) is 製作者（未查證） with nothing created, although the text of tulle (`ek-010710`) says that he invented the net machine.
- NOTE: Michael Thonet's role 發明者 is 未查證, while the line 發明者 on bentwood (`ek-009689`) is marked 已查證. That mark is the link's, but a reader sees two different marks for the same statement.

verdict at 9e6fca1: partly (at 10cb72f: works, see the re-run)
標為發明者的 22 位都看得到技術與視覺效果，也能從技術查回本人；但說明裡明明寫到發明的孔德查不到他的技術，鉛筆那一筆也沒有列出發明者。


## 9. 可以查到建築師、室內設計師、產品設計師與時尚設計師。

How: searched each role by its Chinese label and by its id with `--domain visual-creators --all`; compared with the roles in the records.

| role | listed | role and creator both 已查證 | examples |
|---|---|---|---|
| 建築師 | 36 | 18 | 安藤忠雄, Zaha Hadid, Le Corbusier |
| 室內設計師 | 13 | 12 | 梁志天, 杉本貴志, Andrée Putman |
| 產品設計師 | 54 | 17 | Dieter Rams, Hans J. Wegner, 倉俣史朗 |
| 時尚設計師 | 15 | 12 | 三宅一生, 川久保玲, Coco Chanel |

Label and id return the same creators, exactly the holders of the role, verified ones first. Each role passes the ten verified creators of REQ-9. By name: 三宅一生, "Issey Miyake", 香奈兒, 山本耀司, 倉俣史朗, 札哈·哈蒂, "Zaha Hadid", "Dieter Rams", 梁志天 are all found.

Limits seen:
- Not held: 隈研吾, 丹下健三, Renzo Piano, SANAA, 柳宗理, Jonathan Ive, Alexander McQueen, 高田賢三. The intent promises no particular list.
- 柯比意 finds nothing (see line 6).
- Several verified designers have no Chinese name, such as Dorothy Draper, Andrée Putman and Robin Day; they are found in English, and those three also in Japanese.

verdict: works
四種設計師都能用角色或姓名查到，每種至少有 12 位已查證；但不少知名設計師沒有收錄，用「柯比意」也查不到柯布西耶。


## 10. 原有的詞彙擴充後仍然可以查到，編號不變。

How tried:

- `cmp10.py` reads every entry of both states and compares ids, names, synonyms, tags, tag aliases and
  search forms. It then puts every old term through the matching function of the new tool
  (called in process, not one command each).
- Real commands, spread sample: up to 6 entries from each of the 14 domain and category groups;
  `search <term> --all --json --domain <domain>` for each of their names, synonyms, tags and aliases, and
  `show <id> --json` for each entry.
- Real commands, first page: `top10.py` searches the names of 220 random old entries in both states without `--all`.
- By hand: `search 衣櫃`, `search 沙發床`, `search アマーロリ`, `search 新海誠 --domain visual-creators`.

What came back:

```
old 9591 new 10984 added 1393 missing ids []
terms compared 180299
lost: ek-000615 沙發床 (and its search forms 沙發床, 沙发床); ek-004851 衣櫃 (and its search forms 衣櫃, 衣柜)
groups 14 commands 1028 bad []
tool match of every old term 180299: no match only for the same 6 values
names searched in both 591 was in first 10, now not: []
```

```
$ ekotoba search 沙發床
ek-010581	沙發床	（無資料）	無動漫標籤	無使用次數	未查證
$ ekotoba search 衣櫃            (first line)
ek-010745	衣櫥	ワードローブ	無動漫標籤	無使用次數	未查證
$ ekotoba search アマーロリ
ek-005112	甜美洛麗塔	甘ロリ	sweet_lolita	使用 1659 次	未確認
```

Evidence and notes:

- All 9,591 old ids are held. The only values that no longer find their old entry are the two moved on purpose.
- Three old entries show a different main name; the old spelling still finds each: `ek-005112`
  (アマーロリ to 甘ロリ), `ek-008100` (伊裡·特恩卡 to 伊利唐卡), `ek-008276` (馬裡奧·巴瓦 to 馬里奧·巴瓦).
  They are still the same word or person.
- The 1,217 creators changed domain from `visual-authors` to `visual-creators`, as the spec says; their ids are the same.

verdict: works

原有的 9,591 筆詞彙編號都沒變，舊名稱、同義詞與標籤也都還查得到，只有刻意移走的「衣櫃」與「沙發床」改為找到新的詞。


## 11. 查看已合併的詞彙編號時，會指出併到哪一筆。

How tried: `plugin/data/retired.jsonl` holds two ids, and `inputs/selection.jsonl` holds the same two as
retired, so these are all of them. For each: `show <id>`, `show <id> --json`, then `show` of the successor.

What came back:

```
$ ekotoba show ek-008921
這筆詞彙已併入：卡通渲染（ek-006552）；用 ekotoba show ek-006552 查看          exit 1
$ ekotoba show ek-009011
這筆詞彙已併入：蝕刻版畫（ek-006569）；用 ekotoba show ek-006569 查看          exit 1
$ ekotoba show ek-009011 --json
"status": "retired", "merged_into": {"id": "ek-006569", "names": {"zh": "蝕刻版畫", "ja": "エッチング", "en": "etching"}}
$ ekotoba show ek-008921       (before the change)
這筆詞彙已移除                                                             exit 1
```

Evidence: both successors open, as cel shading and etching. Both match the merges recorded in
`inputs/selection.jsonl`. The upper-case `EK-009011` works too. An id that never existed, `ek-999999`, says
找不到這筆詞彙 instead, so the two cases are told apart. Exit 1 is what the spec asks for.

verdict: works

兩個已合併的編號都會清楚說出併到哪一筆，並附上新編號與查看方式。


## 12. 可以用名稱查到清單中的家具款式與名作，包括歐美經典設計、歐美與亞洲古董及一般款式；知道設計者的名作，可以從作品查到設計者，也可以從設計者查到作品。

How: searched all 258 words of `research/furniture/list.jsonl` by the listed English name (with and without the part in brackets) and by every listed Chinese and Japanese name. Searched all 714 names recorded in the entries. Compared makers and designers of the list with `show` in both directions.

```
258 of 258 found by English name (60 western, 40 antique west, 120 antique Asia, 38 general)
714 recorded names: 0 missing from the first 10 results
84 of the 90 priority words 已查證; the other 6 and all 168 non-priority words 未查證
61 pieces show a designer; each designer shows the piece; 0 bad links
```

```
$ ekotoba search 圈椅       ek-010486 圈椅 圏椅 ... 已查證
$ ekotoba search エッグチェア  ek-009927 蛋椅 ... 已查證
$ ekotoba show ek-009777    設計者：ミヒャエル・トーネット（ek-010903）［已查證…］
$ ekotoba show ek-010897    設計的作品：Cesca chair（ek-009775）… 設計的作品：瓦西里B3椅（ek-010748）…
```

The six priority words still 未查證: highboy, ladder-back chair, Welsh dresser, moon-gate canopy bed, Wanli medicine cabinet, ancestor shrine cabinet.

Faults:
- IMPORTANT, new: two named pieces are not linked to their makers, though the list names the maker and the maker is held as 產品設計師:
  - Neuwied Cabinet (`ek-010319`) and David Roentgen (`ek-010846`).
  - Diana and Minerva Commode (`ek-009884`) and Thomas Chippendale (`ek-010948`).
  - `show` has no 設計者 on the piece and no 設計的作品 on the person. creator-outcomes.jsonl gives a reason only for the unverified role, none for the missing link.
- MINOR: Coronation Chair (`ek-009841`) shows no maker either; the list names Walter of Durham, who is not held.
- MINOR: Morris chair (`ek-010293`) shows no designer, although the list names Philip Webb. The reason is recorded in creator-outcomes.jsonl, but `show` does not tell it.
- MINOR: listed Chinese names that find nothing: 五屏風式鏡台 (only with 臺: 五屏風式鏡臺) and 椅轎 (held as 手轎). The Korean hanja labels 經床, 文匣, 籠, 欌 and 華角欌 do not find their pieces either; the spec decided not to use the hanja of nong, jang, gyeongsang and mungap as Chinese or Japanese names.

verdict: partly
258 個家具都查得到，61 件作品可以和設計者互相查到；但 Neuwied Cabinet 與 Diana and Minerva Commode 沒有連到資料集裡已有的設計者，兩個方向都查不到。

## 13. 查看通用的建築、室內或家具詞彙時，可以看到各地共通的外觀與已知的地區差異；外觀或歷史明顯不同的地區版本各自是一筆，從通用詞可以查到地區版本，從地區版本也可以查到通用詞。

How tried: `reg13.py` takes all 17 generic words and all forms in the spec's table "Regional forms". It runs
`search <name> --all --json` and `show <id> --json` for each, then walks every stored link in both directions and
compares the marks. By hand: `show` of ek-010666, ek-010011, ek-010986, ek-010213, ek-009776, ek-009717, ek-010555, and
searches for absent forms.

What came back, links:

| generic word | forms linked, both directions | held, but not linked | not held |
|---|---|---|---|
| thatched roof ek-010666 | English thatched roof | Gassho-zukuri | |
| stilt house ek-010606 | diaojiao house, Malay house | | |
| canopy bed ek-006202 | alcove bed, jiazichuang, Taiwanese red canopy bed | moon-gate canopy bed, Peranakan wedding bed, tester bed | |
| screen ek-010986 | Chinese folding screen (圍屏), Coromandel, folding screen (byobu), Sun Moon and Five Peaks, tsuitate | kicho, single-panel screen on stand (插屏) | |
| mirror stand ek-010985 | five-panel, gyeongdae, kyodai | Taiwanese mirror box | |
| medicine chest ek-010984 | Japanese medicine chest, yakjang | Wanli medicine cabinet | |
| shophouse ek-010555 | none | machiya, qilou | Peranakan shophouse |
| living room ek-010213 | none | chanoma | |
| coffee table ek-009820 | none | chabudai, kang table, soban | zataku |
| table lamp ek-010632, floor lamp ek-009979 | none | andon | |
| sideboard ek-010561 | none | Welsh dresser | |
| rocking chair ek-010475 | none | Boston rocker | |
| chaise longue ek-009779 | none | | guifei ta |
| dome, bay window, bunk bed | none | none listed in the spec | |

Working example:

```
$ ekotoba show ek-010666
中文視覺特徵：用稻麥稈、蘆葦、莎草等植物鋪成的屋頂，通常坡度陡。以英格蘭為例，…長麥稈屋頂，外觀蓬亂。
東安格利亞傳統上也用蘆葦鋪頂，…日本的草葺屋頂以芒草為主要材料。熱帶地區有些房屋…連牆面也是植物材料。
地區版本：English thatched roof（ek-010982）［已查證（AI 依來源核對）］
$ ekotoba show ek-010982
通用詞：茅草屋頂（ek-010666）［已查證（AI 依來源核對）］
```

Failing example, the one named in the spec's UI flow "Success, a regional form":

```
$ ekotoba show ek-010011      (合掌造民居 / Gassho-zukuri)
中文視覺特徵：日本山村的農家：茅草屋頂以非常陡的角度斜成大三角形…
(no 通用詞 line)
```

What works:

- 6 of the 17 generic words have forms. All 16 stored links are found from both ends, each with name, id and mark, and
  each mark equals that of the listed word.
- All 17 generic words are 已查證 and show a common look.
- Regional differences or examples are named for thatched roof, stilt house, shophouse, living room, canopy bed,
  mirror stand and medicine chest.
- Absent forms: `search zataku`, `search 貴妃榻` and `search 娘惹店屋` say 找不到相符的詞. Nothing is made up.

Faults:

1. 17 forms of the spec's table are held as entries, but `show` names no generic word for them and the generic word does not
   list them. The user cannot go between machiya or 騎樓 and 店屋, 茶の間 and 客廳, 卓袱台 and 茶几, or 行灯 and 檯燈.
2. Gassho-zukuri and thatched roof are among them. The Japanese side of the British and Japanese thatch comparison, the
   example in the intent's Problem, is only text in the generic entry: no linked Japanese form exists.
3. Boston rocker was never researched as a form of rocking chair; `regional-outcomes.jsonl` itself calls this "a gap,
   not a finding that sources are missing". The other missing links have a recorded reason about sources.
4. `show` prints no line when a word has no linked form or generic word; the JSON lists are empty. Only the skill text
   tells an agent to say that none is recorded, so a user of the command is not told.
5. Coffee table, table lamp, floor lamp, sideboard, rocking chair, bunk bed, dome and bay window name no regional
   difference in their traits and do not say that none is known. The screen entry has forms but names no region.
6. Two linked forms, 架子床 ek-009754 and 圍屏 ek-009798, are 未查證 with no look or history text, so the difference cannot be
   read there. For 架子床 the generic entry describes it; for 圍屏 nothing does.

verdict: partly

已連結的 16 筆地區版本都能和通用詞互相查到，但另有 17 筆已收錄的地區版本（包括合掌造、町屋、茶之間）查不到對應的通用詞，17 個通用詞中也有 11 個沒有列出任何地區版本。


## 流程 A. 在對話中詢問 agent
- How I tried it: followed `plugin/skills/visual-vocabulary/SKILL.md` and its reference by hand for the cases of the spec, with the commands and then with the text patterns for reading files only.
- What came back:

```
有哪些室內設計風格       design 室內風格: 36 verified, 30 unverified; traits come from show
粗花呢長什麼樣子         ek-010714: background, traits, mark, five sources
屋頂邊緣突出的那一圈     search 屋簷: ek-009922 屋簷, ek-009839 簷口
an unverified word       ek-010743: 未查證, names only; ek-009614: Getty description, 未查證
圈椅                     ek-010486 已查證
茅草屋頂                 ek-010666: shared look, differences, 地區版本 English thatched roof
塞納菲爾德是誰           ek-010819: 角色 發明者, 石版印刷 with its visible effect, two sources
files only               66 interior words, 36 verified; 36 architects; maker of ek-006599 = ek-010819; form of ek-010666 = ek-010982
```
- The files-only counts equal those of the commands. No real conversation was held. Verdict: partly.

## 流程 B. 直接用指令查詢，沒有網路也可以
- How I tried it: every case of the second table of the spec; a copy of `plugin/` alone, run from another folder; a copy with `records/terms.jsonl` taken away.
- What came back:

```
search 安藤忠雄 --domain visual-creators   ek-008588 已查證
search 建築師 --domain visual-creators     first 10 of 36, then: 加上 --all 可看全部
search 達蓋爾                              ek-008969, then: 另有 1 位創作者相符
search Wassily Chair                       ek-010748; show: 設計者：馬塞爾·布勞耶（ek-010897）
show ek-010897                             角色, 設計的作品 with name, id and traits
search zzqqxx                              找不到相符的詞, exit 1
--domain visual-authors                    沒有這個領域 / 可用的領域：visual-basics、visual-creators, exit 2
file taken away                            資料集檔案遺失或損壞：records/terms.jsonl / 請重新安裝或更新 plugin, exit 2
plugin folder alone                        search 圈椅 works, exit 0
show ek-010011 (Gassho-zukuri)             no 通用詞 line; the spec's case "a regional form" expects one
```
- Verdict: partly, for the last case only.

## Spot checks of the other testers' lines
- 6: `search 宮崎駿 --domain visual-creators` gives ek-007992; `search 柯比意 --domain visual-creators` gives 找不到相符的詞, while the general search finds two texts with that name.
- 7: `search 孔德` gives only ek-010886 Josiah Conder; `show ek-010908` (Conté) gives 角色：藝術家, 未查證, nothing created.
- 8: `show ek-010927` (Wood) gives 發明者 and 紅外線攝影 with its effect; `show ek-001876` tells Conté's invention and has no 發明者 line.
- 9: verified creators listed for the four roles: 18, 12, 17, 12.
- 10: `search 衣櫃` gives ek-010745 first; `search 沙發床` gives ek-010581.
- 11: both retired ids name their successor.
- 12: `show ek-010319` and `show ek-009884` have no 設計者; `show ek-010846` and `show ek-010948` have no 設計的作品.
- 13: `show ek-010666` lists ek-010982 and `show ek-010982` names ek-010666; `show ek-009717` (Boston rocker) has no 通用詞.

## Disclosure lists
- Changed texts: comparison of the records at aed5273 and 9e6fca1 finds 15 verified Chinese texts that changed. Corrected claims: ek-005348, ek-006517, ek-006558, ek-008873, ek-009311.
- Unfindable spellings: each spelling in the report was searched with `--domain visual-creators --all --json`; the results are those reported.
- Names cited from AAT without a description: 52. The split into 47 doubtful matches and 5 without a note was reported by the main agent, not checked.
- Names still marked 由簡體轉換 with a Getty source: ek-009738 (name and synonym), ek-009740, ek-010266.
- Texts naming a maker otherwise than the record: ek-007833, ek-009677, ek-009640.
- Size of `plugin/data`: 21,860 KB at aed5273, 26,392 KB now. `search 椅子`, three runs each: 0.51 to 0.75 s before, 0.62 s now.
- Repository visibility, from `gh repo view`: PRIVATE.
- Removed tests, commit 368a5f2: `test_creator_without_a_role_is_named`, `test_lost_id_or_other_moved_name_is_named`.

## Re-run on 2026-12-25, at 10cb72f

Setup: a clean export (`git archive 10cb72f`) in an empty folder. `plugin/bin/ekotoba` ran at once with Python 3. A copy of `plugin/` alone, run from another folder, works too (exit 0). The marketplace installation was not tried.

Who tried what: two other fresh testers re-tried lines 2, 6, 10 and lines 7, 8, 12, 13 in full on exports of 631f669. The commits from 631f669 to 10cb72f change no command and, in the data, only the names of `ek-009624` (andon) and `ek-009821` (coffered ceiling). The author repeated the main checks of these lines at 10cb72f, tried the rest there, and settled the verdicts.

What the fixes 9e6fca1..10cb72f touch, from a comparison of both data sets: 64 entries (6 of them former creators), 30 records (3 regional forms, 27 creators), the category of one word (tulle, now also a material), and the name matching of `search`. No id is gone and no name or synonym of 9e6fca1 is lost.

The two last fixes:

```
$ ekotoba search 行燈      ek-009624	行燈	行灯 … 已查證            first result, exit 0
$ ekotoba show ek-009624   中文名稱：行燈［…matcha-jp.com/tw/823］ 日文名稱：行灯  日文同義詞：行燈
$ ekotoba search 格天井    ek-009821	花格天花板	格天井 … 已查證  only result, exit 0
$ ekotoba show ek-009821   日文名稱：格天井［観光庁 … 用語集；已確認（AI）］
```

- 1: carried over — no entry of the four style fields is among the 64 changed ones. Sample: `design` and all four field lists give the same output as before (38, 36, 27, 39 verified); only the count of 材質 moved, 24 to 25, because of tulle. Verdict: works.
- 2: re-tested — the seven examples, Japanese and English forms, all 3,407 names and synonyms of the new and priority words, and fresh everyday words. Verdict: partly.

```
anodized aluminum -> ek-009629   軒蛇腹 -> ek-009839             both found nothing before
names tried 3407   miss []   beyond first 10 []
132 priority words of this line: no Chinese name 3 (mermaid line, saekdong, Aran knit)
                                 no Japanese name 2 (swallowtail ridge, tool marks)
找不到相符的詞, exit 1: 踢腳板 巾木 baseboard skirting 格倫格紋 拉絲金屬 線板 鏡面拋光 傘狀裙 沙漏型 燕尾脊
                        ツールマークス 阿倫毛衣 美人魚裙 粉末塗料 five-storey pagoda skeletonised oversised
only other words: 羽目板, brushed metal, 高腰線, ホーロー
spellings of the reviewed list that miss their word: 古埃及建築, 蘇達諾-撒赫利安式建築, 鄉土風格, 粉末塗料, 和洋折衷,
                        五屏風式鏡台, 椅轎, 華角欌 (Chinese); 羽目板, 和洋折衷, 華角欌 (Japanese); English none
千鳥格 ek-005734: still 未確認, no traits
```

- 3: carried over — no picture style and no design style changed. Sample: `styles 印刷與平面` and `design 產品風格` both list ek-006508; 19 picture styles in 30 design places; the design-only words ek-009730, ek-010714 and ek-009595 stand in no styles list. Verdict: works.
- 4: re-tested — recounted all 305 priority words with the rule of the command. Verdict: works.

```
priority words 305, not held: Korean street fashion   verified 295, furniture 84
without historical_background 51, furniture 15 (same words as before)   source oddities []
```

- 5: re-tested — recounted all new entries and searched every English name. Verdict: works.

```
new words 1237   no zh 323   no ja 516   neither 173   no English 0   no text 517
new creators 156 no zh 75    no ja 43    neither 33                   no text 125 (62 of these verified)
English name worded by AI 150 (33 verified), creators 0   English list spellings not finding their word: 0
```

- 6: re-tested — searched all names of all 1,217 former creators at 10cb72f, and every name of the new ones. Verdict: partly. The first run said works; nothing got worse. The re-run tried more usual spellings, and a creator whose usual name finds nothing or somebody else is a gap in "可以用名稱查到創作者".

```
former creators 1217   names 9738   not found []   without a role 0
names of the 156 new creators not finding them: []
柯比意 -> ek-008210   馬特・史坦 -> ek-010899   札哈哈蒂 -> ek-008727      all fixed
莫內 -> 找不到相符的詞   (莫奈 -> ek-008338)
28 spellings used in the dataset's own texts or by its research still miss their creator; 6 give only others:
  孔德 -> ek-010886   謝弗勒爾 -> ek-008540   貝爾托亞 -> ek-007833   馬丁, 伍德, ウッド -> several others
```

- 7: re-tested — by the second tester over all 198 written forms of named-people.md at 631f669; the failing forms were repeated at 10cb72f. Verdict: partly.

```
$ ekotoba show ek-010908   角色：藝術家［未查證］ 角色：發明者［已查證］ 創造的技術：鉛筆（ek-001876）
孔德, 謝弗勒爾, 馬丁, 伍德, ウッド: only others   マルタン, 盧米埃公司, リュミエール社, Alois Senefelder, Instax, Lomography: nothing
the Korean art director of ek-009550: not held, reason recorded
```

- 8: re-tested — all 24 inventors on both pages at 631f669; at 10cb72f all 24 again for a role and a created link, and Conté and Heathcoat on both pages. Verdict: works.

```
發明者: holders 24, label finds all, without a created technique []
$ ekotoba show ek-001876   發明者：ニコラ・ジャック・コンテ（ek-010908）［已查證］  歸屬說明 names Joseph Hardtmuth
$ ekotoba show ek-010710   發明者：John Heathcoat（ek-010883）［已查證］
created links 103, all verified, no mismatch between the two sides (631f669)
```

- 9: re-tested — each role searched by its label at 10cb72f and compared with the records. Verdict: works.

```
建築師 36 (19 verified)   室內設計師 13 (12)   產品設計師 54 (36)   時尚設計師 15 (12)   label finds all holders, no extras
```

- 10: re-tested — in full at 631f669: 9,591 old ids all held; of 125,381 old terms only 沙發床/沙发床 and 衣櫃/衣柜 lead elsewhere, on purpose; the first result of 1,500 random old names did not change. Two partial matches are gone: ek-006558 for "drawn lettering" and ek-006633 for "stained glass"; both are still found by their own names. At 10cb72f: the ids are the same, no name is lost, and 衣櫃, 沙發床, 木漏れ日, 逆光 and 椅子 give the expected first result. Verdict: works.
- 11: carried over — the fixes touch neither `retired.jsonl` nor the code that reads it. Sample: `show ek-008921` names 卡通渲染（ek-006552）, `show ek-009011` names 蝕刻版畫（ek-006569）, exit 1 both. Verdict: works.
- 12: re-tested — all 258 listed words, 714 names and 61 pairs at 631f669; the open pairs again at 10cb72f. Verdict: partly.

```
show ek-010319 (Neuwied Cabinet), ek-009884 (Diana and Minerva Commode), ek-010293 (Morris chair), ek-009841 (Coronation Chair): no 設計者
show ek-009739 (Bureau du Roi)   設計者：Jean-François Oeben; the note says that Riesener completed it
五屏風式鏡台, 椅轎, 瓦西里椅: nothing   バルセロナチェア, イームズ・ラウンジチェア: now found
```

  Walter of Durham, whom the list names for the Coronation Chair, is not held, and no reason is recorded.
- 13: re-tested — all 17 generic words and every form of the spec's table, both directions, at 631f669; the links again at 10cb72f. Verdict: partly.

```
links 19 for 7 generic words; new: ek-009717 Boston rocker, ek-010566 插屏, ek-010392 Peranakan wedding bed
$ ekotoba show ek-009717   通用詞：搖椅（ek-010475）    $ ekotoba show ek-010475   地區版本：波士頓搖椅（ek-009717）［未查證］
$ ekotoba show ek-010011   (Gassho-zukuri) no 通用詞 line
held without a link 14: ek-010011, ek-010231, ek-009638, ek-010980, ek-009776, ek-010153, ek-010580, ek-009624,
                        ek-010758, ek-010173, ek-010288, ek-010661, ek-010641, ek-010744; reasons in regional-outcomes.jsonl
```

- Flow A: re-tested — the same steps by hand as in the first run; the outputs differ only by the new names. Files only: 66 interior words, 36 verified, 36 architects, the maker of ek-006599 and the form of ek-010666, as the commands give. No real conversation was held. Verdict: partly.
- Flow B: re-tested — every case of the first run again: same answers and exit codes, the damaged copy and the copy of `plugin/` alone included. The Gassho-zukuri case still shows no 通用詞. Verdict: partly.

Disclosure lists at 10cb72f:

- Verified link, unverified role: 14 creators, counted from the records; seven of them have no verified role.
- Texts naming a maker otherwise than the record: ek-007833, ek-009677, ek-009640 and ek-010203 (皮耶・尚涅雷; the record of ek-010915 says 皮埃爾·讓納雷).
- ek-010143 (Japanese traditional style) describes tatami, fusuma, shoji and tokonoma, as washitsu ek-010747 does. ek-010069 (hammered finish): the Getty text tells the process, the traits tell the marks.
- Reported by the main agent or read in the project's research notes, not checked here: the reasons for names, links and roles left out; the 139 further spellings of 54 creators; the doubts about 太師椅 and 粉末塗料.
- Size of `plugin/data`: 26,412 KB.
- Not tried in the re-run: a real conversation, any web page, and the complete test suite (`uv run pytest`).

## Re-run on 2026-12-25, at f2729d7

Setup: a clean export (`git archive f2729d7`) in an empty folder. `plugin/bin/ekotoba` ran at once with Python 3; a copy of `plugin/` alone, run from another folder, works too (exit 0). The marketplace installation was not tried. One tester, the author of the report, ran everything in this section. The setup check, all command cases of the 10cb72f run and the counts were repeated, and the outputs compared.

What the fixes 10cb72f..f2729d7 touch, from a comparison of both data sets: 2 entries (`ek-009707`, now with the Chinese name 波希米亞風格; `ek-008801`, now unconfirmed), 70 records, and the name matching of `search`. All ids are the same, and no name of 9e6fca1 is lost.

- 1: re-tested. `design` and the four field lists: 38, 36, 27, 39 verified. The only difference from 10cb72f is the Chinese name of ek-009707. Verdict: works.
- 2: re-tested. The seven examples and their Japanese and English forms are found. The same everyday words find nothing or other words as in the 10cb72f section, except 燕尾脊, which now finds ek-010628 because its new text holds the word. Every name and synonym of the new and priority words was searched. Verdict: partly.

```
names tried 3408   miss []   beyond first 10 []
132 priority words of this line: no Chinese name 3 (mermaid line, saekdong, Aran knit)
                                 no Japanese name 2 (swallowtail ridge, tool marks)
all 304 held priority words, counted by id: no Chinese name 49, no Japanese name 54, at least one missing 84, both missing 19
```

- 3: re-tested. The picture style lists and the design lists give the same words. 19 picture styles are also design styles, each under one id (ek-006508 stands in both). Verdict: works.
- 4: re-tested. Verdict: works, with the 35 words below open for the user to decide.

```
priority words 305, not held: Korean street fashion   verified 295, furniture 84
without historical_background 35, furniture 12; the same 35 words have a "no background" row in priority-outcomes.jsonl
grouped by the recorded reason: one source or language 11, no page ties a cause to the look 13, evidence too narrow 2,
  accounts disagree 1 (coffee table), only origin account marked "citation needed" 1 (chaise longue),
  search not finished 3 (indirect lighting, floor lamp, Taiwanese floral cloth), no reason about the background 4
moon-gate bed ek-010288: background supported, no trait text, so no record; unverified
```

- 5: re-tested. Verdict: works.

```
new words 1237   no zh 322   no ja 516   neither 172   no English 0   no text 517
new creators 156 no zh 75    no ja 43    neither 33                   no text 125 (62 of these verified)
English name worded by AI 150 (33 verified), creators 0
```

- 6: re-tested. Verdict: partly, for the same spellings as before.

```
former creators 1217   names at 10cb72f 9751   not found []
all 24 creators whose English name has initials, typed without full stops: first result each time
  at 10cb72f six of them found nothing: CFA Voysey, EH Shepard, JJ Grandville, JC Leyendecker, MC Escher, NC Wyeth
IM Pei -> ek-008033   US Steel -> ek-010951   M C Escher -> ek-008301   CFA ヴォイジー -> ek-007717
250 random names, both versions: 247 first, 3 later, no difference
莫內 -> 找不到相符的詞   28 spellings still miss their creator, 6 give only others
```

- 7: re-tested with the forms that failed before; the results are the same. The Korean art director in the text of ek-009550 has no name there and is not held. Verdict: partly.
- 8: re-tested. All 24 inventors have a created technique, and each of these techniques has a trait text; `show` of ek-010908 and ek-010951 prints it. Created links 103. Verdict: works.
- 9: re-tested. Architects 36 (19 verified), interior 13 (12), product 54 (36), fashion 15 (12); each label finds all holders and nobody else. Verdict: works.
- 10: re-tested. Same ids, no name lost, 衣櫃 and 沙發床 as decided. Verdict: works.
- 11: re-tested. `show ek-008921` names ek-006552, `show ek-009011` names ek-006569, exit 1 both. Verdict: works.
- 12: re-tested. The listed words by the name pass above; the same open pairs, the same maker links. Verdict: partly.
- 13: re-tested. 19 links for 7 generic words, seen from both sides; `show ek-010011` has no 通用詞 line. 屏風 (ek-010986) also names no regional difference, which makes nine such words. Verdict: partly.
- Flow A: re-tested by hand with the changed skill text. All 36 verified interior words give traits through `show <id> --json`; `show` of a merged id exits with 1 and names the new id, and `data/retired.jsonl` gives the same answer from files only; Art Deco, a design word that is also a picture style, shows the additional fields. No real conversation was held. Verdict: partly.
- Flow B: re-tested. All command cases, the offline copy and the damaged copy answer as before. Verdict: partly, because of the Gassho-zukuri case.

Values that rested on Wikipedia only, compared by script:

```
verified values (without original_name) whose references are all on wikipedia.org: 59 at 10cb72f, 6 at f2729d7
the 6 left are the empty conditions of ek-009506 and ek-009556 in three languages; by the rule an empty list needs the check only
German Expressionist film ek-009058: techniques []   ek-008801: names, category and subcategory 未確認
```

Texts of the former round that changed since aed5273: 20 values. New since 10cb72f: film noir background, German Expressionist film background and traits, letterpress background, Wuxia Manhua traits; each of the five drops or narrows a statement. The background of Wuxia Manhua still says that realism became the standard of Hong Kong comics, a statement that was removed from its traits.

Quotes and cited hosts:

```
Design Museum (designmuseum.org, www.designmuseum.org): rows with a quote 25 -> 0; rows without a quote now 31
JAANUS (projects.mcah.columbia.edu): rows with a quote 7 -> 0; rows without a quote now 11
encyclopedia.com: 3 rows -> 0
Kotobank: cited by 36 records or entries (4 records, 32 entries for names); quote rows 6
themefile.culture.tw: cited by 18 records or entries (9 records, 14 entries for names, 5 in both); quote rows 10, 8 with a quote
```

Wrong old names, from `search` and the data: ek-007857 Eric Carle shows 卡爾, ek-007871 Ezra Jack Keats shows 濟慈著.圖, ek-008321 Larionov shows 卡西米爾·馬列維奇. 埃羅·沙裡寧, 馬裡奧·巴瓦 and 伊裡·特恩卡 are only search names. 23 creators have a main Chinese name with 裡 in a transliteration.

Weak sources: the texts and cited addresses were read in the data. That a statement stands on one page only, that Moove promotes a furniture shop and that the artzukan page names no author come from the project's research notes or the main agent and were not checked against the pages. The saved copy of the Arabic Wikipedia article on muqarnas opens with the template for a missing source, dated July 2023. The second source of damask, marefa.org, is a wiki.

Not tried in this run: a real conversation, any web page, and the complete test suite (`uv run pytest`). Size of `plugin/data`: 26,492 KB.
