# 詞條名稱支援多種語言，第一個新增韓文 — plan
intent: 2026-12-30-korean-names@eb1249a
spec: docs/loom/2026-12-30-korean-names/spec.md@fac1f0d
charter: 1.1

## Task DAG
One wave; tasks run in order.

**W0-01 Name-language list; lookup and display**  after: none  acceptance: 2, 3, 4, 5
- Files: plugin/skills/visual-lexicon/ekotoba/dataset.py (entry: NAME_LANGUAGES codes, load), plugin/skills/visual-lexicon/ekotoba/cli.py (labels from LANGUAGE_NAMES; help text), tests/test_cli_search.py, tests/test_dataset.py
- Test: A2 positive: find-by-korean-name-and-synonym; negative: unknown-korean-word-not-found. A3 positive: show-korean-name-line; boundary: korean-only-list-name-column. A4 positive: entry-without-korean-output-unchanged; negative: no-empty-ko-key. A5 positive: added-language-looked-up; negative: unlisted-language-key-rejected.
- Risk: text-language loops must stay three; read the list at call time. agent-decided: extra languages are keys only when filled (spec Design decision). agent-decided: labels reuse LANGUAGE_NAMES.

**W0-02 Import and build names in listed languages**  after: W0-01  acceptance: 1, 5
- Files: pipeline/maintain.py (entry: add-words), pipeline/build.py, pipeline/selection.py, pipeline/records.py, tests/test_add_words.py, tests/test_build.py, .agents/skills/enrich-lexicon/SKILL.md, README.md
- Test: A1 positive: add-korean-only-word; negative: korean-description-rejected-nothing-written. A5 positive: added-language-imported; negative: unlisted-language-rejected-nothing-written.
- Risk: rebuild must leave existing data files byte-identical (REQ-4). agent-decided: unlisted source priority defaults to hand-added words; no per-language sources.json entry (REQ-5). Document that long texts stay zh, ja, en.

## Simplicity check
- merge the wording-only task into W0-01 and W0-02 — taken
- name list holds codes only, labels come from the existing LANGUAGE_NAMES map — taken

## Questions asked
① — what — 「照這個做法改需求稿，韓文名稱開始做」
② — behaviour — 「韓文長篇敘述 是？」「當前敘述文的多語言資料結構也是跟名稱一樣嗎？」 answer 「只做名稱（建議）」

## Risks
1. Another branch holds uncommitted folklore changes to inputs, data and enrich-lexicon SKILL.md; merging either later may need a data rebuild.
