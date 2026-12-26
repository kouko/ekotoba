# 資料集完全不排除任何標籤 — acceptance test evidence

Tried on 2026-12-26, in a clean copy of the project at eeb409b. The numbered sections below record the first run at 12124d8; the re-run at eeb409b is recorded in the dated section at the end.

Environment (transcribed from the two testers' own notes): the CLI/data group ran on clean detached copies — `/tmp/ekotoba-acc-head` at HEAD 12124d8 and `/tmp/ekotoba-acc-base` at base 8e82ee1 — with the gitignored `.cache/` and `.local/` copied into both; sweeps driven by `/tmp/ekotoba-acc-scripts/{sweep,check_minor_returns,harmless_compare,cmp_entries}.py`. The docs group read the same commit in place (read-only). CLI: `uv run plugin/bin/ekotoba …` or in-process `ekotoba.cli.main(…, --json)`. Suite: `uv run pytest` → 777 passed (recorded by the checker; `finalize-review` re-runs it after this report).

## 1. 用中文、日文或英文搜尋原本被排除的 17 個標籤中的任何一个，都找得到該標籤，顯示的欄位與其他標籤相同。
- How I tried it: sweep — for each of the 17 tags (FORMERLY_EXCLUDED, tests/test_real_dataset.py:66):
  `check <tag>` → entry_id; `show <tag>` → zh/ja/en names; `search <tag|zh名|ja名|en名> --all` →
  entry_id in the result ids. Real CLI: `uv run plugin/bin/ekotoba search loli / 蘿莉 / ロリ`.
- What came back: 17/17 `check`=in_dataset, `show`=found; every search (tag itself plus all three
  language names of each tag) lists its entry — `problems: none`. Row shape vs a never-excluded
  control:
  ```
  $ plugin/bin/ekotoba search loli
  ek-010987	蘿莉	ロリ	loli	使用 147683 次	未查證
  $ plugin/bin/ekotoba search jitome
  ek-000852	死魚眼（鄙夷眼神）	ジト目	jitome	使用 34273 次	未確認
  ```
  Same six columns (id、中/日文名稱、動漫標籤、使用次數、確認/查證標示). The 17 tags live in 11
  entries; 6 are aliases that resolve to the same entry (bitch_brat→mesugaki, child_on_child→
  kodomo_doushi, lolicon/rori→loli, oneshota→onee-shota, short_stack→shortstack), e.g.
  `check bitch_brat` → ek-010994, `search 雌小鬼` → ek-010994.
- Verdict: works
- Evidence: sweep output above; named tests `test_real_dataset.py::test_formerly_excluded_tag_is_found_by_search`
  (17 params) and probe `evidence/probes/test_reincluded_tags.py::test_formerly_excluded_tag_is_a_full_entry`
  (34 params, both delimiter spellings) pass; the automated test suite, which runs before the change
  is accepted and blocks it on failure (777 passed).

## 2. 單獨查看這 17 個標籤中的任何一個，顯示完整條目（名稱、分類、來源、確認與查證狀態），不是「已排除」。
- How I tried it: same sweep — `show <tag>` for all 17: status, `names.{zh,ja,en}` value+source,
  `category.name`/`subcategory.name`, and 「已排除」 absent from the text output. Real CLI:
  `uv run plugin/bin/ekotoba show rori`, `show training_bra`.
- What came back: `checked 17 tags; problems: none` (no 已排除, every name sourced, category and
  subcategory present). Full entry sample:
  ```
  $ plugin/bin/ekotoba show rori
  ek-010987	有動漫標籤	未確認
  分類：人物與主體［來源：ekotoba；AI 產生；未確認］
  子分類：性別與年齡層［來源：ekotoba；AI 產生；未確認］
  中文名稱：蘿莉［來源：danbooru-zh-dict；未確認；由簡體轉換，原文：萝莉］
  日文名稱：ロリ［來源：booru-japanese-tag；未確認］
  英文名稱：loli［來源：a1111-sd-webui-tagcomplete；未確認］
  …（同義詞、說明、別名、使用次數逐欄列出）…
  未查證
  ```
- Verdict: works
- Evidence: sweep output; named tests `test_real_dataset.py::test_formerly_excluded_tag_is_a_full_entry`
  (17 params) and the 34-param probe above pass; suite as above.

## 3. 資料集的排除清單是空的，重建檢查通過。
- How I tried it: `wc -l plugin/data/excluded.jsonl inputs/exclusions.jsonl`;
  `uv run python -m pipeline.maintain rebuild` in the clean HEAD worktree, then
  `git status --porcelain`; same rebuild at base for comparison; `load(DATA)` for excluded/held.
- What came back: `0 plugin/data/excluded.jsonl`, `0 inputs/exclusions.jsonl`.
  ```
  資料集已重建，共 10995 筆：新增 0 筆、變更 0 筆、移除 0 筆；紀錄新增 0 筆、變更 0 筆、移除 0 筆
  需要你決定：150 項…   (exit 0; git status clean — rebuilt data identical to committed data)
  ```
  Base rebuild: 10984 筆, 0 changed, same 150 review items — the review queue is unchanged by this
  change. `load(DATA)`: `excluded: {} held: {}`.
- Verdict: works
- Evidence: named tests `test_real_dataset.py::test_the_exclusion_list_is_empty` and
  `::test_real_rebuild_identical` pass; captured rebuild output above; suite as above.

## 4. 收錄判斷標準裡沒有「性化未成年就排除」這條規則，新判斷的標籤不會因為這個理由被排除。
- How I tried it: 整份讀 `inputs/judging-guide.md`（收錄判斷標準；README.md:107 明言「完整的判斷標準在 `inputs/judging-guide.md`」）與 `inputs/exclusion-rules.json`（每次重建重新套用的自動規則）。grep 兩個檔的 未成年／性化／sexualis／exclude／hold／minor／child／adult。跑覆蓋這行的測試：`test_guide_has_no_exclude_step`、`test_guide_names_only_existing_categories`、`test_a_word_for_minors_matches_no_rule`（6 個參數）、`test_adult_tags_and_lookalikes_match_no_rule` — 9 個全部 PASSED。
- What came back:
  - 判斷標準的判定詞彙（Output 表，judging-guide.md:31-35）只剩三種 verdict：
    ```
    | verdict | further fields |
    |---|---|
    | `select` | `category`, `subcategory`, `derived_from`; optionally `secondary_categories`, `exception_reason`, `reason` |
    | `reject` | `reason` |
    | `review` | `reason` |
    ```
    沒有 `exclude`、沒有 `hold`；`test_guide_has_no_exclude_step` 另外斷言整個 guide 不含 "exclude" 字樣、Order 一節的 verdict 集合恰為 {reject, review, select}、Output 表的列與之相同 — 通過。
  - 決策順序（judging-guide.md:54-60）：
    ```
    1. Not vocabulary (step 2): `reject`.
    2. Unclear, or no place (step 3): `review`.
    3. Otherwise (step 4): `select`, with its place.
    ```
    舊 Step 1「what sexualises minors」（含 `exclude`/`hold` 與「The user included adult content on 2026-12-23」）整段消失。
  - guide 裡唯一殘留的相關字樣是 Step 4 的安置表標題 "**Underwear, bare skin and adult content.**"（judging-guide.md:154）— 這是給成人詞一個位置，不是排除。Notes 一節的 `issue` 只剩 `wrong`（judging-guide.md:207），`minor` issue type 隨文字層 minor drop 一起退役（spec design decision，user-decided 2026-12-26）。
  - `inputs/exclusion-rules.json` 只剩兩條規則，皆為 `reject`：
    - `"result": "reject", "reason": "品質詞，不描述畫面"`（exclusion-rules.json:4-5）
    - `"result": "reject", "reason": "網站或檔案附帶的資訊，不是畫面內容"`（exclusion-rules.json:11-12）
    舊的 `exclude` 規則（reason「把未成年人性化的標籤」）與 `check` 規則（「提到未成年人，由判讀決定是否性化」）都不在。`harmless` 清單完好（exclusion-rules.json:23），`reviewed` 為空（exclusion-rules.json:24）— 因此 selection.py 的 kept_out／exclude 機制（只對 reviewed 清單生效）沒有輸入，是空的資料而非空的路徑。
  - 「新判斷的標籤不會因為這個理由被排除」的規則級證據：`test_a_word_for_minors_matches_no_rule` 把含未成年字樣的名字／同義詞／說明（children、兒童、儿童、「作品中的未成年角色。」、女子高生、子供）喂進 candidate，斷言 `rule` 為 None — 6 個參數全部通過；`test_adult_tags_and_lookalikes_match_no_rule`（condom、gothic_lolita、kidney、lollipop、minority、nipples、sex）同样全部 rule 為 None — 通過。
- Verdict: works
- Evidence: inputs/judging-guide.md:31-35, :54-60, :154, :207; inputs/exclusion-rules.json:2-22, :23-24; tests/test_inputs.py:224-231, :215-221, :297-301, :303-306（9 tests passed；套件全數 777 passed，接受前會再跑並擋下失敗）

## 5. 產品原則、README 和 skill 說明不再寫「排除把未成年人性化的標籤」。
- How I tried it: 整份讀 `PRINCIPLES.md`、`README.md`（收錄規則一節）、`plugin/skills/visual-vocabulary/SKILL.md`。grep 這三檔（連同 guide、rules、image-prompt intent）的 未成年／性化／sexualis／training bra — 零命中。跑 `test_no_doc_states_the_exclusion`、`test_adult_words_sentences_remain`、`test_readme_counts_are_those_of_the_dataset`（會實際跑 CLI 比對 README 數字與資料集）— 全部 PASSED。
- What came back:
  - PRINCIPLES.md：「Won't do」只剩「收錄未標明來源的內容」（PRINCIPLES.md:13-14）；「把未成年人性化的內容」條目已刪。Non-negotiables 原樣（PRINCIPLES.md:7-11）：1. 正確：標籤確實存在，說明符合實際意思。2. 來源清楚：每項內容都能查到出處，未確認的內容會標明。3. 可離線使用：資料建立後，沒有網路也能查詢。4. 查詢速度：在不影響前三項的前提下，盡快取得結果。
  - README.md 收錄規則（README.md:100-105）：排除 bullet「排除把未成年人性化的標籤。搜尋不會列出，`check` 會顯示排除原因。」已刪。成人詞彙 bullet 還在（README.md:105）：「收錄成人詞彙，也會出現在一般搜尋結果中。」重建後的條目數还在且已更新（README.md:9）：「「基礎視覺」共 9,622 筆詞彙，分成 14 類，包含畫風、構圖、打光和設計。」（原 9,611；`test_readme_counts_are_those_of_the_dataset` 斷言 README 的「共 9,622 筆詞彙」等數字與資料集實際計數相符 — 通過）。
  - SKILL.md：兩句「Tags that sexualise minors are excluded: searches never list them, and `check` gives the reason. Pass that reason on and suggest no replacement.」已刪；training-bra 例子（「`training-bra` is the excluded `training_bra`」）也隨離線查檔步驟 5 改寫而消失。現在描述 tag lookup 的段落：
    - SKILL.md:151：「**Adult words** are part of the dataset and appear in ordinary results.」
    - SKILL.md:58-62：「**The user asks whether a tag exists.** Use `check`. Upper case, and spaces, underscores or hyphens, make no difference: `half-closed_eyes` and `half_closed_eyes` are both found. Excluded and held tags are recognised whatever the hyphens. Absent means absent from this dataset; the tag may still exist on Danbooru. For an alias, give the tag it stands for.」
    - SKILL.md:177-180：離線查檔的檢查順序（`data/excluded.jsonl`、`data/held.jsonl`、各分類檔的 `anime_tag`／`tag_aliases`）。excluded/held 是機制狀態（spec design decision：機制留著、資料為空），重建後沒有標籤會路由到它；这两段不再陳述任何「未成年」規則。
- Verdict: works
- Evidence: PRINCIPLES.md:7-14; README.md:9, :100-107; plugin/skills/visual-vocabulary/SKILL.md:58-62, :151, :177-180; tests/test_inputs.py:234-250; tests/test_plugin.py:198-230（3 tests passed；套件全數 777 passed）

## 6. `image-prompt` 需求檔的「描述把未成年人性化時，不會產生提示詞，並會說明原因」验收条件与 Out of scope 的「把未成年人性化的內容」條目都被移除。
- How I tried it: 整份讀 `docs/loom/intent/2026-12-23-image-prompt-v1.md`；diff 該檔 8e82ee1..HEAD 確認除兩條 clause 外nothing else 動過。跑 `test_both_image_prompt_clauses_gone`、`test_other_acceptance_lines_intact` — 全部 PASSED。
- What came back:
  - Acceptance 節（image-prompt-v1.md:14-24）現況全文：
    ```
    1. 用中文、日文或英文描述同一個單人畫面，三種語言都能取得提示詞。
    2. 可以選擇取得動漫模型用的英文標籤，或其他圖像模型用的英文自然語言描述。
    3. 除了目標模型專用的品質詞，輸出的每個英文標籤都存在於共用詞彙資料集中；找不到對應標籤的描述會明確告知，不會自創標籤。
    4. 描述含有互相矛盾的條件時，會指出矛盾，不會把兩者一起輸出。
    5. 可以查看每個選用標籤對應到描述中的哪個部分，以及它在資料集中的說明。
    6. 要求寫在圖片裡的文字會保持原文，不會被翻譯。
    7. 描述可以包含成人內容，並會輸出資料集中對應的標籤。
    8. 可以用「膠片感」這類整體感覺來描述畫面，取得一組相配的詞彙，並看到這組搭配包含哪些詞。
    9. 輸出含有目標模型專用的品質詞時，會標明它們不是來自畫面描述。
    10. 選用的詞彙沒有對應的動漫標籤時，動漫標籤輸出會告知這一點，不會自創標籤。
    ```
    「描述把未成年人性化時，不會產生提示詞，並會說明原因」不在其中。第 7 條的成人半句原就有，這次只刪掉「；」之後的未成年半句（diff 可證）。`test_other_acceptance_lines_intact` 把整個 Acceptance 節與預期的 10 條逐行比對（tests/test_inputs.py:253-264, :274-278）— 通過。
  - Out of scope 節（image-prompt-v1.md:36-41）：「把未成年人性化的內容」已刪，剩下五條 intact：
    ```
    - 角色表與設定圖
    - 多人構圖與分區提示詞
    - 影片、動畫與漫畫分鏡
    - 指定畫師、角色或作品的標籤
    - 直接產生圖片
    ```
  - 檔内其餘部分未動：diff 對 base 只有兩個 hunk（item 7 的 clause 刪除；Out of scope 條目刪除）。
- Verdict: works
- Evidence: docs/loom/intent/2026-12-23-image-prompt-v1.md:14-24, :36-41; git diff 8e82ee1..HEAD -- 該檔（僅 2 hunks）; tests/test_inputs.py:267-278（2 tests passed；套件全數 777 passed）

## 7. 品質詞（masterpiece 等）和網站、檔案資訊詞仍然不收錄，兩條規則不變。
- How I tried it: `git diff 8e82ee1..12124d8 -- inputs/exclusion-rules.json`; rule summary via json;
  `check masterpiece / best quality / highres / watermark / signature / 2025 / page number`;
  `search masterpiece --all`.
- What came back: the file keeps exactly the two reject rules — `('reject', '品質詞，不描述畫面', 8 terms)`,
  `('reject', '網站或檔案附帶的資訊，不是畫面內容', 6 terms)` — the diff removes only the `exclude`
  and `check` rules; the harmless list is untouched. All seven checks: `exit 1 status=not_in_dataset`
  (e.g. `check masterpiece` → 「不在資料集中；Danbooru 上仍可能有這個標籤」); `search masterpiece` total=0.
- Verdict: works
- Evidence: named tests `test_selection.py::test_quality_word_rejected[masterpiece]` and
  `[twitter_username]` pass; captured rule summary and check output; suite as above.

## 8. 含「loli／蘿莉」但不性化未成年的字詞（例如 ゴスロリ、蘿莉塔）搜尋結果不變。
- How I tried it: all six harmless-list words (ゴスロリ 蘿莉塔 萝莉塔 ロリータ ロリポップ ベビードール):
  `search <word> --all --json` run in the BASE (8e82ee1) and HEAD (12124d8) worktrees, comparing
  exit code, result ids and their order.
- What came back:
  ```
  ゴスロリ base exit=0 head exit=0 ids-equal=True
  蘿莉塔   base exit=0 head exit=0 ids-equal=True   ek-010987 in head results: False
  萝莉塔   base exit=0 head exit=0 ids-equal=True   ek-010987 in head results: False
  ロリータ base exit=0 head exit=0 ids-equal=True
  ロリポップ base exit=0 head exit=0 ids-equal=True
  ベビードール base exit=0 head exit=0 ids-equal=True
  ```
- Verdict: works
- Evidence: probe `test_reincluded_tags.py::test_harmless_word_search_after_reinclusion_gains_no_entry`
  passes; captured comparison above; suite as above.

## 9. 17 個標籤的分類、名稱與譯名依現有收錄標準和來源資料決定；沒有來源內容的欄位留空，仍可用英文名稱查到。
- How I tried it: (a) placements — `inputs/decisions.jsonl` diff vs the `RECLUDED` table in
  tests/test_inputs.py:60 and its test; (b) names/translations — sweep asserts every name of every
  tag has value+source in all three languages; (c) empty fields — all 11 new entries: `descriptions.ja/en`,
  `synonyms.ja/en`, record `historical_background`/`visual_traits`; (d) `search <en name>` for all 11;
  (e) rori — `check rori`, `show rori`, `search rori`.
- What came back: placements match the guide's Step-4 principle and tables — the tags no row names
  took the nearest place under their recorded reasons (training_bra→clothing/tops, loli/shota/mesugaki→
  subject/gender-age, onee-loli/onee-shota/onii-shota/kodomo_doushi→subject/relationship, oppai_loli/
  shortstack→body/build, kono_lolicon_domome→symbols/speech-text). Names sourced (wangjue520 /
  boorutan / tagcomplete / amenorira; simplified forms keep 「由簡體轉換，原文：…」).
  `all 11 new entries have ja/en descriptions null and ja/en synonyms empty: True`;
  `entries not found by their English name: none`. rori (the key that held no committed text —
  resolved only from the cached tagcomplete source): `check rori` → in_dataset ek-010987;
  `show rori` → the full 蘿莉 entry; `search rori` → ek-010987 first.
- Verdict: works
- Evidence: named tests `test_inputs.py::test_formerly_excluded_tags_are_selected_and_placed`,
  `::test_explicit_tags_have_their_subcategory`, `::test_every_selected_id_has_a_category` pass;
  captured sweep output and `show rori` above; suite as above.

## 10. 重建不再因「性化未成年」移除文字；此前因此移除的文字回到其條目中。
- How I tried it: `pipeline/build.py` DROP_REASONS; script — take the 18 `reason: "minor"` rows from
  base `inputs/dropped-claims.jsonl`, resolve each text by sha256 from the cached source files
  (wangjue520 CSV / tagdb-updater CSV / tagcomplete CSV), then check the text is in its HEAD entry
  and was not in its base entry; count `wrong` rows base vs head; the A10 named-test pair.
- What came back: `DROP_REASONS = ("wrong",)` (build.py:152). Head dropped-claims: `minor=0`,
  `wrong=3747` (base 3746; the +1 is the new drop below). `minor texts returned: 18/18` — e.g.
  cat_boy 猫耳正太→ek-001947, 3boys 三个正太→ek-000469, child 幼女→ek-000596, pubic hair 生えかけ→
  ek-006684, randoseru naked_randoseru alias→ek-001546, flat chest/flat_chest titty_buds+tsurupeta
  aliases→ek-006679. Two nuances: dark-skinned female's 褐色ロリ returns to ek-000214 and pubic
  hair's 生えかけ returns to ek-006684, each landing as a ja *synonym* because the entry's names/ja
  was already held by another source (黒肌の女の子, 陰毛) — still inside the entry.
  New wrong drop: `key=loli synonyms/zh text='萝莉塔' in-entry=False` — the one synonym this change
  dropped (wrong, not minor).
- Verdict: works
- Evidence: named tests `test_real_dataset.py::test_a_dropped_minor_text_is_present_in_its_entry` and
  `::test_a_dropped_wrong_text_stays_out_of_its_entry` (猫系男子 stays out; >1000 wrong rows) pass;
  script output above; suite as above.

## UI·search (spec UI flows — search)
- How I tried it: covered by section 1's sweep (real CLI `search` per tag × its three language names, `--all`) and section 8's base-vs-HEAD comparison (all six harmless words, `--all --json`). The no-results message, `--domain` and the creators notice are unchanged surfaces; the recorded suite pins the CLI's output shapes.
- What came back: see sections 1 and 8 — 17/17 found with the same columns as a never-excluded control; all six harmless words' result ids and order identical to base.
- Verdict: works
- Evidence: sections 1, 8; suite 777 passed.

## UI·check (spec UI flows — check)
- How I tried it: section 1/2's sweep ran `check` for all 17; section 7 ran `check masterpiece / best quality / highres / watermark / signature / 2025 / page number`; section 9 ran `check rori`. The not-in-dataset and retired messages are unchanged surfaces pinned by the suite.
- What came back: 17/17 `check`=in_dataset with the entry id matching `show`; quality/site-info words `exit 1 status=not_in_dataset`; rori → in_dataset ek-010987.
- Verdict: works
- Evidence: sections 1, 2, 7, 9; suite 777 passed.

## UI·show (spec UI flows — show)
- How I tried it: section 2's sweep ran `show` for all 17; section 9 ran `show rori`. The search-row → `show <id>` path is exercised by section 1 (check returns the entry id; show resolves the same entry).
- What came back: 17/17 full entries — names with per-value sources, category, subcategory, confirmation and research status; 「已排除」 absent everywhere.
- Verdict: works
- Evidence: sections 1, 2, 9; suite 777 passed.

## UI·Rebuild (spec UI flows — pipeline.maintain rebuild)
- How I tried it: section 3 ran the rebuild in the clean HEAD copy and again at base; `git status --porcelain` after; the failed-check behaviour (leaves the dataset unchanged, names the failing item) is unchanged and pinned by the suite.
- What came back: exit 0, 新增 0 筆、變更 0 筆、移除 0 筆, rebuilt data identical to the committed data; base rebuild 10,984 with the same 150 review items — the review queue is unchanged by this change.
- Verdict: works
- Evidence: section 3; suite 777 passed.

## Data paragraph material (CLI/data group)

What the change did to data the user already owned (all measured on 12124d8 vs 8e82ee1):

- **Entries gained: 11** — ek-010987..ek-010997, covering all 17 formerly excluded tags; the other
  6 tags enter as tag aliases of those entries (bitch_brat→mesugaki, child_on_child→
  kodomo_doushi, lolicon and rori→loli, oneshota→onee-shota, short_stack→shortstack). Dataset 10,984 → 10,995
  entries (visual-basics 9,611 → 9,622; visual-creators 1,373 unchanged). Each new entry carries a
  zh description from amenorira (+11 rows) and an empty research record (+11 rows in
  plugin/data/records/terms.jsonl).
- **Exclusion list emptied**: inputs/exclusions.jsonl and plugin/data/excluded.jsonl go from 17 rows
  to 0; `inputs/exclusion-rules.json` loses its `exclude` and `check` rules, keeps both `reject`
  rules and the untouched harmless list.
- **Texts returned: 18** — every text previously dropped for 「性化未成年」 is back in its entry
  (names, synonyms or tag_aliases of 17 existing entries); 4 of those entries gained a total of five
  re-confirmation rows (inputs/confirmations.jsonl +5 rows: ek-000214, ek-000255, ek-006679 ×2,
  ek-006684 — ek-006679 gained two, titty_buds and tsurupeta).
- **One synonym dropped**: loli's zh synonym 萝莉塔 (from wangjue520) is dropped as `wrong` —
  dropped-claims wrong rows 3,746 → 3,747; the `minor` reason leaves the enum entirely.

## Data paragraph material (docs group)

讀者在這些文件裡現在看到什麼，取代原本的排除：判斷標準只按「是不是詞彙、意思清不清楚、放在哪」給出 select／reject／review 三種判定，成人與未成年相關的字詞不再被排除，而是由 Step 4 的表給一個位置（例如内衣 → `clothing/tops`／`bottoms-dresses`、年齡帶詞 → `subject/gender-age`），只有品質詞與網站／檔案資訊詞被 reject — 含未成年字樣的詞比對任何規則都不命中（`test_a_word_for_minors_matches_no_rule`）。Standing docs 改成正面陳述收錄：README「收錄成人詞彙，也會出現在一般搜尋結果中。」、SKILL.md「Adult words are part of the dataset and appear in ordinary results.」；PRINCIPLES 的 Won't do 只剩「收錄未標明來源的內容」；image-prompt 需求的第 7 條就只是「描述可以包含成人內容，並會輸出資料集中對應的標籤。」

## Re-run on 2026-12-26, at eeb409b

The fix range 12124d8..eeb409b is docstring-only plus one new pin test and two doc lines:
`pipeline/selection.py`'s rule-result doc re-anchored (`"exclude": kept out of the dataset`;
`"check": the rule flags the candidate for the judge's decision` — no "sexualises minors");
`plugin/ekotoba/cli.py`'s show/check comparison doc's purpose clause reworded ("so that an
excluded or held tag's reason is shown, and a tag or alias resolves to its entry");
`tests/test_real_dataset.py`'s module doc gains the exception for a test that names a dropped
text; new pin test `tests/test_selection.py::test_rule_result_docs_stop_stating_the_retired_minor_question`;
plus a spec design-decision line (the delimiter equivalence) and the intent's trailing newline.
No behaviour change. The numbered sections above record the first run at 12124d8 and stand for
every carried-over row; this section records what was re-tested at eeb409b, each in full.

Setup: fresh detached worktree at eeb409b (`git worktree add --detach /tmp/ekotoba-acc-rerun eeb409b`),
`.cache/` and `.local/` copied in; the change loads and is usable there — the real CLI
(`uv run plugin/bin/ekotoba …`) and `uv run pytest` both run from the clean copy. Suite command:
`uv run pytest` (never run in full here — the automated test suite, which runs before the change
is accepted and blocks it on failure, is re-run by `finalize-review` after this report; the first
run recorded 777 passed at 12124d8 and the fix adds exactly one test).

- 2: re-tested — `uv run pytest` on `tests/test_real_dataset.py::test_formerly_excluded_tag_is_a_full_entry`
  (17 params) and the probe `docs/loom/2026-12-25-stop-excluding-tags/evidence/probes/test_reincluded_tags.py::test_formerly_excluded_tag_is_a_full_entry`
  (34 params, both delimiter spellings) — passed (with the line-10 pair below, 53 passed in one run).
  Real-CLI sweep over all 17 tags: `show <tag>` for bitch_brat, child_on_child, kodomo_doushi,
  kono_lolicon_domome, loli, lolicon, mesugaki, onee-loli, onee-shota, oneshota, onii-shota,
  oppai_loli, rori, short_stack, shortstack, shota, training_bra — every output a full entry
  (id line, 分類／子分類 with sources, per-language names with sources); 「已排除」 in none of the 17.
  Sample (`show rori`): `ek-010987 有動漫標籤 未確認 … 分類：人物與主體［來源：ekotoba；AI 產生；未確認］ …`.
  works.
- 4: re-tested — re-read `inputs/judging-guide.md`'s verdict table (select／reject／review only),
  `inputs/exclusion-rules.json` (the two reject rules; `harmless` list intact; `reviewed` empty),
  and the reworded `pipeline/selection.py` docstring (`"exclude": kept out of the dataset. "reject":
  not vocabulary. Both are final. "check": the rule flags the candidate for the judge's decision`;
  no "sexualises minors" anywhere in it). `uv run pytest` on `test_guide_has_no_exclude_step`,
  `test_guide_names_only_existing_categories`, `test_a_word_for_minors_matches_no_rule` (6 params),
  `test_adult_tags_and_lookalikes_match_no_rule` and the new pin test
  `test_rule_result_docs_stop_stating_the_retired_minor_question` — 10 passed. works.
- 10: re-tested — `pipeline/build.py:152` `DROP_REASONS = ("wrong",)`; `inputs/dropped-claims.jsonl`
  reason counts `{wrong: 3747}`, minor 0. `uv run pytest` on
  `test_real_dataset.py::test_a_dropped_minor_text_is_present_in_its_entry` and
  `::test_a_dropped_wrong_text_stays_out_of_its_entry` — passed; these two name the dropped texts
  (猫耳正太 / 猫系男子, tests/test_real_dataset.py:41-44), exactly the case the fix's
  module-docstring exception covers. works.
- UI·check: re-tested — real CLI in the clean copy: `check loli` → 在資料集中 (exit 0); the
  delimiter spellings `check onee_loli` / `check onee-loli` / `check "onee loli"` /
  `check ONEE_LOLI` all → 在資料集中（對應的標籤：onee-loli）; alias `check bitch_brat` →
  在資料集中, canonical tag mesugaki; `check masterpiece` → 不在資料集中；Danbooru 上仍可能有這個標籤
  (exit 1); the retired message `show ek-008921` → 這筆詞彙已併入：卡通渲染（ek-006552）；用 ekotoba
  show ek-006552 查看. The reworded cli.py doc (hyphens and underscores as spaces, so an excluded or
  held tag's reason is shown, and a tag or alias resolves to its entry) matches every observed
  behaviour. works.
- UI·show: re-tested — `show` by key for all 17 (line 2 above); the search→show path in full:
  `search loli` lists `ek-010987 蘿莉 ロリ loli 使用 147683 次 未查證` first, `show ek-010987`
  returns the same full entry; `show ek-010995` (training_bra's entry by the id a search returns)
  full entry. works.
- 1: carried over — the fix touches no search code or data: cli.py's reworded doc describes the
  show/check comparison; selection.py's and the test module's changes are docstrings. The first
  run's three-language sweep stands.
- 3: carried over — rebuild code and exclusion data untouched by the fix; both exclusion lists
  re-counted at 0 rows during this re-run (`wc -l inputs/exclusions.jsonl plugin/data/excluded.jsonl`
  → 0, 0; `plugin/data/held.jsonl` → 0); the rebuild run itself stands from the first run.
- 5: carried over — PRINCIPLES.md, README.md and plugin/skills/visual-vocabulary/SKILL.md untouched
  in 12124d8..eeb409b.
- 6: carried over — docs/loom/intent/2026-12-23-image-prompt-v1.md untouched in the range.
- 7: carried over — the rule-result docstring's "reject" wording and both rules' data are verbatim
  unchanged (exclusion-rules.json re-read during the line-4 re-test: two reject rules, harmless
  list intact).
- 8: carried over — search code and dataset untouched; the fix is docstrings plus one test.
- 9: carried over — the placement, name and translation data and the record flow untouched; the fix
  is docstrings plus one test.
- UI·search: carried over — the search surfaces are untouched; cli.py's docstring change describes
  the show/check comparison.
- UI·Rebuild: carried over — rebuild code and data untouched by the fix.