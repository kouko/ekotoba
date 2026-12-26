# Theme lookup and lookup of several ideas at once — plan
intent: 2026-12-27-theme-and-multi-idea-lookup@0f57272
spec: docs/loom/2026-12-27-theme-and-multi-idea-lookup/spec.md@eb6f817
charter: 1.1

## Task DAG

The command comes first, because the skill instructions call it.

### Wave 0 — the command

**W0-01 Look up several ideas with `find`**  after: none  acceptance: 5, 6, 7, 9, 10, 11, 13
- Files: plugin/skills/visual-lexicon/ekotoba/cli.py, tests/test_cli_search.py
- Test: A5 positive: ideas-in-order; boundary: five-at-most. A6 positive: phrasings-merged; boundary: word-once. A7 positive: unmatched; negative: no-candidate. A9 positive: stored-tag; negative: tagless. A10 positive: forty-ideas; boundary: single. A11 positive: copied-folder; negative: damaged-data. A13 positive: outputs-equal; boundary: usage-only.
- Risk: REQ-5 to REQ-7, REQ-9 to REQ-11, REQ-13. Entry `ekotoba.cli.main`. Reuses `_match` and its order; existing search cases stay and coverage widens. agent-decided: speed and old outputs are measured once on a sample, not kept as tests.

### Wave 1 — the instructions

**W1-01 Theme, variants and ideas in the skill instructions**  after: W0-01  acceptance: 1, 2, 3, 4, 8, 12, 14, 15
- Files: plugin/skills/visual-lexicon/SKILL.md, README.md, tests/test_plugin.py
- Test: A1 positive: cafe-menu; negative: no-match. A2 positive: grouped; boundary: one-category. A3 positive: compact; boundary: more. A4 positive: judgement; negative: omitted. A8 positive: part-named; negative: full-match. A12 positive: files-only; negative: unreadable. A14 positive: dimensions; boundary: other-theme. A15 positive: variants; negative: absent-word.
- Risk: REQ-1 to REQ-4, REQ-8, REQ-12, REQ-14, REQ-15. Instruction behaviour is tried by a cold agent, since a text match proves nothing; existing tests already run every example command and the file searches (agent-decided).

## Simplicity check
- Edit README.md once, in W1-01 — taken
- Add no new permanent test for the instructions; only add `find` to the expected commands in `tests/test_plugin.py` — taken

## Questions asked
① — what — 你直接問「咖啡店有哪些相關的詞」時，希望看到哪一種結果？
① — what — 這樣切可以嗎？
② — behaviour — 這樣對嗎？
② — behaviour — 要照這樣加進這次嗎？

## Risks
1. A theme answer depends on the AI model, so its words differ between runs; the tests check form and dataset membership, not one fixed list.
2. `SKILL.md` grows; new steps must not weaken the rule against tags from memory.
