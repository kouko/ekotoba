# Acceptance report

1. Bow carrier dimension + anchor + restraint, no whole-object multiplier — pass (dogfood.md; diagnostic size-first row rewritten).
2. Hat and pattern restraint omitted under natural anchors — pass (dogfood.md; cited pilot).
3. Depth tiers distinguishable, volumetric records depth landmark — pass (dogfood.md; cited three-image pilot).
4. Dimension reference on-demand, own-suggestion marking, not in skill body — pass.
5. Full test suite — 1208 passed, 73 skipped, 1 failed:
   tests/test_real_dataset.py::test_a_dropped_minor_text_is_present_in_its_entry
   fails on a missing gitignored dataset cache file
   (.cache/wangjue520/danbooru_zh_dict.csv) absent from a fresh clone.
   Pre-existing environment gap, unrelated to this change (no dataset files touched).

Closing review: diff limited to motif-expansion body + new reference, one
recording paragraph each in appearance-design and costume-design, structure
tests, and loom/research docs. New runtime text is English. Undecided
proposals marked own suggestion. Overlap: costume four-axes merged to main
as #71 during this change; rebased onto it cleanly, no conflict. PR #70
touches appearance-design SKILL.md; merge order may need a small rebase in
that paragraph.
