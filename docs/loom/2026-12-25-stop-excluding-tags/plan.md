# Stop excluding tags — plan
intent: 2026-12-25-stop-excluding-tags@194eadc
spec: docs/loom/2026-12-25-stop-excluding-tags/spec.md@83cb50c
charter: 1.1

## Task DAG

No code module changes (spec Design decision): every task below edits data,
criteria or docs. The README count is the rebuilt count: W2-01 runs in parallel
in its own worktree (user-decided, 2026-12-25) writing the expected count, and
the merge verifies it against W1-01's rebuild.

### Wave 1 — the dataset

**W1-01 Re-include the 17 tags**  after: none  acceptance: 1, 2, 3, 7, 8, 9
- Files: inputs/exclusion-rules.json, inputs/exclusions.jsonl, inputs/selection.jsonl, inputs/decisions.jsonl, plugin/data/, tests/test_inputs.py, tests/test_selection.py, tests/test_real_dataset.py
- Test: A1 positive: all-17-searchable; negative: uncollected-word-still-missing. A2 positive: check-loli-shows-entry; negative: unknown-word-reports-missing. A3 positive: exclusion-lists-empty; negative: selected-key-excluded-still-fails. A7 positive: quality-word-still-rejected; negative: harmless-word-not-rejected. A8 positive: gothloli-results-unchanged; negative: rebuild-diff-touches-only-the-17. A9 positive: 17-placed-by-the-guide; negative: nameless-key-is-named-at-build.
- Risk: SPEC REQ-1/2/3/7/8/9. Record partial — a full record run retires keys the new candidate list drops (A8). test_inputs.py's and test_selection.py's cases on the real exclude/check rules narrow to inclusion, as do test_real_dataset.py's exclusion and minor-wording cases.

### Wave 2 — the documents

**W2-01 The criteria and the docs stop stating the exclusion**  after: none  acceptance: 4, 5, 6
- Files: inputs/judging-guide.md, PRINCIPLES.md, README.md, plugin/skills/visual-vocabulary/SKILL.md, docs/loom/intent/2026-12-23-image-prompt-v1.md
- Test: A4 positive: guide-has-no-exclude-step; negative: guide-names-only-existing-categories. A5 positive: no-doc-states-the-exclusion; negative: adult-words-sentences-remain. A6 positive: both-image-prompt-clauses-gone; negative: other-acceptance-lines-intact.
- Risk: SPEC REQ-4/5/6. The guide's exclude row and check-rule paragraph, and SKILL.md's training-bra example, dangle with the removals (REQ-4/5); the minor note re-anchors inline. test_guide_names_only_existing_categories preserved; the README count is W1-01's rebuilt count.

### Wave 3 — the text-level drop retires

**W3-01 Retire the text-level minor drop**  after: W1-01, W2-01  acceptance: 10
- Files: pipeline/build.py, inputs/dropped-claims.jsonl, inputs/judging-guide.md, tests/test_real_dataset.py, plugin/data/
- Test: A10 positive: dropped-minor-text-is-present-after-rebuild; negative: wrong-reason-drops-still-applied.
- Risk: SPEC REQ-10 (supersedes the minor re-anchor below). build.py:411 validates reason against DROP_REASONS, so the 18 rows leave with the enum. The :98-99 comment goes stale. The implementer decides which of test_real_dataset.py's :195 assertions survive.

## Simplicity check
- Name only the two test files whose cases narrow instead of enumerating five — taken
- One reason for Risks#2 instead of two — taken
- Named files instead of umbrella directories in W1-01's Files — taken
- Two sentences of plan work in the DAG preamble instead of restating the spec — taken

## Questions asked
① — what — PRINCIPLES.md 的「Won't do：把未成年人性化的內容」怎麼處理：刪掉，還是換成別的说法？ (answer: 「好」 — 刪掉)
① — what — 未開工的 image-prompt 需求写了「描述把未成年人性化時，不會產生提示詞」：這次一起改，還是等那個需求確認時再改？ (answer: 「好」 — 這次一起改)
① — what — image-prompt 需求檔的 Out of scope 也有一條「把未成年人性化的內容」：這次一起刪，還是留著？ (answer: 「好」 — 一起刪)
② — behaviour — 这些都对吗？对的话我就写确认、提交 spec，接着做 plan。 (answer: 「對」)

## Risks
1. Fetch (network) or copy the main checkout's cache before rebuilding — neither `.cache` nor `.local` exists here — or the 17 keys resolve no names and the rebuild-backed tests skip silently; `rori`, holding no committed text, is most exposed.
2. A tag the Step-4 tables do not name goes to the nearest place under the principle, with a one-line reason at ③; `review` would drop it, but A1 requires all 17 findable. agent-decided.
3. New entries carry minor-wording names (蘿莉, ロリ, ショタ): the re-anchored test_real_dataset.py safeguard cases must pass or be re-anchored, and A1's three-language search must still hold.
4. The image-prompt intent stays open and unconfirmed; REQ-6 edits it without re-running ① — it carries no confirmation pin.