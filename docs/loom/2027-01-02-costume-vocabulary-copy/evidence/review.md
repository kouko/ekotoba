# Independent review

Reviewer: separate agent, read-only, 2027-01-02. Verdict before fixes:
not ready — set reconciliation, sync-rule text and English rule
passed, but state and colour exclusions leaked systematically.

Fatal, fixed:
1. State terms leaked (~63): unworn_*, *_aside, *_partially_removed,
   untied_*, undone_*, sleeves_pushed_up, tucked/untucked, hood_up,
   no_* absence markers, *_under_* / *_over_* wearing combinations.
   STATE_MARKERS expanded and absence prefix added; state exclusion
   is now 249 tagged (102 subcategory + 147 elsewhere).
2. Colour variants leaked (64): multicolored_*, two-tone_*,
   gradient_* with base present. Added to the colour-prefix rule;
   colour exclusion is now 816. Copied set is 2,234; all counts in
   intent/spec/plan/research regenerated.

Important, fixed:
3. Files group by garment family, not strictly by part. SKILL.md and
   spec now say so: read the group file plus accessories/whole-outfit
   where relevant; the Part column states the matrix part.
4. Tests mirrored the generator's constants. Added an independently
   maintained absent/present example list (state, colour, variant,
   pattern) and spot pins for part/layer/role and file membership.
5. Sync rule narrowed: skill copy is authoritative for
   classification and selection; names and tags follow the mother
   lexicon on re-copy. Generator now fails on an unclassified
   subcategory instead of printing and dropping the term.
6. PR #73 merged to main cdde40c during the work; branch rebased
   onto it, keeping the selective-transformation recording sentence
   in costume SKILL.md alongside the lookup order and sync rule.
7. Classification spot fixes: jewellery part keywords (armlet,
   thighlet, earclip, cuff_links, belly_chain, nipple_*,
   barefoot_sandals), details belt part by prefix, elbow variant
   marker narrowed to gloves/sleeves, blazer/cardigan spans arms,
   detached_hood aligned with hood (head, L2, detail).

Minor, recorded:
- Pattern-prefix variants (striped/plaid/print, base present) are
  kept deliberately and now marked variant: pattern kind and scale
  belong to costume, unlike hue. Stated in the research note.
- Gold/silver prefixes are excluded as colour variants where a base
  exists; as material they remain available through the base entry
  plus material prose.
- Usual-layer conventions are coarse by design (headwear L1,
  ornaments/glasses/jewellery L3); assignment by purpose wins.
