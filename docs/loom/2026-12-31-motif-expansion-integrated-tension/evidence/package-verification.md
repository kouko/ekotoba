# Package verification and environment recovery

Functional target: 3388688266de84af606214cdb6f334d433f695c3
Command: `UV_CACHE_DIR=/private/tmp/ekotoba-uv-cache UV_OFFLINE=1 <installed-loom-code>/scripts/loom-python --ready package-tests 2026-12-31-motif-expansion-integrated-tension`
Configured complete suite: `uv run pytest`
Final command result: exit 0, `package-tests: passed; recorded .../suite-runs/97aa17996a8cce896a2abd094a12e7b416e43c68.json`
Functional content digest: `97aa17996a8cce896a2abd094a12e7b416e43c68`
Official record result: `pass`, target HEAD and command verified from the checker-generated record.

## Earlier prerequisite failure

The first complete run collected 1162 items and returned 1 failed, 1088 passed,
73 skipped. The only failure was
`tests/test_real_dataset.py::test_a_dropped_minor_text_is_present_in_its_entry`,
a FileNotFoundError for the ignored source snapshot
`.cache/wangjue520/danbooru_zh_dict.csv`.

The main repository already had that snapshot. Before copying it into this
worktree's ignored cache, its SHA-256 was checked against inputs/sources.json:
`4e7b29976cb6c9b1831411c35a4cff7fd419f644fc3796f7a29384922b90f2e9`.
The copied file was checked again. No source dataset, test, dependency declaration
or external download changed. The previously failing test then passed on its own.

The next complete suite passed, but sandbox permissions prevented the checker
from saving its official record to shared Git metadata. The same checker command
was rerun with the required metadata access and exited 0 with the saved pass.
The checker does not retain the successful suite's full stdout, so do not infer
final per-test or skip counts from the earlier failing run.

Focused motif/character checks also passed independently after each increment:
59 after the loop, 60 after the diagnostic selection. A fresh clean-copy
acceptance actor separately reported 60 focused checks passing.

## Trunk freshness

The final sync-trunk check ran with access to shared FETCH_HEAD and returned
up to date: target 3388688 already contains origin/main 052599e. No new commit
was added by that check. An earlier sandbox-only fetch warning is not used as
freshness evidence.
