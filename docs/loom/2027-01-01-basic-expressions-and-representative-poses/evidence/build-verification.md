# Appearance implementation — build evidence

Date: 2027-01-01. Change: 2027-01-01-basic-expressions-and-representative-poses.
Branch base observed before integration: df5f27c3c9cc0e5792651e69682d79bca7fc830e.

## Handoff and scope

The saved second-tab conversation and its question-tool answers were inspected
before resuming. Existing user decisions were retained: a standalone conditional
catalogue, this round's locs/age/texture research, ordinary character files,
optional expressions/pose, text-only scope, and opening a PR after verification
while asking separately before merge. No source skill or installed cache was
updated outside this change's worktree.

An independent plan review identified missing caller paths, story-dependent
method text and underspecified acceptance coverage. The corrected plan passed
its fix verification before skill implementation started. Three stage callers
were subsequently discovered and migrated under the same method-ownership task.

## Focused observations

These checks ran on working-tree content subsequently committed under the
named task commit; they are not claims that the command ran after that commit.

| Task | Observed RED | Observed GREEN | Content commit |
|---|---|---|---|
| Head relationships | `uv run pytest tests/test_appearance_design.py -q`: 1 failed, 6 passed; missing coordination section | Same command: 7 passed | db07283 |
| Expression/pose ownership | `uv run pytest tests/test_appearance_design.py tests/test_character_design.py -q`: 2 failed, 51 passed; old/new method homes disagreed | Same command: 53 passed | b5839fb |
| Ordinary file contract | Same two-file command: 1 failed, 52 passed; representative-pose row missing | Same command: 53 passed | 809d173 |
| Catalogue | Appearance test file: 2 failed, 8 passed; catalogue and entry absent | Two-file command: 55 passed | 7beed5d |

The baseline two-file command also passed 51 cases before these additions.
The project environment was created through `uv`; the conda base environment
was not modified. `git diff --check` passed after each task. Structural checks
cover file/row/source-record integrity, not artistic quality or model behavior.

## Source and packaging boundaries

Runtime methods include their original public source locators and retained book
bibliography. Repository research records are development provenance rather than
installed runtime dependencies. New methods distinguish cited construction from
authored integration, and retain conditions and limits. Only the soft impression
currently has a two-source group; locs, age diversity and texture are construction
seeds, and single-source legacy clues remain explicitly limited.

Incoming benchmark reports were archived as supplied. Their reported tests,
measurements and broader recommendations were not reproduced by this build and
are not automatically adopted as runtime rules. The bounded expansion record
separates inspected practitioner guidance from unsupported emotional mappings.

The previous session described vocabulary lookup and Mandala too narrowly.
Current whole-character motif exploration permits early targeted lookup and
sampling; the category-specific Mandala recipe is not imposed as a mandatory
whole-character stage. The existing public shared-skill contract is unchanged.

## Confirmation metadata verification

The retained spec's `@53aa758` is the hash of its content with the
`confirmed-behavior:` line removed. It need not be a stored Git object. The
observed full fingerprint was 53aa758aa2fdacc5468d974ae4fd314fe2412b2b;
the intake check passed. A pre-build review nit based only on `git cat-file`
was dismissed using the checker's actual identity rule and this computation.

The intent's previous status/needs-design introducer lacked the exact reason in
its commit body. An independent diagnosis confirmed that a later message-only
repair could not change the introducer. Commit 2caa86d updates the reason to
include the already approved catalogue/research scope, pins the same confirmed
requirements and records the existing PR-opening authorization. The post-commit
intent repair check exited 0. Merge authorization was not added.

## Limits pending independent checks

Three complete candidates, exhaustive preservation of supplied fixed values and
decision marks, optional/skip/stop/save/handoff behavior, older-file continuation,
and three source mappings across face/hair/makeup require independent acceptance.
No image was generated and no audience-recognition effect was measured.

Post-task readback raised a possible loss of specific emotion-brow examples
when the old face table became a pointer to the expression method. A follow-up
dispatch resolver returned `execution-failed: no-legal-escalation` for an
inherited, unobservable profile. No retry of that task was made. The concern
remains for independent assessment; the retained expression method still has
basic and mixed-expression construction guidance. No substantive acceptance
failure has yet been established for that concern.

Integration, adversarial and acceptance results are recorded separately once
they actually run. This document alone does not certify delivery.

## Preserved incoming review evidence

The initial integration sync stopped because root `review_output.yaml` was
untracked. That change-specific pre-build review was moved unchanged to
`prebuild-spec-review.yaml` beside this record; SHA-256 before and after was
`578bd59292d018cb32d014494e59ca845fce2a56c57b1b6d12ec3a29c13075f6`. It remains the original review of its named older revision,
not a branch-end verdict. Its missing-Acceptance and mark-ambiguity findings
were corrected in the retained intent/spec; fresh fix verification found no
important remaining spec blocker. No untracked data was discarded.
