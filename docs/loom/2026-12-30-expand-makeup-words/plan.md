# Expand makeup, eyebrow, eye and face-shape vocabulary — plan
intent: 2026-12-30-expand-makeup-words@7e859fb
spec: docs/loom/2026-12-30-expand-makeup-words/spec.md@54d673e
charter: 1.1

## Task DAG

Words enter with `pipeline.maintain add-words`; a held word keeps its id and gets only missing
names and texts. Reading the book, research and checks are done by separate agents, several at a
time; only the task's implementer writes `inputs/`. Page images stay outside the repository.
Every task that changes `inputs/` rebuilds the plugin data and corrects the counts in README.md.

### Wave 0 — the words

**W0-01 Word list, subcategories and import**  after: none  acceptance: 1, 2, 6
- Files: docs/loom/2026-12-30-expand-makeup-words/research/, inputs/, plugin/skills/visual-lexicon/data/, plugin/skills/visual-lexicon/NOTICES.md, README.md, tests/test_real_dataset.py, tests/fixtures/snapshot.json
- Test: A1 positive: book-rows-have-outcomes; negative: added-row-missing-is-named. A2 positive: listed-names-held; boundary: word-without-a-language-found-by-another. A6 positive: old-ids-and-names-kept; negative: held-word-not-added-twice.
- Risk: REQ-1, REQ-2, REQ-6. Existing book-outcome cases are widened to this research folder, their cases preserved. The old snapshot is compared before it is made again.

### Wave 1 — checked content

**W1-01 Checked texts with impression and personality, with boundary test for excluded content**  after: W0-01  acceptance: 3, 4, 5
- Files: inputs/, docs/loom/2026-12-30-expand-makeup-words/research/, plugin/skills/visual-lexicon/data/, README.md, tests/test_real_dataset.py
- Test: A3 positive: every-new-or-mapped-word-verified-or-explained; negative: unsupported-stays-unverified; boundary: existing minors scan. A4 positive: look-text-names-supported-parts; negative: unsupported-part-absent. A5 positive: book-page-shown; negative: no-book-passage.
- Risk: REQ-3, REQ-4, REQ-5. Researcher and checker are separate agents; the checker reads the page image. A rejected text is rewritten twice at most, then stays unverified with its reason.

## Simplicity check
- none found

## Questions asked
① — what — 除了化妝畫法和妝容風格之外，這次還要一起收哪些詞？（可複選）
① — what — 化妝詞彙擴充：化妝畫法、妝容、眉型、眼形眼皮、臉型，本書為主再上網查證；只有本書用的分類名不收。這是你要的嗎？
② — what — 要讓你能依個性、風格、背景找妝容，這次做到哪裡？
② — behaviour — 查妝容會看到各部位、用色、印象、場合與出處（只寫有來源的），可用印象找妝；配妝功能留下次。這樣對嗎？

## Risks
1. Risk: a new name or text sexualises minors; boundary test W1-01, the existing scan in `tests/test_real_dataset.py`.
2. user-decided 2026-12-30: impression and personality lead (「先以印象 個性 為主」); occasions are recorded only in passing.
3. The unmerged Korean-names branch edits `pipeline/` and README.md; whichever merges later resolves and rebuilds. Korean names are stored only if it has merged at import.
4. A page image can be misread; a second agent compares every book-based statement with the page.
6. user-decided 2026-12-30: research more types and variants on the web (「可以延伸搜尋網路資料尋找更多的類型或是變體」). agent-decided: regional, historical and stage make-up count; the user was told and may drop them.
7. user-decided 2026-12-30: a drawing guide's reading of thin lips as masculine and full lips as feminine is written, labelled as a drawing convention (「寫，標明是作畫慣例」). agent-decided: group-linked nose descriptions are left out.
5. agent-decided: no new test for a single word; a source that blocks programs or asks for a human check is left.
