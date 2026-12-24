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
