# Styles, composition and lighting in the shared vocabulary — acceptance test evidence

Tried on 2026-12-24, in a clean copy of the project at cf688f2 (`cf688f2b073ca07cae15670358762851568a63c9`).

## Setup

- Two fresh clones outside the repository: `clean` at cf688f2 and `base` at c122cdf. macOS, Python 3.12.11.
- Install as in the README, with an isolated `CLAUDE_CONFIG_DIR`: `claude plugin marketplace add ./`, then
  `claude plugin install ekotoba@ekotoba`. Both succeeded; `claude plugin validate ./plugin`: "Validation passed with
  warnings". The installed `bin/ekotoba search 即可拍` listed ek-007522, exit 0. The user's own profile was not touched.
- No web page was opened. The source snapshots in `.cache/` were copied into `clean` for the rebuild.
- Data counts come from throwaway scripts that read the shipped files in `plugin/data` directly, without project code.
- Covering tests only: `tests/test_real_dataset.py` 32 passed, 2 skipped (no snapshots), and those 2 passed once the
  snapshots were there; `test_cli_styles.py`, `test_cli_entry.py`, `test_cli_search.py`, `test_dataset.py` 185 passed;
  `test_inputs.py`, `test_plugin.py`, `test_records.py` and the probe `test_barred_pages.py` 140 passed, 24 skipped.
- The complete suite (`uv run pytest`) was reported as passed at this commit by the main agent, and a suite-run record
  for cf688f2 exists. It was not run again here.
- `uv run python -m pipeline.maintain rebuild`: exit 0, 9585 entries, 0 added, 0 changed, 0 removed; `git status` clean.
- One combined shell command was refused by the local command guard, because it could not parse a command substitution.
  The same checks were then run from a plain Python script (`walk.py`, in the scratchpad).

## 1. 可以依大類（攝影、影視、動畫、手繪與繪畫、印刷與平面、3D 與遊戲）取得該類的畫風；同一種畫風可以屬於多個大類。
- How I tried it: `ekotoba styles`, then `styles <family>` and `styles <family> --all` for all six.
- What came back (verified / unverified): 攝影 27/127, 影視 27/39, 動畫 27/47, 手繪與繪畫 38/302, 印刷與平面 32/103,
  3D 與遊戲 24/58. The lists hold the same numbers, verified ones first.
- Evidence: the data give the same counts; 127 styles have several families, 28 of them common. ek-006544 appears under
  both 攝影 and 影視, ek-005348 under both 手繪與繪畫 and 印刷與平面.

## 2. 每種畫風可以查看歷史背景與看得見的特徵。
- How I tried it: `show ek-007522`, `show ek-008854`; script over all 723 style records.
- What came back: 歷史背景 then 視覺特徵 in three languages for ek-007522; for the unverified ek-008854 only
  英文視覺特徵, the rest （無資料）.
- Evidence: 0 of 147 common styles lack a background or traits in any of zh, ja, en. 0 of 576 other styles lack traits;
  all 576 lack a background, as the spec says.

## 3. 每則特徵敘述可以分辨有沒有查證；查證過的可以查看來源，以及來源中支持敘述的原文短句；來源明文禁止轉載時，改看以原語言改寫、並標明「改寫，非原文」的短句；兩者都沒有時會標明原因。
- How I tried it: `show` on ek-007522, ek-007518, ek-008854, and on one entry per missing-quote reason.
- What came back: 已查證（AI 依來源核對）, 未查證, 來源原句：…, 來源改寫（非原文）：…, and （無原句：reason） with the reasons
  "page refuses automated reading" (17), "reuse not allowed" (56), "page holds no supporting sentence" (4) and
  "text not in the page source" (1). The reasons are shown in English.
- Evidence: 1,282 quotes, 170 paraphrases, 78 bare reasons. No reference of a verified trait, background or condition
  lacks all three. No AI-verified text has fewer than 2 pages or 2 languages. No quote or paraphrase is over 300
  characters.
- Site terms: no quote comes from a site decided "not quoted" in `reuse-terms.md`; no paraphrase from a site that bans AI.
- Known limit reproduced in the copy: one word of the first quote of ek-000856 was changed in
  `inputs/records/source-quotes.jsonl`; `rebuild` exited 0 and `show` displayed the altered quote. The file was restored
  and rebuilt; `git status` clean.
- Quote count: 1,286 at b800151, 1,282 at cf688f2, which turned 4 rows into "reuse not allowed". The word-for-word
  comparison of the 1,286 was reported to me, not repeated.

## 4. 有必要條件的畫風會標明那些條件，例如即可拍的正面閃光。
- How I tried it: `show ek-007522`, `show ek-001533`, `show ek-008887`.
- What came back: 中文必要條件：近距離的正面閃光［來源：ekotoba；人工修正］; 無［…已查證…］; 必要條件：未整理.
- Evidence: no common style has null conditions; 5 have conditions; 23 other styles were not assessed.

## 5. 用中文、日文或英文都能查到常用的構圖方式與打光方向，例如三分法、引導線、對角線構圖、框架式構圖、頂光與底光。
- How I tried it: `search` with 三分法, rule of thirds, 引導線, leading lines, 對角線構圖, 対角線構図,
  diagonal composition, 框架式構圖, 額縁構図, frame within a frame, 負空間, negative space, 頂光, トップライト,
  top lighting, 底光, underlighting, 逆光, 側光, 三點式打光, 3点照明.
- What came back: the right entry first each time, marked 已查證. `三点照明`, with a Chinese numeral, finds only related
  entries (ek-006620, ek-009570), not ek-006644; `視線誘導` finds nothing. Neither is a recorded name.
- Evidence: all 28 checked terms have three names and verified traits in three languages. 30 term records are verified.

## 6. 描述畫面安排的詞與描述作品形式的詞分屬不同分類。
- How I tried it: `show` on the example words.
- What came back: 三分法, 負空間, 左右對稱 in `composition/arrangement`; 封面, 4koma, `poster_(medium)` in
  `composition/work-form`; `poster_(object)` in 物品 / 書籍與文具.
- Evidence: 34 entries in arrangement, 140 in work-form, none left in the retired `composition/layout`.

## 7. 原有的詞彙擴充後仍然可以查到，編號不變。
- How I tried it: compared all 7,517 entries of `base` with `clean`; searched 598 old words of 60 random entries.
- What came back: 0 ids missing, 0 tags changed, all 598 words found.
- Evidence: 7 stored words are gone: 漏光 (ek-000774), 魔幻時刻 (ek-006545), 図面 and pellet print (positive)
  (ek-006488), 輪廓光 (ek-000856), each with the verdict "refuted"; and Nihonga (ek-006411) and Bleach bypass (ek-006544),
  which changed only in letter case. `test_former_entries_keep_id_and_tag` and
  `test_former_words_are_found_except_the_refuted_ones` passed.
- 9 entries whose names and synonyms were all confirmed before are no longer fully so: ek-001163, ek-002435, ek-002638,
  ek-002709, ek-006488, ek-006508, ek-006558, ek-006562, ek-006599.

## 8. 約 150 種常用畫風的特徵都已查證；其餘收錄的畫風標為未查證，沒有中文或日文名稱時留空，仍可用英文查到。
- How I tried it: script over the style records; English search for 12 random styles out of the 316 unverified ones
  without a Chinese or Japanese name.
- What came back: 147 common styles, every record value verified (one condition by the user); 0 of the other 576
  verified; 12 of 12 found.
- Evidence: missing names among the 147: 37 Chinese, 31 Japanese, 48 at least one, 20 both. 9 have no English name:
  ek-009531, 009534, 009535, 009538, 009550, 009557, 009559, 009560, 009565. 26 main names of 17 common styles are
  未確認; each has the verdict "unsettled".

## 9. 可以用名稱查到作者與其作品看得見的特徵；作者與一般詞彙可以分開查詢，約 150 種常用畫風裡提到的作者，特徵已查證，其餘標為未查證。
- How I tried it: `search 新海誠`, the same with `--domain visual-authors`, `show ek-007518`; then searched the author
  domain for people named in the texts of common styles.
- What came back: 另有 1 位作者相符；加上 --domain visual-authors 可查看; then ek-007518, 已查證, with background, traits and
  sources. All 1,209 authors have traits; 14 are verified, among them all 12 linked from common styles.
- Why partly: people named as artists in the texts of common styles, but not verified. All but McLaren gave
  "找不到相符的詞" or only another person.

  | Named in | Person | Author domain |
  |---|---|---|
  | ek-009367 70 年代日本電視動畫 | Osamu Dezaki | no entry |
  | ek-006578 劇畫 | Takao Saito | no entry |
  | ek-006551 月份牌 | Zheng Mantuo | no entry |
  | ek-009506 Wuxia Manhua | Ma Wing-shing, Ryoichi Ikegami | no entry |
  | ek-006562 藍曬法 | Anna Atkins | no entry |
  | ek-009247 畫玻璃動畫 | Aleksandr Petrov, Caroline Leaf | no entry |
  | ek-008990 Direct-on-Film Animation | Norman McLaren | ek-008372, unverified, not linked |

- `inputs/records/guide.md` asks for an `authors` row for each author that the sources connect with a style "if that
  author has an entry", which McLaren does. The names were found by a pattern over the English texts, so there may be
  more.

## 10. 鏡頭光暈、藍調時刻、黃金時刻、藍圖、藍曬法與石版印刷的同義詞都經過查證；錯誤的同義詞不再查到這些詞，正確的仍然可以查到。
- How I tried it: searched every name and synonym with a verdict for the six entries, with `--all`.
- What came back: verdicts supported / unsettled / refuted: ek-000774 7/5/1, ek-006545 6/1/1, ek-006489 7/13/0,
  ek-006488 8/7/2, ek-006562 10/4/0, ek-006599 6/4/0; in all 44/34/4. All 44 supported ones find their word. None of the 4
  refuted ones is still a name or synonym, and no kept one contains one of them.
- 漏光 now leads to LOMO, 魔幻時刻 to nothing (exit 1). 図面 still lists ek-006488, matched in `descriptions.ja`, its
  Wikipedia description; the spec allows a hit through a description.
- Evidence: every current name and synonym of the six has a verdict, and all unsettled ones are 未確認. The supported ones
  of ek-000774, ek-006545, ek-006489 and ek-006488 are 未確認 too, so the display does not tell them from unsettled ones.
- `pipeline/records.py` reads the verdicts and the build keeps unsettled ones unconfirmed. I found no code in
  `pipeline/build.py` or `pipeline/records.py` that rejects a refuted synonym; `tests/test_real_dataset.py` and
  `tests/test_inputs.py` do.

## 11. 可以分開取得技法、風格與概念的詞；風格可以查看慣用的技法，技法可以查看有哪些風格慣用它；常用畫風的慣用技法都已查證，查不到時留空。
- How I tried it: `styles --group 技法|風格|概念`, `styles 攝影 --group 技法`, `show ek-006517`, `show ek-006572`,
  `show ek-001642`, `show ek-009542`.
- What came back (verified / unverified): 技法 54/574, 風格 111/246, 概念 1/58. Pop art shows 絲網印刷 and 本戴網點, both
  已查證. ek-006572 shows 慣用此技法的風格：即可拍. ek-009542 shows 慣用技法：（無資料）.
- Evidence: 212 techniques are linked, all in the technique group; 0 unverified technique links on common styles; 39 common
  styles have none. For a word that is only a technique or concept, the line is left out by design (`cli.py`, "is not
  expected to have techniques").

## Flow A. Asking the agent in chat
- How I tried it: I took the part of the agent and followed `SKILL.md` and `styles-and-authors.md`.
- What came back: a family, techniques, one style, an unverified style and an author: the data of rows 1–4, 9 and 11.
  「光從頭頂打下來叫什麼」: `頭頂` and `從上方` did not show 頂光 among the first results, `正上方` and `真上` gave only 頂光.
  Not held: `search 量子糾纏`, 找不到相符的詞, exit 1. Files only: the pattern in the reference file gave 27 and 127 for
  攝影, as the command does.
- Not tried: a real chat. Whether the skill starts by itself and how the agent words its answers were not seen.

## Flow B. Looking up directly by command, also offline
- Unknown family and unknown group: the message and the valid names, exit 2; with `--json`, `unknown_family` and
  `families`. `search 新海誠 --json`: `total` 0, `author_total` 1, exit 0. `styles 攝影 --group technique --json`:
  `verified_total` 15, `unverified_total` 101, `without_family` 235.
- Offline: `show ek-007521` and `styles` under `sandbox-exec` with network denied, exit 0.
- Damaged, then missing, `records/styles.jsonl` in a copy of the plugin: 資料集檔案遺失或損壞：records/styles.jsonl and
  請重新安裝或更新 plugin, exit 2.

## Points for the user, checked in the data
- Size of `plugin/data`: 15,788,933 bytes at c122cdf, 22,205,370 at cf688f2. Entries: 7,517, then 9,585.
- Speed, median of 7 runs, before and now: `search 水彩` 0.34 / 0.45 s, `show jitome` 0.24 / 0.32 s, `check jitome`
  0.23 / 0.32 s, `search 光 --all` 0.34 / 0.47 s.
- `reuse-terms.md`: 144 site decisions, 29 sites that ban AI use, 344 hosts never opened. 1,182 of the 1,282 quotes come
  from those hosts, 436 of all quotes from Wikipedia.
- Sites that ban AI use and are still quoted, 13 sites with 41 quotes: larousse.fr 16, kotobank.jp 4, cnc.fr 4, cined.com 3,
  lex.dk 3, moegamer.net 2, uxmag.com 2, webiano.digital 2, japannakama.co.uk 1, popsci.com 1, animehunch.com 1,
  hardcoregaming101.net 1, williamsemeraro.com 1. The number given to me was about 25.
- Paraphrases on sites whose recorded wording names derivative works: gamedeveloper.com 6, sketchfab.com 1
  (ek-009547). Apollo: 2 paraphrases (ek-007519, ek-008241). Nintendo: 1 quote, Mega Cat: 2 quotes (both ek-008830), terms
  never opened.
- Older sources in `families` and `techniques`: moegirl in ek-003118, ek-004024, ek-006534, and also ek-006526 and
  ek-009537; chinawriter in ek-009371 (`techniques`); Adobe in ek-008830. chinawriter also supports ek-009539, and Adobe
  ek-006563, ek-008827, ek-009480 and ek-006602.
- Single page, from the research notes in `writing/`: ek-009550 lavish details (gouhuo.qq.com), ek-006460 consistent light
  (sina), ek-003118 one or two tones (medibangpaint.com). ek-009379 cites technews.tw; that it reprints ifanr is not
  recorded in the notes I searched.
- README: 本專案自己的內容尚未指定授權.

## Re-run on 2026-12-25, at ad03758

Full sha `ad03758b1807f8de60c479a74c08211c19ce7439`; fixes 1086520..ad03758. The sections above describe cf688f2. Where a
number differs, this section is the current one.

Setup: a new clone at ad03758, with the source snapshots copied in. An isolated install as in the README succeeded, and the
installed `bin/ekotoba search 即可拍` listed ek-007522. Covering tests: `test_real_dataset.py`, `test_cli_search.py`,
`test_cli_styles.py`, `test_build_decisions.py`, `test_plugin.py`: 180 passed. Rebuild: exit 0, 9593 entries, 0 added,
0 changed, 0 removed; `git status` clean. A suite-run record for ad03758 has `"result": "pass"`; I did not run the full
suite. No web page was opened. The local command guard refused one combined command, because it redirected output to a path
held in a variable. None of it ran; the checks were then run as separate plain commands without a redirect.

- 1: re-tested — `styles`, then all six families with and without `--all`: 攝影 27/127, 影視 27/39, 動畫 27/47, 手繪與繪畫
  38/302, 印刷與平面 32/103, 3D 與遊戲 24/58 (verified / unverified). 127 styles have several families; `show ek-006544`
  gives 攝影、影視.
- 2: re-tested — all 147 common styles have background and traits in three languages; the other 576 have traits and no
  background. `show ek-008854` prints （無資料） for the background.
- 3: re-tested — 1,356 quotes, 186 paraphrases, 78 reasons (56 / 17 / 4 / 1); no source of a verified text lacks all three.
  Reasons are now in Chinese: ek-002709 網頁禁止轉載, ek-001533 網頁拒絕自動讀取, ek-006637 網頁中沒有支持這段敘述的句子,
  ek-009371 網頁原始碼中沒有這段文字. Against cf688f2: 5 quotes withdrawn, all from ghibli-museum.jp (4 in ek-009531, 1 in
  ek-009247), 79 added, 16 paraphrases added, none lost. `show ek-009531` prints 來源改寫（非原文） for the withdrawn ones.
  I did not compare the 79 new quotes with their pages.
- 4: re-tested — ek-007522 近距離的正面閃光, 人工修正; ek-001533 無, 已查證; ek-008887 未整理. 5 common styles have conditions.
- 5: re-tested — 三分法, 引導線, 對角線構圖, 框架式構圖, 負空間, 頂光, 底光, 逆光, 側光 and 三點式打光, each searched by a
  Chinese, a Japanese and an English word: the right entry came first, 已查證. All 28 chosen terms have three names and
  verified traits.
- 6: re-tested — `show ek-007521`: 畫面安排; `show ek-000499` and `show 4koma`: 作品形式; `show "poster_(object)"`: 物品,
  書籍與文具.
- 7: re-tested — all 7,517 ids are present and no tag changed; no id of cf688f2 is lost, and the new ones are ek-009586 to
  ek-009593. Words gone: the 5 refuted synonyms and 2 case-only name changes. 598 old words searched, 0 not found.
- 8: re-tested — 147 common styles fully verified, 0 verified outside them, 576 marked 未查證. 12 of 316 unverified styles
  that lack a Chinese or Japanese name were searched by English name: 12 found. Missing names are unchanged (37 / 31 / 20 both).
- 9: re-tested — 1,217 authors, all with traits. 25 are verified; the other 1,192 are 未查證. All 21 authors linked from
  common styles are verified. Every recorded name and synonym of the 25, also with each of `·・．‧•` in place of its dot,
  finds the author with `--domain visual-authors`; 0 misses. Without the domain, `search 新海誠` gives 另有 1 位作者相符 and
  no author row.

  | Named in | Person | Now |
  |---|---|---|
  | ek-009367 | Osamu Dezaki | ek-009590, 已查證, linked |
  | ek-006578 | Takao Saito | ek-009592, 已查證, linked |
  | ek-006551 | Zheng Mantuo | ek-009593, 已查證, linked |
  | ek-009506 | Ma Wing-shing | ek-009589, 已查證, linked |
  | ek-009506 | Ryoichi Ikegami | ek-009591, 已查證, not linked: named only as an influence on Ma |
  | ek-006562 | Anna Atkins | ek-009587, 已查證, linked |
  | ek-009247 | Aleksandr Petrov, Caroline Leaf | ek-009586, ek-009588, 已查證, linked |
  | ek-008990 | Norman McLaren | ek-008372, 已查證, linked |

  Alphonse Mucha (ek-008343) is now verified and linked from ek-005348. Vladimir Tatlin (ek-008671) is verified and not
  linked from ek-006558: his texts are about reliefs, the entry is about 1920s advertising and does not name him.
  I went through the capitalised names in the English texts of all 147 common styles. Named, and "找不到相符的詞" in the author
  domain: Senefelder (ek-006599), Robert W. Wood (ek-006592), John Herschel (ek-006562), Nicolas-Jacques Conté (ek-001876),
  Adolphe Alexandre Martin (ek-009443), Frederick Scott Archer (ek-009490), Watanabe Shozaburo, publisher (ek-006629), Run Run
  Shaw (ek-009559), Tomoya Asano (ek-009548); Disney, UPA, Square Enix, Fleischer Studios, Buck; Year 24 Group (ek-009532),
  Provoke (ek-009536). I count none of them as an author in the sense of this line: inventors and scientists, publishers and
  producers, studios, groups. That reading was given to me, not decided by the user; the report asks.
  Names marked 未確認: 馬栄成, 出﨑統, 亞歷山大．彼得羅夫, Aleksandr Petrov, 諾曼·麥克拉倫. Caroline Leaf has no Chinese name;
  卡洛琳·利夫 is an unconfirmed synonym and finds her. `さいとうたかを` without the dot finds nothing.
- 10: re-tested — all 82 names searched with `--all`: 44 of 44 supported and 34 of 34 unsettled found, 3 of 4 refuted ones no
  longer lead to their word. 図面 still lists ek-006488 through `descriptions.ja`, which the spec allows. Supported names now
  show 已確認（AI）and unsettled ones 未確認, for example 藍調時刻 and 藍色時間 in `show ek-006545`.
- 11: re-tested — 技法 54/574, 風格 111/246, 概念 1/58. ek-006517 shows 絲網印刷 and 本戴網點, 已查證; ek-006572 shows 即可拍.
  0 unverified technique links on common styles; 39 have none.
- Flow A: re-tested — the same lookups, taking the part of the agent, with the same results: 頂光 is found by `正上方` and
  `真上`, not by `頭頂`. The new advice in `SKILL.md` on dots works: `洛特.雷妮格` finds ek-008241. The files-only pattern gave
  27 and 127. No real chat was opened.
- Flow B: re-tested — unknown family, unknown group, no match, network denied, damaged file and missing file gave the same
  messages and exit codes as before.

Points for the user, checked again:
- Size of `plugin/data`: 22,337,357 bytes. Entries: 9,593.
- Speed, median, c122cdf and ad03758: `search 水彩` 0.34 / 0.48 s, `show jitome` 0.23 / 0.30 s, `check jitome` 0.23 / 0.31 s,
  `search 光 --all` 0.34 / 0.48 s. cf688f2 in the same session: 0.45, 0.31, 0.31, 0.47 s.
- `reuse-terms.md`: 163 site decisions, 30 sites that ban AI use, 347 hosts never opened, and ten more named there. 1,223 of
  the 1,356 quotes come from the 347, 0 from the ten; 457 of all quotes come from Wikipedia.
- Sites that ban AI use and are still quoted: 14 with 45 quotes. Changes to the list above: kotobank.jp 6,
  theconversation.com 2.
- moegirl supports `families` and `techniques` of ek-003118, ek-004024, ek-006526, ek-006534 and ek-009537.
- An altered quote in a copy still passes the rebuild and is shown. The altered file was restored.

## Re-run on 2026-12-25, at ba02842

Full sha `ba02842aa35b10da8c6e2d9a08379b16e0396f44`; fixes 722e0b2..ba02842. Where a number differs from a section above, this
section is the current one. All rows were tried again: the display code and the dataset changed, so no row could be carried
over without doubt.

Setup: new clones of ba02842, ad03758 and c122cdf, with the source snapshots copied into the first. An isolated install as in
the README succeeded, and the installed `bin/ekotoba search 即可拍` listed ek-007522. Covering tests: `test_real_dataset.py`,
`test_cli_search.py`, `test_cli_styles.py`, `test_dataset.py`, `test_inputs.py`, `test_plugin.py`, `test_cli_entry.py`:
314 passed. Rebuild: exit 0, 9591 entries, 0 added, 0 changed, 0 removed; `git status` clean. The suite-run record for ba02842
has `"result": "pass"`; I did not run the full suite. No web page was opened. The local command guard refused one combined
command because of a process substitution. That comparison was dropped, as another script had already made it; the other
parts were run as separate plain commands.

Shipped data against ad03758: ek-008921 and ek-009011 are gone, no entry is new, and ek-006552, ek-006569 and ek-009539
changed. No remaining record changed, so no quote, paraphrase, trait text or link did. No record points at a retired id.

- 1: re-tested — verified / unverified: 攝影 27/127, 影視 27/39, 動畫 27/46, 手繪與繪畫 38/302, 印刷與平面 32/102, 3D 與遊戲
  24/57. 126 styles have several families; `show ek-006544` gives 攝影、影視.
- 2: re-tested — 721 style records: 147 common ones with background and traits in three languages, 574 with English traits only.
  `show ek-008854` prints （無資料） for the background.
- 3: re-tested — 1,356 quotes, 186 paraphrases, 78 reasons (56 / 17 / 4 / 1); no source of a verified text lacks all three, and
  each has at least 2 pages and 2 languages. The four reasons are shown in Chinese; `show ek-009531` prints
  來源改寫（非原文）. One page, one number: `show` of 341 entries (all common styles, all 169 term records, the 25 verified authors)
  listed no address twice, left no gap in the numbers and missed no cited page.
- 4: re-tested — ek-007522 近距離的正面閃光, 人工修正; ek-001533 無, 已查證; ek-008887 未整理.
- 5: re-tested — the same ten terms as at ad03758, each in Chinese, Japanese and English: the right entry came first, 已查證.
- 6: re-tested — ek-007521 畫面安排; ek-000499 and 4koma 作品形式; poster_(object) 物品, 書籍與文具.
- 7: re-tested — all 7,517 ids present, no tag changed; words gone: the 5 refuted synonyms and 2 case-only name changes; 598
  old words searched, 0 not found. The two retired ids were never among the 7,517. `show ek-008921` and `show ek-009011`:
  這筆詞彙已移除, exit 1, without naming the entry that replaced them. `search "Cel-Shaded 3D"` finds ek-006552, `acid etching`
  finds ek-006569, `Etching / Intaglio` finds nothing.
- 8: re-tested — 147 common styles fully verified, 0 verified outside them, 574 marked 未查證. 12 of 314 unverified styles that
  lack a Chinese or Japanese name were searched by English name: 12 found. Missing names among the 147: 37 Chinese, 31
  Japanese, 20 both, 9 English. `paper-cutting film` and 剪紙動畫 find ek-009539; `cutout animation` now lists the technique
  ek-008751 first and no longer ek-009539.
- 9: re-tested — 1,217 authors, all with traits; 25 verified, 1,192 未查證; all 21 linked from common styles are verified. Every
  recorded name of the 25, also with each of `·・．‧•` in place of its dot, finds the author; 0 misses. The persons, studios and
  groups listed in the section above are still not entered. The user has since decided to include all of them, and to rename
  the domain to `creator` with a `role` field, both in the next expansion (passed on by the main agent).
- 10: re-tested — 82 names searched with `--all`: 44 of 44 supported and 34 of 34 unsettled found, 3 of 4 refuted ones not
  found. 図面 still lists ek-006488 through `descriptions.ja`. Supported names show 已確認（AI）, unsettled ones 未確認.
- 11: re-tested — 技法 54/572, 風格 111/245, 概念 1/58. ek-006517 shows 絲網印刷 and 本戴網點, 已查證; ek-006572 shows 即可拍;
  ek-009542 （無資料）. 0 unverified technique links on common styles; 39 have none.
- Flow A: re-tested — the same lookups with the same results. The files-only pattern gave 27 and 127. No real chat was opened.
- Flow B: re-tested — unknown family, unknown group, no match, network denied, damaged file and missing file: same messages and
  exit codes as before.

Points for the user, checked again:
- Size of `plugin/data`: 22,333,889 bytes. Entries: 9,591 (8,374 and 1,217), 2,074 of them new.
- 11 entries whose names and synonyms were all confirmed at c122cdf now hold an unconfirmed one: the 9 above, and ek-006552 and
  ek-006569 through their new synonyms `cel-shaded 3D` and `acid etching`.
- Speed, median of 7, c122cdf and ba02842: `search 水彩` 0.34 / 0.47 s, `show jitome` 0.23 / 0.31 s, `check jitome`
  0.25 / 0.30 s, `search 光 --all` 0.33 / 0.49 s.
- Unopened terms, `reuse-terms.md`: 347 + 10 + 28 + 65 hosts, no host in two of the last three groups. Every host in the
  records and in `inputs/records/` is covered by the note. 1,223 of the 1,356 quotes come from the 347, of which 345 have a
  quote; 344 are left when `www.` is ignored. eiga.com, among the 28, is the one whose terms were opened. 457 of all quotes
  come from Wikipedia.
- The note heads the group of ten "Quoted, 10 hosts", but the data hold 0 quotes and 0 paraphrases from them. All ten have only
  a reason in place of a quote: 9 "page refuses automated reading", 1 "text not in the page source" (publish.fid-media.de).
- Sites that ban AI use and are still quoted: 14 with 45 quotes, no paraphrase. Unchanged: Game Developer 6 and Sketchfab 1
  paraphrases, Apollo 2 paraphrases, Nintendo 1 quote, Mega Cat 2 quotes.
- Adobe supports `families` and `techniques` of ek-008830 and ek-008827, `techniques` of ek-006526 and `families` of
  ek-009480. moegirl and chinawriter as before.
- An altered quote in the copy still passes the rebuild and is shown. The altered file was restored.

## Re-run on 2026-12-25, at dbda4b1

Full sha `dbda4b1dfe5f50e296ace91bddd204a39708f1b5`. `git diff ba02842 dbda4b1` touches three files: the acceptance report, this
file, and the `status:` line of the intent. No Acceptance line differs. `plugin/`, `pipeline/`, `inputs/`, `tests/` and
`.claude-plugin/` have the same Git tree ids at both commits, so program, data and tests are identical.

Run again, in a new clone at dbda4b1: the isolated install as in the README succeeded (installed version dbda4b1dfe5f). With
the installed command: `search 即可拍` ek-007522; `search "rule of thirds"` ek-007521; `search 出崎統 --domain visual-authors`
ek-009590; `show ek-007522` with families, traits, condition 近距離的正面閃光 and sources; `styles` with the same six counts as at
ba02842; `search 量子糾纏` 找不到相符的詞, exit 1. The files-only pattern gave 27 and 127 for 攝影. No tests were run here. The
newest suite-run record I found is the pass at ba02842; there was none for dbda4b1.

- 1 to 11, flow A and flow B: carried over — program, data and Acceptance lines are identical to ba02842, where every row was
  re-tested in full. The short check above tried parts of 1, 2, 4, 5 and 9 and of both flows, and nothing differed.
