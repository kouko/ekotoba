# Theme and multi-idea lookup — acceptance test evidence

Tried on 2026-12-27, in a clean copy of the project at 114b99e.

Three testers who made no part of the change each tried some of the lines in their own copy of the skill
folder: A 1 to 4, 14, 15; B 5 to 10, 13; C 11, 12. Their sections are transcribed unchanged.

## 1. 詢問一個主題有哪些相關的詞，例如咖啡店，可以取得詞彙庫中與它直接相關的詞，不限於名稱含有主題文字的詞。

- Typed, for example: `find '菜單|メニュー|menu' '圍裙|エプロン|apron'`. Came back: `ek-004121 菜單 メニュー menu 使用 2614 次 未確認 物品／書籍與文具 由「菜單」找到` and `ek-000194 圍裙 エプロン apron 使用 207386 次 已確認 服裝與配件／制服與工作服 由「圍裙」找到`.
- `find '咖啡店|カフェ|cafe|coffee shop'` alone gave 6 matches and none of 菜單, 托盤, 圍裙.
- All 101 different tags in Q1 to Q5 went to one `check --json`: 101 results, all `confirmed`, exit 0.
- Q6: `粒子加速器`, `強子對撞機`, `迴旋加速器`, `超導磁鐵`, `粒子軌跡` gave 「找不到對應的詞」; the other ideas gave only unrelated words, such as `ek-006592 紅外線攝影` for 物理學家.

## 2. 主題查詞的結果依分類分開列出，例如服裝、物件和場景。

- `verify.py` compared the category heading, name and mark of every word in Q1, Q2 and Q5 with the line that `find` printed. No mismatch, no word missing from the output.

## 3. 主題查詞預設只列出每個分類最貼切的詞，合計約 20 到 30 個；使用者想看更多時可以再要求。

- Counted by `verify.py`: Q1 28, Q2 29, Q5 24. No name in Q2 is in Q1 (tags compared by script, the two untagged words too). Q1 offers more.

## 4. 主題查詞的結果說明相關與否是 AI 的判斷。

- Q1 「相關與否是我的判斷」, Q2 「相關與否仍是我的判斷」, Q5 and Q6 「相關與否是我的判斷」.

## 5. 可以一次查多個想法，每個想法都有自己的結果，並附上候選詞的分類。

- How I tried it: the two `find` calls below, plus `E find '起霧的玻璃' '圈椅|chair' --json`, `E find` and `E find '留聲機' ''`.

`E find '留聲機|唱機|蓄音機|gramophone|phonograph|record player' '空椅子|椅子|空の椅子|chair|empty chair' '起霧的玻璃|起霧|霧面玻璃|曇ったガラス|結露|foggy glass|condensation|steam on glass'`

```
留聲機|唱機|蓄音機|gramophone|phonograph|record player	1 筆相符
  ek-004636	留聲機	レコードプレイヤー	phonograph	使用 2035 次	未確認	物品／電子產品	由「留聲機」找到
空椅子|椅子|空の椅子|chair|empty chair	122 筆相符，顯示前 5 筆
  ek-000395	椅子	（無資料）	chair	使用 91462 次	未確認	物品／家具	由「椅子」找到
  ek-002323	課椅	椅子	school_chair	使用 7479 次	未確認	物品／家具	由「椅子」找到
  ek-006684	陰毛	陰毛	pubic_hair	使用 136069 次	已確認	身體特徵／身體部位	由「chair」找到
  ek-001203	在椅子上	椅子の上	on_chair	使用 21903 次	未確認	姿勢與動作／全身姿勢	由「椅子」找到
  ek-001509	空氣椅子	空気椅子	invisible_chair	使用 15330 次	未確認	姿勢與動作／全身姿勢	由「椅子」找到
  另有 6 位創作者相符；用 ekotoba search 加上 --domain visual-creators 可查看
起霧的玻璃|起霧|霧面玻璃|曇ったガラス|結露|foggy glass|condensation|steam on glass	6 筆相符，顯示前 5 筆
  ek-003007	尾跡雲	飛行機雲	contrail	使用 4675 次	未確認	場景／自然景觀	由「condensation」找到
  ek-007361	側繫帶露出	見せ紐	side-tie_peek	使用 1579 次	未確認	服裝與配件／穿著狀態與破損	由「結露」找到
  ek-006596	片邊漏光	光漏れ	無動漫標籤	無使用次數	已查證	光線與色彩／光線效果	由「起霧」找到	只在說明文字中提到
  ek-009429	Terrarium / Miniature Garden	（無資料）	無動漫標籤	無使用次數	未查證	物品／裝飾與道具	由「condensation」找到	只在說明文字中提到
  ek-011011	黑柔焦濾鏡	ブラックミスト	無動漫標籤	無使用次數	已查證	構圖與視角／鏡頭、對焦與攝影效果	由「起霧」找到	只在說明文字中提到
  另有 2 位創作者相符；用 ekotoba search 加上 --domain visual-creators 可查看
exit 0
```

`E find '彩繪玻璃|彩色玻璃|ステンドグラス|stained glass' '打字機|タイプライター|typewriter' '破掉的鏡子|鏡子|割れた鏡|broken mirror' '滴水的水龍頭|水龍頭|蛇口|faucet' '圈椅|round-backed armchair' '量子電腦|量子コンピュータ|quantum computer'`

```
彩繪玻璃|彩色玻璃|ステンドグラス|stained glass	10 筆相符，顯示前 5 筆
  ek-003136	花窗玻璃	ステンドグラス	stained_glass	使用 4318 次	未確認	物品／裝飾與道具	由「ステンドグラス」找到
  ek-009397	Stained Glass	（無資料）	無動漫標籤	無使用次數	未查證	畫風與質感／媒材	由「stained glass」找到
  ek-006506	馬賽克	モザイク	mosaic_art	使用 77 次	未查證	畫風與質感／媒材	由「stained glass」找到	只在說明文字中提到
  ek-006583	哥德式藝術	ゴシック美術	無動漫標籤	無使用次數	已確認	畫風與質感／藝術流派	由「stained glass」找到	只在說明文字中提到
  ek-008865	奧托克羅姆	オートクローム	無動漫標籤	無使用次數	已查證	畫風與質感／媒材	由「彩色玻璃」找到	只在說明文字中提到
  另有 5 位創作者相符；用 ekotoba search 加上 --domain visual-creators 可查看
打字機|タイプライター|typewriter	3 筆相符
  ek-009455	（無資料）	タイプライター・アート	無動漫標籤	無使用次數	未查證	畫風與質感／媒材	由「タイプライター」找到
  ek-009523	typewriting	（無資料）	無動漫標籤	無使用次數	未確認	畫風與質感／媒材	由「typewriter」找到
  ek-006487	ASCII藝術	アスキーアート	ascii_art	使用 189 次	未查證	畫風與質感／媒材	由「typewriter」找到	只在說明文字中提到
破掉的鏡子|鏡子|割れた鏡|broken mirror	12 筆相符，顯示前 5 筆
  ek-000995	鏡子	かがみ	mirror	使用 27681 次	未確認	物品／生活用品	由「鏡子」找到
  ek-003718	看鏡子	鏡を見ています	looking_at_mirror	使用 3150 次	未確認	姿勢與動作／視線方向	由「鏡子」找到
  ek-005699	手鏡	手鏡	hand_mirror	使用 1318 次	未確認	物品／生活用品	由「鏡子」找到
  ek-006296	手持鏡子	鏡を保持します	holding_mirror	使用 1054 次	未確認	姿勢與動作／持物	由「鏡子」找到
  ek-011184	對鏡自拍	鏡自撮り	無動漫標籤	無使用次數	已查證	構圖與視角／鏡頭、對焦與攝影效果	由「鏡子」找到
  另有 1 位創作者相符；用 ekotoba search 加上 --domain visual-creators 可查看
滴水的水龍頭|水龍頭|蛇口|faucet	2 筆相符
  ek-003959	水龍頭	蛇口	faucet	使用 2807 次	未確認	物品／生活用品	由「水龍頭」找到
  ek-003365	水槽	流し	sink	使用 3841 次	未確認	物品／生活用品	由「水龍頭」找到	只在說明文字中提到
圈椅|round-backed armchair	2 筆相符
  ek-010486	圈椅	圏椅	無動漫標籤	無使用次數	已查證	物品／家具	由「圈椅」找到
  ek-010439	鹿角椅	（無資料）	無動漫標籤	無使用次數	已查證	物品／家具	由「圈椅」找到	只在說明文字中提到
量子電腦|量子コンピュータ|quantum computer	找不到對應的詞
exit 1
```

- JSON: `schema_version` 3; results `('起霧的玻璃', total 0, 0 candidates)` and `('圈椅|chair', total 115, 5 candidates)`; the candidate looked at has `category`, `subcategory` and `matched_query`; exit 1.
- `E find` and `E find '留聲機' ''`: usage text with a `find` example, exit 2.

## 6. 一個想法可以同時給幾種說法，任何一種說法找到的詞都算在這個想法的結果裡。

- How I tried it: one `find` for each line below, first line of output kept; then the full-width bar. The section of line 5 also shows several phrasings finding words in one idea.

```
椅子	71 筆相符，顯示前 5 筆
chair	115 筆相符，顯示前 5 筆
椅子|chair	122 筆相符，顯示前 5 筆
椅子|chair|椅子	122 筆相符，顯示前 5 筆

E find '量子電腦｜留聲機'
量子電腦｜留聲機	1 筆相符
  ek-004636	留聲機	レコードプレイヤー	phonograph	使用 2035 次	未確認	物品／電子產品	由「留聲機」找到
exit 0
```

## 7. 想法沒有對應的詞時，會明確說明沒有，不會用沒有確認過的標籤代替。

- How I tried it: the second list (output in the section of line 5), the request typed without phrasings, and one retry with other phrasings as SKILL.md asks. Both full answers are above.

```
E find '留聲機' '空椅子' '起霧的玻璃'
留聲機	1 筆相符
  ek-004636	留聲機	レコードプレイヤー	phonograph	使用 2035 次	未確認	物品／電子產品	由「留聲機」找到
空椅子	找不到對應的詞
起霧的玻璃	找不到對應的詞
exit 1

E find '打字機鍵盤|打字員|typist' '破鏡|破碎的鏡子|鏡割れ|shattered mirror|cracked mirror'
打字機鍵盤|打字員|typist	找不到對應的詞
破鏡|破碎的鏡子|鏡割れ|shattered mirror|cracked mirror	找不到對應的詞
```

- An earlier retry, `打字|打字機鍵盤|タイピング|typing|キーボード`, gave 7 matches (電腦鍵盤, 錯別字, 銀版攝影法, 單版畫, 錫版照相法 shown), none a typewriter.

## 8. 想法只有一部分有對應的詞時，會說明哪一部分沒有。

- How I tried it: looked up the uncovered parts, then answered from SKILL.md. The command cannot tell which part is covered; the answer does, as the spec says.
- What came back, first 5 candidates of each:
  - `霧氣|水氣|蒸氣|水滴|くもり|湯気|steam|fogged|frosted glass|毛玻璃`: 32 matches; 蒸汽 `steam`, 水滴 `water_drop`, 磨砂玻璃 (no tag), 霧 `fog`, 身體冒熱氣 `steaming_body`. None means fogged glass.
  - `玻璃|窗戶|窓|ガラス|glass|window`: 264 matches; includes 玻璃 ek-010026, no tag, 已查證, 設計／材質.
  - `空的|無人|empty|vacant`: 34 matches; 無人類 `no_humans`, 空洞的眼神 `empty_eyes`, 未戴的頭飾 `unworn_headwear`, 未穿的襯衫 `unworn_shirt`, 無人機 `drone`. None means an empty seat.
  - `破裂|裂痕|碎玻璃|ひび|割れたガラス|cracked|shattered`: 20 matches; includes 碎玻璃 `broken_glass`.
  - `滴水|水滴|滴る|dripping|water drop`: 18 matches; includes 滴落 `dripping`.
- Limit: this tester is one AI following SKILL.md, whose own example is 「空椅子」. 「起霧的玻璃」 and 「破掉的鏡子」 are not its examples for this rule.

## 9. 列出的詞都在詞彙庫中；有動漫標籤的附上詞彙庫中的標籤寫法，沒有的會註明。

- How I tried it: every tag in the two answers given to one `check`; the two words without a tag are printed with 無動漫標籤 by `find`, and `show` confirms it.

```
E check broken_glass dripping phonograph chair stained_glass mirror faucet
確認	broken_glass	broken_glass
確認	dripping	dripping
確認	phonograph	phonograph
確認	chair	chair
確認	stained_glass	stained_glass
確認	mirror	mirror
確認	faucet	faucet
exit 0

E show ek-010486   → ek-010486	無動漫標籤	未確認 / 中文名稱：圈椅
E show ek-010026   → ek-010026	無動漫標籤	已確認 / 中文名稱：玻璃
```

- `find` prints 已查證 for both because it shows the mark of the record; `show` prints the mark of the entry on its first line. The answers use the mark of `find`, as SKILL.md says for lists of ideas.

## 10. 一次查 40 個想法，比逐一查詢明顯更快完成。

- How I tried it: `python3 -B /private/tmp/claude-501/s/516558173366/scratchpad/accept-theme/b/try.py`: one `find` with 40 different ideas, all 40 separate `search` calls, then the same `find` again, back to back. No sampling or scaling.

```
load (14.91, 8.27, 6.19)
find 40: 4.18 s, exit 0, 40 idea blocks
40 searches: 38.12 s
find 40 again: 2.54 s
slower find / searches: 11.0%
find 40 ideas x 4 phrasings: 6.08 s, exit 0
load (17.17, 10.23, 7.05)
```

- The bound of REQ-10 is 25%. The full test suite was running at the same time, so the times are noisy; both sides were measured close together. Load averages are rounded here.

## 11. 只複製查詞 skill 的資料夾到別的位置，也能離線查詞。

- How I tried it: copied only `plugin/skills/visual-lexicon`; working directory `/`; `sandbox-exec` profile `(version 1)(allow default)(deny network*)(deny file-read* (subpath "/Users/kouko/GitHub/ekotoba"))`.
- Controls under the same profile: `curl https://example.com` gave `Could not resolve host`, exit 6; `ls /Users/kouko/GitHub/ekotoba` gave `Operation not permitted`, exit 1.
- Input: `<copy>/bin/ekotoba find '雨傘|umbrella' '路燈|街灯|lamppost' 'zzqx不存在'`
- Output (first line of each idea's results; the rest is trimmed), exit 1 as documented when an idea finds nothing, 1.408 s total:

```
雨傘|umbrella	16 筆相符，顯示前 5 筆
  ek-000402	雨傘	傘	umbrella	使用 89184 次	未確認	物品／包包與隨身物品	由「雨傘」找到
路燈|街灯|lamppost	4 筆相符
  ek-001977	路燈柱	街灯	lamppost	使用 9834 次	未確認	場景／城市與建築	由「街灯」找到
zzqx不存在	找不到對應的詞
```

- `search 木漏れ日` under the same profile: `ek-001882	斑駁陽光	木漏れ日	dappled_sunlight	使用 10660 次	未確認`, exit 0.

## 12. 不能執行程式的 AI 環境，仍可照 skill 的說明直接讀檔完成這兩種查詢。

- How I tried it: read SKILL.md, `data/catalogue.json` and the last section of the reference, then only `rg` on the data files. No ekotoba command on these ideas until the answers were composed.
- Effort: 20 labelled `rg` passes, 15 to find words and 5 for category names and marks. Most passes joined many words in one pattern and printed only the needed fields. A tool that takes one word per search would need many more; that was not tried.
- Was the section enough: yes. Steps 1, 2 and 6 led to the entries and the Chinese category names.
- Rules: stored tag or 無動漫標籤, category names, 20 to 30 words (29), judgement statement, offer of more, dimensions line, missing variants marked, missing part named, and the statement on direct reading, incompleteness and unchecked files are all present.
- Slip of mine: 打烊後 was reported as absent without a file search. `find '打烊|closed sign'` afterwards gave 找不到對應的詞, so the statement holds.
- `check` of all 50 distinct tags in the answers: 50 lines, all 確認, exit 0.
- `find '留聲機|蓄音機|gramophone|phonograph' '空椅子|椅子|empty chair|chair' '起霧的玻璃|起霧|結露|foggy glass|玻璃|ガラス'`, exit 0, first line of each idea's results:

```
  ek-004636	留聲機	レコードプレイヤー	phonograph	使用 2035 次	未確認	物品／電子產品	由「留聲機」找到
  ek-000395	椅子	（無資料）	chair	使用 91462 次	未確認	物品／家具	由「椅子」找到
  ek-010026	玻璃	ガラス	無動漫標籤	無使用次數	已查證	設計／材質	由「玻璃」找到
```

- The same words, categories and marks as in the file-only answer. The marks of the nine tagless design words and of 圍裙, 白天 and 無人類 also matched `find`.

### Finding

- nit, SKILL.md "When you cannot run the command": the list rule asks for the mark "in the output of `find`". A file reader has no such output, and the section does not say that entries with a record take 已查證／未查證 from the record while others take 已確認／未確認. I had to infer it from the reference. Fix: one sentence in step 4 or 6.

### Guard

- One combined command was blocked once by the dcg hook because it contained a command substitution. I used the Write tool and literal arguments instead; nothing was allowlisted.

## 13. 原有的查詢功能仍可照常使用。

- How I tried it: the same script ran 12 lookups in both copies and compared exit code, stdout and stderr byte for byte.

```
SAME exit 0/0 347 bytes out, 0 err: search 木漏れ日 --json
SAME exit 0/0 5994 bytes out, 0 err: search 椅子 --all
SAME exit 0/0 1101 bytes out, 0 err: search 建築師 --domain visual-creators
SAME exit 1/1 71 bytes out, 0 err: search 空椅子
SAME exit 0/0 2247 bytes out, 0 err: show dappled_sunlight
SAME exit 1/1 22 bytes out, 0 err: show 圈椅
SAME exit 0/0 6342 bytes out, 0 err: show ek-006506 --json
SAME exit 0/0 3901 bytes out, 0 err: styles 攝影
SAME exit 0/0 5929 bytes out, 0 err: design 建築風格 --json
SAME exit 0/0 2088 bytes out, 0 err: sources
SAME exit 1/1 165 bytes out, 0 err: check dappled_sunlight cat ears >:) no_such_tag_xyz
SAME exit 2/2 125 bytes out, 0 err: styles 不存在的大類
```

- `diff -rq` of the two folders: only `SKILL.md` and `ekotoba/cli.py` differ (plus Python's cache folder), so the data files are identical.

## 14. 主題查詞的結果會列出這個主題可以往哪些方向變化，例如咖啡店可以有不同的地區、年代和時段。

- Last line of Q1: 「這個主題還可以在這些方向變化：地區、年代、室內風格、時段、天氣與季節、咖啡店類型、熱鬧程度。」 Q5 ends the same way with six.

## 15. 詢問一個主題有哪些變種時，可以取得每個變化方向在詞彙庫中的詞；詞彙庫沒有的變種也會列出並註明沒有，並說明這些方向是 AI 的判斷。

- Q3 has 31 words in seven dimensions; names and marks match `find`. It says 「這些方向是我的判斷，不是詞彙庫的分類」. Q4 gives only periods.
- Absence: `verify.py` searched every main name, synonym and tag of the 9812 basic entries. No entry for 巴黎, 喫茶, 1940, 深夜/午夜/midnight, 女僕咖啡館, 貓咖啡館, 書店, 客滿/crowded or 排隊/queue. The hits for the others are other things: 維也納分離派 (building style), 土耳其玉 (stone), Diner Menu and 餐廳 (not an American diner), 露天/`outdoors`, 露天溫泉, 露天體育場 (not a cafe terrace), 江戶小紋 (cloth pattern), 江戶浮世繪 (prints), 明治女學生制服 (uniform).

## Flow A. Using `find` directly

- Success, more than 5 matches, an idea without a word, a word found only in a text, and a word without a tag: the two `find` calls in section 5 show each of them, with exit 0 when every idea has a match and 1 when one has none.
- No idea or an empty idea: `ekotoba find` and `ekotoba find ' | '` print the usage text with a `find` example, exit 2. Tester B also tried `find '留聲機' ''`: the same.
- Damaged data, tried by the main agent, not by an independent tester: in a copy, `data/catalogue.json` was overwritten with `damaged`; `ekotoba find '椅子'` printed `資料集檔案遺失或損壞：catalogue.json` and `請重新安裝或更新 plugin`, exit 2.

## Flow B. Asking the AI

- Related words, more words, variants, one dimension and a theme without related words: sections 1 to 4, 14 and 15, and the full answers of tester A.
- Several ideas: sections 5 to 9 and the full answers of tester B.
- An environment that cannot run programs: section 12 and the full answers of tester C.
- An existing lookup: section 13.
- The testers read `SKILL.md` and answered by it. No new Claude session was started to see whether it picks this skill by itself for these questions.

## Problems and limits noted by tester A

1. nit, SKILL.md "The variants of a theme": it only says to mark a variant without a word 「詞彙庫沒有這個詞」. It does not repeat the partial-match rule of "Several ideas". I marked 露天咖啡座 and 明治時代 absent, which is true of the whole variant, but `outdoors` (synonym 露天) and `meiji_schoolgirl_uniform` are held and I did not mention them. Would close it: tell the reader to apply step 3 of "Several ideas" to variants too.
2. nit, SKILL.md, same section: for a period, `find` mostly returns picture styles (`1950s_(style)`, `1980s_(style)`), which change how the whole picture is drawn, not the cafe. Nothing in the section warns of this; I added the note in Q4 myself, and left it out of Q3. Would close it: one sentence on picture styles.
3. nit, SKILL.md "Words for a theme ...": `find` prints four marks (已確認, 未確認, 已查證, 未查證). The section says to state the mark but not to explain how 已確認 differs from 已查證, so a user sees both unexplained.

### Limits of this trial

The tester wrote the answers by following SKILL.md, and had read the Acceptance lines first, so this is not a blind reader. One run per question. The no-match theme was tried once.

## Full answers of tester A

### Q1 「咖啡店有哪些相關的詞」

我在詞彙庫裡查了咖啡店看得到的人、服裝、物品、動作和光線。以下 28 個是我挑出最貼切的詞；詞彙庫沒有記錄哪些詞屬於咖啡店，相關與否是我的判斷。除另外標出的以外，這些詞都是「未確認」，內容可能有誤。

- **場景**：咖啡店 `cafe`
- **人物與主體**：女服務員 `waitress`、男服務員 `waiter`
- **服裝與配件**：圍裙 `apron`（已確認）、腰圍裙 `waist_apron`
- **物品**：咖啡 `coffee`、咖啡馬克杯 `coffee_mug`、茶碟 `saucer`、菜單 `menu`、菜單板 `menu_board`、托盤 `tray`、一塊蛋糕 `cake_slice`、芭菲 `parfait`、羊角麵包 `croissant`、吸管 `drinking_straw`、桌子 `table`、椅子 `chair`、櫃檯 `counter`、吧檯凳 `bar_stool`、吊燈 `hanging_light`
- **姿勢與動作**：持托盤 `holding_tray`、手持杯子 `holding_cup`、飲用 `drinking`、倒液體 `pouring`
- **光線與色彩**：蒸汽 `steam`、陽光 `sunlight`
- **動植物**：盆栽植物 `potted_plant`
- **畫風與質感**：咖啡拉花 `latte_art_(medium)`（未查證）

想看更多詞或來源可以告訴我。
這個主題還可以在這些方向變化：地區、年代、室內風格、時段、天氣與季節、咖啡店類型、熱鬧程度。

### Q2 「還有嗎」

還有，下面 29 個都是前面沒列過的。相關與否仍是我的判斷；沒有另外標出的都是「未確認」。

- **場景**：室內 `indoors`（已確認）、窗戶 `window`、店面 `storefront`、遮篷 無動漫標籤（未查證）
- **服裝與配件**：領結 `bowtie`（已確認）、馬甲 `vest`（已確認）、白色圍裙 `white_apron`
- **物品**：一次性咖啡杯 `disposable_coffee_cup`、茶壺 `teapot`、茶具 `tea_set`、蛋糕 `cake`、三明治 `sandwich`、鬆餅 `pancake`、布丁 `pudding`、聖代 `sundae`、方糖 `sugar_cube`、冰塊 `ice_cube`、勺子 `spoon`、叉子 `fork`、餐巾 `napkin`、花瓶 `vase`、沙發 `couch`、書架 `bookshelf`、筆記本電腦 `laptop`、14號椅 無動漫標籤（已查證）
- **姿勢與動作**：閱讀 `reading`、說話 `talking`、手撐頭 `head_on_hand`、嘴裡含著吸管 `drinking_straw_in_mouth`

我也找過咖啡師、咖啡機、收銀機和麵包店，都找不到對應的詞。還想再看的話，我可以再往別的方向查。

### Q3 「咖啡店有哪些變種」

咖啡店可以往下面七個方向變化。這些方向是我的判斷，不是詞彙庫的分類。沒有另外標出的詞都是「未確認」。

- **地區**：和室 無動漫標籤（已查證）、茶室 無動漫標籤（已查證）、東亞建築 `east_asian_architecture`、日治時期建築 無動漫標籤（已查證）
  - 詞彙庫沒有這個詞：巴黎咖啡館、維也納咖啡館、土耳其咖啡館、美式餐館
- **年代**：維多利亞式 無動漫標籤（已查證）、1920s `1920s_(style)`（已確認）、大正浪漫 無動漫標籤（已確認）、昭和復古 無動漫標籤（已查證）、世紀中期現代主義 無動漫標籤（已查證）、80 年代日本賽璐珞動畫 `1980s_(style)`（已查證）
  - 詞彙庫沒有這個詞：純喫茶、1940年代風格
- **室內風格**：工業風格 無動漫標籤（已查證）、北歐風 無動漫標籤（已查證）、日式北歐風 無動漫標籤（已查證）、波希米亞風格 無動漫標籤（已查證）、法式鄉村風 無動漫標籤（未查證）
- **時段**：早晨 `morning`、白天 `day`（已確認）、日落 `sunset`、傍晚 `evening`、夜晚 `night`
  - 詞彙庫沒有這個詞：深夜
- **天氣與季節**：雨 `rain`、下雪 `snowing`、藍天 `blue_sky`（已確認）、春季 `spring_(season)`、夏天 `summer`、秋天 `autumn`、冬天 `winter`
- **咖啡店類型**：食品攤 `food_stand`
  - 詞彙庫沒有這個詞：女僕咖啡館、貓咖啡館、露天咖啡座、書店咖啡館
- **熱鬧程度**：無人類 `no_humans`（已確認）、背景人群 `people`、人群 `crowd`
  - 詞彙庫沒有這個詞：客滿、排隊

想看某一個方向的更多詞，或想要來源，可以告訴我。

### Q4 「列出不同年代的」

以下只列咖啡店的年代變化；選哪些年代是我的判斷。多數是「已查證」，其他的另外標出。

- **店面與室內的樣子**：維多利亞式 無動漫標籤、昭和復古 無動漫標籤、世紀中期現代主義 無動漫標籤
- **整張畫面的年代感（會影響整張圖的畫法，不只店內）**：新藝術運動 `art_nouveau`、裝飾風藝術 `art_deco`、大正浪漫 無動漫標籤（已確認）、1920s `1920s_(style)`（已確認）、1930年代風格 `1930s_(style)`（已確認）、1950年代 `1950s_(style)`（已確認）、1960年代風格 `1960s_(style)`（已確認）、20世紀70年代 `1970s_(style)`（已確認）、80 年代日本賽璐珞動畫 `1980s_(style)`、90年代畫風 `1990s_(style)`（已確認）、2000 年代日本數位上色動畫 `2000s_(style)`
- 詞彙庫沒有這個詞：江戶時代、明治時代、1940年代風格、純喫茶

需要來源可以告訴我。

### Q5 「夜市有哪些相關的詞」

詞彙庫沒有「夜市」這個詞，但有不少夜市裡看得到的東西。以下 24 個是我挑的，相關與否是我的判斷。除另外標出的以外都是「未確認」。

- **場景**：食品攤 `food_stand`、小巷 `alley`、夜晚 `night`、夏日祭 `summer_festival`
- **人物與主體**：人群 `crowd`
- **服裝與配件**：面具 `mask`、背心 `tank_top`、人字拖 `flip-flops`
- **物品**：紙燈籠 `paper_lantern`、霓虹燈 `neon_lights`、燈串 無動漫標籤（未查證）、章魚燒 `takoyaki`、籤子 `skewer`、香腸 `sausage`、蘋果糖 `candy_apple`、棉花糖 `cotton_candy`、珍珠奶茶 `bubble_tea`、刨冰 `shaved_ice`、塑料袋 `plastic_bag`、摺疊椅 `folding_chair`、小型摩托車 `scooter`
- **姿勢與動作**：進食 `eating`
- **動植物**：袋裝魚 `bagged_fish`
- **光線與色彩**：蒸汽 `steam`

臭豆腐、蚵仔煎和小販都找不到對應的詞。想看更多詞或來源可以告訴我。
這個主題還可以在這些方向變化：地區、年代、季節與天氣、攤位種類、熱鬧程度、燈光。

### Q6 「粒子加速器有哪些相關的詞」

資料集中找不到與粒子加速器直接相關的詞，所以我不提供標籤。
我查過：粒子加速器、強子對撞機、迴旋加速器、超導磁鐵、束流管、粒子探測器、真空管路、粒子軌跡、物理學家（中、日、英文說法都查過）。相關與否是我的判斷。
如果你想要的是一般實驗室的畫面，可以描述看得到的東西，我再查一次。

## Full answers of tester B

### 完整回答一：「幫我替這些畫面找詞：留聲機、空椅子、起霧的玻璃」

我在詞彙庫中查了這三個畫面。以下的詞除了另外標明的，都是未確認。

- **留聲機**：留聲機，標籤 `phonograph`
- **空椅子**：椅子，標籤 `chair`。「空的」沒有對應的詞。
- **起霧的玻璃**：玻璃，無動漫標籤（已查證）。「起霧」沒有對應的詞；我換了「霧氣、水氣、くもり、steam、fogged」等說法再查，只找到蒸汽、水滴、磨砂玻璃這些意思不同的詞。

需要的話，我可以附上各詞的來源。

### 完整回答二：「幫我替這些畫面找詞：彩繪玻璃、打字機、破掉的鏡子、滴水的水龍頭、圈椅、量子電腦」

我在詞彙庫中查了這六個畫面。以下的詞除了另外標明的，都是未確認。

- **彩繪玻璃**：花窗玻璃，標籤 `stained_glass`
- **打字機**：找不到對應的詞。詞彙庫只有用打字機製作的藝術，沒有打字機這個物品。
- **破掉的鏡子**：鏡子，標籤 `mirror`。「破掉的」沒有專指鏡子的詞；意思相近但不同的是碎玻璃，標籤 `broken_glass`。
- **滴水的水龍頭**：水龍頭，標籤 `faucet`；「滴水」可用滴落，標籤 `dripping`。
- **圈椅**：圈椅，無動漫標籤（已查證）
- **量子電腦**：找不到對應的詞

需要的話，我可以附上各詞的來源。

## Full answers of tester C

### 問：「咖啡店有哪些相關的詞」

以下 29 個詞是我判斷與咖啡店相關的，詞彙庫本身沒有記錄哪些詞屬於咖啡店。除了標明的以外，都是「未確認」。

- **場景**：咖啡店 `cafe`、店面 `storefront`、窗戶 `window`
- **人物與主體**：女服務員 `waitress`、男服務員 `waiter`
- **服裝與配件**：圍裙 `apron`（已確認）、腰圍裙 `waist_apron`、員工制服 `employee_uniform`
- **物品**：咖啡 `coffee`、咖啡馬克杯 `coffee_mug`、一次性咖啡杯 `disposable_coffee_cup`、茶碟 `saucer`、方糖 `sugar_cube`、托盤 `tray`、菜單 `menu`、菜單板 `menu_board`、櫃檯 `counter`、吧檯凳 `bar_stool`、吊燈 `hanging_light`、一塊蛋糕 `cake_slice`、羊角麵包 `croissant`、三明治 `sandwich`、芭菲 `parfait`
- **姿勢與動作**：持托盤 `holding_tray`、倒液體 `pouring`、飲用 `drinking`、閱讀 `reading`
- **光線與色彩**：陽光 `sunlight`、蒸汽 `steam`

想看更多詞或各詞的來源，可以再告訴我。這是我直接讀檔找到的，結果可能不完整，也沒有檢查檔案是否損壞。

這個主題可以變化的方向：地區、年代、室內風格、時段、天氣與季節、店的種類、人多人少。

### 問：「咖啡店有哪些變種」

以下的變化方向是我的判斷。除了標明的以外，都是「未確認」。

- **地區**：東亞建築 `east_asian_architecture`、北歐風（無動漫標籤，已查證）。巴黎咖啡館、維也納咖啡館、土耳其咖啡館：詞彙庫沒有這個詞
- **年代**：昭和復古（無動漫標籤，已查證）、維多利亞式（無動漫標籤，已查證）、世紀中期現代主義（無動漫標籤，已查證）
- **室內風格**：工業風格、日式北歐風、侘寂、法式鄉村風（都無動漫標籤；前三個已查證，法式鄉村風未查證）
- **時段**：早晨 `morning`、白天 `day`（已確認）、傍晚 `evening`、夜晚 `night`。打烊後：詞彙庫沒有這個詞
- **天氣與季節**：雨 `rain`、下雪 `snowing`、多雲天空 `cloudy_sky`、春季 `spring_(season)`、夏天 `summer`、秋天 `autumn`、冬天 `winter`
- **店的種類**：女僕咖啡店、貓咖啡店、書店咖啡、露天咖啡座：詞彙庫沒有這個詞。相近而不同的詞有和風女僕 `wa_maid`、圖書館 `library`、戶外 `outdoors`
- **人多人少**：人群 `crowd`、背景人群 `people`、無人類 `no_humans`（已確認）。排隊：詞彙庫沒有這個詞

各詞的來源可以再問我。這是我直接讀檔找到的，結果可能不完整，也沒有檢查檔案是否損壞。

### 問：「幫我替這些畫面找詞：留聲機、空椅子、起霧的玻璃」

- **留聲機**：留聲機 `phonograph`（物品，未確認）
- **空椅子**：椅子 `chair`（物品，未確認）。「空的」沒有對應的詞
- **起霧的玻璃**：玻璃（設計，無動漫標籤，已查證）。「起霧」沒有對應的詞；霧 `fog` 是天氣，磨砂玻璃（無動漫標籤）是加工過的玻璃，意思都不同

各詞的來源可以再問我。這是我直接讀檔找到的，結果可能不完整，也沒有檢查檔案是否損壞。
