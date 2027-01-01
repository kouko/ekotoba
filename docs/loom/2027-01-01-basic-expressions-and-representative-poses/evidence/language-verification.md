# Multilingual character-file clarification — implementation evidence

Date: 2027-01-02. Content commit: cc470e173d1c98f30c95bf1e435bceba86bf9257.

## Directly confirmed outcome

The user clarified in the current conversation that skill source instructions
are English, with proper names and domain know-how concepts allowed in English
or Japanese. Character files follow the conversation language, retaining
necessary Japanese originals and exact dataset tags. This supersedes the earlier
fixed-English-output interpretation; that rejected proposal was never written
to the intent. Existing labels, fixed values and ownership marks remain verbatim.
Original words and tags are distinct values in the existing lexicon cell, not
a requirement to add physical table columns.

The new obligation is retained as Acceptance 9 / REQ-9 / UI-9. The independent
pre-build spec review passed on 1a31aff. Earlier source/structural evidence is
kept only where unchanged; the new localized-output and preservation paths need
fresh acceptance. No review episode or failed task retry was reset by wording.

## Inherited defects and observed repair

The incoming translation was preserved before repair as a 160120-byte patch
outside the repository, SHA-256
aa1feab9410d20bb2596daea61694fd1a0e070a2c29bf8d53fd78e08ab5609a6.
It was unfinished despite the earlier session's completion summary.

Observed command before repair:
`uv run pytest tests/test_appearance_design.py tests/test_character_design.py -q`
returned 11 failed, 44 passed. Failures exposed malformed definition tables,
lost template sections, inconsistent translated labels, a translated legacy-data
assertion and a broad style match that also rejected Hairstyle.

The implementation restored complete definitions/templates from 500db0c before
translating canonical labels, migrated directly affected reference names, kept
the current ordinary-file format and clarified semantic versus display values.
English request phrases are examples; equivalent requests in the conversation
language remain recognized. No saved user character was rewritten.

The same command after repair returned 55 passed in 0.72s. `git diff --check`
passed. A one-off AST comparison found no removed or added function names in
either existing test file: 8 functions in appearance tests and 34 including
nested functions in character tests before and after. This detects accidental
deletions, not semantic coverage by itself; the implementer also compared the
changed cases and field meanings against the committed version.

## Test prerequisite

An earlier complete suite failed on a missing upstream CSV cache. At resume the
correct local snapshot was already present. Its SHA-256 was verified against
inputs/sources.json as
4e7b29976cb6c9b1831411c35a4cff7fd419f644fc3796f7a29384922b90f2e9.
The previously failing single dataset test then passed. No product or test was
changed to avoid the prerequisite.

## Integration boundary

The sync command after cc470e1 reported up to date against origin/main
4b982d737bd0f0608db6aa224b3af724c0431351 and added no commit.
Fresh adversarial reading, complete package testing and independent acceptance
are still required for the language-affected content. Prior structural checks
are not proof of model conversation behavior, image output or installed-plugin
activation. The earlier acceptance executor stopped at a host usage limit and
returned no report; no passing rows are inferred from it.
