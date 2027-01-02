# Closing review: body three axes

Independent review first round: NEEDS_REVISION, 2 fatal.
- Danbooru axis lost vs 100% anchor gate: resolved - confirmed
  carriers named from lexicon lookup (chibi, tall, broad shoulders +
  narrow waist, wide hips + narrow waist adult-only, mature female
  for middle-aged); axis values without a confirmed carrier lose
  their core in that dialect, the gate fails, delivery stops with a
  report. petite is never substituted for compact.
- Supplement meta leaking into prompts: resolved - visible supplement
  parts compile as attributes, meta notes (deliberate deviation,
  real-age relation) are guides only and listed, visible text
  rewritten positive-only.
Important items fixed: Age row no longer duplicates Apparent Age;
count-tag priority with minor safeguard; combination check wired
into appearance final checks and fields; baseline examples all
record deliberate deviation; body.md ratio table aligned to the new
classes; hourglass adult-only with neutral minor terms; realistic-
adult fixed sentence no longer says adult; tests lock the full enum
and mapping contract.
Full suite before review fixes: 1197 passed, 73 skipped, 1 failed
(pre-existing test_real_dataset failure). Relevant tests after
fixes: 60 passed.
