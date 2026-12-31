# Fixed-check regression — independent acceptance evidence

Tried on 2027-01-01, in a clean copy of the project at 5013e9c.

## Setup and execution method

- Created the isolated clean copy with `git archive 5013e9cc1f6df27f582fd8cd5abca0a478fb9ab1 -o /private/tmp/ekotoba-fixed-check-acceptance/source.tar`, then extracted it there.
- Loaded public source `plugin/skills/character-design/SKILL.md`, its Stage 2 and recognition guidance; loaded `plugin/skills/appearance-design/SKILL.md` and the body/face-and-hair methods needed for the actual check-only execution.
- Executed the public Markdown workflows directly in the independent tester runtime. `fixed-check-runtime.md` records the concrete prompts, caller invocation, source-skill returns and caller reuse, not claimed CLI or external delegate output. No mock was used. No external installation/routing was tested.
- Inspected the complete 4904145..5013e9c skill diff to bound affected paths. No full package suite and no production edits.

## 4 / UI-14 — Missing checks and reuse

T1 supplied 13 immutable rows with decision marks, a fully fixed non-plain adult, and no existing results. Character-design named appearance-design in check-only mode. The actual return contained all three applicable results: face alone named jaw and eyelid forms and explicitly excluded glasses as sole carrier; same-white-shirt named unchanged face/hair carriers and compared alternatives of the same kind; the line check named concrete jaw, brow, hair forms and accounted for the fine round glasses.

T2 reused all applicable existing results and made no new appearance call or repeated recognition check. T3 exercised a genuinely ordinary fixed face: face-alone failed with a specific brow-end suggestion; leading-line failed with specific jaw/brow suggestions, retaining the supplied fixed values and marks. Same-white-shirt still passed using the distinctive fixed hair. No result was silently omitted.

The T1 table has SHA256 `ccbd3d5270058e57b65ca9874b04f9ae76275fb3bcb15637871788c39710b906`. It was passed unchanged; the result-only interface returned no replacement rows. Thus there is no copied/reformatted table to compare: all 13 original row strings and marks remained the input state. This is a preservation test of a no-write interface, not a saved-file rewrite test.

No alternative looks, motif call, sampling, vocabulary lookup, repair, save question or save occurred during these check-only executions. The tester's evidence files are the only new files.

## 7 / UI-15 / UI-16 — Short paths

T4 plain passerby with missing results skipped the appearance call and all six design checks. T5 local saved-character hair-length edit displayed old/new value and likewise skipped the new invocation. T5 deliberately did not request writing: the earlier committed file-diff acceptance evidence remains necessary for the full saved-file compatibility claim. This run establishes the newly changed invocation boundary only.

## UI-4 and open supporting rows

T6 tested stop at caller and public callee entry; both executed no checks. The caller retained the original state. T7 reused unchanged face/white-shirt results and skipped the open leading-line row instead of fabricating a result.

## File verification

Command: `python3 /private/tmp/ekotoba-fixed-check-acceptance/verify.py`

Raw output:

```text
Archived tracked files changed: []
Character directory created: False
T1 immutable supplied table SHA256: ccbd3d5270058e57b65ca9874b04f9ae76275fb3bcb15637871788c39710b906
T1 fixed row count: 13
PASS: no character writes and no source mutation; table retained as supplied, no replacement table returned.
```

The pre-run archive likewise contains no `characters/` directory. No real user data was read or changed. No approval-requiring operation, refused action, package installation, or outbound message was used.

## Carryover and limitations

The original committed report at 59f7f04 remains the source for unaffected workflow stages and rows. The new diff adds only the check-only entry and caller ownership/reuse/exception rules plus corresponding contract tests and plan text; it changes no save implementation, proposals, picture behavior or file format. Retain existing original evidence/outcomes including A8 not verified. This supplement does not establish installed automatic skill routing, image recognition, aesthetic quality, arbitrary legacy-file safety or cross-model generality.
