# Plan: 2026-12-30-fix-slow-and-brittle-input-tests

## Intent
`docs/loom/intent/2026-12-30-fix-slow-and-brittle-input-tests.md` (`kind: engineering`, `needs-design: no`).

## Questions asked
- Decision point ① — what — Confirmed fixing the slow `tests/test_inputs.py` reloads, removing the 6 one-off historical doc-wording tests, and loosening the historical-batch snapshot assertions, with automatic Ready PR creation authorized (merge still pending Decision point ③).

## Waves

### Wave 1
- **W1-01**: Update `tests/test_inputs.py` only:
  1. Add a module-level cache / `autouse` fixture monkeypatching `cli._load` so calls with `Path(root) == built[1]` and default `local_wiki` return a once-loaded `Dataset` (other `root` or `local_wiki` values delegate to the original `cli._load`). Do NOT patch `cli.load`, because `test_text_of_each_style_of_the_book_names_items_and_colours` mutates the object returned by `cli.load(built[1])`.
  2. Remove the 6 one-off historical doc-wording tests and their dedicated constants/helpers: `test_no_doc_states_the_exclusion`, `test_adult_words_sentences_remain`, `HIGHEST_COUNT`, `takes_the_highest_count`, `test_only_the_plain_sentence_states_the_highest_count`, `test_readme_takes_the_highest_count_of_the_lists`, `IMAGE_PROMPT_INTENT`, `IMAGE_PROMPT_ACCEPTANCE`, `test_both_image_prompt_clauses_gone`, `test_other_acceptance_lines_intact`.
  3. Loosen historical-batch snapshot assertions while preserving structural and integrity invariants:
     - `test_every_priority_camera_word_is_verified_or_explained`: `assert len(words) == 178` → `assert words`.
     - `test_variants_of_the_lolita_style_are_held_as_far_as_checked`: replace exact equality `== LOLITA_CHECKED` with subset `LOLITA_CHECKED <= ...`; remove negative assertions pinning `LOLITA_NAMED` unverified traits and `punk_lolita`/`hime_lolita` missing names; keep positive checked-names assertions.
     - `test_every_stylebook_style_is_decided`: `assert len(ids) == len(set(ids)) == 809` → `assert ids and len(ids) == len(set(ids))`.
     - `test_omitted_style_has_a_reason`: `assert len(omitted) == 5` → `assert omitted`.
     - `test_designer_whose_role_has_one_page_is_not_counted`: remove hardcoded `Gerrit Rietveld`/`Lilly Reich` unverified-state test.
     - `test_every_checked_link_joins_a_form_to_its_generic_word`: replace `assert len(links) == 19` and exact list equality with invariant checks (`assert links`, all `verified_by == "ai"`, expected `REGIONAL_FORMS` pairs are a subset of `links`, and `not left_out & {link[:2] for link in links}`).
     - `test_generic_word_shows_shared_look_differences_and_forms`: keep structural CLI output checks (`地區版本：`, `通用詞：`, `已查證`, ID links), remove the 4 hardcoded Chinese prose substring assertions on `regional:mirror_stand` (check `main(["show", stand], root=built[1]) == 0` and `"中文視覺特徵："` / `"地區版本："` presence instead).
     - `test_thatched_roof_shows_how_regions_differ`: keep `已查證` and `中文視覺特徵：` presence and non-empty `regional_outcomes("difference shown")`, remove the 5 hardcoded Chinese prose substrings and exact `== 4` / `== 2` counts.
  4. Verify `git diff --stat main -- plugin/ pipeline/ inputs/` is empty.
  5. Verify `uv run pytest -q tests/test_inputs.py` passes quickly and run `package-tests 2026-12-30-fix-slow-and-brittle-input-tests` to confirm the full suite passes well within 600 seconds.

## Risks
- If another test file outside `tests/test_inputs.py` turns out to be slow when running the full suite, escalate and re-plan.
