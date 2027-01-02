# Trial lookups

Worked by hand against the emitted tables, 2027-01-02.

## 1. Hairstyle name with defaults (bob cut, longer)
Query "bob cut" in vocabulary-hair.md hairstyle table: role family,
usual_length chin, usual bangs straight, usual tie loose.
Record: `bob cut; length: longer; bangs: keep; tie: loose`.
length_delta longer is relative to chin, so the compiler can state
shoulder-length bob instead of guessing; bangs keep resolves to
straight. Before this change both were agent improvisation.

## 2. Tie term rejected as name (ponytail)
Query "ponytail": role tie, no defaults. Per SKILL.md it must not be
recorded as the hairstyle name; it goes in the tie variant:
`{family name or supplement}; tie: ponytail`. The collision the
alignment inventory flagged (name = ponytail plus tie: ponytail) is
now mechanically visible.

## 3. Mark term routed to marks (ahoge)
Query "ahoge": role mark. Recorded in marks prose after the em dash,
not as name or variant.

## 4. Multi-colour pattern carriers
Base black + inner teal + fringe streak orange: vocabulary-hair.md
color_pattern lists streaked_hair (pattern: streak),
colored_inner_hair (pattern: inner), dyed_bangs (placement: fringe),
black_hair (base colour). Each pattern core has a carrier term with
tag, so danbooru compile lookup has something to confirm.

## 5. Face enum coverage spot check
eye_shape almond resolves to the ja term アーモンド・アイ (ek-015238,
no tag — compile marks carrier unconfirmed, does not invent);
narrow resolves to the added-here row plus three variants; brow
angled and nose small resolve to added-here rows. lips small
resolves to 小さい口 (ek-015392).

## Counts
face-shape 25/25, eye-shape 27/107, eyebrows 42/47, nose 20/20,
mouth 21/95, hairstyle tagged 185/449, bangs 71/71, length 10/10,
colour 52/52. Excluded face terms are expression/state vocabulary
(closed eyes, open mouth, pupil symbols, furrowed/raised brows),
left in the mother lexicon for expression use.
Hairstyle roles: family 82, tie 40, mark 24, compound 11, other 28.
