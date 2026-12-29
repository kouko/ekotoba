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
