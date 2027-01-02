# Review: face and hair structure

Independent review (separate agent, diff against origin/main
13fbaf3): no fatal findings. Five important findings, all fixed
before ship:

1. Legacy distinctive `Nose` row orphaned — face-and-hair.md and
   artist-sheet synced to Nose Shape / Lips; prompt-compile now
   compiles a legacy Nose row as a nose attribute with the dimension
   open, never dropped, never promoted to an enum value.
2. Colour-pattern grammar inconsistent between structure file and
   mapping — gradient (no placement) and split (`on the {side}`)
   defined as the two exception forms in face-hair-structure.md.
3. Variant elements unclassified for the coverage gate —
   length_delta, bangs and tie are cores; prose hairstyle form is
   the styling core when no term exists; compound-pattern downgrade
   boundary defined (pattern type kept = rewritten/covered, lost =
   gate fail).
4. Name/variant conflict cascade undefined — length_delta and bangs
   keep turn open, name-implied length/fringe recorded lost.
5. Danbooru half of Acceptance #1 without evidence — trial Case 5
   records gradient/tips natural compile and the danbooru gate-fail
   path; no carrier claimed confirmed in skill text.

Minor fixes applied: character fields preamble grammar, IR brow
wording, partial brow / base-less pattern / marks-without-tie
definitions, make-up table `Lips` renamed `Lip colour`. Not fixed:
bangs parted carries no centre/side distinction in the enum; the
side goes in marks prose.

Verified by reviewer: template mirror exact, enum values consistent
across intent/spec/structure/fields/mapping, English-only runtime
files, no sources in runtime files, example terms (bob cut, hime
cut, ahoge) exist in visual-lexicon.
