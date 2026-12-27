# Removed tests of `tests/test_real_dataset.py`

Compared with commit 658b8c0, where this change starts: 26 test functions with 175
cases are gone and 9 with 23 cases are new, so the file went from 234 to 82 cases.
No new entry needs a test of its own; the docstring of the file says so.

## The checks that catch the errors now

| Short name | Test in `tests/test_real_dataset.py` | What it covers |
|---|---|---|
| snapshot | `test_no_entry_lost_or_changed_what_the_snapshot_holds` | Every entry: its category, subcategory, further places, tag, names, synonyms, aliases, search forms, descriptions and count, and the source's own text of a converted one. Each text is held with its field and language, so a lost one shows although another field spells the same. It now also fails when an entry **gains** one of them; before, only a loss, a change or a gained tag failed. |
| wrong names | `test_no_recorded_wrong_name_stands_in_its_entry` | All rows of `inputs/dropped-claims.jsonl`, `REFUTED`, `NAMES_OF_ANOTHER_THING` and `WRONG_NAMES`, each for its own entry, field and language; a wrong name is looked for in the names and synonyms of its language and in the tag aliases, which have none. Limit: it is not named in another language, in a search form, as the anime tag itself, or in another spelling, such as one with an extra space. Other languages and search forms stay out because 674 texts recorded as wrong in Japanese stand as Chinese names or synonyms of the same entry (not judged), such as `太師椅` for `design:taishi_chair`. The snapshot still fails in each of these cases. |
| search forms | `test_every_name_synonym_tag_and_alias_is_what_the_search_compares` | Every name, synonym, tag, alias and search form of every entry (167,157 spellings) matches its entry as a whole name or synonym. |
| rebuild | `test_real_rebuild_identical` | The shipped files equal what the inputs give. |
| small data | tests in `tests/test_cli_search.py`, `test_cli_entry.py`, `test_cli_styles.py` | Order of the results (`test_order_is_match_kind_then_count_then_id`), exact match, shown fields and marks (`test_empty_field_shown`). |

## How the defects were tried

P1 to P8 and K1 to K4 were planted in separate copies of the repository, by an
edit of the inputs and a rebuild. The old file, the new file, `tests/test_inputs.py`
and `tests/test_plugin.py` then ran on that copy. Without a defect all cases of
that run passed. P9 and P10 changed the search or the loaded data in memory, and
P11 is the negative test that stays in the file. Later, each single text of each
field that the snapshot holds was removed from its entry in memory: 349,292 trials,
and the comparison with the snapshot named the entry in all of them.

| Trial | Planted defect | Kept checks that failed |
|---|---|---|
| P1 | A synonym removed (`四股辮` of `quad_tails`), another gained (`jitome`) | snapshot |
| P2 | Wrong names back: `猫系男子` in `cat_boy`, `沙發床` in `couch` | wrong names, snapshot |
| P3 | The row that drops `猫系男子` deleted, so the name returns | snapshot |
| P4 | An unsourced Chinese name for `author:caroline_leaf` | the build refuses it as unconfirmed; `test_every_filled_core_field_is_confirmed` in `test_inputs.py` |
| P5 | An alias turned into a synonym (`newsboy_cap`), an alias gained (`igote`) | snapshot, `test_every_common_tag_has_an_outcome` |
| P6 | The tag of `hair:mullet` lost | snapshot, `test_every_common_tag_has_an_outcome`, `test_every_candidate_has_one_decision` in `test_inputs.py` |
| P7 | The record of the style scratchboard lost | `test_every_stylebook_style_is_decided` and three more in `test_inputs.py`, `test_readme_counts_are_those_of_the_dataset` in `test_plugin.py` |
| P8 | Texts marked as verified for three words that have none (`camera:freelensing`, `scheme:pentad`, `design:atomic_age_design`) | `test_each_page_behind_a_verified_text_has_a_quote_or_a_reason` in `test_inputs.py` |
| P9 | The search no longer compares Japanese synonyms | search forms (1,871 spellings named) |
| P10 | An exception of the wrong-name check is no longer needed | wrong names |
| P11 | Category, count, tag, name, synonym, alias, search form, description or original text changed, lost or gained (not every combination); an entry lost or added | `changed`, the comparison behind the snapshot check, in `test_each_kind_of_loss_or_change_is_named` |
| P12 | The spellings that the five older files held removed from every 97th of their entries, in memory (5,963 losses, tried in the acceptance test) | snapshot, each time |

## Removed tests

| Removed test | Cases | Kind of defect | Kept check | Trial |
|---|---|---|---|---|
| `test_former_entries_keep_id_and_tag` | 1 | entry or tag of the first 7,517 entries lost or changed | snapshot | P6, P11, P12 |
| `test_former_words_are_found_except_the_refuted_ones` | 1 | name, synonym, tag or alias of the first 7,517 entries lost | snapshot | P1, P11, P12 |
| `test_entries_from_before_the_design_words_keep_id_names_and_tag` | 1 | the same for the 9,591 entries before the design words | snapshot | P11, P12 |
| `test_entries_from_before_the_camera_words_keep_id_names_and_tag` | 1 | the same for the 10,995 entries before the camera words | snapshot | P11, P12 |
| `test_entries_from_before_the_hair_words_keep_id_names_and_tag` | 1 | the same for the 11,185 entries before the hair words | snapshot | P11, P12 |
| `test_entries_from_before_the_highest_counts_keep_names_descriptions_and_count` | 1 | the same for the 11,701 entries before the highest counts, and a description or count changed | snapshot | P11, P12 |
| `test_formerly_excluded_tag_is_a_full_entry` | 17 | entry, tag or name lost; place wrong; tag excluded again | snapshot; `test_formerly_excluded_tags_are_selected_and_placed` in `test_inputs.py`; `test_the_exclusion_list_is_empty` | P6, P11; the last two by reading |
| `test_formerly_excluded_tag_is_found_by_search` | 17 | name or tag lost, or missed by the search | snapshot, search forms | P1, P6, P9 |
| `test_jitome_by_name` | 4 | name lost, or missed by the search | snapshot, search forms | P1, P9 |
| `test_creator_is_found_by_the_name_in_the_style_texts` | 15 | name lost or missed; mark of the name changed | snapshot, search forms; the mark stays in `test_name_of_a_creator_keeps_its_mark` | P1, P9, K1 |
| `test_creator_without_a_sourced_chinese_name_has_none` | 1 | unsourced name gained | build check, snapshot | P4, P11 |
| `test_known_bad_names_absent` | 6 | wrong name back | wrong names | P2 |
| `test_unverified_style_without_chinese_name_is_found_in_english` | 1 | name gained; record lost; false mark; missing data not shown | snapshot; the tests named in P7 and P8; small data | P7, P8, P11; the display by reading |
| `test_supported_synonym_finds_blue_hour` | 1 | synonym lost or missed | snapshot, search forms; `test_supported_synonym_finds_its_word` in `test_inputs.py` | P1, P9 |
| `test_refuted_synonym_no_longer_finds_its_entry` | 6 | wrong name back | wrong names | P2 |
| `test_moved_name_finds_its_new_word` | 6 | name back in the entry it left, or lost in the new one | wrong names, snapshot | P1, P2 |
| `test_unverified_word_without_a_name_is_found_by_another` | 3 | name gained; false mark; missing data not shown | snapshot; the test named in P8; small data | P8, P11; the display by reading |
| `test_a_dropped_wrong_text_stays_out_of_its_entry` | 1 | dropped name back, or its row deleted | wrong names, snapshot | P2, P3 |
| `test_word_of_the_newer_lists_is_found_by_name` | 28 | name lost or missed; order of the results | snapshot, search forms, small data | P1, P9; the order by reading |
| `test_label_of_a_tag_list_that_names_another_look_is_not_shown` | 1 | wrong name back; right name lost | wrong names, snapshot | P1, P2 |
| `test_common_tag_that_the_oldest_list_lacks_is_found` | 4 | tag or alias lost; count changed | snapshot, `test_every_common_tag_has_an_outcome` | P5, P6, P11 |
| `test_word_of_a_rarer_tag_is_found_by_tag_and_by_name` | 13 | tag, alias or name lost or missed | snapshot, search forms | P1, P5, P6, P9 |
| `test_common_style_of_the_web_pages_is_found_by_each_name` | 41 | name lost or missed; order of the results | snapshot, search forms, small data | P1, P9; the order by reading |
| `test_open_hair_rings_and_folded_twintails_are_two_looks` | 1 | wrong name back; the two looks share their pages | wrong names, snapshot; the pages stay in `test_open_hair_rings_and_folded_twintails_rest_on_different_pages` | P1, P2 |
| `test_name_of_two_looks_shows_both` | 2 | name lost in one of two entries | snapshot, search forms | P1, P9 |
| `test_hair_word_without_a_chinese_name_is_found_in_english` | 1 | name gained; missing data not shown | snapshot, small data | P11; the display by reading |

Not caught any more: an error that already stood in the dataset when the snapshot
was first made, although an older file held the right text. None was known: the six
comparisons with the older files passed until they were removed.

Also not caught any more: a **new** entry that takes a name of an older one and comes
before it in the results. The snapshot fails when the entry is added, as for every
new entry, but it does not say that the two share a name.

## Tests of single words that stay

For K1 to K4 no other test failed at the time. Since then the snapshot holds the
places of a word too, so it also fails for K2 and K3 (tried in memory). It is made
again with every addition and does not say which place is right, so their tests stay.

| Test | Cases | Why it stays |
|---|---|---|
| `test_name_of_a_creator_keeps_its_mark` | 15 | K1: a name marked as checked without evidence (`艾爾吉`) failed only here. |
| `test_word_of_a_rarer_tag_stands_in_its_own_group` | 4 | K2: another subcategory for `hair_knot` failed here, and now in the snapshot too. |
| `test_art_deco_is_one_word_in_both_lists`, `test_picture_only_style_is_in_no_design_list` | 2 | K3: a further place lost or gained failed here, and now in the snapshot too. |
| `test_real_merged_id_names_successor` | 2 | K4: another successor, or none, for `ek-008921` failed only here. |
| `test_tag_narrower_than_its_word_is_unconfirmed` | 2 | The mark of a tag is held nowhere else, like that of a name (K1). Not tried on its own. |
| `test_hair_word_shows_its_tag_and_the_list_that_has_it` | 4 | The snapshot does not hold the source of a tag. A wrong source in the shipped files alone fails the rebuild test; one that the build itself gives would not. Not tried. |
| `test_open_hair_rings_and_folded_twintails_rest_on_different_pages` | 1 | Which pages stand behind which look is a judgement that no general check holds. A changed text or page fails the build until it is checked again; a wrong check would pass. |
| `test_a_rare_or_undecided_tag_is_not_collected`, `test_colour_names_wait_for_their_own_change`, `test_common_tags_that_are_no_vocabulary_are_not_collected` | 7 | They guard what must not be added. The snapshot is made again with every addition, so a wrong one would pass with the others. |
| `test_check_offers_near_spellings_but_no_unrelated_word` | 1 | The limit of similarity was set by real words that the small data lacks. |
| `test_a_dropped_minor_text_is_present_in_its_entry`, `test_wording_that_sexualises_minors_is_caught_in_a_camera_or_hair_word` | 5 | The first: the snapshot would fail too, but made again without the text it would pass; this test holds that the text is back. The second: the records and added entries that the check reads hold no such wording, so only this test shows that it would be found in these words. |

## What guards the places, and the parts that the snapshot does not hold

- **Category and further places**: the snapshot fails when one changes, the loader
  checks that the place exists and the rebuild test that it equals the inputs. A
  place that is wrong when the snapshot is made is caught only for the words named
  in `test_inputs.py` and in the tests above.
- **Record texts**: the build refuses a required text that differs from the one
  that was checked, or whose pages changed (tried on `hair_rings`).
- **The list a tag comes from**: the rebuild test, and the test named above.
