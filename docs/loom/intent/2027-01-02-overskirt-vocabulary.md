---
originator: Chang
kind: product
status: confirmed 2027-01-02
needs-design: yes — costume vocabulary gains an exception copy rule; visual-lexicon gains missing terms
---

# Intent: overskirt-family vocabulary in both skills

## Problem
Chang's four overskirt designs (open-front overskirt with front panel,
tucked-up overskirt over a kilt, polonaise-style swagged overskirt,
panelled war skirt) cannot be named from the costume tables copied in
PR #74: only part words exist (overskirt, layered skirt, front slit,
armored skirt, faulds). The 2027-01-02 overskirt-variants research
graded the family P0 (tagged, gap clear), P1 (no Danbooru tag found,
conventional or construction name), P2 (whole-gown or obscure
historical name), plus a do-not-collect list (period labels, surjupe,
French false friends jupon/jupe, 裾, 겉치마). The family spans four
levels — construction, wearing operation, whole gown, inner
structure — and mixing them unmarked pollutes selection (a polonaise
brings a bodice; a pannier is not an overskirt at all).

Chang 2027-01-02: collect all of P0+P1+P2 into both costume-design
and visual-lexicon; the do-not-collect list stays out (false friends /
not entries).

## Proposed outcome
- visual-lexicon: missing terms enter through `pipeline.maintain
  add-words` with cited references and visual traits; existing untagged
  terms (wrap skirt, crinoline, bustle, robe à la polonaise, peplum,
  pannier, apron skirt, robe à la française, robe à l'anglaise,
  mantua, redingote, caraco) keep their ids. No tag is invented:
  add-words cannot set danbooru_tag, and terms whose tag the dataset
  does not hold stay untagged in the mother lexicon.
- costume-design: the family is copied as a named exception to the
  tagged-only copy rule of PR #74. Rows keep lexicon id and names;
  the tag cell reads `unconfirmed` where the mother lexicon holds no
  tag. A family guide in vocabulary-lower.md marks each term's level
  (construction / operation / whole gown / inner structure) and its
  selection caution, so whole-gown and inner-structure terms are not
  picked as plain overskirts.
- Sync rule gains the exception clause: exception rows are listed in
  the generator; re-copying keeps them, names follow the mother
  lexicon, classification stays with the skill copy.
- Stacked on PR #74 (feat/costume-vocabulary-copy, unmerged): this
  change's PR bases on that branch and says so.

## Acceptance
1. Every P0+P1+P2 term from the research list resolves in
   visual-lexicon (search/show) and stands as a costume table row
   with the same lexicon id; do-not-collect terms have no entry.
2. No invented tags: costume tag cells equal the mother tag, or read
   `unconfirmed` where the mother holds none.
3. Family guide marks level and caution for every family term;
   operation terms are marked as operations, not cuts; whole-gown
   terms warn that the bodice comes with them; inner-structure terms
   warn they give silhouette only.
4. Generator re-run reproduces the tables; full test suite passes
   (pre-existing failure named).

## Constraints
- Skill files English only (term names in zh/ja are data); sources and
  research basis in docs/research and docs/loom, not runtime files.
- One batched push, one PR, stacked on #74; no merge, Chang decides.
- README dataset counts updated if the build changes them.

## Out of scope
Danbooru tag verification beyond the dataset (tags the research
reports but the dataset does not hold stay unconfirmed here),
generation-obedience testing (visual QA layer), period labels and
false friends listed in the research, other vocabulary families.

## Open questions
- none (Chang 2027-01-02: all of P0+P1+P2 into both skills)
