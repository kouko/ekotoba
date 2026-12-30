# Expand make-up vocabulary — acceptance test evidence

Tried on 2026-12-30, in a clean copy of the project at 3ba1e2b.

Setup: `git worktree add --detach <scratch>/accept-3ba1e2b HEAD`; `claude plugin validate <copy>/plugin` answered "Validation passed with warnings"; the lookup `plugin/skills/visual-lexicon/bin/ekotoba` ran from the copy. The plugin was not installed into the user's Claude Code; chat runs used `--plugin-dir`.

Tests run (selected, not the full suite):
`uv run pytest tests/test_real_dataset.py -q -n auto -k "book or outcome or added or name or make or minors or old or snapshot or held"` -> `90 passed, 1 skipped`.

## 1. Book words checked one by one
- Test: `test_every_word_of_the_books_and_lists_has_an_outcome[makeup]` passed. It covers that listed rows have outcomes and added words are held, not whether the list and its reasons are right.
- By hand: page images (image = printed page + 2) for the contents page, pp. 14, 16, 25, 27, 36, 50, 70, 79, 96, 120, compared with `research/book-review.jsonl` (211 rows: 44 added, 18 held, 149 left out).
- 64 left-out rows carry "heading, colour scheme, combination, or name only the book uses (web name not confirmed)".
- モードメイク (contents p. 110) has that reason. A web search on 2026-12-30 listed maquia.hpplus.jp and oggi.jp pages using the name for a kind of make-up (search results and their summary; pages not opened). `ekotoba search モードメイク` -> 找不到相符的詞. レトロメイク (p. 120), 透明感メイク, ボーイッシュメイク, ピュアメイク are also not held; for レトロメイク the search found only weak support.
- Hand-off reasons with no pick-up: うさぎ目メイク p. 70 "屬其他組（眉、腮紅、妝容）" (named on the page image), ハイライト型 p. 65 and 下まぶたハイライト p. 142 "眼影技法，屬眼妝組". `search うさぎ目メイク`, `search 下まぶたハイライト` -> nothing; no row for them in `list-review.jsonl`.

## 2. Common words the book lacks
- `search` hits: 韓系妝 -> ek-015196; 日系妝; 煙燻妝 / smokey eye; 修容 / contouring; 打亮; ノーズシャドウ; 地雷系メイク; 純欲妝; タイメイク; douyin; fox eye.
- Misses (找不到相符的詞, exit 1): 韓国メイク, オルチャンメイク, Korean makeup, K-beauty, 韓国風メイク, 裸妝, ヌードメイク, no-makeup makeup, 素顏妝, 歐美妝, 抖音妝, drag makeup.
- `show ek-015196`: Japanese and English names （無資料）. A web search showed biteki.com pages using オルチャンメイク / 韓国メイク.
- `grep` of `list-review.jsonl` and `word-list.jsonl` for 韓国メイク, オルチャン, 裸妝, ヌードメイク, no-makeup: no row.

## 3. Traits and mark
- Tests: `test_every_make_up_word_is_verified_or_explained`, `test_make_up_text_that_a_check_did_not_support_stays_unverified`, the minors scans: passed.
- Script over `show --json` for all 318 ids in `text-outcomes.jsonl`: 0 without trait text. 91 verified, 227 not.
- `show ek-015204`, `ek-015186`, `ek-015208`, `ek-015277`, `ek-015278`, `ek-015291` print traits with 已查證 or 未查證 and sources; impression is written in them. The reason for 未查證 is in the research notes, not in the lookup output.

## 4. A look tells its parts
- Test: `test_look_tells_the_parts_that_a_page_supports_and_no_other` (goth) passed.
- WebFetch of https://www.beauty321.com/post/53645: dewy base, gradient eye shadow, soft brows, wide mid-face blush, no lip look -> matches ek-015196, which names no lip.
- WebFetch of https://www.fun-japan.jp/jp/articles/14491: イガリ (glowing base, high flushed blush, pink or reddish-brown brows) and 地雷系 (pale base, red or pink shadow, drooping liner, dark red lip; no brows, no cheek) -> ek-015186 and ek-015177 agree on these.
- Book p. 96 against ek-015204: brown natural eyes, arch brow, straight lip, faint cheek -> agrees.
- Other source pages of ek-015177 and ek-015186 were not opened; this is a sample of the 110 looks.

## 5. Book shown as title and page, no passage or picture
- Test: `test_text_from_the_make_up_book_shows_its_page_and_no_passage` passed (includes: no quote stored for any URL of this book).
- `show ek-015329` -> "メイクで女の子キャラを描き分けるテクニック 第 79 頁 ISBN 9784768313145"; same form for p. 36, 50, 96.
- `git diff --numstat 8a7bec4..HEAD`: no binary file.
- Texts compared with pages 36, 50, 79, 96: reworded.

## 6. Old words stay, none doubled
- Tests: `test_held_word_is_not_added_twice[makeup]`, snapshot and name tests: passed.
- Script reading both commits with `git show`: base 15169, head 15463; 0 ids removed; 294 added; 0 old entries lost a name, synonym or tag; only `synonyms` changed, on ek-000746 (つり目), ek-004131 (涙袋), ek-012761 (protruding eyes).
- Shared strings between old and new: baking, ハイライト (other senses), 黑臉, 高挑眉, 眯縫眼, 八字眉 (ek-011711 expression tag and new ek-015277; the research notes record keeping them apart).

## Flow A. Asking in chat
`claude -p "<question>" --setting-sources project,local --plugin-dir <copy>/plugin --model sonnet`, lookup command allowed.
- Plain questions, first batch: 韓系妝長什麼樣子, 適合知性、內向角色的妝有哪些, 狐狸腮紅是什麼 were answered with no mark, no source, and content the dataset does not hold (for example a full definition of 狐狸腮紅, which `search` does not find). 有哪些眉型 used the dataset. The tool calls of that batch were not logged; "no lookup" is read from the answers.
- Plain 韓系妝長什麼樣子 run again with `--output-format stream-json`: the skill `ekotoba:visual-lexicon` was called and the lookup ran. So triggering varies.
- Prefixed with 用視覺詞庫查: all three used the dataset. 韓系妝 gave the entry's parts, 未查證 and the URL; 知性/內向 listed words with traits, marks and sources and said the pairing was its own judgement; 狐狸腮紅 said it is not held and listed near words as different.
- The `description` of the skill's SKILL.md names no make-up, eyebrow or face word (grep count 0).

## Flow B. Direct commands
- `search 一字眉`, `pool --subcategory face/makeup-look` (110), `face/eyebrows` (47), `face/face-shape` (25), `face/nose` (20), `show ek-015204` -> exit 0.
- `search 不存在的妝xyz` -> 找不到相符的詞 and the advice line, exit 1.
- On a separate copy of the plugin with one broken line appended to `visual-basics-face.jsonl`: `資料集檔案遺失或損壞：visual-basics-face.jsonl / 請重新安裝或更新 plugin`, exit 2.
- `time search 煙燻妝`: 1.18 s.

## Re-run on 2026-12-30, at ef16995

Fix range `0d75808..ef16995`: data, research notes, README counts, the skill description and the test snapshot; no program changed. Setup: `git worktree add --detach <scratch>/accept-ef16995 ef16995`; `claude plugin validate plugin` -> "Validation passed with warnings"; lookup run from the copy.

Tests (selected, not the full suite):
`uv run pytest tests/test_real_dataset.py -q -n auto -k "book or outcome or added or name or make or minors or old or snapshot or held or look"` -> `91 passed, 1 skipped`.

- 1: re-tested — `book-review.jsonl`: 211 rows, 48 added, 20 held, 143 left out; the listed-outcome and held tests passed. The shared 64-row reason is gone (largest group now 18, "only the book uses the name or a one-off combination"). モードメイク -> added (ek-015468), `search` finds it. ハイライト型, 下まぶたハイライト, うさぎ目メイク now each have their own left-out reason (うさぎメイク added as ek-015469). Web spot checks: `サブカルメイク 特徴 やり方` and `森ガールメイク やり方` returned no page describing either look (森ガール風 appears only in passing), consistent with the reasons. アーモンドアイ is held (ek-015238); the left-out アーモンド型 row is a p. 62 label. The other reasons were not re-searched.
- 2: re-tested — `search` hits: 韓系妝, 韓国メイク, Korean makeup (ek-015196); オルチャンメイク, ulzzang makeup (ek-015472); 裸妝 (ek-015473); ヌーディーメイク; no-makeup makeup; すっぴん風メイク; 歐美妝; drag makeup; 新娘妝; 舞台メイク; 特殊メイク; 煙燻妝. Misses (找不到相符的詞): ヌードメイク, 素顏妝, 抖音妝, K-beauty, レトロメイク, 曬傷妝, 復古妝, 港風妝, 蜜桃妝, 約會妝, 上班妝, 派對妝, 甜妹妝, 御姐妝. `list-review.jsonl` records 港風妝, 復古妝, 蜜桃妝, 御姐妝, 甜妹妝, 約會妝, 上班妝, 派對妝 as "not researched in this pass". `search Douyin` -> ek-015195 (no Chinese name); ek-015471 peach makeup has no Chinese name.
- 3: re-tested — script over `show --json` for all 336 ids in `text-outcomes.jsonl`: 0 without trait text; 98 verified, 238 not. `show` of ek-015196, 015466, 015472, 015479 printed traits with the mark. Trait, explanation and minors tests passed.
- 4: re-tested — ek-015472 against its two pages (WebFetch): aumo.jp/articles/1150394 gives dewy skin, level brows, moist eyes with stressed aegyo sal, plump glossy nude lips; lorealparisusa.com ulzzang page gives dewy base, soft lash line, liquid blush on the apples blended upward, gradient lips. The entry states base, brows, eyes and lips and says nothing of cheeks. The stored quote supports "large, rounder-looking eyes". ek-015479 bridal states base and finish only. The goth parts test passed. A sample, not every look.
- 5: carried over — the fix diff adds no `urn:isbn` line to `records-terms.jsonl` (count 0) and no binary file.
- 6: re-tested — script reading `git show` of 8a7bec4, 0d75808 and ef16995 (all data JSONL rows with `names`): 0 ids lost, 0 names, synonyms or tags lost against either; 310 entries added since 8a7bec4 (16 since 0d75808). Snapshot and held-word tests passed.
- Flow A: re-tested — `claude -p "<question>" --setting-sources project,local --plugin-dir <copy>/plugin --model sonnet --output-format stream-json --verbose`, lookup allowed, none told to use the dataset. 韓系妝長什麼樣子 (3 times), 適合知性、內向角色的妝有哪些, 狐狸腮紅是什麼, 有哪些眉型, 裸妝長什麼樣子: all 7 called `ekotoba:visual-lexicon` and ran the lookup. Answers carried 未查證 / 已查證; 6 listed source pages or provenance, the eyebrow list offered them on request. 狐狸腮紅 was reported as not held and near words named as different. The eyebrow answer's "all other descriptions unverified" matches `pool --subcategory face/eyebrows` (no 已查證).
- Flow B: carried over — no program changed in the fix (diff stat); `search`, `show` and `pool` ran throughout this re-run.

## Re-run on 2026-12-30, at 3384ab1

Fix range `ef16995..3384ab1`: data, research notes, README counts, the skill description and the test snapshot; no program changed. Setup: `git worktree add --detach <scratch>/accept-3384ab1 3384ab1`; `claude plugin validate plugin` -> "Validation passed with warnings"; lookup run from the copy.

Tests (selected, not the full suite):
`uv run pytest tests/test_real_dataset.py -q -n auto -k "book or outcome or added or name or make or minors or old or snapshot or held or look"` -> `91 passed, 1 skipped`.

- 1: carried over — the fix diff does not touch `book-review.jsonl`.
- 2: re-tested — `ekotoba search <name>`. Hits: 韓系妝, 韓国メイク, Korean makeup, オルチャンメイク, 日系妝, 歐美妝, 裸妝, ヌードメイク, 素顏妝 (reaches 偽素顏妝), 抖音妝, 曬傷妝 (synonym of blush word ek-015316), 復古妝, 港風妝, 蜜桃妝, 約會妝, デートメイク, 上班妝, オフィスメイク, 派對妝, 甜妹妝, 御姐妝, 血色メイク, 清透妝, 白開水妝, 純欲妝, 泰妝, 煙燻妝, 貓眼妝, 地雷系, 量産型メイク, ギャルメイク, 辣妹妝, 哥德妝, punk, Y2K, clean girl, latte makeup, glass skin, grunge makeup, soft glam, 花鈿, 病嬌. Misses (找不到相符的詞): K-beauty, 韓妝, レトロメイク, 通勤妝, 辦公室妝, 霧面妝, 水光妝, 偽素顔メイク, 初戀妝, 混血妝, 古風妝, 古裝妝, 唐妝, 漢服妝, 戲曲妝, 藝伎妝 (geisha makeup is held), 萬聖節妝, 學生妝, 面試妝, 畢業妝, 龐克妝, Y2K妝, 病嬌妝, cold girl makeup, old money makeup, 自然妝, ピーチメイク, うるツヤメイク, 大人メイク, 下至眼線. `中國妝` returns only ek-015065 拱形眉. No 古風/水光妝/自然妝 row in `list-review.jsonl`.
- 3: re-tested — `show` of the 8 new entries (ek-015482 to 015489) and of ek-015316, 015204, 015475, 015471, 015195: each prints traits in three languages with 已查證 or 未查證. Trait, explanation and minors tests passed.
- 4: re-tested — WebFetch of https://ibeautyreport.com/posts/202008231200-001-13566 (name source of ek-015482 港風妝) and `curl` of the same page: it has the step 「港風妝教學STEP1｜略帶攻擊性的眼妝+眉毛」, 「畫出彎彎的眉峰外框」, 「眉尾稍微灣一點，讓眉毛呈現彎彎細眉」, and 「野生眉」. `show ek-015482` traits name base, eyes, contour and lips and no brows. WebFetch of https://www.ellechina.com/beauty/mingxingbangyang/a46894555/makeup-saihong/ (ek-015488 甜妹妝): blush as the focus, outward-blurred lip (in the entry), softened brow and eye lines (not in the entry). Other new looks' pages not opened.
- 5: carried over — the fix adds no `urn:isbn` line to `records-terms.jsonl` (count 0) and no binary file. `show ek-015204` prints the book, p. 96, ISBN, and 不收錄書籍原文.
- 6: re-tested — script over `git show` of 8a7bec4, ef16995 and 3384ab1 (data rows with `id` and `names`): 15167 -> 15485, 0 ids lost, 318 added (8 since ef16995), 0 names, synonyms or tags lost against either. Snapshot and held-word tests passed.
- Flow A: re-tested — `claude -p "<question>" --setting-sources project,local --plugin-dir <copy>/plugin --model sonnet --output-format stream-json --verbose`, lookup allowed. Skill called and lookup run: 韓系妝長什麼樣子 (twice), 港風妝長什麼樣子 (answer noted the entry mentions no brows), 御姐妝和甜妹妝差在哪, 適合知性、內向角色的妝有哪些, 霧面妝是什麼樣子 (said no whole-look entry), 有哪些眉型, 約會妝長什麼樣子 (已查證 and two sources), 血色メイクってどんなメイク？ (未查証 and source), 長焦拍出來是什麼樣子, 有哪些室內設計風格. No skill call and no source: 約會妝怎麼畫, 3 of 3 runs.
- Flow B: carried over — no program changed in the fix; `search` and `show` ran throughout.

## Re-run on 2026-12-30, at 713052a

Fix range `ab69f98..713052a`: data, research notes, README count and test snapshot; no program or skill file changed. Setup: `git worktree add --detach <scratch>/accept-713052a 713052a`; `claude plugin validate plugin` -> "Validation passed with warnings"; lookup run from the copy.

Tests (selected, not the full suite):
`uv run pytest tests/test_real_dataset.py -q -n auto -k "book or outcome or added or name or make or minors or old or snapshot or held or look"` -> `91 passed, 1 skipped`.

- 1: carried over — the fix diff does not touch `book-review.jsonl`.
- 2: re-tested — `search`: 偽素顏妝 and 素顏妝 -> ek-015490; すっぴん風メイク and すっぴんメイク -> ek-015475; 港風妝 -> ek-015482; 裸妝 -> ek-015473, ek-015470. The misses listed at 3384ab1 were not re-run; the fix adds no word under those names.
- 3: re-tested — `show ek-015482`, `ek-015475`, `ek-015490`: traits in three languages, each marked 未查證.
- 4: re-tested — `show ek-015482` now states brows (tidied, brushed, curved arch, filled, tail slightly bent) with eyes, contour and lips; `list-review.jsonl` records that thickness is left out because the page says both 野生眉/濃眉 and 彎彎細眉. WebFetch of https://www.beauty321.com/post/49941: uses 偽素顏; base, brows along their own shape, earth-tone lids, under-eye line, lashes; no blush or lips. `show ek-015490` agrees.
- 5: carried over — `git diff ab69f98..713052a --stat` shows no binary file, and the changed words cite web pages only.
- 6: re-tested — script over `git show` of 8a7bec4, ab69f98 and 713052a: 15167 -> 15486, 0 ids lost, 319 added (1 since ab69f98). Against 8a7bec4 no name or synonym lost. Against ab69f98 one string moved: zh 偽素顏妝 from ek-015475 (added by this change) to ek-015490. Snapshot and held-word tests passed.
- Flow A: carried over — the skill description did not change.
- Flow B: carried over — no program changed.
- Nits left as they are: ek-015488 甜妹妝 brow and eye line (the builder records that the source sentence is about one actress, 赵露思; the page was not re-read in this run); how-to questions not triggering the lookup.

## Re-run on 2026-12-30, at 5444c41

Range `b5a022d..5444c41`: `tests/test_real_dataset.py`, eight name citations in the data and research inputs, manifest. Setup: `git worktree add --detach <scratch>/accept-5444c41 5444c41`; `claude plugin validate plugin` -> "Validation passed with warnings"; lookup run from the copy.

Tests (selected, not the full suite):
`uv run pytest tests/test_real_dataset.py -q -n auto -k "book or outcome or added or name or make or minors or old or snapshot or held or look"` -> `90 passed, 1 skipped`.

- 1: carried over — the diff does not touch `book-review.jsonl`.
- 2: re-tested — `search` for each re-cited name finds its entry and `show` prints the new URL: yamanba, manba (news.qoo-app.com), double eyelid (webmd.com), 假睫毛 (beauty321.com/post/40464), matte lips (elle.in), huadian (theworldofchinese.com), タナカ (serai.jp), Auguste clown (famousclowns.org). The new pages were not opened in this run. The other misses listed at 3384ab1 were not re-run; no name was added.
- 3: re-tested — the same eight entries print traits marked 已查證 or 未查證; script comparing b5a022d and 5444c41 rows: no field outside `names`/`synonyms` changed. Selected tests passed.
- 4: carried over — no text changed. The fix removes `test_look_tells_the_parts_that_a_page_supports_and_no_other`; no test now checks which parts a look states.
- 5: re-tested — `test_no_passage_of_the_make_up_book_is_stored` replaces the earlier office-look test and passed. By hand: `show ek-015204` prints the book, p. 96, ISBN 9784768313145 and 不收錄書籍原文.
- 6: re-tested — script over `git show` of 8a7bec4, b5a022d and 5444c41: 15167 -> 15486, 0 ids lost, 319 added (0 since b5a022d), 0 names or synonyms lost against either.
- Flow A, Flow B: carried over — no skill file, text or program changed.
- Older defect: `show ek-004131` prints 日文名稱 エギョサル (tagdb-updater) and 日文同義詞 涙袋.
- Unchecked name citations (as reported by the station, not re-checked here): six maquia pages block automated reading; five book citations.

## Re-run on 2026-12-30, at a7b4722

Range `5444c41..a7b4722`: the report and evidence commit, and the intent's `status:` line. Setup: `git worktree add --detach <scratch>/accept-a7b4722 a7b4722`; `claude plugin validate plugin` -> "Validation passed with warnings"; lookup run from the copy.

Tests (selected, not the full suite):
`uv run pytest tests/test_real_dataset.py -q -n auto -k "book or outcome or added or name or make or minors or old or snapshot or held or look"` -> `90 passed, 1 skipped`.

- 1: carried over — the range changes no data or review list.
- 2: re-tested — `search` for the eight re-cited names finds each entry; 韓系妝, 韓国メイク, Korean makeup -> ek-015196; 偽素顏妝 -> ek-015490; 港風妝 -> ek-015482; 古風妝 -> 找不到相符的詞. The other names listed in earlier sections were not searched again.
- 3: re-tested — `show` of the eight re-cited entries prints the source URL and 已查證 or 未查證.
- 4: carried over — no text changed.
- 5: re-tested — the quote test passed with the selected tests; `show ek-015204` prints the book, p. 96, ISBN and 不收錄書籍原文.
- 6: re-tested — script over `git show` of 8a7bec4, b5a022d and a7b4722: 15167 -> 15486, 0 ids lost, 319 added, 0 names or synonyms lost. Snapshot and held-word tests passed.
- Flow A, Flow B: carried over — no skill file, text or program changed. No chat run in this section.
- Older defect still present: ek-004131 prints 日文名稱 エギョサル, 日文同義詞 涙袋.

