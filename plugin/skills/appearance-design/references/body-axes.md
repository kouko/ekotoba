# Body axes: apparent_age, proportion, body_shape

Three independent axes recorded in the Body section. Settle each on
its own; never infer one from another, from real age, or from build
prose. Write the enum token first, then an optional prose supplement
after an em dash for individual detail (mass, muscle, weathering).
Supplement text splits in two: visible detail compiles as an
attribute; meta notes (a deliberate-deviation record, a relation to
real age) guide the design only and never enter a prompt.
Rendering simplification is a style choice, not body data, and does
not belong in these rows.

## apparent_age

How old the figure looks, apart from real age.

| Value | Reads as |
|---|---|
| child | clearly a child |
| teen | adolescent |
| young-adult | late teens to twenties |
| adult | settled adult |
| middle-aged | visibly past youth, not elderly |
| elder | elderly |

## proportion

The coarse head-to-body class. Bands are anchors, not a partition; a
figure between bands keeps the nearer class and records the exact
count under Head-to-Body Ratio.

| Value | Heads tall | Typical use |
|---|---|---|
| chibi | about 2-3 | miniature / super-deformed form of any age |
| compact | about 4-5.5 | short figure, mini form |
| stylized | about 5.5-6.5 | manga, anime and webtoon standard |
| realistic-adult | about 6.5-7.5 | realistic adult |
| elongated | about 8 or more | heroic or fashion figure; say which in the supplement |

## body_shape

The torso outline class, shared across sexes, defined by the width
relations of shoulders, waist and hips. Mass and muscle go in the
prose supplement, not in the enum.

| Value | Shoulder / waist / hip relation |
|---|---|
| trapezoid | shoulders slightly wider than the waist, balanced chest |
| inverted-triangle | shoulders and chest clearly wider than a narrow waist |
| rectangle | shoulders, waist and hips about the same width |
| triangle | waist and hips wider than the shoulders |
| oval | widest through the midsection |
| hourglass | chest and hips balanced over a narrow waist |

For a child or teen apparent age, describe body_shape only in
neutral shoulder, waist and hip terms; hourglass is an adult class
and is not used for a minor.

## Age baseline bands and combination check

Each apparent_age has a baseline proportion band. The axes stay
independent, but a combination outside the baseline must be recorded
as deliberate design, not left as a silent mismatch; if it is not
deliberate, one axis was filled in wrong and must be corrected.

| apparent_age | baseline proportion |
|---|---|
| child | about 4-5 heads (compact) |
| teen | about 6-6.5 heads (stylized) |
| young-adult | about 7-7.5 heads (realistic-adult) |
| adult | about 7.5-8 heads (realistic-adult upper end to elongated) |
| middle-aged | about 7-7.5 heads (realistic-adult) |
| elder | about 6.5-7 heads (realistic-adult, shortened by posture) |

Head count itself carries age: below about seven heads a figure
reads young whatever the face says, and a mature face needs the
upper bands to sit comfortably. These bands are a guardrail from
industry convention, not a measurement formula; position inside a
band is a design choice.

### Facial-style adjustment

Within the baseline band, facial style positions the chosen count
across the band (about half a head end to end), never across the
band edge:

| Facial style | Position in band |
|---|---|
| mature features (high eye line, defined nose bridge, pointed chin) | upper end |
| neutral | centre |
| youthful features (low eye line, large eyes, round chin) | lower end |

Record the chosen exact count under Head-to-Body Ratio. The
adjustment is a direction hint, not a calculation; deviating from
it needs a recorded reason, not a correction.

Combinations that only work when all three axes are written:

| Figure | apparent_age | proportion | body_shape |
|---|---|---|---|
| Short, sturdy adult | adult | compact | inverted-triangle |
| Early-maturing tall teenager | teen | realistic-adult | trapezoid |
| Miniature version of an adult | adult | chibi | rectangle |

All three rows sit outside their age baseline, so each supplement
must record the deviation as deliberate, for example "compact —
deliberate deviation, short and sturdy" (meta note, not compiled). Leave an axis undecided until it is
settled; a missing axis is information, not a gap to fill by guessing.
