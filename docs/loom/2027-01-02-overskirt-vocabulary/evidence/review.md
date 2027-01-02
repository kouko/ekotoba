# Independent review (2027-01-02)

Reviewer verified: family 34 ids all present in both skills with
aligned ids; 29 unconfirmed tag cells, 5 tagged rows byte-identical
to mother; do-not-collect absent by exact name; generator re-run
byte-identical; inputs/data +17 rows, no deletions; README counts.

Fatal (fixed): FAMILY classification applied only while untagged, so
a tag gained later would silently re-classify 26 rows against the
sync rule. Fix: FAMILY classification unconditional; classification
pins added to tests.

Important (fixed): operation entries contradicted the wearing-state
rule — SKILL.md now carves out the three operation entries with the
base-skirt requirement; FAMILY values for the 5 tagged rows were
dead/inconsistent (surcoat, pelvic curtain, showgirl skirt now take
FAMILY classification); maedare and retroussée added as mother
synonyms; guide gained lexicon id and row-file columns; level and
classification test pins added; do-not-collect test widened.

Important (disclosed, not fixed here): 7 of 11 P0 terms are also
unconfirmed in the dataset (kilt, tassets, pteruges, wrap skirt,
side-tie skirt, crinoline, bustle) although research reports
Danbooru tags for them; tags enter through the dataset's tag
sources, not by hand, so rows stay unconfirmed until then. Named in
the PR body for Chang.

Noted: descriptive construction names cite the Overskirt article as
name source (provenance stronger than evidence); caraco collected
with the casaquin group although the P2 list did not name it.
