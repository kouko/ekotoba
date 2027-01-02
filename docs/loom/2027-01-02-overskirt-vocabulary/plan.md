# Plan: overskirt-family vocabulary in both skills

## Questions asked
- none (Chang: all of P0+P1+P2 into costume-design and
  visual-lexicon; do-not-collect list out; P1 exception rows marked
  tag unconfirmed; stacked on PR #74; one PR, no merge)

## Wave 1 — mother lexicon
- T1 add-words batch for missing terms (kilt, tassets, pteruges,
  side-tie skirt, swagged/looped-up/open-front/panelled/tucked-up
  overskirt, tablier front panel, separate hanging panels, sacque,
  casaquin, pet-en-l'air, sideless surcoat, safeguard, tunic skirt)
  with cited references and visual traits; rebuild; record new ids
  acceptance: 1, 2
  Files: inputs/, plugin/skills/visual-lexicon/data/, README counts
  Test: ekotoba search/show resolves each new term; dataset tests
  Risk: name claims without a cited page; mitigate by en-only names
  for descriptive construction terms, zh/ja only where the research
  table or a cited page gives them.
## Wave 2 — costume copy
- T2 generator exception table (id -> part/layer/role) + family
  guide emission into vocabulary-lower.md; regenerate six files
  acceptance: 1, 2, 3, 4
  Files: docs/loom/2027-01-02-costume-vocabulary-copy/evidence/
  generate_vocabulary.py, references/vocabulary-*.md
  Test: re-run generator, git diff empty; row/id alignment check
  Risk: preamble copy-rule text changes all six files; intended and
  stated in PR body.
- T3 SKILL.md sync-rule exception clause + family guide pointer
  acceptance: 3
  Files: plugin/skills/costume-design/SKILL.md
  Test: test_instructions_name_every_reference_and_template
- T4 tests: family set present with aligned ids, tag cells honest,
  guide levels, do-not-collect absent acceptance: 1, 2, 3, 5
  Files: tests/test_costume_design.py
  Test: pytest tests/test_costume_design.py
## Wave 3 — evidence and ship
- T5 research note into docs/research, trial lookups (four designs
  named from tables), independent review, full pytest, one batched
  push to a stacked branch, one PR based on feat/costume-
  vocabulary-copy, no merge acceptance: 4
  Files: docs/research/2027-01-02-overskirt-vocabulary.md,
  evidence/, PR body
  Test: PR head matches pushed commit; base is PR #74's branch
  Risk: snapshot push has no merge parent; stacked branch created
  from #74's branch so the diff is this change only.

## Risks
- agent-decided — descriptive construction names (swagged overskirt
  etc.) enter as en-only entries; they are selection vocabulary, not
  historical terms, and the guide marks their level.
- agent-decided — caraco copied with the casaquin group (mother
  already holds it; research table groups the three).
- agent-decided — maedare recorded as the pelvic-curtain row's
  caution/alias in the guide, not a second entry (same garment,
  ja name 前垂れ already on the mother entry).
