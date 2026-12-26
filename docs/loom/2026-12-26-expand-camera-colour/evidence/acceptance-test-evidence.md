# 擴充鏡頭、攝影技法與配色方法詞彙 — 驗收證據

Tried on 2026-12-26, in a clean copy of the project at ef81035.

Each section below reports how the acceptance line was tried and what came back. All five
lines were re-tested in fresh clean clones at HEAD ef81035 after the post-acceptance fix
commit (range 7a0f53c..ef81035), by three independent fresh-context acceptance testers.

## 1. 用中文、日文或英文都能查到常用的鏡頭與攝影技法，包括鏡頭與光學、對焦與景深、曝光與快門、濾鏡、光學瑕疵、底片與沖印、相機種類、特殊拍攝手法，例如長焦與長曝光。

- How I tried it: in a clean clone of the worktree at ef81035, ran `plugin/bin/ekotoba search`
  per family (each family at least 2 words, each word at least 2 languages), then
  `plugin/bin/ekotoba show` on each hit; counted the entries per family from
  `docs/loom/2026-12-26-expand-camera-colour/research/word-list.jsonl` and the dataset; ran
  the focused tests
  `uv run --offline pytest tests/test_real_dataset.py -k "camera_or_scheme_word_is_found_by_name or each_camera_group_holds_words or angle_family" -q`
  → 16 passed.
- What came back: every query's first hit was the target word itself, with the right
  id/language. Excerpt:
  `search 長焦` / `search 望遠レンズ` / `search telephoto lens` → `ek-011130 長焦鏡頭 望遠レンズ … 已查證`;
  `search 長曝光` / `search 長時間露光撮影` / `search long-exposure photography` →
  `ek-006600 長時間曝光攝影 長時間露光撮影 … 已查證`.
  `show` on 24 hits printed zh/ja/en names, historical background, visible traits (all
  three languages), sources with passages, and the 已查證 mark; two unverified words
  (ek-011092 移軸鏡頭, ek-011063 horizontal lens flare) visibly show 未查證 with no traits.
  Families: lenses 16, focus 15–16, exposure 21, filters 12, faults 23, film 50, cameras 25,
  techniques 44–45 (two word-list rows are held words whose entries live in scene.jsonl /
  pose.jsonl); `composition/lens` subcategory holds 138 entries.
- Evidence: the captured outputs are reproducible by the commands above;
  `plugin/data/visual-basics/composition.jsonl`; `tests/test_real_dataset.py:614-643`.

## 2. 用中文、日文或英文都能查到常用的配色方法與調色方式，例如分裂補色、三角配色與青橙色調。

- How I tried it: in the same clean clone ran `search` on 分裂補色 / 三角配色 / 青橙色調 by
  their zh, ja and en names and synonyms (`search 分裂補色`, `search スプリット・コンプリメンタリー配色`,
  `search split complementary color`, `search 三角配色`, `search トライアド配色`,
  `search triadic color scheme`, `search 青橙色調`, `search ティール&オレンジ`,
  `search Teal and Orange` …), then `show ek-011168`, `show ek-011176`, `show ek-011171`.
- What came back: all three words were found in all three languages, first hit = the word
  itself: `分裂補色 → ek-011168`, `三角配色 → ek-011176`, `青橙色調 → ek-011171`, all 已查證.
  `show` printed three-language names, historical background, visible traits and sourced
  passages (e.g. ek-011168 "畫面由三個色相組成：一個主色，加上色相環上其補色左右兩側的兩色……",
  4 sources incl. NBS LC987 and RMIT Colour Theory; ek-011176 "三個色相分布在色相環的三等分位置……",
  4 sources; ek-011171 "畫面以青綠與橙這兩種互補色調色……", 2 sources). Exit 0 for all.
- Evidence: `plugin/data/visual-basics/light-colour.jsonl` (ek-011168, ek-011171, ek-011176);
  `tests/test_real_dataset.py:614-635` (5 parameterised query cases, passed).

## 3. 選定的詞表都逐條檢查過：單張圖看得出效果、會有人用到、名稱有來源、也還沒收錄的詞都已收錄，其餘記下沒有收錄的原因；沒有中文或日文名稱時留空，仍可用英文查到。

- How I tried it: read-only python3 -I recount of every row of
  `research/list-review.jsonl`, `research/word-list.jsonl`, `research/priority-outcomes.jsonl`,
  `inputs/design-words.jsonl` and `inputs/selection.jsonl`; for all 87 words missing a zh or ja
  main name, ran `show <id>` and `search <name> --json --all` on every name/synonym they have
  (233 searches); re-checked the five colour-scheme words changed by the fix; ran the focused
  tests (`uv run pytest tests/test_real_dataset.py -k "every_row_of_the_chosen_lists_has_an_outcome or no_outcome_contradicts_a_name_or_another_list or every_name_of_the_word_list_is_held or held_word_is_not_added_twice or unverified_word_without_a_name_is_found_by_another or the_angle_family_uses_one_group_label"` → 8 passed).
- What came back: `list-review.jsonl` 2,461 rows — 243 added → 99 distinct words (all in the
  dataset), 563 already held → 176 ids (all exist), 1,655 left out — every one with a reason
  (141 distinct phrasings); `word-list.jsonl` 296 rows — 190 new (each exactly one dataset
  entry, no doubles), 106 held; 664 names/synonyms on new rows all carry source+url, origin
  non-AI. The fix is live: `search "dominant colour"` → ek-011154 rank 1 (NAER source);
  `search Pentadic` → ek-011162 rank 1; `show` prints both en names with sources; boundary
  test `tests/test_real_dataset.py:536` updated to Pentadic and passes. 87 words missing
  zh/ja all print （無資料）; 233/233 searches by existing names find the entry; 84/87 are
  reachable by an en name. The remaining 3 (ek-011150 camaieu, ek-011155 dominant_tone,
  ek-011158 faux_camaieu) have no English name in any source — reasons recorded at
  `research/priority-outcomes.jsonl:55-57` — consistent with the no-self-translation rule
  (spec Design decision; intent Constraints). 29/29 priority words lacking zh/ja have a
  recorded reason; angle group labels unified to `angles` (`test_the_angle_family_uses_one_group_label`).
- Evidence: `docs/loom/2026-12-26-expand-camera-colour/research/list-review.jsonl`,
  `word-list.jsonl`, `priority-outcomes.jsonl`; `inputs/design-words.jsonl:1668,:1677`;
  `plugin/data/visual-basics/light-colour.jsonl:152,:160`; `tests/test_real_dataset.py:536,646`;
  `tests/test_inputs.py:903`.
- Known limit: the five source term lists themselves are not in the repo (read from the web
  by research agents), so row-completeness of the lists cannot be independently recounted —
  the records are the evidence.

## 4. 標為常用的詞彙都查證過，可以查看看得見的特徵與來源依據，有可靠來源時也可以查看歷史背景；來源不足而無法查證的常用詞列出原因，並和其餘的詞一樣標為未查證。

- How I tried it: from `word-list.jsonl` took the 178 `priority: true` rows, resolved them via
  `inputs/selection.jsonl`, ran `show <id> --json` on all 178 and read `verified_by`,
  `visual_traits` (with references) and `historical_background`; cross-checked against
  `research/priority-outcomes.jsonl`; sampled 23 verified words from every family in text
  `show`; ran the focused tests
  `uv run pytest tests/test_inputs.py -k "priority_camera or verified_camera_word_without_background or priority_word_without_a_chinese_or_japanese_name"` (4 passed) and
  `tests/test_real_dataset.py -k "angle_family or unverified_word_without_a_name or each_camera_group"` (5 passed).
- What came back: 178 priority words — 173 CLI-verified, 5 unverified; 153 of the verified
  have historical background in all three languages; 20 have no background (三語 無資料,
  matching `no background` rows); traits never empty, references never missing; 29 priority
  words lacking zh/ja → 29 with a recorded reason. The 5 unverified: camera:advertising_photography
  (ek-011001), camera:press_photography (ek-011097), camera:spirit_photography (ek-011118),
  neon_palette (ek-006458, old word), scheme:dominant_color (ek-011154) — each has its reason
  in `priority-outcomes.jsonl`; the 4 new ones show 未查證 in search and show; neon_palette
  shows 未確認 (no record segment, pre-existing; see the report's open items).
  `show ek-011130`: 三語歷史背景 with 依據 1–4, 三語視覺特徵 with 依據 5–9, source passage
  "The principle upon which the Telephotographic lens is constructed …". `show ek-011176`
  (三角配色) likewise.
- Evidence: `docs/loom/2026-12-26-expand-camera-colour/research/priority-outcomes.jsonl`,
  `word-list.jsonl`; `tests/test_inputs.py:871-912`; `plugin/ekotoba/cli.py:228-229,555-578`.

## 5. 原有的詞彙擴充後仍然可以查到，編號不變；已經收錄的詞不會重複成兩筆。

- How I tried it: compared HEAD ef81035's `plugin/data` against a `git archive` of main
  6c00289 (the pre-change baseline): old ids present, names/synonyms/search forms/tags/
  categories per entry, duplicate ids, new ids above old max; replayed all 124,792 old
  spellings through `cli._match`; verified `tests/fixtures/before-camera.json` equals
  6c00289 (10,995 ids); checked the 106 held word-list rows; checked the 17 re-admitted tags
  (check/show identical); searched the spec-named words 長曝光/移軸/鏡頭光暈/即可拍/大遠景/特写 etc.;
  ran the focused tests (60 passed in `tests/test_real_dataset.py -k "…"`; duplicate tests
  in test_dataset/test_build/test_selection passed).
- What came back: old entries 10,995 → new 11,185; no old id missing; tags/categories
  unchanged; old ids gained 35 names + 134 synonyms; only two words each lost a
  refuted name group (ek-000675 大特写/大特寫, ek-001466 大远景/大遠景 — test-documented
  corrections); new ids ek-010998..ek-011187 all above old max ek-010997; no id on two
  lines; 106 held rows: none resolves into the new range; 124,792 old spellings: only those
  4 refuted spellings no longer match their own entry; 12 new one-spelling-two-senses
  overlaps (existing pattern: 2,970 before), old words all still findable; the 17
  re-admitted tags unchanged (check/show identical old vs new, records unchanged, all found
  by search in the new data); fix touched only light-colour.jsonl two lines + manifest hash.
- Evidence: `plugin/data/` vs `git show 6c00289:plugin/data`; `tests/fixtures/before-camera.json`;
  `tests/test_real_dataset.py:706-726,127-147`.

## Findings (non-blocking)

- nit — ek-011150 / ek-011155 / ek-011158 still have no English name, so English search
  misses them (`search "faux camaieu"` → 找不到; `search camaieu` → another entry 單色畫).
  Reasons recorded at `research/priority-outcomes.jsonl:55-57`; consistent with the
  no-self-translation rule. Fix only if a usable English source is later found.
- nit — ek-006458 霓虹配色 (old word, unverified) shows 未確認 not 未查證: it has no record
  segment (pre-existing, untouched by this change; reason recorded).
- nit — 8 shared-spelling overlaps between old and new senses (傻瓜相機, 大頭照, posterization,
  オーブ, orbs, ポートレート, 漫射光, 漸層) are not pinned in NAMES_WITH_TWO_SENSES; old words
  still findable, no held word gained a second entry.
- nit — 5 research-record rows have a double space between the two joined reason sentences
  (priority-outcomes.jsonl: camera:lensball_photography, muted_color, scheme:dominant_color,
  scheme:tone_in_tone, scheme:tone_on_tone); layout only.
