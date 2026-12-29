# 詞條名稱支援多種語言，第一個新增韓文 — spec
intent: 2026-12-30-korean-names@eb1249a
confirmed-behavior: 2026-12-30 @6265b70
pre-build-review: not-required — additive optional name keys; no existing data is rewritten and no security or privacy surface changes

## Requirements                                    [user-readable; shown for product]
REQ-1 — Korean-only words can be imported
  WHEN a new word carries only a Korean name and a Korean reference, the importer shall accept it → Acceptance #1
REQ-2 — Lookup by Korean
  WHEN the user looks up a Korean name or Korean synonym, the lookup tool shall return that entry → Acceptance #2
REQ-3 — Korean name is shown
  WHEN the user views an entry that has a Korean name, the lookup tool shall show that name → Acceptance #3
REQ-4 — Entries without Korean are unchanged
  WHEN the user looks up or views an entry that has no Korean name, the lookup tool shall show the same results as before → Acceptance #4
REQ-5 — One list of name languages
  WHEN a language is added to the list of name languages, the system shall import, look up and show names and synonyms in that language with no other program change → Acceptance #5

## Design decision                                 [mixed; not shown]
- Split the single language tuple into name languages (zh, ja, en, ko; each with its display label) and text languages (zh, ja, en). agent-decided: the confirmed Constraint keeps long texts in three languages.
- zh, ja and en keys stay present in every entry's `names` and `synonyms`; any other name language is a key only when it has content. agent-decided: existing records and JSON output stay byte-identical (REQ-4).
- The first name column of a result line shows, for an entry with no zh, ja or en name, its first other name. agent-decided: otherwise the line has no name at all.
- A new name language needs no source-priority entry of its own; it takes the default priority of words added by hand. agent-decided: REQ-5.
- No script or character check per language. agent-decided: a name is accepted on its reference, as for the other languages.

## Alternatives considered                         [engineering; not shown]
- A dedicated Korean field: every further language would need another field.
- Reusing `original_name`: one name only, no synonyms, and type entries have no such field.
- Making every language key optional, zh/ja/en included: rewrites all existing entries for no user gain.

## Current state evidence                          [engineering; not shown]
- Forward: pipeline/maintain.py `_require(language in LANGUAGES, ...)` gates the names of new words.
- Reverse: plugin/skills/visual-lexicon/ekotoba/dataset.py `LANGUAGES` is imported by cli.py and pipeline build, records, selection, sources, type_records, maintain.
- Error: add-words rejects a `ko` name with 「names 語言代碼不合法：ko」.
- Data: entry `names` is {"zh","ja","en"} value-or-null and `synonyms` the same keys with lists.
- Boundary: descriptions, visual_traits, historical_background, conditions and type texts stay in the three text languages.

## UI flows                                        [user-readable; shown for product]
| case | what the user does | what they see |
|---|---|---|
| Korean name or synonym | looks it up | the matching entry, with the same result layout as today |
| Korean word with no match | looks it up | the same "not found" message as today |
| entry with a Korean name | views it | a 「韓文名稱」 line, and 「韓文同義詞」 when it has any |
| entry without a Korean name | views it | no Korean line; the page is as today |
| entry with only a Korean name | sees it in a result list | the Korean name in the name column |
| new word with only a Korean name | imports it with a reference | counted as added |
| word with a language not on the list | imports it | the existing "language code not valid" message and nothing is written |
| Korean long text (e.g. a description) | imports it | refused with the same message; nothing is written |
