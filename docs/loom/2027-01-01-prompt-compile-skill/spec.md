# Spec: prompt-compile skill
intent: 2027-01-01-prompt-compile-skill
pre-build-review: not-required — text skill, no security/irreversible/public-contract risk

## Requirements
REQ-1 — Coverage gate
  WHEN compiling a character file, the skill shall deliver only at 100% identity-anchor coverage, recorded → Acceptance #1
REQ-2 — Dialect formats
  WHEN emitting natural, the skill shall use positive restatement without a negative field; WHEN emitting danbooru-tag, it shall emit Illustrious-family quality tags and no Pony score tags or BREAK → Acceptance #2
REQ-3 — Loss accounting
  The skill shall mark every source field mapped/rewritten/lost in a mapping table → Acceptance #3
REQ-4 — No invented tags
  IF a tag is unverified THEN the skill shall mark it 詞庫未收；標籤未確認； open fields stay uncompiled → Acceptance #4
REQ-5 — No generation
  The skill shall not generate images → Acceptance #5

## Design decision
Two dialects only (agent-decided, research basis: tag families are not interchangeable). IR before dialect text (agent-decided). Guides-only fields never compiled (pinned by character fields.md semantics).

## Alternatives considered
- One skill for compile+generate: rejected, different verification surfaces.
- All tag families at once: rejected, quality-tag families conflict.

## Current state evidence
- Forward: character-design produces character files; no prompt skill exists.
- Reverse: no caller hooks in this change.
- Error: manual conversion drifts silently today.
- Data: character file fields incl. 詞彙庫的詞 tag column.
- Boundary: stops at prompt text; generation is image-generate later.

## UI flows
User gives a character file and dialect; sees prompt block, mapping table, coverage, open fields, unverified tags.
