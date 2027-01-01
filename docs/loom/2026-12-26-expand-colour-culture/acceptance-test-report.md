# Acceptance Test Report
**Change**: a8ef334 fix(maintain): accept Korean readings and pool original name forms in the Names test
**Tried on**: 2558133fa2a0a2fe8c8bcc26382b8d77852bea26

## Summary
All acceptance criteria verified. The change allows Korean (ko) readings to be corrected via the `correct` command, and updates the Names test to pool both current and original name forms when checking for duplicates.

## Results by Criterion

| Line | Description | Verdict | Evidence |
|------|-------------|---------|----------|
| 1 | Korean readings accepted in `correct` command | works | `test_reading_correction_in_korean_is_accepted` passes; `correct COMBO readings --language ko --add ppalkan-saek` succeeds |
| 2 | Invalid readings language names valid ones | works | `test_readings_correction_in_an_unknown_language_names_the_valid_ones` passes; error message lists "zh、ja、ko" |
| 3 | Original name forms pooled in Names test | works | `names_given_twice` function updated to include `original` field; all 43 name-related tests pass |
| 4 | No regression in maintain commands | works | 80/80 maintain tests pass |
| 5 | No regression in build | works | 29/29 build tests pass |
| 6 | No regression in dataset validation | works | 123/123 real_dataset tests pass |

## New Data Discovered
- Korean (`ko`) is now part of `READING_LANGUAGES` and can be used for reading corrections
- The `names_given_twice` function now checks both `value` and `original` fields when detecting duplicate names
- The error message for invalid readings languages now lists: "zh、ja、ko"

## REVISION Items
None — all tests pass and no regressions found.

## Older Problems
None affected by this change.