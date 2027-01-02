# Spec: hair fields as term selections

intent: 2027-01-02-hair-term-fields
pre-build-review: not-required — field-value form change inside
appearance-design and prompt-compile; legacy enum values keep
compiling, so existing character files do not change meaning

## Requirements
REQ-1 — Bangs as term selection
  The bangs segment shall hold a term from the bangs table in
  vocabulary-hair.md, or the special values keep (the name's usual
  fringe, segment omitted) and none (no fringe). The table's class
  mapping (straight/side/parted/none) stays as the term's class for
  default comparison and conflict checks, not as the field value.
REQ-2 — Tie as term selection
  The tie segment shall hold a term whose role is tie, or loose
  (the no-tie special value). Compound names already fix a tie;
  an explicit tie term that contradicts it is a variant conflict.
REQ-3 — Marks as term selections
  The marks segment shall hold one or more terms whose role is
  mark, comma-separated, with optional prose supplement after an
  em dash for what no term carries. Each settled mark term is a
  core; the prose supplement stays an attribute.
REQ-4 — Placement as term selection
  A colour pattern's placement shall be a placement term from
  vocabulary-hair.md (skill-local placement terms added where the
  mother lexicon has none, marked added here, no invented tag).
  Gradient keeps no placement; split keeps its side form.
REQ-5 — Enum stays where vocabulary is absent
  length_delta and the five face dimensions stay enum, unchanged.
REQ-6 — Legacy values keep compiling
  Old files with bangs/tie enum values or prose marks/placement
  compile as before (enum fixed sentences; prose as attribute),
  never dropped and never silently promoted to a term.
REQ-7 — Compile mapping
  prompt-compile natural sentences use the term itself; danbooru
  tags come from lookup of the term (its copied danbooru_tag is a
  candidate, verified at compile time like every tag). A settled
  term with no confirmed carrier is a lost core and fails the
  coverage gate, as variant elements did before.
