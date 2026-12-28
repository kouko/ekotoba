# 讓 add-words 支援 historical_background，並補齊眉型批次背景 — plan
intent: 2026-12-29-add-words-historical-background@abbb6f9
charter: 1.1

## Current State Evidence
<!-- each bullet ≤30 words (checker rule plan.field-caps) -->
- Forward: `pipeline/maintain.py` `_add_words` (335-518) parses names/visual_traits only; writes `field: "visual_traits"` research rows (484-496).
- Reverse: enrich path (430-453) adds missing `visual_traits` languages for existing keys; `historical_background` never checked.
- Error: pre-validation refuses bad rows before any write (356-389); `rebuild` failures after append leave partial state (506-515), known gap, out of scope.
- Data: `inputs/records/research.jsonl` holds 4,308 `historical_background` rows; `pipeline/records.py:515` emits the field.
- Boundary: 22 eyebrow keys touched by batches 1-2 (ek-015064..78 + ek-000359, ek-002533, ek-003624, ek-003789, ek-004715, ek-005382, ek-012012) all lack backgrounds.
- Constraint: `pipeline/records.py:496-498` requires zh/ja/en together once any background exists; all 1,436 background ids have three rows.

## Task DAG

**W1-01 add-words accepts optional historical_background and the skill documents it**  after: none  acceptance: 1, 2, 5
- Files: pipeline/maintain.py, tests/test_add_words.py, tests/test_add_words_adversarial.py, .agents/skills/enrich-lexicon/SKILL.md
- Test: A1 positive: new-key-background-lands-in-research-rows; negative: background-absent-batch-unchanged (existing add-words rows omit field); A1 negative: partial-language background refused before write. A2 positive: existing-key-missing-lang-enriched-only; boundary: existing-key-with-background-skipped-not-overwritten. A5 positive: existing test_enrich_lexicon_dev_skill_and_symlink extended with historical_background and forbidden-source asserts; negative: skill states two modes and stop conditions.
- Risk: agent-decided — mirror `visual_traits` handling (378-379, 484-496, 430-453, 437-439); one shared loop, no helper module (code-design §2/§4). Background must carry zh/ja/en non-empty, matching records.py:496-498. Anime-tag marking stays manual. Assert rows via `--no-rebuild`.

**W2-01 Backfill backgrounds for the 22 eyebrow keys**  after: W1-01  acceptance: 3, 4
- Files: inputs/ (all five jsonl via add-words), plugin/skills/visual-lexicon/data/
- Test: A3 positive: each sourced key has zh/ja/en background rows with allowed-source references (one-off query over inputs/records/research.jsonl, no new permanent test); negative: donmai-or-pixiv-reference-rejected (existing tests/test_records.py forbidden-host cases). A4 positive: full-suite-green-before-PR; negative: readme-count-matches-rebuilt-dataset (existing test_plugin.py::test_readme_counts_are_those_of_the_dataset).
- Risk: agent-decided — four parallel workers, disjoint key subsets (user request 2026-12-29), rows reuse canonical keys; text: historical origin or typical character image, source-gated; sourced get zh/ja/en, unsourced listed. add-words + pytest + one commit; README count via test.

## Simplicity check
- W1-01 and W1-02 merged into one task; skill edit is ~6 lines — taken
- Extend existing test_enrich_lexicon_dev_skill_and_symlink instead of a new test — taken
- Drop rebuild half of A1: assert research rows with `--no-rebuild`, records emission already covered — taken
- Fold background-absent check into existing add-words test rows — taken
- W2-01 drops new permanent tests and README.md from Files; existing tests cover the negative and count — taken
- One 22-key worker batch, one add-words run, one commit instead of two batches of 11 — taken

## Questions asked
① — what — 「讓 add-words 支援背景文化欄位，再幫這批補背景」（使用者原話，2026-12-29 確認）
① — what — 確認範圍限本分支批次觸及的 22 個 key；不覆蓋既有值；黑名單沿用 donmai.us/pixiv.net
① — what — 同輪回報的三個 add-words 缺口（假原子性、README 計數、anime_tag 標記）：僅於意圖 Out of scope 記錄，本次不修（使用者已知悉）
① — what — 「查得到可靠來源的眉型才補三語背景，查不到就留空並在報告列出 不過我覺得可以敘述一下眉型的典型角色形象」（2026-12-29 改寫驗收 3 並重新確認）
① — what — 「可以多開幾個 subagent 平行做嗎」（2026-12-29；W2-01 改為 4 個 worker 平行查不同 key）

## Risks
1. `rebuild` refusals surface after `add-words` appends (pipeline/maintain.py:506-515); batch 1 hit it via a danbooru URL. Mitigation: W1-01 documents forbidden sources; W2-01 worker pre-filtered; stash recovery proven. Known gap, not fixed here.
2. A backfill key may already carry a background from another source before the worker runs; `add-words` skip logic (A2 boundary) makes that a no-op, verified idempotent by rerun test.
3. pytest takes ~17 min full-suite; W1-01 runs `tests/test_add_words*.py` first, W2-01 runs the full `uv run pytest` once before the PR.
4. Anime-tag eyebrow keys may lack citable sources; W2-01 worker leaves those empty and lists them in the report, as acceptance 3 allows.
