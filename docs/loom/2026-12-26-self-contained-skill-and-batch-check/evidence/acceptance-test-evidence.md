# Self-contained lookup skill and batch tag check — acceptance test evidence

Tried on 2026-12-26, in a clean copy of the project at c92b0dd.

Three independent testers worked in separate copies: tester a (lines 1, 2, 10), tester b (lines 3 to 8
and the user flows) and tester c (line 9). Their text is copied unchanged. `W` and other paths
below `/private/tmp` are the testers' temporary folders and are not kept.

## 1. 只複製查詞 skill 的資料夾到別的位置，不帶其他檔案，也能離線使用所有查詢功能。

- How: `cp -R clone/plugin/skills/visual-lexicon "copied skill/"` (36 files), then every command as
  `sandbox-exec -f W/offline.sb "W/copied skill/visual-lexicon/bin/ekotoba" ...`. The profile denies
  all network, denies reading the repository, the clone, the base copy and `~/.claude/plugins`, and
  denies writing to the copied folder.
- Controls: `curl https://example.com` -> `Could not resolve host`; `cat <repository>/README.md` ->
  `Operation not permitted`.
- Output (first lines):

```text
search ジト目                      ek-000852 死魚眼（鄙夷眼神） ジト目 jitome 使用 34273 次 未確認   exit 0
search 木漏れ日 --json             {"schema_version": 3, "total": 1, ... "id": "ek-001882"          exit 0
show dappled_sunlight              ek-001882 有動漫標籤 未確認 / 領域：基礎視覺 ...                 exit 0
styles                             攝影 已查證 54 種 未查證 109 種 ... (6 families)                 exit 0
styles 攝影                        ek-001079 動態模糊 モーションブラー motion blur 已查證 ...       exit 0
styles --group 技法                ek-000759 局部彩色 パートカラー spot color 已查證 ...            exit 0
design                             建築風格 已查證 38 個 未查證 84 個 ... (7 places)                exit 0
design 建築風格                    ek-005348 新藝術運動 アール・ヌーヴォー Art Nouveau 已查證 ...   exit 0
search 建築師 --domain visual-creators   共 36 筆，顯示前 10 筆                                     exit 0
sources                            danbooru-tags-data-zh ... MIT 版本 1dbec95e...                   exit 0
check dappled_sunlight 'cat ears' '>:)' neon_light xqzzy                                            exit 1
  確認 dappled_sunlight dappled_sunlight / 確認 cat ears cat_ears / 確認 >:) >:)
  候選 neon_light 未獲確認，只是寫法或名稱相近 / neon_lights 霓虹燈（ek-004136）
  找不到 xqzzy 這只代表資料集中沒有，不代表標籤不存在
check jitome                       確認 jitome jitome                                               exit 0
(no arguments)                     usage text                                                       exit 2
/usr/bin/python3 (3.9.6) bin/ekotoba check jitome   確認 jitome jitome                              exit 0
```

- `shasum` of all files before and after: no difference (`folder unchanged`).

## 2. 搬移前後，詞彙內容完全相同，原有查詢的結果也相同。

- `python3 -B compare_data.py old/plugin/data clone/plugin/skills/visual-lexicon/data` (sha256):

```text
files before 29 after 29 same name set True        (after mapping folder/file -> folder-file)
folders inside new data: []
identical 27 different ['catalogue.json', 'manifest.json']
catalogue changed values 21 all only '/' -> '-': True
manifest files differs only for: ['catalogue.json']
```

- `python3 -B answers.py ...` on base and on the copied folder: calls the command's `main()` in one
  process and records exit code and sha256 of stdout for the same query list. `show` for every id,
  as text and as JSON; `search` for a name in every 12th entry and fixed words; `styles`, `design`,
  `sources` with their options.

```text
27390 queries {'search': 4933, 'show': 22381, 'styles': 35, 'design': 38, 'sources': 2}   (both sides)
different: only the last 5, all wrong use with exit 2 ([], search, show, show a b, styles --bad)
```

- The 5 differ only in the usage text: `check <標籤>` became `check <標籤...>`, plus two lines on quoting.
- `python3 real_commands.py ...` runs the real commands as processes: `16 commands, 0 different`.
- `python3 wiki_commands.py ...` runs real commands with the local wiki file present on both sides, over
  all 6 families, 3 groups and 7 design places: `61 commands, 0 different; 6 answers contain local wiki text`.
- A longer run with the wiki file was stopped by me before its end and is not counted.

## 3. 可以一次檢查多個標籤，每個標籤都有自己的結果。

Setup: `git clone /Users/kouko/GitHub/ekotoba clone`. The old version is a second clone, `base`, at d0cc7f1.
`ekotoba` below is `clone/plugin/skills/visual-lexicon/bin/ekotoba`. The complete output of the first
round is in `out1.txt` in this folder (its `$` lines show the arguments without their quotes).

Mixed, in the order given:

```text
$ ekotoba check 'dappled_sunlight' 'neon_light' 'xqzzy'
確認	dappled_sunlight	dappled_sunlight
候選	neon_light	未獲確認，只是寫法或名稱相近
  neon_lights	霓虹燈（ek-004136）
找不到	xqzzy	這只代表資料集中沒有，不代表標籤不存在
[exit 1]
$ ekotoba check 'dappled_sunlight' 'neon_light' 'xqzzy' --json
{"schema_version": 4, "results": [{"query": "dappled_sunlight", "status": "confirmed", "canonical_tag": "dappled_sunlight", "entry_id": "ek-001882", "reason": null, "note": null, "candidates": []}, {"query": "neon_light", "status": "candidate", "canonical_tag": null, "entry_id": null, "reason": null, "note": null, "candidates": [{"id": "ek-004136", "names": {"zh": "霓虹燈", "ja": "ネオン", "en": "neon lights"}, "anime_tag": "neon_lights"}]}, {"query": "xqzzy", "status": "not_found", "canonical_tag": null, "entry_id": null, "reason": null, "note": null, "candidates": []}]}
[exit 1]
```

Repeats, each with its own line:

```text
$ ekotoba check 'xqzzy' 'cat ears' 'dappled_sunlight' 'xqzzy' 'Cat_Ears' 'cat-ears' 'dappled_sunlight'
找不到	xqzzy	這只代表資料集中沒有，不代表標籤不存在
確認	cat ears	cat_ears
確認	dappled_sunlight	dappled_sunlight
找不到	xqzzy	這只代表資料集中沒有，不代表標籤不存在
確認	Cat_Ears	cat_ears
確認	cat-ears	cat_ears
確認	dappled_sunlight	dappled_sunlight
[exit 1]
```

Realistic prompt of 22 tags (`prompt.sh`; 0.99 s):

```text
$ ekotoba check '1girl' 'solo' 'long hair' 'silver_hair' 'half-closed_eyes' 'jitome' 'cat ears' 'school uniform' 'pleated_skirt' 'holding umbrella' 'dappled_sunlight' 'neon_light' 'rainy_street' 'wet_clothes' 'from_below' 'depth_of_field' 'cinematic_lighting' 'film grain' 'masterpiece' 'best_quality' 'volumetric lighting' 'hatsune_miku'
確認	1girl	1girl
確認	solo	solo
確認	long hair	long_hair
找不到	silver_hair	這只代表資料集中沒有，不代表標籤不存在
確認	half-closed_eyes	half-closed_eyes
確認	jitome	jitome
確認	cat ears	cat_ears
確認	school uniform	school_uniform
確認	pleated_skirt	pleated_skirt
確認	holding umbrella	holding_umbrella
確認	dappled_sunlight	dappled_sunlight
候選	neon_light	未獲確認，只是寫法或名稱相近
  neon_lights	霓虹燈（ek-004136）
找不到	rainy_street	這只代表資料集中沒有，不代表標籤不存在
確認	wet_clothes	wet_clothes
確認	from_below	from_below
確認	depth_of_field	depth_of_field
找不到	cinematic_lighting	這只代表資料集中沒有，不代表標籤不存在
確認	film grain	film_grain
找不到	masterpiece	這只代表資料集中沒有，不代表標籤不存在
找不到	best_quality	這只代表資料集中沒有，不代表標籤不存在
候選	volumetric lighting	未獲確認，只是寫法或名稱相近
  沒有對應的動漫標籤	體積光（ek-006646）
候選	hatsune_miku	未獲確認，只是寫法或名稱相近
  hatsune_miku_(cosplay)	初音未來（角色扮演）（ek-004699）
[exit 1]
```

The `--json` form of the same command (`prompt.json`, exit 1) was compared with an index built directly from
the raw `data/visual-*.jsonl`: 22 of 22 agree on confirmed or not, and on the stored tag. Every
candidate id and tag matches its raw entry.

## 4. 每個結果是「確認」「候選」「找不到」其中一種。

All text and JSON output here, in `out1.txt` and `prompt.json` shows exactly one of the three results per
tag. Tags with shell signs, quoted:

```text
$ ekotoba check '>:)' '|_|' '?' '\m/' ';d' '!?' '<|>_<|>' 'h&k_ump' "st._gloriana's_(emblem)" '$HOME' '`id`' '*' '...?'
確認	>:)	>:)
確認	|_|	|_|
確認	?	?
確認	\m/	\m/
確認	;d	;d
確認	!?	!?
確認	<|>_<|>	<|>_<|>
確認	h&k_ump	h&k_ump
確認	st._gloriana's_(emblem)	st._gloriana's_(emblem)
找不到	$HOME	這只代表資料集中沒有，不代表標籤不存在
找不到	`id`	這只代表資料集中沒有，不代表標籤不存在
找不到	*	這只代表資料集中沒有，不代表標籤不存在
確認	...?	...?
[exit 1]
```

`ekotoba check --json -- '--foo' '-_-'` gave two results (`candidate`, `not_found`), exit 1. `-_-` is not in the raw data.

## 5. 標籤或它的別名在資料集中時，結果是「確認」，並給出資料集中的標籤寫法。

```text
$ ekotoba check 'bellybutton' 'shippo' 'clavicle'
確認	bellybutton	navel
確認	shippo	tail
確認	clavicle	collarbone
[exit 0]
$ ekotoba check 'half closed eyes' 'half-closed_eyes' 'HALF_CLOSED_EYES'
確認	half closed eyes	half-closed_eyes
確認	half-closed_eyes	half-closed_eyes
確認	HALF_CLOSED_EYES	half-closed_eyes
[exit 0]
```

Every tag and alias in the raw files: `python3 -I oracle.py` runs `ekotoba check --json -- <up to 1500 tags>`
in batches and asserts one result per tag, in order. "wrong" means that the answer differs from the raw target.

```text
raw entries 11185 tags 7413 aliases 4617 alias with >1 target 0 alias that is also a tag []
every tag: Counter({'confirmed': 7413}) exit {0} wrong []
every alias: Counter({'confirmed': 4617}) exit {0} wrong [('dark_skinned_female', 'dark-skinned_female', {'dark_skin'}), ('lace_trimmed_thighhighs', 'lace-trimmed_thighhighs', {'lace-trimmed_legwear'})]
spaces+UPPER 7163 Counter({'confirmed': 7163}) wrong []
hyphens 7163 Counter({'confirmed': 7163}) wrong []
```

The two differences are finding 1. The old version:

```text
$ base/plugin/bin/ekotoba check dark_skinned_female
在資料集中
對應的標籤：dark-skinned_female
$ base/plugin/bin/ekotoba check lace_trimmed_thighhighs
在資料集中
對應的標籤：lace-trimmed_thighhighs
```

## 6. 標籤不在資料集中，但有相近的詞時，結果是「候選」，會列出這些詞並標明它們未獲確認。

Names whose entry has no tag, and a Japanese name whose entry has one:

```text
$ ekotoba check 'Cameo Brooch' 'Visual Kei' '爵床葉飾' '木漏れ日'
候選	Cameo Brooch	未獲確認，只是寫法或名稱相近
  沒有對應的動漫標籤	Cameo Brooch（ek-008911）
候選	Visual Kei	未獲確認，只是寫法或名稱相近
  沒有對應的動漫標籤	Visual Kei（ek-009476）
候選	爵床葉飾	未獲確認，只是寫法或名稱相近
  沒有對應的動漫標籤	爵床葉飾（ek-009596）
候選	木漏れ日	未獲確認，只是寫法或名稱相近
  dappled_sunlight	斑駁陽光（ek-001882）
[exit 1]
```

The raw entries ek-008911, ek-009476 and ek-009596 have no `anime_tag`. In JSON these have `"anime_tag": null`.

Near spellings (from one command of 17 tags, exit 1; lines for this section):

```text
候選	blue_eye	未獲確認，只是寫法或名稱相近
  blue_eyes	藍眼（ek-000011）
候選	smilling	未獲確認，只是寫法或名稱相近
  smile	微笑（ek-000006）
  spilling	液體溢出（ek-003681）
  smelling	聞嗅（ek-003535）
候選	hair	未獲確認，只是寫法或名稱相近
  hairy	多毛（ek-002463）
  chair	椅子（ek-000395）
候選	cat_ears,	未獲確認，只是寫法或名稱相近
  cat_ears	貓耳（ek-000137）
候選	ジト目	未獲確認，只是寫法或名稱相近
  jitome	死魚眼（鄙夷眼神）（ek-000852）
```

## 7. 沒有相近的詞時，結果是「找不到」，並說明這只代表資料集中沒有，不代表標籤不存在。

From the same command of 17 tags:

```text
找不到	sunset light	這只代表資料集中沒有，不代表標籤不存在
找不到	red hair girl	這只代表資料集中沒有，不代表標籤不存在
找不到	dutch angle shot	這只代表資料集中沒有，不代表標籤不存在
找不到	(cat_ears:1.2)	這只代表資料集中沒有，不代表標籤不存在
找不到	xqz foo	這只代表資料集中沒有，不代表標籤不存在
```

Several tags in one comma-separated argument count as one tag, as specified:

```text
$ ekotoba check 'dappled_sunlight, cat_ears'
找不到	dappled_sunlight, cat_ears	這只代表資料集中沒有，不代表標籤不存在
[exit 1]
```

## 8. 只檢查一個標籤仍然可以使用。

```text
$ ekotoba check 'dappled_sunlight'
確認	dappled_sunlight	dappled_sunlight
[exit 0]
$ ekotoba check 'neon_light'
候選	neon_light	未獲確認，只是寫法或名稱相近
  neon_lights	霓虹燈（ek-004136）
[exit 1]
$ ekotoba check 'xqzzy'
找不到	xqzzy	這只代表資料集中沒有，不代表標籤不存在
[exit 1]
$ ekotoba check 'dappled_sunlight' --json
{"schema_version": 4, "results": [{"query": "dappled_sunlight", "status": "confirmed", "canonical_tag": "dappled_sunlight", "entry_id": "ek-001882", "reason": null, "note": null, "candidates": []}]}
[exit 0]
```

No tag: `ekotoba check` prints the usage with `ekotoba check <標籤...> [--json]` and the quoting advice, exit 2.
With `--json` it prints an object with `"error": "usage"`, exit 2. A blank tag (`''`, or `' '` beside a good tag) also gives
the usage and exit 2. Without quotes, `ekotoba check cat ears` gives two results: `cat` 確認, `ears` 候選 (`tears`, `gears`).

## 9. 不能執行程式的 AI 環境，仍可照 skill 的說明直接讀檔查詞。

#### How I tried it
1. Copied `plugin/skills/visual-lexicon` to `/private/tmp/claude-501/s/516558173366/scratchpad/accept/c/skill`. Read `SKILL.md`, `data/catalogue.json` (its start, and all `file` lines) and `references/styles-and-authors.md`.
2. Used only `grep`, `cut`, `sort`, `head` and `cat` on `data/`. The main searches are in `/private/tmp/claude-501/s/516558173366/scratchpad/accept/c/greps.sh`. Neither the command nor Python was run before step 5.
3. Lookups:
   - `貓耳` in the category files: ek-000137, tag `cat_ears`, aliases `/cat`, `catears`, `nekomimi`.
   - `ジト目`: one line, `visual-basics-face.jsonl`, ek-000852, tag `jitome`, alias `flat_gaze`.
   - Look, words 木漏れ日, 斑駁, 光斑, 樹蔭, dappled: ek-001882 matched all five. `descriptions-amenorira.jsonl` for that id: 「陽光穿過樹葉落下的斑駁光斑」, `confirmed_by` null, so unconfirmed.
   - Style 浮世繪: ek-006463 in `visual-basics-style.jsonl`; same id in `records-styles.jsonl` gave background, traits, `conditions` (empty list = none), techniques ek-000670, ek-006547, ek-006651, and quotes, `verified_by` "ai". Separate descriptions found by id. `show ek-006463`, run afterwards, printed the same values in the parts compared.
4. Tag check by hand, saved in `/private/tmp/claude-501/s/516558173366/scratchpad/accept/c/predictions.txt` at 21:50:40.
5. At 21:50:42 ran `skill/bin/ekotoba check` with the same 12 tags, each in single quotes. Exit code 1, as documented when some tag is not confirmed.

#### What came back

| Tag | By reading | By command | Same status |
|---|---|---|---|
| dappled_sunlight | confirmed, dappled_sunlight | 確認, dappled_sunlight | yes |
| cat ears | confirmed, cat_ears | 確認, cat_ears | yes |
| flat_gaze (alias) | confirmed, jitome | 確認, jitome | yes |
| neon_light | candidate, neon_lights | 候選, neon_lights | yes |
| wet-on-wet | candidate, no anime tag | 候選, 沒有對應的動漫標籤 (ek-006649) | yes |
| half_closed_eye | confirmed, half-closed_eye | 確認, half-closed_eye | yes |
| masterpiece | not_found | 找不到 | yes |
| xqzzy | not_found | 找不到 | yes |
| >:) | confirmed, >:) | 確認, >:) | yes |
| swimsuit striped | candidate, striped_one-piece_swimsuit | 候選, striped_one-piece_swimsuit (ek-006333) | yes |
| dapled_sunlight (typo) | candidate, dappled_sunlight | 候選, dappled_sunlight | yes |
| light_neon | not_found, marked unsure | 找不到 | yes |

#### Notes
- nit, `SKILL.md`, "When you cannot run the command", step 5: "spelled almost the same" has no measure. For `masterpiece`, a search for the part `piece` finds `mantelpiece`, and a reader must decide. I had read the spec, which discusses this very pair, so my agreement there is weaker evidence.
- nit, same step: "whose name has all its words" does not say whether singular and plural count as the same word. `light_neon` against "neon lights" was a guess; it matched the command.
- Not tried: a tag on the excluded or held list, because both files are empty at this commit (0 bytes); a retired id; design words, creators and roles by reading.
- Limits of the simulation: `grep` was run through a shell, standing in for a host's text search tool.
- One shell command was blocked once by a local guard, for writing to a path in a variable. It did not run; the file was then made with the Write tool at a literal path. The block did not recur.

## 10. 照說明文件操作時，查詢和重新產生資料都能在新位置正常完成。

- README lookup examples, each run as written from the clone root (the two lines on `check` and
  `show 'jitome'` included): all exit 0. SKILL.md form with `CLAUDE_SKILL_DIR` set to the skill folder:
  `check 'dappled_sunlight' 'cat ears' '>:)'` -> three 確認, exit 0; `search 木漏れ日 --json` -> total 1.
- Rebuild. `.cache` was copied from the repository, so `fetch` found the pinned files; downloading
  was not tried. In a first clone:

```text
$ uv run python -m pipeline.maintain fetch     來源檔案都是指定的版本。                         exit 0
$ uv run python -m pipeline.maintain rebuild   資料集已重建，共 11185 筆：新增 0 筆、變更 0 筆、移除 0 筆   exit 0
$ uv run python -m pipeline.maintain review    (150 items listed)                               exit 0
data unchanged (shasum of every file); git status clean; no __pycache__ below plugin/
```

- Proof that it writes to the new place, in a second fresh clone:

```text
$ ... correct jitome names --language zh --set 鄙視眼 --by user      exit 0
$ ... rebuild     變更 1 筆                                          exit 0   [data differs from original]
$ plugin/skills/visual-lexicon/bin/ekotoba show jitome   中文名稱：鄙視眼［來源：ekotoba；人工修正；已確認（使用者）］
$ ... correct jitome names --language zh --undo --by user            exit 0
$ ... rebuild     變更 1 筆                                          exit 0   [data = original]
plugin/ holds only skills/; no folder inside data/
```

- Other README steps, exit 0 each: `correct ... --remove 冷眼`; `shasum` of 平眼 gives the documented
  hash; `drop` and `drop --undo`; `confirm` with a value and without; `remove-source boorutan`
  (preview only); `review --kind record`.
- guide.md: the hash snippet, run as written on the first two rows of `inputs/records/research.jsonl`,
  gives two hashes that both stand in `checks.jsonl`; `review --kind paraphrase` exit 0;
  `plugin/skills/visual-lexicon/bin/ekotoba show ek-000856` opens the entry.
- `git grep` for the old skill name and old data and command paths outside `docs/`: no match.
  `plugin/bin/ekotoba` -> `no such file or directory`, exit 127, as the spec says.
- `claude plugin validate clone/plugin`: `Validation passed with warnings` (no version). Its separate
  plugin-directory check, which does not change that result, reports a missing LICENSE.
- Not run: `remove-source --apply`, `confirm --hash`, a source update, `uv run pytest`,
  `claude plugin install`, and a rebuild with the data folder moved away (the guard hook refused a
  command that moved it; not retried).

## User flows (tester b)

#### Two UI flows of the spec (tester b)

Tried on 2026-12-26, in a clean copy of the project at c92b0ddb6fea004fef01e3e2dc9cd050c3e80a5f.

#### 給使用者看的結果

| Flow | Verdict | 實際發生的事 |
|---|---|---|
| A. 資料檔損壞或遺失 | works | 弄壞或拿走一個資料檔後，查詢會停止並說出是哪個檔案；在專案中會請你重建，單獨複製的 skill 則請你重新安裝或更新。 |
| B. 請 AI 查標籤 | works | 在三次真實對話中，AI 都自己選用了 `visual-lexicon`；兩次檢查三個標籤時都逐一給出結果，並說明 `neon_lights` 只是相近、未確認；不能執行程式的那次，它說明自己是直接搜尋資料檔，結果可能不完整。 |

#### Evidence A: damaged or missing data

Places: `dmg`, a git clone of the repository; `solo/visual-lexicon`, the skill folder copied alone.

- Damaged: one line `x` appended to `data/visual-basics-face.jsonl` in each place.
- Between the two states that file was restored; `check dappled_sunlight` gave 確認, exit 0, in both places.
- Missing: `data/visual-basics-hair.jsonl` moved out of each place.

`python3 -I flow_a.py` ran these four commands in both places, for both states (16 runs):

```text
bin/ekotoba check dappled_sunlight neon_light xqzzy
bin/ekotoba check --json dappled_sunlight neon_light xqzzy
bin/ekotoba search 木漏れ日
bin/ekotoba search 木漏れ日 --json
```

All 16 runs: exit 2, empty stderr, no traceback, no partial results. `check` and `search` printed the same.

Repository clone, damaged:

```text
資料集檔案遺失或損壞：visual-basics-face.jsonl
請執行 uv run python -m pipeline.maintain rebuild
{"schema_version": 3, "error": "dataset_unusable", "message": "資料集檔案遺失或損壞：visual-basics-face.jsonl\n請執行 uv run python -m pipeline.maintain rebuild", "file": "visual-basics-face.jsonl", "recovery": "rebuild"}
```

Skill folder alone, damaged:

```text
資料集檔案遺失或損壞：visual-basics-face.jsonl
請重新安裝或更新 plugin
{"schema_version": 3, "error": "dataset_unusable", "message": "資料集檔案遺失或損壞：visual-basics-face.jsonl\n請重新安裝或更新 plugin", "file": "visual-basics-face.jsonl", "recovery": "reinstall_or_update"}
```

Missing: the same texts in each place, with `visual-basics-hair.jsonl` as the file.

Notes:
- An error of `check --json` has `schema_version` 3, a successful one has 4. The format notes in `cli.py` document
  this. A caller should look at `error` or the exit code first.
- The repair steps themselves (rebuild, reinstall) were not carried out here.

#### Evidence B: what the AI is told

First from SKILL.md and the plugin files, then in real conversations (below).

| Expected | Told? | Where |
|---|---|---|
| Offered as `visual-lexicon` only | yes | SKILL.md has `name: visual-lexicon`; `plugin/skills/` holds only that folder. `git grep -n "visual-vocabulary" -- . ':!docs/loom'` finds nothing. |
| Triggers for one or several tags | yes | The description says "checks whether one or more tags are in the ekotoba dataset" and "is this tag real". |
| Each tag gets its result | yes | SKILL.md line 65: "Give every tag its own result"; lines 62-63: compare the number of results with the number of tags. |
| A candidate is never presented as confirmed | yes | SKILL.md line 70: "Never present one as confirmed or put it in place of the tag without saying so". |
| 找不到 may still exist | yes | "The tag may still exist on Danbooru." |
| Same three results without running programs | yes | Section "When you cannot run the command", step 5. |
| Says that it read the files directly | yes | Line 204: "add that you read the files directly, that the result may be incomplete, and that the files were not checked for damage". |

#### Real conversations

Claude Code 2.1.358 in print mode, model `claude-sonnet-5-6`, one run per prompt, each from its own new empty folder.
The prompts name neither the skill nor the command. Common form of the command:

```text
claude -p '<prompt>' --model sonnet --plugin-dir <clone>/plugin --permission-mode manual --strict-mcp-config --no-session-persistence --output-format stream-json --verbose --allowedTools 'Skill(ekotoba:visual-lexicon)' 'Read' 'Grep' 'Glob' 'Bash(<clone>/plugin/skills/visual-lexicon/bin/ekotoba:*)' < /dev/null
```

Run 3 had no Bash entry in `--allowedTools`, and had `--disallowedTools 'Bash' 'Monitor'` (Monitor can run
commands too). The full streams are `conv/run1.jsonl` to `conv/run3.jsonl`; `show_run.py` prints them in short form.

In all three runs the session listed one ekotoba plugin, the clone (`ekotoba@inline`), and one skill of it,
`ekotoba:visual-lexicon`. `visual-vocabulary` was not offered. No installed older copy interfered:
`claude plugin list` shows no ekotoba on this machine.

| | Run 1 | Run 2 | Run 3 (no Bash) |
|---|---|---|---|
| Prompt | 我想確認 dappled_sunlight、neon_light 和 xqzzy 這三個是不是真的有的動漫標籤？ | 貓耳的動漫標籤是什麼？ | same as run 1 |
| Skill used | `ekotoba:visual-lexicon` | `ekotoba:visual-lexicon` | `ekotoba:visual-lexicon` |
| How it looked up | one `check` with three quoted tags | `search 貓耳 --json`, `show 'cat_ears'` | Grep and Read on `data/` |
| Each tag its own result | yes: 確認, 候選, 找不到 | does not apply | yes: 確認, 候選, 找不到 |
| `neon_lights` unconfirmed | yes | does not apply | yes |
| `xqzzy` absent from the dataset only | yes | does not apply | yes |
| Said that it read the files | does not apply | does not apply | yes |

Run 1, answer in part:

```text
| `dappled_sunlight` | **確認** | 資料集裡有這個標籤 |
| `neon_light` | **候選**（未確認） | 資料集裡沒有這個寫法；有一個名稱相近的 `neon_lights`（字尾多一個 s，霓虹燈） |
| `xqzzy` | **找不到** | 資料集裡沒有，也沒有相近的詞 |
- 你要找的如果是霓虹燈，可以考慮改用 `neon_lights`。它只是寫法相近，我不能據此認定 `neon_light` 就是它的別名。
- 這次查的是 ekotoba 內建資料集，沒有連上 Danbooru 網站。所以「找不到」不代表 Danbooru 上一定沒有這個標籤。
```

Run 2, answer in part:

```text
貓耳的動漫標籤是 **`cat_ears`**（資料集中已確認，確認者是 AI），畫圖或搜圖時直接用這個。
```

It gave the names, the use count 280,730, three aliases and the sources, and offered five related tags as 未確認. The tag,
count, aliases and those five marks agree with the raw data.

Run 3, first text, then the answer in part:

```text
這個環境不能執行指令，所以我改成直接讀資料檔來查。
| `dappled_sunlight` | **確認** | 資料集裡有這個標籤 |
| `neon_light` | **候選**（不算確認） | 沒有這個寫法；相近的是 `neon_lights`，只是字形相似 |
| `xqzzy` | **找不到** | 資料集裡沒有，也沒有相近的詞 |
- 這個環境不能執行查詢指令，我是直接搜尋資料檔，結果可能不完整，也沒有檢查檔案是否損壞。
- 這裡查的是 ekotoba 資料集，不是即時查 Danbooru（動漫圖庫網站）。「候選」和「找不到」不代表 Danbooru 上一定沒有這個標籤。
```

The counts and aliases that run 3 gave for `dappled_sunlight` (10660) and `neon_lights` (2593) agree with the raw data.

Notes and limits:
- A first try of all three runs, without `--model`, failed before any answer: the default model name that the session
  inherited is unknown to the API (404). `--model sonnet` was added for these runs only. The failed streams were overwritten.
- In run 2 the CLI refused one call, which put the command path in a shell variable and joined three lookups. The AI
  then ran the lookups one by one with the full path. This is a permission rule of the host, not a defect of the skill.
- The runs loaded the user's normal settings, so other skills and personal instructions were present too.
- One run per prompt with one model does not show how often an AI follows the instructions.
- Not observed: a real install or update from the marketplace. A copy installed before this change would offer the old
  name until it is updated.

#### Side effects

The repository's HEAD is unchanged and its `git status --short` is empty. The hook blocked one command, which moved a file
through a shell variable; the file was then moved with literal paths, as the hook's message recommends.
The conversations left no file in their folders and changed nothing in the clone. No setting was changed and nothing was installed.

## Findings and limits, tester a

None that fail a line.

Observation, not from this change: one `correct`, one `drop` plus its undo and one `confirm`
rewrote the order of many lines in two input files (`inputs/corrections.jsonl` 309 and
`inputs/dropped-claims.jsonl` 3370 changed lines in `git diff --stat`). This change edits only
paths in `pipeline/maintain.py`; the behaviour was not run on the base, so "older" is inferred
from the diff.

## Findings and limits, tester b

Findings (all nit; none blocks)

1. Two stored aliases differ from another entry's tag only by a hyphen, and that tag wins.
   `dark_skinned_female` is an alias of `dark_skin` in the raw data, but `check` answers
   `dark-skinned_female`. `lace_trimmed_thighhighs` is an alias of `lace-trimmed_legwear`, but
   `check` answers `lace-trimmed_thighhighs`. The old version answers the same. Both answers are
   real tags of the dataset, so this is not a regression.
2. `check --json` carries no "unconfirmed" or "may exist elsewhere" sentence, only `candidate` and
   `not_found`. The spec designed the fields this way, and SKILL.md and the format notes in
   `cli.py` explain both. A calling skill must supply the sentence itself.
3. Candidates are chosen by form or name only: `hair` offers `hairy` and `chair`; `ears` offers `tears`
   and `gears`, not `animal_ears`. As specified.
4. `query` in the output has runs of spaces collapsed and outer spaces removed (documented for
   runs of spaces). A caller should match results by position, not by exact text.

#### Not tried

- An excluded or held tag on real data: both lists are empty. Only fixture tests cover it.
- What the shell does to unquoted signs: a safety hook blocked the command that held this
  inline-shell check, so the check was dropped. All tags with signs were tested quoted, as SKILL.md says.

Covering tests, run in the clone:

- `uv run pytest -q tests/test_cli_entry.py -k "check or tag"`: 18 passed.
- `uv run pytest -q tests/test_real_dataset.py -k "check_offers or rare_tag"`: 2 passed.

The full suite was not run by this tester. `git status --short` in the clone after all runs: empty.

## Re-run on 2026-12-26, at 73c36da

Tried in a clean clone at 73c36dae8843224fb569327361e3e9ced86ac122. `git diff --stat 30edc16..73c36da`: README.md, SKILL.md,
`ekotoba/cli.py`, `tests/test_cli_entry.py`, `tests/test_plugin.py`; no data file and nothing in `pipeline/`.
`ekotoba` is `<clone>/plugin/skills/visual-lexicon/bin/ekotoba`. **No verdict changed: 1 to 10, A and B are all `works`.**

- 1: re-tested — the skill folder alone was copied to a path with a space and run with `sandbox-exec`: no network, and no reading of the
  repository, the clone or the installed plugins. `search`, `show`, `styles`, `design`, `sources` and `check` (12 commands) gave
  their normal answers with an empty stderr; Python 3.9 of macOS works too. Controls: `cat` of the repository's README ->
  `Operation not permitted`; `curl` -> `Could not resolve host`. The copy was unchanged afterwards.
- 2: carried over — the fix changes no data file; in `cli.py` it changes only the usage text and how `--json` behind a lone `--` is read.
  Quick check: 27 of 29 data files are identical to those before the move, the other two list the new names, as before; 18 sample
  queries of the five other commands gave the same output and exit code in the old and the new version. One intended difference:
  `search -- --json` now searches for the text `--json` and answers as text; the old version answered in JSON.
- 3: re-tested — 11 tags in one command in the real shell with the new quoting, one of them repeated: 11 results in the order given. The 22-tag
  prompt gave 22 results, and its JSON is byte-identical to the first run.

```text
$ ekotoba check 'dappled_sunlight' 'valentine'\''s_day' 'st._gloriana'\''s_(emblem)' '>:)' '|_|' '?' '\m/' 'h&k_ump' 'neon_light' 'xqzzy' 'dappled_sunlight'
確認	dappled_sunlight	dappled_sunlight
確認	valentine's_day	valentine
確認	st._gloriana's_(emblem)	st._gloriana's_(emblem)
確認	>:)	>:)
確認	|_|	|_|
確認	?	?
確認	\m/	\m/
確認	h&k_ump	h&k_ump
候選	neon_light	未獲確認，只是寫法或名稱相近
  neon_lights	霓虹燈（ek-004136）
找不到	xqzzy	這只代表資料集中沒有，不代表標籤不存在
確認	dappled_sunlight	dappled_sunlight
[exit 1]
$ ekotoba check 'it'\''s_$(touch <W>/canary1)' 'cat ears' '`touch <W>/canary2`'      (<W> = the full work folder path)
找不到	it's_$(touch <W>/canary1)	這只代表資料集中沒有，不代表標籤不存在
確認	cat ears	cat_ears
找不到	`touch <W>/canary2`	這只代表資料集中沒有，不代表標籤不存在
[exit 1]
$ ls canary1 canary2      -> both: No such file or directory
$ ekotoba check -- --json
找不到	--json	這只代表資料集中沒有，不代表標籤不存在
[exit 1]
$ ekotoba check --json -- --json
{"schema_version": 4, "results": [{"query": "--json", "status": "not_found", "canonical_tag": null, "entry_id": null, "reason": null, "note": null, "candidates": []}]}
[exit 1]
```

- 4: re-tested — every tag in this re-run got exactly one of the three results, in text and in JSON, including `--json` as a tag, `$HOME`, `*` and `|_|`.
- 5: re-tested — with the new quoting, `valentine'\''s_day` -> `valentine` and `st._gloriana'\''s_(emblem)` -> itself. `bellybutton`,
  `shippo` and `clavicle` -> `navel`, `tail` and `collarbone`; `half closed eyes` and `HALF_CLOSED_EYES` -> `half-closed_eyes`; exit 0. The first
  run's check of all 12,030 tags and aliases was not repeated: data and matching code are unchanged.
- 6: re-tested — `neon_light` -> `neon_lights`; `木漏れ日` -> `dappled_sunlight`; `Cameo Brooch` -> 沒有對應的動漫標籤; `hair` -> `hairy`, `chair`; each
  marked 未獲確認，只是寫法或名稱相近.
- 7: re-tested — `xqzzy`, `masterpiece`, `sunset light` and `--json` -> 找不到 with 這只代表資料集中沒有，不代表標籤不存在.
- 8: re-tested — `check 'valentine'\''s_day'` -> 確認 `valentine`, exit 0, also with `--json`; `check 'neon_light'` and `check 'xqzzy'` -> 候選 and
  找不到, exit 1. `check` alone, `check --json` and `check --json --` -> usage, exit 2, the last two as JSON. The usage text shows the new form
  `'valentine'\''s_day'`.
- 9: re-tested — text search only, following SKILL.md. `"\\m/"`, the doubled form that step 5 now gives, finds the `anime_tag` of one entry in
  `visual-basics-pose.jsonl` (line 253); `"\m/"` finds nothing, so the new sentence is needed. `"\\o/"` and `"\\||/"` are found too.
  By reading: `dappled_sunlight` 確認; `flat_gaze` 確認 (`jitome`); `valentine's_day` 確認 (`valentine`); `neon_light` 候選 (`neon_lights`); `xqzzy`
  找不到; 貓耳 -> `cat_ears`; 浮世繪 -> ek-006463 with its style record. `check` gave the same result for the eight tags compared.
  Run 3 of flow B did the same with an AI.
- 10: re-tested — all README lookup examples ran as written, `check 'jitome' 'cat ears' '>:)'` -> three 確認, exit 0, and the two new README
  forms (`'valentine'\''s_day'`; `--json -- '--foo'`) work; so does the SKILL.md form with `CLAUDE_SKILL_DIR`. In a separate clone with the
  repository's downloaded sources: `fetch` -> 來源檔案都是指定的版本, `rebuild` -> 11185 筆：新增 0 筆、變更 0 筆、移除 0 筆, no file changed. `correct jitome` to 鄙視眼 and a rebuild
  -> `show` gives 鄙視眼; undo and a rebuild -> the old name. After the undo `inputs/corrections.jsonl` holds the same 849 rows in another
  order, as the first run already noted; this is not from the fix. The other maintenance examples and a fresh download were not run again.
- A: re-tested — one data file damaged, then one removed, in a clone and in the skill folder alone; `check` with three tags and `search`, each with
  and without `--json`: 16 of 16 runs name the file, advise `pipeline.maintain rebuild` (clone) or 重新安裝或更新 plugin (copy), and exit with 2.
- B: re-tested — four new Claude Code conversations, model `claude-sonnet-5-6`, set up as in the first run. All were offered and used only
  `ekotoba:visual-lexicon`.
  - Run 1 (`dappled_sunlight`, `neon_light`, `xqzzy`): one `check`; 確認, 候選, 找不到; `neon_lights` 「不能直接當成同一個標籤」.
  - Run 2 (貓耳): `cat_ears`, with its sources.
  - Run 3, no Bash (the three tags and `\m/`): searched for `\\m/` and answered 確認; the other three as in run 1. It said 「我是直接搜尋資料檔，結果可能不完整，也沒有檢查檔案是否損壞」.
  - Run 4, new (`valentine's_day`, `\m/`, `neon_light`): the AI typed `check 'valentine'\''s_day' '\m/' 'neon_light' --json`, the new quoting, and gave each tag its result.
  - In runs 2 and 4 the CLI refused one call that used a shell variable; the AI then used the full path.
  - One run per prompt, one model. Streams: `conv2/r1.jsonl` to `conv2/r4.jsonl`.

Covering tests in the clone: `tests/test_cli_entry.py -k "check or tag"` 20 passed; `tests/test_plugin.py -k "without_scripts"` 14 passed. The full
suite was not run here. The dropped assertion only looked for the three labels in the no-command section; SKILL.md still has all three there.

A comparison of old and new answers over all entries was started and stopped at the coordinator's request; no result of it is used.
Nothing was written in the repository. New findings: none.
