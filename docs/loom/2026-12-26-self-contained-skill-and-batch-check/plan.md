# Self-contained lookup skill and batch tag check — plan
intent: 2026-12-26-self-contained-skill-and-batch-check@fcc0bf9
spec: docs/loom/2026-12-26-self-contained-skill-and-batch-check/spec.md@9421f0f
charter: 1.1

## Task DAG

The move comes first and changes no answer, so that any later difference comes from `check`.

### Wave 0 — the move

**W0-01 Move and rename the skill with its data, code and command**  after: none  acceptance: 1, 2, 10
- Files: plugin/, pipeline/maintain.py, pyproject.toml, README.md, inputs/records/guide.md, tests/
- Test: A1 positive: copied-folder-runs-every-command; negative: copied-folder-with-damaged-data-says-reinstall. A2 positive: data-tree-hash-equal; boundary: outputs-equal-to-d0cc7f1. A10 positive: build-target-is-the-lookup-data; negative: damaged-data-in-the-repository-says-rebuild.
- Risk: REQ-1, REQ-2, REQ-10. Entry stays `ekotoba.cli.main`. agent-decided: `git mv`, old paths removed. `cli.py` finds `.local` and `pipeline` three levels higher, by chained `.parent`. Existing tests, `tests/test_dataset.py` included, change paths only; coverage preserved.

### Wave 1 — the batch check

**W1-01 Check several tags with three results**  after: W0-01  acceptance: 3, 4, 5, 6, 7, 8, 9
- Files: plugin/skills/visual-lexicon/ekotoba/cli.py, plugin/skills/visual-lexicon/SKILL.md, README.md, tests/test_cli_entry.py, tests/test_cli_search.py, tests/test_plugin.py, tests/test_real_dataset.py
- Test: A3 positive: mixed-tags-in-order; boundary: repeated-tag. A4 positive: each-result; negative: no-tag-is-usage. A5 positive: alias; negative: tagless-name. A6 positive: near-spelling; boundary: five-at-most. A7 positive: unknown; negative: masterpiece. A8 positive: single; negative: single-unknown. A9 positive: files-named-exist; negative: no-program.
- Risk: REQ-3 to REQ-9. Entry `ekotoba.cli.main`. Rewrites the `check` cases of `tests/test_cli_entry.py` and `tests/test_real_dataset.py`: every query stays, answers take the new form, coverage widens. agent-decided: similarity 0.85, adjusted only on evidence from real tags.

## Simplicity check
- Compare the data and the outputs with `d0cc7f1` once instead of adding two permanent tests — taken
- Keep `test_real_rebuild_identical` and assert only that the build target is the lookup data — taken

## Questions asked
① — what — 這樣分三次可以嗎？
② — behaviour — 這樣對嗎？

## Risks
1. The colour-culture branch names old paths; its documents need the new ones after the merge. It holds no dataset change.
2. Installed copies of the plugin keep the old skill name until the plugin is updated.
