# Face and hair structure

Five face dimensions, a hairstyle styling group and a hairstyle
colour group, recorded in the Face and Hair section. Write the enum
token first, then an optional prose supplement after an em dash for
individual detail. Supplement text splits in two: visible detail
compiles as an attribute; meta notes guide the design only and never
enter a prompt. Only dimensions an image model reliably carries get
an enum; everything finer stays in the supplement. Leave a dimension
undecided until it is settled; a missing dimension is information,
not a gap to fill by guessing, and no dimension is inferred from
another. Construction relationships between features stay in
`face-and-hair.md`; this file fixes the coarse classes a compiler
can map.

## face_shape

The outline class of the face. A naming convention for description,
not a drawing-construction system; jaw and chin detail goes in the
supplement.

| Value | Outline |
|---|---|
| oval | balanced length and width, softly curved jaw |
| round | width near length, full cheeks, soft chin |
| square | strong jaw about as wide as the forehead |
| oblong | clearly longer than wide, even width top to jaw |
| heart | wide forehead tapering to a narrow chin |
| diamond | narrow forehead and jaw, widest at the cheekbones |
| triangle | jaw wider than the forehead |

## eye_shape

The resting outline of the eyes. Tilt, lids, spacing, iris size and
placement go in the supplement.

| Value | Outline |
|---|---|
| almond | tapered at both corners, wider than tall |
| round | open, near-circular outline |
| narrow | low height against width, elongated line |

## brow

Two values together: shape, then weight — "arched, thin". A brow settled in only one of the two records that one and leaves the other open; neither is inferred from the other. Resting
angle, length and distance to the lid go in the supplement. A usual
brow form is fixed construction, not a standing emotion.

| Shape | Line |
|---|---|
| straight | near-horizontal, little arch |
| arched | clear curve, peak toward the outer third |
| angled | straight runs meeting at a peak |

| Weight | Reads as |
|---|---|
| thin | fine line |
| thick | strong, dense line |

## nose

The coarse form. Bridge height, length and tip detail go in the
supplement.

| Value | Form |
|---|---|
| small | short and low against the face |
| straight | even bridge line, defined tip |
| aquiline | high bridge with a downward curve |
| button | short, upturned tip |

## lips

The coarse form. Lip colour and edge belong to Makeup; corner shape
and asymmetry go in the supplement.

| Value | Form |
|---|---|
| thin | narrow lip band |
| full | thick, pronounced lip band |
| small | narrow mouth width |
| wide | broad mouth width |

## Hairstyle styling group

Hairstyle has mature vocabulary, so the name leads and variant
elements fix the specification. The Hairstyle row holds, separated
by semicolons:

`{hairstyle name}; length: {length_delta}; bangs: {bangs term}; tie: {tie term}; marks: {mark term}, … — {prose supplement}`

- Hairstyle name: a term from `vocabulary-hair.md` whose role is
  family or compound, where one exists (never invent a term; terms
  outside the table go through visual-lexicon by skill name). The
  name denotes a family; the variants below settle which member.
  The table's defaults state the name's usual length, bangs and tie,
  which length_delta and bangs keep are relative to. With no term,
  describe the form in the supplement instead and leave the name out.
- length_delta: shorter / as-is / longer, relative to the name's
  usual form. Omit the segment for as-is. A length_delta with no
  name is relative to nothing and stays open.
- bangs: a term from the bangs table in `vocabulary-hair.md`
  (blunt bangs, swept bangs, curtained hair, crossed bangs, …),
  or a special value: keep (the name's usual fringe; omit the
  segment) or none (no fringe; the table's No bangs row is this
  value, not a selectable term). Selectable terms are those with
  an English term whose mapping is a class (straight / side /
  parted) or supplement (bangs form); sidelocks rows and rows
  with no English term are supplement vocabulary, not bangs
  values. The class, where the table gives one, compares against
  the name's usual bangs; a class deviation is a normal variant,
  not a conflict. A supplement-form term has no class and the
  comparison stays open.
- tie: a term whose role is tie in `vocabulary-hair.md` (high
  ponytail, twin braids, single hair bun, …), or loose, the
  no-tie special value. Omitting the segment leaves tie open,
  not loose. A tie term's class, for comparison with a name's
  usual tie: bun/knot terms are bun; braid terms are braid;
  twintails, tails and twin drills are twintails; side ponytail,
  sidetail and side-up terms are side-ponytail; other ponytail
  terms are ponytail; hair rings and multi-tied hair have no
  class and the comparison stays open. Deviating from a family
  name's usual tie is a normal variant. A compound name fixes
  its tie as part of its defining form: a tie term of another
  class, or loose, contradicts it and is a variant conflict; a
  tie term of the same class refines it.
- marks: one or more terms whose role is mark (ahoge, hair
  intakes, widow's peak, …), comma-separated, or none (settled:
  no mark; the plain-character form). Omitting the segment
  leaves marks open. An optional prose supplement after an em
  dash carries what no term carries — asymmetry (the character's
  own left and right), texture, volume, an irregular detail; a
  prose-only irregular detail sits in the supplement with no
  marks segment. Each settled mark term is part of the identity;
  the prose supplement is not. Hair ornaments worn always belong
  to Fixed Accessories, not marks. A mark term that presupposes
  a tie or bangs form (flower in braid, widow's peak) loses to a
  settled tie or bangs segment that contradicts it: the mark is
  dropped and the drop recorded, never silently kept.

If a variant contradicts the name's defining form, the variant wins:
the name stays in the file as a label but stays out of the prompt,
and the rewrite is recorded. Changing the styling group never
rewrites the colour group, and the reverse.

## Hairstyle colour group

The Hair Colour row holds a base colour plus any number of stacked
patterns, separated by semicolons:

`base {colour}; {pattern}: {colour} at {placement term}; … — {prose supplement}`

Two patterns write placement in their own form instead: gradient
takes no placement (`gradient: {colour}`, the colour the base fades
into toward the tips) and split names the side (`split: {colour} on
the {side}`, the character's own left or right). Every other
pattern uses `at {placement term}`. A pattern with no base colour is
incomplete: the base stays open and is never guessed from the
pattern.

| Pattern | Placement means |
|---|---|
| streak | where the coloured strands run (fringe, one side, scattered) |
| inner | the inner layer, seen under the outer hair or at the ears |
| gradient | no placement; the colour the base fades into toward the tips |
| split | `on the {side}`: which side carries the second colour (character's own left/right) |
| tips | the coloured ends; placement states how far up they reach |

Placement is a selectable placement term, not free prose and not
a carrier row: fringe, sidelocks, nape, ear-side inner layer,
face-framing streaks, one side, scattered, ahoge — listed in
`vocabulary-hair.md` under color_pattern, where carrier rows
(dyed bangs, colored sidelocks, money piece, …) are lookup
carriers for those placements, not selectable values. Tips
placement is a landmark term instead (chin / shoulder / chest /
waist / hip): how far up the coloured ends reach. One side
states the character's own side in the segment: `at one side
(left)`. Where no term fits, the placement stays in the row's
prose supplement after an em dash and the pattern's placement
half is open; the pattern type and colour still settle. An
ahoge placement presupposes an ahoge mark; without one the
placement is open. Write each colour as a hue
plus how light, dark or muted it is.
Patterns stack: base black with an inner layer and a fringe streak
is three cores, each kept in every picture. Palette choice belongs
to color-design by skill name; this row records where each colour
sits. A single-colour design is base alone, with no pattern segment.
