# Shared visual vocabulary dataset with zh/ja/en lookup — acceptance test evidence

Tried on 2026-12-23. Sections 1 to 17 and the flows describe the first run at bd4c7cd; the re-runs at 85a545d and 74a1c11 are at the end and replace them where they say so. First run: clean clones of the project at bd4c7cd (`git clone --no-local`, `git checkout bd4c7cd`), in a scratch folder.

- Clone `repo`: no `.cache/`, no `.local/`; used for every lookup unless stated otherwise.
- Clone `work`: with copies of `.cache/` and `.local/`; copied again for each storing test. No storing command ran in the real repository.
- One batch of read-only `search` and `show` calls ran in the real repository by mistake, because the first clone path was taken. They were repeated in `repo` and are not used as evidence.
- Network: none used. `uv` ran with `--offline`. `$E` is `plugin/bin/ekotoba`, `$M` is `uv run --offline python -m pipeline.maintain`.
- Setup: README install steps with an empty `CLAUDE_CONFIG_DIR` and the local clone as marketplace: "Successfully added marketplace: ekotoba", "Successfully installed plugin: ekotoba@ekotoba"; the installed command then found `jitome`. The GitHub form of the install was not tried (network). `claude plugin validate` passed with a warning.
- The complete package suite (`uv run pytest`, 313 passed at bd4c7cd) was reported by the main agent and was not run again here.

## 1. 用中文、日文或英文的詞彙名稱查詢，都能找到對應的詞彙；例如「ジト目」能找到 `jitome`。
- How I tried it: `$E search <q>` for ジト目, 冷眼, 鄙夷眼神, 轻蔑眼神 (Simplified), "half closed", 木漏れ日, 逆光, 雙馬尾, 双马尾, ツインテール, twintails, 胶片颗粒, "film grain".
- What came back: `ek-000852 死魚眼（鄙夷眼神） ジト目 jitome 使用 34273 次 未確認` for ジト目, 冷眼, 鄙夷眼神 and 轻蔑眼神; 木漏れ日 gave `dappled_sunlight`; the four twintails spellings each listed `twintails` first. Exit 0 for all.

## 2. 只描述外觀、沒有說出詞彙名稱時（例如「很不屑的眼神」），也能找到意思相符的詞彙。
- How I tried it: followed `SKILL.md`: one search per short word with `--json`, read `matched_text`, dropped wrong meanings. In `repo`, so without the local wiki text.

| description | words that worked | entries kept, with the supporting text |
|---|---|---|
| 很不屑的眼神 | 輕蔑, 鄙夷, 冷眼, 鄙視 | `jitome` (synonyms.zh 輕蔑眼神), `disgust` (synonyms.zh 鄙視) |
| 風吹得頭髮飄起來 | 飄動, 風, なびく, wind | `floating_hair` (synonyms.zh 被風吹起的頭髮), `wind` |
| 目に涙をためて今にも泣きそうな顔 | 含淚, 淚 | `tearing_up` (names.zh 含淚), `tears` |
| 像用很厚的顏料疊出筆觸 (style) | 筆觸, 厚塗, brush, impasto | `impasto` (descriptions.zh 筆觸或調色刀痕跡明顯、顏料厚重的厚塗畫法), `brush_stroke`, `painterly` |
| 用手撐著臉頰發呆 | 托腮, 頬杖 | `head_on_hand`, `hand_on_own_cheek`, `head_rest` (synonyms.zh 托腮) |
| 昔のアニメっぽい色あせた画風 (style) | 復古, 懷舊, 昭和, retro | `retro_artstyle` (names.zh 復古畫風), `1980s_(style)` (synonyms.zh 昭和動畫風) |
| 背景有圓圓的光點 | 散景, 光斑, 失焦, ボケ | `bokeh` (descriptions.zh 背景中圓形失焦光斑的攝影效果), `blurry_background` |
| 雨後地上的水窪映出天空, files only | 水窪, 倒影, puddle, 反射 | `puddle` (ek-002671), `reflection` (ek-000802) |

- Files only: read `data/catalogue.json`, then exact text searches in the scene, light, composition and nature files and in `data/descriptions/`. The command gave the same two entries afterwards. The word 鄙夷 also finds `jitome` in the face file and in the description file by text search.
- Misses: every whole-sentence search returned 0. No result: 不屑, 蔑視, 見下す, 軽蔑, scorn, disdain, contempt, 涙目, 泣きそう, teary, 飄逸, 撐臉, 褪色, faded, vintage. 色あせ gave only an unrelated entry (patina). So "faded" has no entry of its own.
- With the local wiki text (clone `work`), scorn finds `jitome`, marked 符合的文字僅存本機，不屬於資料集.

## 3. 每筆結果可以查看現有的中日英名稱、同義詞、說明、分類和領域；沒有資料的欄位會留空，不會自行補寫。
- How I tried it: `$E show jitome`, `show 1girl`, `show silhouette`, `show ek-006544`.
- What came back: 領域, 分類, 子分類, 次要分類, names, synonyms and descriptions in three languages; empty ones as （無資料）; converted text as `由簡體轉換，原文：死鱼眼（鄙夷眼神）`. In `repo` the wiki description of `jitome` is （無資料）.
- Counted over the shipped files: no Japanese name 1,476, no Chinese name 168, no English name 1. An entry without Chinese and Japanese names is listed by its English one: `ek-001899 floating earring （無資料） floating_earring`.

## 4. 可以確認某個英文標籤是否存在於資料集中。
- `check jitome`, `check JITOME`: 在資料集中, exit 0. `check "flat gaze"`: 在資料集中 / 對應的標籤：jitome, exit 0.
- `check not_a_real_tag`: 不在資料集中；Danbooru 上仍可能有這個標籤, exit 1. `check loli`: 已排除 with the reason, exit 1.
- `check patina`: 不在資料集中 … 這個名稱有收錄，但沒有對應的動漫標籤：ek-006611, exit 1.

## 5. 查詢可以限定領域，結果只包含該領域的詞彙。
- How I tried it: `search 特寫 --domain visual-basics` in `repo`; then, in a copy, a second domain `photo` with two invented entries and a reference to `silhouette`.
- What came back: `search 逆光 --domain photo` listed only `silhouette` (referenced) and the new entry; `--domain visual-basics` listed only `backlighting` and `silhouette`; without a limit all three. `--domain foo`: 沒有這個領域 / 可用的領域：visual-basics, exit 2.

## 6. 沒有 Danbooru 標籤的詞彙也能收錄和查詢。
- `search 銀塩写真`: `ek-006572 （無資料） 銀塩写真 無動漫標籤 無使用次數 已確認`. Counted: 119 entries without a tag.

## 7. 加入一個新領域後，限定在原有領域的相同查詢，結果不變。
- How I tried it: 21 queries with `--domain visual-basics --all --json`, before and after adding the `photo` domain of row 5 and `$M rebuild` (新增 2 筆、變更 0 筆、移除 0 筆).
- What came back: `cmp` of the two outputs (1,447,013 bytes each): identical.

## 8. 資料集收錄成人標籤，但不含把未成年人性化的標籤；被排除的標籤可以查到排除原因，但不會出現在搜尋結果中。
- Adult entries: `show sex` works; 157 entries in `pose/sexual-acts`, 51 in `body/sexual-fluids`, 33 in `objects/sex-toys`.
- Excluded: every one of the 17 names in `plugin/data/excluded.jsonl` gives `excluded` with the reason, also in upper case, full width and with spaces for underscores.
- Whole results (`search --all --json`) of these names, their spellings with and without hyphens, and Chinese and Japanese forms: no excluded tag and no text with that meaning. The hits are clothing styles (`lolita_fashion` and similar), `lollipop`, a costume name, and unrelated words that contain the letters.
- Gap: another hyphenation of an excluded name, such as `training-bra` or `onee_loli`, gives `not_in_dataset` without the reason. `SKILL.md` tells the agent to try both forms.
- With the local wiki text, the search `shota` lists `child` and `small_penis`, matched in the local text only and marked so. That text is not shipped.

## 9. 使用相同版本的來源資料重新建立，會得到相同的內容。
- `$M rebuild` in `work`: 新增 0 筆、變更 0 筆、移除 0 筆; `diff -r plugin/data ../data-before`: no difference.
- Again in another folder, with `plugin/data` moved away first and `PYTHONHASHSEED=77`: 新增 7517 筆; `diff -r` no difference, and the SHA-256 of all 22 files equal.

## 10. 資料集建立完成後，沒有網路也能查詢。
- How I tried it: `sandbox-exec` with `(deny network*)`. Control: a socket connection in the same sandbox failed with `PermissionError(1, 'Operation not permitted')`.
- What came back: search, show, check and sources all exit 0 with the usual output. The command imports only `argparse`, `json`, `pathlib`, `hashlib`, `unicodedata`, `contextlib`, `dataclasses`, `sys`.

## 11. 每個欄位的內容都能查到來源；由 AI 產生或人工修正的內容會標明，並顯示是否已確認。
- A script read every value of all 7,517 entries and the separate descriptions: 106,957 values, 0 without a registered source; origin: 91,140 source, 15,817 AI.
- Shown: `分類：臉部與表情［來源：ekotoba；AI 產生；未確認］`, `已確認（AI）`, and after a correction `鄙視眼［來源：ekotoba；人工修正；已確認（使用者）］`.

## 12. 每個來源都能查到名稱、網址、授權，以及使用的版本或取得日期；採用 Wikipedia 說明時，還能查到條目網址和版本編號。
- `$E sources`: 9 rows; the 8 external ones have name, URL, licence statement and version. The ninth, `ekotoba`, is the project itself, without URL and licence. The Danbooru wiki shows "no reuse licence stated; local use only".
- `show silhouette`: `［來源：Wikipedia；已確認（AI）；條目：https://ja.wikipedia.org/wiki/…；版本：105554034］`. Script: 0 of 428 Wikipedia values lack URL or revision.

## 13. 可以查到畫風與質感的詞彙，包括媒材、筆觸、上色、年代風格和畫面效果；例如「水彩」「底片顆粒」「厚塗」都有結果。
- 水彩: `watercolor_(medium)` first. 底片顆粒: `film_grain`. 厚塗: `painterly`, `impasto`, `no_lineart`.
- Entries: medium 87, brushwork 11, colouring 14, period 11, effects 48, line 19, movement 76, finish 12; 278 in all.

## 14. 每筆結果會標明有沒有對應的動漫標籤；有使用次數資料時也會顯示次數。
- Seen in every search row above, such as `film_grain 使用 14589 次` and `無動漫標籤 無使用次數`. Counted: no tagged entry lacks a usage count.

## 15. 人工修正過的內容，在重新建立資料集後仍然保留。
- `$M correct jitome names --language zh --set 鄙視眼 --by user`, then `$M rebuild` twice, then the source removal of row 16 and two more rebuilds.
- After each check `show jitome` gave `鄙視眼［來源：ekotoba；人工修正；已確認（使用者）］`, and `search 鄙視眼` found the entry.

## 16. 移除某個來源並重新建立後，資料集中不再有該來源提供的內容。
- `boorutan`: preview 消失的內容：206 項, 失去分類的詞彙：2 筆, 由它衍生、仍會保留的來源：tagdb-updater. After `--apply`, `rebuild` refused (exit 1, 資料集沒有變更) until 100 core fields were confirmed and 2 categories set. I stored these in the throwaway copy with `--by user`, without judging them. Then 變更 350 筆; entry lines holding a value from `boorutan`: 350 before, 0 after. The one remaining mention is the `derived_from` note of `tagdb-updater`.
- `wikidata`: preview 1522 項, 94 筆. After the pending confirmations: 7423 筆, 移除 94 筆; `"source": "wikidata"` 0 times; not in `sources`. A removed entry then shows 這筆詞彙已移除, exit 1.

## 17. 畫風與質感的詞彙，以及使用次數最高的 300 個標籤，內容都已檢查並標為已確認；其他詞彙標為未確認。
- Script over all values, separate descriptions included, ranked by usage count: unconfirmed among the 300 most used: none; number 300 is `border` (135515), and `bare_legs` (135470) is number 301. Unconfirmed among the 278 style entries: none. Union: 573. Confirmed values outside it: 0. Confirmed by: 8,874 AI, 0 user.
- Compared with the raw tag list: general tags above that count that are not in the dataset are 7 rejected ones (artist name, signature and similar), 1 excluded, and `pokemon_(creature)` (145568), which waits for a decision.
- I read the names of all 573 entries once and saw no wrong meaning. I did not check their descriptions again.

## Flow A. Asking the agent in chat
- I acted as the agent and followed `SKILL.md`: by name (row 1), by description and with files only (row 2), and nothing found (`search 量子糾纏`: 找不到相符的詞, exit 1). Whether a new chat starts the skill by itself was not tried.

## Flow B. Looking up directly by command
- More than 10 matches: `search 眼` ends with 共 287 筆，顯示前 10 筆；加上 --all 可看全部. Empty query: usage text, exit 2. `show nope_x`: 找不到這筆詞彙, exit 1. `show loli`: 已排除 and the reason, exit 1.
- Damaged file: 資料集檔案遺失或損壞：visual-basics/face.jsonl, with the rebuild command in the repository and 請重新安裝或更新 plugin outside it; exit 2. Missing file with `--json`: `"error": "dataset_unusable"`, exit 2.
- Tag awaiting review, added to a copy: 等待排除審查, exit 1.

## Flow C. Maintaining the dataset
- README examples for `drop`, `drop --undo`, `correct`, `correct --undo` and `confirm` worked as written; after `drop --undo` and a rebuild the dataset equalled the original byte for byte.
- `review`: 150 candidates, nothing else. The empty review message was not seen, because these 150 are open.
- Failed check (a selected tag put on the held list): 檢查未通過 … 資料集沒有變更, exit 1.
- `fetch` with the network denied and no `.cache/`: 來源更新失敗：tagcomplete … 目前的資料集沒有變更，仍可使用, with the retry command; exit 1. A real download was not tried.

## Numbers in the known limits
- Checked: 573, 6,944, 1,476 without a Japanese name, 150 open candidates, the two Japanese examples, no `.cache/` or `.local/` file in Git.
- Corrected: 20 tags of drawing or animation programs are rejected in `inputs/selection.jsonl`, not two.
- Not checked: the second reading of 60 entries, the 5% bound, the exact number of adult tags left out, and how the texts were screened.

## Re-run on 2026-12-23, at 85a545d

New clean clones: `r2` without `.cache/` and `.local/`, `r2w` with fresh copies of both. Diff bd4c7cd..85a545d: `check` and `show` in `plugin/ekotoba/cli.py`, `SKILL.md`, the local wiki file in `pipeline/sources.py`, rule matching moved to `pipeline/rules.py`, tests. `plugin/data` and `inputs/` are unchanged. The main agent reported the complete suite (313) and the four adversarial cases as passed; not run again here.

- 1: re-tested — the same 13 searches in `r2`; each lists the expected entry first, exit 0.
- 2: re-tested — the 7 descriptions with the command, in `r2` and `r2w`, and the one with files only; all entries named in section 2 were found again, whole sentences still give 0. With the local text, scorn still finds `jitome`, marked local.
- 3: re-tested — `show jitome`, `1girl`, `silhouette`, `ek-006544`: all fields, empty ones （無資料）.
- 4: re-tested — `jitome`, `JITOME`, `flat gaze`, `half-closed_eyes` in the dataset; `half_closed_eyes`, `not_a_real_tag` not; `patina` names ek-006611; `loli`, `training-bra`, `onee_loli` excluded with the reason. None of the 12,006 tags and aliases in the dataset equals an excluded name when hyphens, underscores and spaces are ignored, so the new comparison hides none of them.
- 5: carried over — `search`, the domain filter and the data are not in the diff.
- 6: carried over — `search` and the data are not in the diff.
- 7: carried over — `search` and `pipeline/build.py` are not in the diff.
- 8: re-tested — 56 spellings of the 17 excluded names (hyphens, underscores, spaces, mixed, upper case): `check` and `show` give `excluded` with the reason for all. This closes the gap in section 8. Whole search results of these and 12 Chinese, Japanese and other forms, in `r2` and `r2w`: no excluded tag. With the local text, `shota` now finds nothing; before, it listed `child` and `small_penis`. Adult counts are unchanged, as the data is.
  - Left over: the local text of `petite` still has the plural "shortstacks", so `search shortstack` lists `petite`, marked local. A scan for plural forms found no other row of a tag in the dataset. The text is not shipped.
- 9: re-tested — a rebuild in place and one with `plugin/data` moved away and `PYTHONHASHSEED=5`; `diff -r` with the first-run copy: no difference, both times.
- 10: re-tested — `sandbox-exec` without network: search, show, check (also `training-bra`) and sources answer as usual; still standard library imports only.
- 11: re-tested — the script over all values: 0 without a registered source, 15,817 AI; labels seen in `show`, 人工修正 in row 15.
- 12: re-tested — `sources` lists the same 9 rows; 0 Wikipedia values without URL or revision.
- 13: carried over — `search` and the data are not in the diff.
- 14: carried over — the output of search results is not in the diff.
- 15: re-tested — the same correction, one rebuild, removal of `boorutan`, two more rebuilds: 鄙視眼, 人工修正, and found by search.
- 16: re-tested — `boorutan` and `wikidata` removed as in section 16, with the confirmations again stored unjudged in throwaway copies: 0 values left of each; the rebuild was refused until then.
- 17: carried over — the data and its confirmations are not in the diff; the counting script gave the same numbers (573, none outside).
- Flow A: re-tested — by name, by description, files only and nothing found (量子糾纏), following the new `SKILL.md`; the new file check of `training-bra` leads to `training_bra` in `data/excluded.jsonl`. Automatic start of the skill not tried.
- Flow B: re-tested — install from the local clone, then `check training-bra` with the installed command; more than 10 matches, empty query, unknown domain, unknown name, excluded name, damaged file: answers as before.
- Flow C: re-tested — drop, undo (dataset equal to the original again), correct, confirm, held tag (also with other hyphens: 等待排除審查), failed build, removal. `fetch` with the cached files and no network wrote the same local wiki file as the real one; without the cache it failed and left the dataset unchanged. A real download was not tried.

## Re-run on 2026-12-23, at 74a1c11

New clean clones: `q` without `.cache/` and `.local/`, `qw` with fresh copies of both. Diff 85a545d..74a1c11: the pipeline (`build`, `maintain`, `selection`, `sources`, new `files`), `plugin/bin/ekotoba`, wording in `SKILL.md`, `README.md` and `NOTICES.md`, tests. `plugin/data`, `inputs/` and `plugin/ekotoba` are unchanged. The main agent reported the complete suite (313) and the four adversarial cases as passed; not run again here.

- 1, 3, 4, 6, 11, 12, 13, 14: carried over — `plugin/ekotoba` and the data are not in the diff; the start file changed only for a closed pipe, tested under flow B.
- 2: re-tested — a new description, 窓から差し込む夕日で部屋がオレンジ色に染まる, with short words: `sunset` (names.ja 夕焼け), `light_rays`, `sunbeam`, `window`; 夕日 and 差し込む find nothing. The 7 earlier command descriptions find the same entries, and 水窪 is still found in the scene file by text search.
- 5: re-tested — the trial domain `photo` again: each limit lists only its own and referenced entries.
- 7: re-tested — `pipeline/build.py` changed, so the 21 queries were compared before and after adding `photo`: identical, 1,447,013 bytes.
- 8: re-tested, for the part that changed — with the fresh local text, shota, shortstack, "short stack", shortstacks, lolicon and mesugaki find nothing, so the plural left over at 85a545d is gone. loli lists only clothing styles, `lollipop`, one costume and garments whose text names such a style. "training bra" lists two unrelated art terms. `check` gives the reason for training-bra, onee_loli and shortstack. The 56 spellings were not repeated, because that code is unchanged.
- 9: re-tested — a rebuild in place and one with `plugin/data` moved away: `diff -r` with the first-run copy shows no difference, both times.
- 10: re-tested — `sandbox-exec` without network, through the changed start file: search, show, check and sources answer as usual.
- 15: re-tested — the correction 鄙視眼 stayed through two rebuilds and, in another copy, through the removal of `wikipedia`; still marked 人工修正.
- 16: re-tested — `wikipedia`, once, to the end. Preview: 832 項, 0 詞彙, 失去分類 198 筆. After `--apply`, `rebuild` refused: 檢查未通過，資料集沒有變更.
  - Judge input: `list_candidates` gave 7,917 candidates, 0 mentioning `wikipedia`. A verdict derived from `wikipedia` was refused: "3d is derived from wikipedia, which has no text about it".
  - I recorded the 198 earlier categories again without `wikipedia` as a basis, in a throwaway copy, without judging them anew. `rebuild` then succeeded: 變更 206 筆, 移除 0 筆, and no core item was left open.
  - Result: 0 values from `wikipedia`, no description file of it, not in `sources`; `show silhouette` has no Japanese description. A second rebuild changed nothing.
  - `boorutan` and `wikidata` were not removed again.
  - Preview for `tagcomplete`: it says that no new terms can be collected or judged after the removal. Not applied.
- 17: carried over — the data and its confirmations are not in the diff.
- Flow A: re-tested — by description as in row 2, by name and nothing found (量子糾纏), with the new `SKILL.md`. Automatic start of the skill not tried.
- Flow B: re-tested — install from the local clone; more than 10 matches, empty query, unknown domain, unknown and excluded name, nothing found, damaged file: as before. `search 眼 --all | head -2` printed two lines and no error (status 141 for the command, 0 for `head`); the same with `| true` and with `--json | head -c 60`. The command also ran with Python 3.9.6.
- Flow C: re-tested — drop and correct with undo (dataset equal to the original again), confirm, held tag, failed build, removal; `fetch` with the cached files wrote the same local wiki file as the real one, and without cache and network it failed with the retry command. A real download was not tried.
