# Independent review and fixes

Reviewer (separate agent) found 2 fatal, 7 important, 5 minor.
All fatal/important fixed before push:

- Bangs selectable domain defined (English term, class or
  supplement bangs-form mapping; sidelocks and no-English rows are
  supplement; No bangs row is the none value).
- Placement selectable domain defined (placement terms only,
  carrier rows are lookup carriers; tips takes landmark terms);
  per-term natural placement phrases replace the broken template.
- Tie term class rules added; deviation from usual tie/bangs is a
  normal variant, compound-name tie contradiction is the conflict.
- Bare ponytail/braid/twintails compile the legacy sentence, so
  old and new files read alike; legacy prose placement form and
  core/attribute split stated.
- danbooru gate covers none/loose; keep carried by the name;
  placement downgrade exception stated; one side states its side
  in the segment; Hair Colour supplement syntax defined.
- Duplicate added-here sidelocks/ahoge rows removed.
- Omission semantics: tie/marks omitted = open; marks none is the
  settled plain form; prose-only detail in the supplement.
- Cross-segment: presupposing mark loses to settled tie/bangs,
  drop recorded; ahoge placement needs an ahoge mark.
- Tests pin term form, legacy rule, placement added set, and
  fields-mirror row identity.

Minor: IR parenthetical completed; trial wording fixed; SKILL
line wrap fixed. Generator BANGS_OVERRIDES feathered_bangs dead
setting is pre-existing, left for a vocabulary round.
