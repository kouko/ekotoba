# Implementation and integration evidence

## Target and scope

Source implementation commits: `28e5305` (compatible motif scope) and `209bf21`
(four-stage caller). The original planning-only authorization was explicitly
extended by the user's implementation request and recorded in `df80f49`.
The user had already restated and confirmed the package-selection interaction;
no new implementation-only question was asked.

The worktree inherited earlier body-mark/template changes at `31a9d34` before
this change's first intent commit `05e6a16`. They were retained, not introduced
or rewritten by this change. Integration fetched and merged `origin/main`
`848ded8`, producing tested target `1664964e69a6fa4871f0564d471ed3c1cf036496`.
The trunk addition affects existing README/pipeline maintenance help, not the
character skill. No push, PR, merge to main or installed-plugin update ran.

## Focused checks

- Before source edits: `UV_CACHE_DIR=/private/tmp/ekotoba-uv-cache uv run pytest
  tests/test_character_design.py tests/test_motif_expansion.py` — 42 passed.
- Motif implementer: the motif-only file — 5 passed; `git diff --check` clean.
- Character implementer: both focused files — 42 passed; no new or weakened
  tests. The final readback fixed stage-dependent detail wording, selected-goal
  continuity and a leftover universal contrast-count rule inside existing
  components. There is no new executable behavior or prose-pin harness.
- Final source diff and link checks were followed by independent acceptance in
  clean copies; their concrete results are retained separately.

## Full package suite and environment recovery

The committed default command remains `uv run pytest`. Dependencies were
installed with `uv sync --locked` into this worktree's `.venv`; no global or
conda-base packages changed. The default uv cache was sandbox-denied, so runs
used a temporary uv cache.

The first complete suite on `1664964` reported **1 failed, 895 passed, 74
skipped**. The failure was a missing ignored input snapshot, not an assertion
failure in changed skills. The registered snapshot already existed in the
main local checkout. Before copying it into this worktree's ignored `.cache`,
its SHA-256 was checked against `inputs/sources.json`:
`4e7b29976cb6c9b1831411c35a4cff7fd419f644fc3796f7a29384922b90f2e9`.
No dataset, test, registry or external source was edited.

The previously failing case then passed with:
`UV_CACHE_DIR=/private/tmp/ekotoba-uv-cache uv run pytest
tests/test_real_dataset.py::test_a_dropped_minor_text_is_present_in_its_entry`.

A complete rerun passed its tests but exited 2 while saving suite evidence to
the shared Git metadata directory. The same checker command was repeated with
the required filesystem access, without changing content:

`UV_CACHE_DIR=/private/tmp/ekotoba-uv-cache <loom-code>/scripts/loom-python
--repair package-tests 2026-12-29-progressive-character-design`

Observed result: exit 0, `package-tests: passed; recorded ...`.
The stored record has `result: pass`, command `uv run pytest`, target
`1664964e69a6fa4871f0564d471ed3c1cf036496`, and content digest
`a8b27e4904d1ac05ed2d050b3e0685d01027290b`. The successful wrapper suppresses
per-case totals, so no final passed/skipped count is claimed. The initial
skips above are preserved; a successful suite exit is not evidence that every
optional snapshot-dependent case executed.

## Behavioral evidence and limits

- `old-responses.md`: fresh-context old-skill C1–C3 output, retained before edits.
- `new-responses.md` and `new-run-info.md`: separate fresh-context source runner,
  same user prompts and response boundaries. The runner executed local CLI
  lookups before late fixture steering, then regenerated the final responses
  under the unavailable-capability fixture. This limits the comparison to
  interaction and ownership. It is not equivalent capability execution, a
  vocabulary benchmark or an installed-host trial.
- `motif-before.md` and `motif-after.md`: implementer's same-context C7 examples,
  explicitly not independent blind evaluation.
- `adversary-responses.md` and `adversary-session.md`: six actual responses from
  an additional fresh-context native runner, independently judged by the
  adversary. No product defect was found, so no permanent program or case was
  kept; zero new test lines. The no-program reason is not a skipped attack.

Model profiles inherited the host; exact model identifiers, token counts and
comparable timing are unavailable. No outside-provider review was selected.
Textual process checks do not establish image recognition or aesthetic gains.

## Final upstream integration and acceptance target

Before formal review, a later fetch found upstream `fa0e6af`, the squash of
body-mark work already inherited by this branch. Sync first blocked on
uncommitted direct evidence, then correctly refused overlapping merge conflicts.
After committing evidence, an implementer resolved the two conflicts in the
character entry and the earlier change's plan, preserving upstream records and
the current four-stage source. The resulting merge is
`8ca9d2b78c693184c1a22ac7481b50c6d108d63f`.

`git diff 1664964..8ca9d2b -- plugin/skills/character-design
plugin/skills/motif-expansion tests/test_character_design.py
tests/test_motif_expansion.py` is empty. The only merge additions are the
previous change's acceptance records and its own package-test exception. That
exception is not an instruction to skip this change's tests. Focused tests on
the resolved content passed 42 cases; the complete checker command then passed
again at 8ca9d2b, recording digest
`a91e3825649637f8a2f90f4526d86728496f9af7`.

The final sync check returned up to date with upstream fa0e6af and added no
commit. Both acceptance testers checked out 8ca9d2b in their clean clones,
repeated setup/CLI smoke and independently confirmed source identity before
carrying over unaffected dialogue evidence. No adversarial program exists to
rerun, and no source scope widened, so the six unchanged-source attacks were
retained rather than redispatched. All seven Acceptance rows work; one of 18
UI rows remains not verified for actual autonomous two-round repair counting.
