# Dialects

Basis: `docs/research/2027-01-01-prompt-compile-dialects.md` and
`docs/research/2027-01-01-official-spec-sources.md` on this branch.

## natural (Flux / GPT Image / Gemini)

- English sentences; order Scene -> Subject -> Details -> Constraints.
- No negative field in the official APIs: positive restatement first.
- Anchors as one frozen descriptive string, reused verbatim per image.
- Colour name primary, hex auxiliary; exact colour is a check value.

## danbooru-tag (Illustrious/NoobAI family)

- Tag string; order quality -> count -> fixed appearance -> composition ->
  outfit -> pose/expression -> setting -> light -> style.
- Quality tags: this family's `masterpiece` line only. Pony `score_*`
  tags have no expected effect here and are never emitted.
- Spaces not underscores; escape parentheses; weights 1.1-1.4, <= ~1.5.
- Short targeted negative; no `BREAK`.
- Tags only from `visual-lexicon` or the file's tag column; otherwise
  `not in lexicon; tag unconfirmed`.

## Out of scope in this version

Pony family, Midjourney parameters, NovelAI weight syntax. Decline and
offer the two supported dialects rather than improvising a third.
