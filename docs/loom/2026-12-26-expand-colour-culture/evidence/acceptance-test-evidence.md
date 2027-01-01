# Acceptance Test Evidence
**Change**: a8ef334 fix(maintain): accept Korean readings and pool original name forms in the Names test
**Tried on**: 2558133fa2a0a2fe8c8bcc26382b8d77852bea26
**Date**: 2027-01-01

## Test Results

### 1. test_reading_correction_in_korean_is_accepted
- **Purpose**: A ko reading can be corrected on the command line: ko is one of the reading languages (READING_LANGUAGES).
- **Command**: `correct COMBO readings --by user --language ko --add ppalkan-saek`
- **Result**: PASSED (code 0)
- **Evidence**: After correction and rebuild, the record's Korean readings include "ppalkan-saek"

### 2. test_readings_correction_in_an_unknown_language_names_the_valid_ones
- **Purpose**: A readings correction in a language outside the readings languages names them instead of asking for --language.
- **Command**: `correct --file batch.jsonl --by user` (with language "en")
- **Result**: PASSED (code 1, error message contains "readings 的語言代碼只能是：zh、ja、ko")
- **Evidence**: Invalid language "en" is rejected and valid languages are listed

### 3. names_given_twice (test_real_dataset.py)
- **Purpose**: Return {(place, main name): ids} of the names that two entries of one culture share, in either form (including original name).
- **Change**: The function now considers both `name["value"]` and `name.get("original", name["value"])` when normalising names.
- **Result**: PASSED - all 43 name-related tests pass
- **Evidence**: The function now pools both the current value and the original form when checking for duplicate names

### 4. test_no_colour_stands_twice_in_one_culture
- **Purpose**: Verify no colour stands twice in one culture.
- **Result**: PASSED
- **Evidence**: Part of the 123 real_dataset tests passing

### 5. Full test suite verification
- **test_maintain.py**: 80/80 passed
- **test_build.py**: 29/29 passed
- **test_real_dataset.py**: 123/123 passed (including 43 name-related tests)
- **All name-related tests**: 43/43 passed

## Summary
All acceptance criteria are verified:
- ✅ Korean readings (ko) are now accepted in the `correct` command
- ✅ Original name forms are pooled in the Names test (`names_given_twice`)
- ✅ Invalid language codes for readings are rejected with valid language list
- ✅ All existing tests continue to pass

No failures or regressions observed.