# Admit general tags by their highest count across the tag lists — plan
intent: 2026-12-27-count-tags-across-lists@9e68f42
spec: docs/loom/2026-12-27-count-tags-across-lists/spec.md@a3aa945
charter: 1.1

## Task DAG

### Wave 0 — the counts

**W0-01 Highest count of the four lists**  after: none  acceptance: 3, 5, 6
- Files: pipeline/sources.py, pipeline/selection.py, inputs/sources.json, tests/test_sources.py, tests/test_selection.py, tests/test_build.py
- Test: A3 positive: tag-shows-highest-count-and-its-list; boundary: equal-counts-take-first-list. A5 positive: tag-at-1000-in-one-list-is-candidate; boundary: tag-at-999-everywhere-is-not, alias-of-a-tag-is-not. A6 positive: low-count-style-term-stays; negative: medium-tag-ignores-count.
- Risk: REQ-3, REQ-5, REQ-6. Entry: `read_claims`. agent-decided: a tag the first list already admits, a mapped tag and a chosen term keep today's count. Existing cases preserved, widened.

**W0-02 One entry for a renamed tag**  after: W0-01  acceptance: 4
- Files: pipeline/sources.py, pipeline/build.py, tests/test_sources.py, tests/test_build.py
- Test: A4 positive: renamed-tag-becomes-alias-and-its-names-synonyms; boundary: empty-language-takes-its-name; negative: name-description-and-count-stay.
- Risk: REQ-4. Entry: `read_claims`. agent-decided: a `same_tags` field in `inputs/mappings.jsonl`, not corrections, so `show` names the true list. A tag in no list or a key without an entry is refused.

### Wave 1 — the words

**W1-01 Judge the tags and rebuild**  after: W0-01, W0-02  acceptance: 1, 2, 4, 7, 8
- Files: inputs/, plugin/skills/visual-lexicon/data/, README.md, tests/test_inputs.py, tests/test_real_dataset.py, docs/loom/2026-12-27-count-tags-across-lists/research/
- Test: A1 positive: every-common-tag-has-outcome; negative: missing-tag-named. A2 positive: duo-found; boundary: newsboy-cap-finds-cabbie-hat. A4 positive: entries-unchanged; negative: changed-entry-named. A7 positive: rules-reject; negative: username-absent. A8 positive: readme-highest; negative: old-wording-absent.
- Risk: REQ-1, REQ-2, REQ-4, REQ-7, REQ-8. Parallel judges use the unchanged guide; a second judge repeats a sample blind. A tag joins an entry through a list's alias column, or by the same English name and the same meaning in the texts. Existing real-dataset cases preserved, widened.

## Simplicity check
- Renamed tags as correction rows instead of W0-02 — declined: `show` would name AI as the source of a list's name, against non-negotiable 2 of `PRINCIPLES.md`; the hair change decided the same for mapped tags
- No change to `pipeline/build.py` for the counts — taken

## Questions asked
① — what — 這是你要的範圍嗎？
② — behaviour — 查詢時看到這些結果，對嗎？

## Risks
1. user-decided 2026-12-27: 「這次只改出現次數的計算方式 不要額外追加其他的過濾邏輯」. No new exclusion rule or guide criterion; the guide changes only where it names the source of a tag.
2. A judge misreads a tag. Sample agreement is reported; a systematic error returns that kind of tag for judging again.
3. Simplified Chinese converts wrongly. The existing build check and conversion file handle it; new phrases are added there.
4. Other open branches edit the same generated data; whichever merges later rebuilds.
5. agent-decided: undecided tags stay out with a reason, and are listed for the user at acceptance.
6. user-decided 2026-12-27: the 15 tags between two earlier estimates (2,596 and 2,611) need no explanation (「沒必要管15個詞的差異啦」). The candidates that the finished code lists are judged.
