# Trial compiles: face and hair structure

Hand-compiled against the new mapping tables (no generation backend
run; danbooru carriers decided by lexicon lookup at compile time and
not claimed here).

## Case 1 — multi-colour hair, name plus variants (Acceptance #1)

Rows: Face Shape `heart — narrow pointed chin`; Eye Shape
`almond — upturned outer corners`; Usual Brow Shape `arched, thin`;
Nose Shape `straight`; Lips `full`; Hairstyle
`bob cut; length: longer; bangs: straight; tie: loose — ahoge`;
Hair Colour `base black; inner: deep red at the nape; streak: white at the fringe`.

Natural Subject segment: "a heart-shaped face, narrow pointed chin,
almond-shaped eyes, upturned outer corners, arched, thin brows, a
straight nose, full lips, black hair, inner layer dyed deep red at
the nape, white streaks at the fringe, a longer bob cut, straight
bangs, worn loose, ahoge". Colour group before styling group; base,
inner and streak are three cores, all present. Coverage 100%.

## Case 2 — name/variant conflict, variant wins (Acceptance #1)

Rows: Hairstyle `bob cut; tie: twintails`; Hair Colour
`base silver; split: black on the left`.

Twintails contradicts the bob's defining loose outline, so the name
stays out of the prompt and the mapping table records Hairstyle name
as rewritten (dropped, variant kept). Natural: "silver hair,
split-coloured hair, black on the character's left, tied in
twintails". No length sentence: length_delta absent, nothing
invented.

## Case 3 — old prose file (Acceptance #2)

Rows (pre-structure file): Face Shape `long face, strong jaw`; Eye
Shape `sharp eyes`; Hairstyle `long straight hair tied back`; Hair
Colour `dark brown`; no Nose Shape or Lips row.

Compile: prose compiles as attributes ("long face, strong jaw,
sharp eyes, dark brown hair, long straight hair tied back"); face
shape, eye shape, brow, nose, lips enum dimensions and hairstyle
name/variants listed open. No enum value invented, nothing inferred
from the prose wording.

## Case 4 — length_delta without a name (Acceptance #2)

Row: Hairstyle `length: longer; bangs: side` with no hairstyle name.
Length stays open (relative to nothing, no absolute length
invented); bangs compile: "side-swept bangs".

## Case 5 — gradient and tips natural; danbooru gate (Acceptance #1)

Rows: Hair Colour `base pale pink; gradient: mint green; tips: white at the last hand-width`;
Hairstyle `hime cut; bangs: parted; tie: loose`; Face Shape `diamond`.

Natural: "a diamond face, pale pink hair, fading from the base
colour at the roots to mint green at the tips, white tips reaching
the last hand-width, hime cut, parted bangs, worn loose".

Danbooru-tag for the same file: candidate tags batch-checked in the
lexicon at compile time. Any settled core without a confirmed
carrier (for example a face-shape or gradient core the lexicon
cannot carry) is lost, the coverage gate fails, and compilation
stops and reports the uncovered cores instead of delivering a prompt
silently missing them. No carrier is claimed confirmed in the skill
text, so this case records the gate path, not a tag list.
