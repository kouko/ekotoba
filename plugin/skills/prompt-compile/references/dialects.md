# Dialects

## natural (Flux / GPT Image / Gemini)

- English sentences; order Scene -> Subject -> Details -> Constraints.
- No negative field in the official APIs: positive restatement first.
- Anchors as one frozen descriptive string, reused verbatim per image.
- Colour name primary, hex auxiliary; exact colour is a check value.
- Body axes use the fixed mapping sentences in SKILL.md; exclusions
  stay positive-only, with no "not X" supplement.
- Face and hair use the fixed mapping sentences in SKILL.md, hair
  colour group before styling group; bangs none is positive-only.

## danbooru-tag (Illustrious/NoobAI family)

- Tag string; order quality -> count -> fixed appearance -> composition ->
  outfit -> pose/expression -> setting -> light -> style.
- Quality tags: this family's `masterpiece` line only. Pony `score_*`
  tags have no expected effect here and are never emitted.
- Spaces not underscores; escape parentheses; weights 1.1-1.4, <= ~1.5.
- Short targeted negative; no `BREAK`.
- Tags only from `visual-lexicon` or the file's tag column; otherwise
  `not in lexicon; tag unconfirmed`.
- Body-axis tags follow the same lookup rule; no axis negative tag
  without a confirmed lookup for that exact tag.
- Face and hair tags follow the same lookup rule; no carrier is
  claimed confirmed in the skill, and a settled core without one
  fails the coverage gate.

## Out of scope in this version

Pony family, Midjourney parameters, NovelAI weight syntax. Decline and
offer the two supported dialects rather than improvising a third.
