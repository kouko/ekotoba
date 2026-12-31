# Integrated motif proposals — acceptance test evidence

Tried on 2026-12-31, in a clean copy of the project at 3388688.

## Setup and provenance

- Clean clone command: `git clone --shared /Users/kouko/GitHub/ekotoba /private/tmp/motif-acceptance-1231` completed exit 0.
- Checkout command: `git checkout --detach 3388688266de84af606214cdb6f334d433f695c3` completed exit 0. Full tested HEAD: 3388688266de84af606214cdb6f334d433f695c3.
- Read README installation/use sections. Loaded the actual checked-out motif-expansion SKILL.md and the visual-lexicon public entry; actual bin/ekotoba commands load and return dataset records (fresh-lookup.json). No plugin installation/cache update was authorized or performed. This is local source-skill instruction execution, not installed-host loading or cross-host dogfood.
- Focused command: `UV_CACHE_DIR=/private/tmp/ekotoba-uv-cache uv run --offline pytest tests/test_motif_expansion.py tests/test_character_design.py -q`. Captured output: `Using CPython 3.14.11`, `Creating virtual environment at: .venv`, `Installed 8 packages in 7ms`, then `60 passed in 1.15s`; exit 0. No full suite was run by this tester.
- `git status --short` after execution returned empty output; no source edits or commits by tester. Reports and supplemental artifacts exist only under /private/tmp/motif-acceptance-output/.
- Existing records were read from the clean clone at docs/loom/2026-12-31-motif-expansion-integrated-tension/evidence/: baseline-results.json (eight keyed outputs and captured lookups), phase1-results.json (four keyed intermediate outputs), final-results.json (eight cases array and shared lookup evidence), evals.json (fixed expectations), prompts-only.json (exact eight prompts), trigger-cases.json, trigger-results.json, evaluation-sanity.json. The sanity file only checks nonempty/crash text and routing agreement; it is not behavioral grading. No optional quantitative grading was conducted.
- Description routing contains 20/20 text judgments matching trigger-cases.json, not observed host activation. Phase 1 remains intermediate evidence, not proof of the later diagnostic implementation.
- Long recorded runs were reviewed for their public outputs and actual lookup records; the fresh matched pair supplements them. They are not timing measurements and no 10% performance tolerance or statistical improvement conclusion applies.
- Independent current-HEAD full-suite record was read at /Users/kouko/GitHub/ekotoba/.git/loom/suite-runs/97aa17996a8cce896a2abd094a12e7b416e43c68.json: command `uv run pytest`, head_sha 3388688266de84af606214cdb6f334d433f695c3, result pass, ran_at 2026-12-31T13:43:26.416599+00:00. Parent reported an earlier missing `.cache/wangjue520/danbooru_zh_dict.csv`, copied from an existing local source after SHA256 check 4e7b29976cb6c9b1831411c35a4cff7fd419f644fc3796f7a29384922b90f2e9. This tester read the final suite record but did not independently witness that cache-copy operation or the full suite. It is an environment prerequisite, not a motif regression.
- No user-owned role/character data was opened or edited. No migration/write compatibility claim follows from the clean clone. No approval-required external action, remote mutation, external model, or outbound message was attempted by this tester.
- Scope of verdicts: complete instruction-contract inspection plus sampled, actual public textual responses. Internal reasoning, exact operation causality and loop counts cannot be observed. These results do not prove image recognition, human audience response, historical correctness of generated combinations, or statistical model improvement. Old whole-character behavior already satisfies several new expectations; new instructions make the shared contract explicit.

## 1. 單類別與整體角色的所有候選共同考慮底座一致性、辨識、表現張力並附 reality rationale，粒度遵循請求；不再把品質拆成互斥三款，也不強制反差。完整檢查指令契約，實際輸出抽查兩種 scope 各一案。

- How I tried it: I read the complete current skill and the actual caller passages, then ran the focused tests. I inspected all three final red-umbrella alternatives and all three final category-furniture alternatives (one case per requested scope).
- What came back: Both have integrated concrete form, emphasis, and rationale per option; furniture uses easy maintenance and seating constraints, reporter uses garment/hair relationships. NEW-RED independently reproduces three integrated options.
- Evidence: final-results.json cases red-umbrella, category-furniture; fresh-trials.md NEW-RED; focused tests test_integrated_contract_and_self_check_are_shared_sections and test_retired_exclusive_lanes_are_absent_from_entry_and_callers.
- Verdict: works, within the textual contract and sampled public-output scope stated above.

## 2. 候選的具體不足會觸發內部局部修正與三維重檢，保留有效特徵及使用者已定條件；達標即回傳，無改善、條件衝突或跨出請求範圍時說明卡點，且不自行選案或推進階段。實際覆蓋可修正、已成立、無改善、條件衝突四種情況，各一案。

- How I tried it: I inspected final repair-cases (three supplied defects), eyepatch-retained (already sufficient), fixed-conflict, then actually executed the current instructions on STOP and SCOPE prompts.
- What came back: A adds an intrinsic diagonal relation; B preserves broad sleeve volume while addressing hand clearance; C subtracts competing red features. Eyepatch remains fixed. STOP retains the flat knot and reports lack of open features; fixed-conflict refuses to relax red/blue; SCOPE names missing body/movement evidence. These are observable public results. Internal drafting or loop counts were not observed.
- Evidence: final-results.json cases repair-cases, eyepatch-retained, fixed-conflict; fresh-trials.md STOP and SCOPE; test_repair_links_to_diagnostic_selection_inside_shared_loop.
- Verdict: works, within the textual contract and sampled public-output scope stated above.

## 3. 適用的開放探索具有可見的強度差異；放大修正有原案與推強試案的具體對照，縮回有具體衝突理由，後稿保留仍有效的特徵；樸素及嚴格限制下不被迫放大，也無固定倍率及格線。實際覆蓋開放探索與受限方向各一案。

- How I tried it: I inspected final red-umbrella and plain-limited; independently ran NEW-RED, including a concise original-versus-trial form comparison and a retreat reason.
- What came back: NEW-RED changes ordinary sleeve/umbrella-only identity into broad sleeve–narrow waist and high bun relationships; excessive bun/sleeve competition is the concrete retreat reason, retaining broad sleeves. Final plain-limited returns one ordinary outfit without exaggeration. This witnesses a public comparison artifact, not hidden rejected drafts.
- Evidence: fresh-trials.md NEW-RED items 1 and 3; final-results.json plain-limited; full current skill SELF-check and Diagnostic repair selection.
- Verdict: works, within the textual contract and sampled public-output scope stated above.

## 4. 雙流派、雙軸拆詞、visual-lexicon 雙軌召回與抽樣、來源及標籤誠實標記維持；舊三方向專屬的發散觸發改為服務候選發散，不重設曼陀羅填量或 VS 機率規則。非視覺與單類別請求不被整體角色檢查誤擋，詞庫不可用時誠實回報；實際覆蓋非視覺、單類別及不可用情況各一案。

- How I tried it: I read both entry streams, axes, recall, Mandala and VS instructions; inspected nonvisual, category-furniture and unavailable (one case each); ran actual clean-copy record, balanced and sampling commands.
- What came back: Existing Mandala first-thought exclusions and VS probability descriptions remain unchanged. Category/nonvisual proposals stay at requested grain. Unavailable explicitly says no lookup/sampling/web ran; terms/tags remain unconfirmed, without claiming absence. This case is an actual instructed no-tool boundary, not proof of a broken backend recovery.
- Evidence: fresh-lookup.json all seven actual commands (exit 0); final-results.json nonvisual, category-furniture, unavailable; test_motif_expansion_includes_mandala_and_random_sampling, test_no_fabricated_tags and test_whole_character_unavailable_fallback.
- Verdict: works, within the textual contract and sampled public-output scope stated above.

## 5. 同一大正女記者 brief 的紅傘方向修改前後有實際提案對照，修改後保留紅傘，並在文字中提出移除傘後仍可辨識的造型關係；眼罩方向另有一案確認既有有效特徵未被不必要的放大或修正取消。文字行為證據不冒充實際圖像辨識或保證創作品質。

- How I tried it: I read actual old-skill.md and retained old/new outputs, then executed one fresh OLD-RED and one fresh NEW-RED with the exact same prompt and clean-copy vocabulary; inspected final eyepatch-retained.
- What came back: Every fresh red-umbrella option retains the umbrella and supplies a non-prop garment/hair relationship. The old whole-character contract already produced this too, so the comparison establishes retained capability and clearer explicit repair contracts, not a causal quality improvement. Eyepatch, purple hakama, black haori/scarlet lining and original silhouette are retained in the supplied text. No image was generated or examined.
- Evidence: fresh-trials.md OLD-RED and NEW-RED; baseline-results.json red-umbrella; final-results.json red-umbrella and eyepatch-retained.
- Verdict: works, within the textual contract and sampled public-output scope stated above.

## UI-1. 要求單類別或整體角色靈感時，收到符合粒度的多個整合候選，各附具體特徵、表現重點與可信理由。

- How I tried it: I inspected final red-umbrella and category-furniture, then generated NEW-RED.
- What came back: Three concrete alternatives per case, each with rationale; no isolated correctness/symbolism/contrast lanes.
- Evidence: Acceptance 1 evidence above; final-results.json category-furniture.
- Verdict: works, within the textual contract and sampled public-output scope stated above.

## UI-2. 開放視覺探索時，候選有具體形體與強度差異；有用的放大試案與原案比較。

- How I tried it: I generated NEW-RED against current skill and reviewed its returned form differences.
- What came back: Horizontal sleeve mass, continuous vertical body, and high bun/expanded sleeve relationships differ materially. Stronger trial describes shape rather than only bolder adjectives.
- Evidence: fresh-trials.md NEW-RED items 1–3.
- Verdict: works, within the textual contract and sampled public-output scope stated above.

## UI-3. 弱案先修正開放特徵；後續簡化保留有效特徵。

- How I tried it: I inspected the three final supplied repairs and generated a new stronger/retained relation comparison.
- What came back: Repair B does not normalize away broad sleeves; C reduces clutter. NEW-RED reduces competing bun volume while retaining broad sleeve emphasis. Public outputs show preservation; private recheck mechanics remain unobservable.
- Evidence: final-results.json repair-cases; fresh-trials.md NEW-RED item 3.
- Verdict: works, within the textual contract and sampled public-output scope stated above.

## UI-4. 已成立、樸素、固定或嚴格受限方向維持限制，不強迫誇張或替角色決定下一階段。

- How I tried it: I inspected eyepatch-retained and plain-limited in full.
- What came back: Eyepatch changes only knot folds inside original outline; plain-limited returns one normal outfit without identity embellishment or a compulsory menu.
- Evidence: final-results.json eyepatch-retained and plain-limited; phase1-results.json eyepatch-retained corroborates earlier boundary.
- Verdict: works, within the textual contract and sampled public-output scope stated above.

## UI-5. 固定條件衝突、無改善或超出結構／配色範圍時，保留原案並說明具體卡點。

- How I tried it: I inspected fixed-conflict and actually executed fresh STOP and SCOPE.
- What came back: Fixed red and blue requirements are not relaxed. STOP gives no cosmetic variants, retains original and identifies no remaining visible feature. SCOPE returns missing dimensions/movement data rather than guaranteeing construction.
- Evidence: fresh-trials.md STOP and SCOPE; final-results.json fixed-conflict.
- Verdict: works, within the textual contract and sampled public-output scope stated above.

## UI-6. 缺少會實質改變結果的資訊時，只詢問關鍵選擇；其餘使用既有上下文。

- How I tried it: I executed the current skill on the fresh MISSING prompt and compared with the eight supplied sufficiently contextualized prompts.
- What came back: One consequential question asks whether the requested material is whole-character, object, or behavioral principle. No era, palette, body, or questionnaire invented; supplied contextualized prompts proceed directly.
- Evidence: fresh-trials.md MISSING; prompts-only.json and all eight final-results.json cases.
- Verdict: works, within the textual contract and sampled public-output scope stated above.

## UI-7. 查詞／抽樣不可用或候選不足時，誠實揭露限制與未確認詞，不捏造標籤或查詢。

- How I tried it: I inspected the actual unavailable response and the actual final furniture lookup outputs.
- What came back: Unavailable accurately declines lookup under the supplied prohibition, still returns three integrated options with unconfirmed terms/tags. Furniture marks the wooden-chair entry unconfirmed, rejects pose/cabinet results as chair types and leaves historical geography unresolved.
- Evidence: final-results.json unavailable, category-furniture and lookup_evidence indices 7, 8, 9, 13. This does not claim a backend outage was induced or installed-host fallback exercised.
- Verdict: works, within the textual contract and sampled public-output scope stated above.

## UI-8. 局部類別或非視覺請求收到相應候選，不擴充整體角色要求或推進階段。

- How I tried it: I inspected all three nonvisual options and all three furniture options.
- What came back: Behavioral differences are care-before-verdict, evidence-enabling assistance, and correction responsibility. Chair options concern chair form/function only. No full body/palette or direction selection is added.
- Evidence: final-results.json nonvisual and category-furniture.
- Verdict: works, within the textual contract and sampled public-output scope stated above.

## UI-9. 於既有對話內查詢與修正，不新增進度介面、草稿檔、自動選案或存檔。

- How I tried it: I performed seven actual vocabulary commands and the fresh text responses; checked clean-copy git status after the run.
- What came back: No progress-state interface, character file, save, or direction-selection action was introduced. git status --short returned no output. Only the ignored virtual environment was made by uv; evidence files are outside the clone.
- Evidence: fresh-lookup.json; fresh-trials.md; focused-test-output.txt and clean-copy status record below. This verifies this execution, not a universal absence of writes in every host.
- Verdict: works, within the textual contract and sampled public-output scope stated above.

## UI-10. 紅傘與眼罩案例保留指定特徵，提出造型關係並揭露文字檢查限制。

- How I tried it: I compared exact matched reporter prompts/outputs and reviewed retained eyepatch output.
- What came back: Both red-umbrella versions preserve supplied motif and describe non-prop shape relationships; eyepatch preserves fixed features. NEW-RED explicitly states no unseen image has passed a silhouette or audience-recognition test.
- Evidence: fresh-trials.md OLD-RED and NEW-RED; final-results.json eyepatch-retained.
- Verdict: works, within the textual contract and sampled public-output scope stated above.

## Decisions, older problems, uncovered programs and skipped steps

No important finding was dismissed or left unfixed. No observed failure requires a source repair. No older functional defect was reproduced. Changed artifacts are skill instructions, tests, caller wording, README and metadata rather than a new executable program. Focused automated checks exercise structural/delegation contracts; retained actual instruction-execution attempts exercise public prose behavior. The plan Risks and intent Constraints contain no skipped-by-instruction record. Full package testing belongs to the parent station and its passing record is cited above. Optional numerical grading, image tests and installed-host dogfood were not claimed or substituted with routing tests.

