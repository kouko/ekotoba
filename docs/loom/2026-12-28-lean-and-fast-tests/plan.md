# Lean tests for the shipped dataset, and a faster suite — plan
intent: 2026-12-28-lean-and-fast-tests@ff79591
charter: 1.1

## Current State Evidence
- Forward: `plugin/skills/visual-lexicon/ekotoba/cli.py` `main` loads and verifies the whole dataset on every call, 0.74 s measured; later work is 0 to 0.37 s.
- Reverse: `tests/test_real_dataset.py` `lookup`, and `main(..., root=built[1])` in `tests/test_inputs.py`, call it hundreds of times; the slow plugin tests do too.
- Error: `test_every_common_tag_has_an_outcome` reads `selection.jsonl` once per entry (255 of 308 s); with one read the same check takes 0.34 s.
- Data: entry ids never skip across snapshots: each old snapshot equals the current ids up to its highest one, so one id replaces it.
- Boundary: 4,519 rows of `inputs/dropped-claims.jsonl` record wrong texts; 14 still stand in their entry, from another field or source. `plugin/`, `pipeline/` and `inputs/` stay untouched.

## Task DAG

### Wave 0 — speed

**W0-01 Load a folder that does not change only once**  after: none  acceptance: 1
- Files: tests/conftest.py, tests/test_inputs.py, tests/test_real_dataset.py
- Test: A1 positive: full-suite-under-two-minutes; boundary: changed-or-other-folder-is-loaded-again.
- Risk: agent-decided: one conftest fixture wraps `ekotoba.cli.load`; it keeps only the shipped folder and registered built ones, without a local wiki. Product code untouched. Cases of `tests/test_inputs.py`, `tests/test_real_dataset.py` preserved.

### Wave 1 — one snapshot

**W1-01 Compare with one snapshot of today's dataset**  after: W0-01  acceptance: 2, 4
- Files: tests/test_real_dataset.py, tests/fixtures/
- Test: A2 positive: every-entry-keeps-id-tag-names-descriptions-count; negative: planted-loss-and-change-of-each-kind-named. A4 positive: one-snapshot-file; negative: no-reader-of-the-old-five.
- Risk: agent-decided: highest ids replace the old files where a test needs "older than". Cases of `tests/test_real_dataset.py` widened to every entry; earlier losses are no longer compared. One pure function returns the rows; the docstring tells how. Old exception tables go.

### Wave 2 — fewer tests

**W2-01 One check for wrong names, and no tests of single words**  after: W1-01  acceptance: 3, 5, 6, 7
- Files: tests/test_real_dataset.py, docs/loom/2026-12-28-lean-and-fast-tests/removed-tests.md
- Test: A3 positive: no-recorded-wrong-name-in-its-entry; negative: planted-wrong-name-named. A5 positive: each-removed-test-has-a-catcher; negative: uncaught-test-stays. A6 positive: docstring-states-rule; negative: checked-by-reading. A7 positive: rebuild-identical; negative: input-change-detected.
- Risk: agent-decided: one planted defect per kind; an uncaught test stays with a reason. Same key and language, any name field, `value` and `original`; the tables of wrong names join it. Cases of `tests/test_real_dataset.py` narrowed only with a catcher.

## Simplicity check
- One conftest fixture instead of edits in four test files — taken
- One pure snapshot function, no write mode, old exception tables deleted — taken
- One planted defect per kind instead of one per removed test, and no test about the docstring rule — taken

## Questions asked
① — what — 這是你要的範圍嗎？

## Risks
1. user-decided 2026-12-28: from now on, entries are added without tests for single words.
2. user-decided 2026-12-28: the new snapshot is made from today's dataset, so it cannot show an error that exists today, and a deliberate change of an old entry must update it.
3. A loader shared by tests could hide a command that changes the data in memory. Measured: six commands left entries and records unchanged; the boundary case keeps other folders uncached.
4. The two-minute limit depends on load by other work; acceptance measures it with no other heavy process running.
5. Other open branches edit `tests/test_real_dataset.py`; whichever merges later resolves the conflict and drops its own single-word tests.
