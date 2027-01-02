# Appearance fields

These shared ordinary-character file definitions apply to ../templates/appearance-file.md. Read ../SKILL.md for ownership, pointers and lookup rules. Keep core and garments open as undecided and omit Background. Design the resting expression; basic expressions and a representative pose are optional visible choices, without biography questions or required counts. Keep gaze and hand habits open unless supplied. Retain supplied facts and decision marks; personality examples guide visual impressions, not inferred inner traits. AI-added acquired marks require an already established cause; invent none.

Older files without the optional expression section, the representative-pose row, the Apparent Age / Proportion / Body Shape rows, or the Nose Shape / Lips rows remain usable unchanged; a missing axis or dimension row means it is undecided, never inferred from the others, and face or hair recorded as free prose compiles as prose with the enum dimensions open. Add no migration or automatic rewrite. Preserve explicitly skipped requested rows as undecided; otherwise unused optional rows may be absent. These definitions specify the shared format; sourced selection methods are in this skill's method files.

## Columns of all tables

A column that only one section has, or that means something else there, is defined in that section.

| Column | What it is for | Holds | Does not hold | How to write |
|---|---|---|---|---|
| Content | Gives the other sections and later skills one fact to build on instead of guesses | The fact that the row asks for | A look in full → the section of that part; here only a pointer to it | A plain fact, in a few words unless the row says otherwise |
| Visible Feature | What a picture is drawn from. Left vague, every picture fills the gap in another way | A visible lasting feature applicable across outfits, or an explicitly selected reusable expression/pose variant used only when chosen | A bare impression or trait → Impression, Personality. What one outfit alone has, such as a collar, a tool, a colour or a shape in the outline → that outfit, also when the user named it. If it is always worn or carried → Fixed Accessories | The part and its form, exact enough to draw it the same way twice. Name a colour, not only "calm colours" |
| Who Decided | Tells the AI what it may not change by itself, and the user what was invented. Guides only | Who decided the content of the row | How well a word fits → the last column | Exactly one of the three marks in the template's note |
| Lexicon Word: Tag (Result) | Makes the wording more exact, and gives the skill that writes a prompt a checked tag instead of a guessed one. The word may enter a picture description, the tag and the result do not | The dataset's word (retaining a necessary Japanese original), its exact stored tag as a distinct value, and one result | Your own description → the content of the row | As "Look words up" says; — if there is nothing to look up, or the row only points or is undecided |

## Basic Data

Who the character is, as plain facts.

| Item | What it is for | Holds | Does not hold | How to write |
|---|---|---|---|---|
| Name | Lets the user call the character up again, and names the saved file. Guides only | What the character is called | A title or job → Identity | The name, with a reading or nickname if the user gives one |
| Age | Real age only; sets which clothes and words are fit, above all for a minor | How old the character is | How old they look → Apparent Age. Signs of age on the face or body → Face and Hair, Build | A number or a narrow band |
| Gender | Settles it for picture and text, so that it is not guessed from hair or clothes | The character's gender | Build → Build. Clothes → Outfit | One word or a short phrase, as the user puts it. `1girl` and `1boy` count people, so they are partial match unless the lookup shows that they mean exactly this gender |
| Era and World | Limits which garments, materials, hairstyles and objects can exist, in later outfits too | The era, the place or culture, and the level of technology or magic | The place of one picture, or a drawing style → stays out | One line |
| Identity | Gives a reason for clothes, tools and signs of work; a later outfit can start from it. A picture shows those, not the title | The work, social position or role that others know the character by | How they live with it → Current Life. Its clothes and tools → Outfit, or Fixed Accessories | A short phrase |
| Personality | The reason behind the choice of face, hair and habits, and a guide to how the character would act in a new situation. Guides only | What the character is like inside: lasting traits, such as speaking little, and every word that the user calls Personality | What they want, insist on or do in a conflict → Character Core. How they come across to a viewer, such as aloof or quiet, if the user did not place the word → Impression. What shows a trait → the section of that part. A mood of one picture → stays out | A few short traits; two may contradict each other |

## Character Core (optional)

These shared story rows are placeholders here. Keep the section and leave
each row undecided without requesting answers; character-design can fill it
later. Their definitions below explain compatibility, not an appearance task.

| Item | What it is for | Holds | Does not hold | How to write |
|---|---|---|---|---|
| Wants | Gives stance, gaze and carried objects a direction, so that they belong to one person. Guides only | What the character wants in their life, now or in the long run | A trait word → Personality. A past event that caused it → A Past Event. A wish of one picture → stays out | One sentence that names the thing or state they want |
| Principles | Decides what the character keeps in order, wears or carries even when it is inconvenient. Guides only | What the character will not give up or do otherwise | A trait word → Personality. A habit without a principle behind it → Current Life, Usual Habits. Its cause in the past → A Past Event | One sentence that says what they always or never do |
| Response to Conflict | Guides the usual stance and expression, and how the character reacts in a later scene. Guides only | What the character does when someone or something stands against them | A trait word → Personality. A feeling that nobody could see. A conflict that has happened → A Past Event. The face in an emotion → Expression | One sentence with an action, as someone who watches would see it |

## Impression

How the character comes across to someone who only sees them. It may differ from Personality: a kind person can look cold. A word that the user calls Personality, as in "an aloof personality", stays there with the user's mark; if it also shows, it stands here too, with its visible features.

| Item | What it is for | Holds | Does not hold | How to write |
|---|---|---|---|---|
| Impression | Shows which features to keep or change when the effect should change. Guides only | One impression and the features that cause it | What sets the character apart from others → Recognition Features | One row per impression |

| Column | What it is for | Holds | Does not hold | How to write |
|---|---|---|---|---|
| Impression | The aim against which face, clothes and colours are chosen and checked | The impression itself | A trait that does not show → Personality. A mood of one picture → stays out | One word or a short phrase |
| Visible Feature | Proves that the impression can be drawn; with nothing here it is only a claim | The features that give this impression | A feature in full → its own section | Pointers, never empty |
| Who Decided | Shows whether the AI may choose another impression, apart from who chose the features. Guides only | Who decided the impression | Who decided each feature → its own section | One mark |
| Lexicon Word: Tag (Result) | Names the exact shade of the impression, such as aloof or shy, to compare the features with | The word for the impression only | Words for the features → their own sections | As in all tables |

## Recognition Features

What people recognise this character by, among others of the same kind. At least one, usually a few: the row Feature 1 says which comes first; the others follow, the strongest first. Except for a plain character, every feature that carries a recognition check has a row, also one that was there before the check. Everything here but Leading Line must be visible in every outfit; an outfit that hides it on purpose says why in its own rows, for a colour under Colour Combination.

| Item | What it is for | Holds | Does not hold | How to write |
|---|---|---|---|---|
| Feature 1 | What every picture and new outfit must keep in sight, so that the character is not taken for another. If space or detail is short, this stays first | The strongest feature that others of the same kind do not have and that can be seen in a small full-body picture: the outline of the hair, the build, or another large shape or area of colour that lasts. If the user names another feature as the most important, it stays here; if it is too small to be seen then, the small check is told as not met, with a suggestion. For a plain character, a feature that it already has, however small; add none for the sake of recognition | A small hair clip, a mole, an expression or another small thing that you chose → Feature 2 or later. A feature that only gives an impression → Impression. The feature in full → its own section. A colour for name, interface and goods → Character Colour | A pointer; for a colour, see below |
| Feature 2 (optional) | Still tells the character apart when the first feature is hidden, such as from behind or in a close view | The next strongest, which may be small: a mark, an accessory, a habit; go on with Feature 3 if needed | As Feature 1, but small things may stand here | As Feature 1. Leave out if Feature 1 carries every check, or for a plain character if one is enough |
| Pattern Theme (optional) | Gives new garments and ornaments a shape to repeat, so that different outfits still belong to one character. A picture shows the shapes, not the name of the theme | The theme whose shapes return on the character, and what carries it in every outfit | What carries it in one outfit → that garment's row | The theme in full if it stands nowhere else, then pointers. Leave out if there is no theme |
| Leading Line (optional) | Lets hair, clothes and objects made later share a line with the parts already there, so that they look like one design. Guides only; a picture takes the forms from the rows of the parts | The leading line: curved, straight, pointed or a mix; why it suits this person; the parts that show it; the opposite line, if any, with its reason | The form of a part → its own row. The outline → Silhouette, Whole Outline. Motifs of a theme → Pattern Theme. Another line in one outfit → Design Focus of that outfit | "{line}: {reason}; {part} (see {item})", then the opposite line in the same way. A garment always names its outfit too: "{part} (see {item} in {outfit name})". No lookup. Leave out if there is no leading line |

**An identifying colour.** If people recognise the character by a colour or a combination of colours, it has a row here, with a pointer to each place: "{short name} (see Hair Colour and Eye Colour)". If only clothes carry it, point to Common Colours. If hair shape, an accessory or build is what identifies the character, do not add a colour.

## Body

| Item | What it is for | Holds | Does not hold | How to write |
|---|---|---|---|---|
| Apparent Age | Sets how old the figure looks, apart from real age and from proportion, so a short adult is not read as a child and a tall teenager is not read as an adult | Exactly one of child, teen, young-adult, adult, middle-aged, elder, with an optional prose supplement after an em dash | Real age → Age. Head count → Proportion. Outline shape → Body Shape. Signs of age on the face → Face Shape, Wrinkles | The enum token first, then the supplement if any: "adult — weathered, looks older than the real age". Never infer it from Age, Proportion or Body Shape; check the age baseline band in appearance-design references/body-axes.md; leave undecided until settled |
| Proportion | Fixes the coarse head-to-body class in every picture, so the figure does not drift taller, shorter or chibi when the style or scene changes | Exactly one of chibi (about 2-3 heads), compact (about 4-5.5 heads), stylized (about 5.5-6.5 heads), realistic-adult (about 6.5-7.5 heads), elongated (about 8 heads or more), with an optional prose supplement after an em dash | The exact head count → Head-to-Body Ratio. Outline shape → Body Shape. Height and mass → Build | The enum token first, then the supplement if any: "compact — legs shorter than the torso". The bands are anchors, not a partition; a figure between bands keeps the nearer class and records the exact count under Head-to-Body Ratio. Never infer it from Apparent Age or Body Shape; a baseline deviation is recorded deliberate in the supplement (meta note, not compiled) |
| Body Shape | Fixes the torso outline class shared across sexes, so the silhouette does not drift between pictures | Exactly one of trapezoid, inverted-triangle, rectangle, triangle, oval, hourglass, defined by shoulder, waist and hip width relations in appearance-design references/body-axes.md; hourglass is adult-only, a minor uses neutral shoulder/waist/hip terms, with an optional prose supplement after an em dash for mass and muscle | Height and mass detail -> Build. Head count -> Proportion. How old the figure looks -> Apparent Age | The enum token first, then the supplement if any: "inverted-triangle — broad shoulders, lean". Never infer it from Apparent Age or Proportion |
| Build | Keeps height and mass the same from picture to picture, and decides how clothes hang and how tall the character stands beside others | Height, frame, mass, limbs, and how work or habit has shaped them | The overall outline → Silhouette. Head size against height → Proportion, Head-to-Body Ratio. How old the figure looks → Apparent Age. Outline class → Body Shape. The face → Face Shape. How the body is held → Stance. A scar → Body Marks | Only the points that matter for this character; without a number, compare the height with people or things. For a minor only height, shoulders and limbs, in neutral words |
| Head-to-Body Ratio (optional) | Keeps a child-like or a long figure from drifting to ordinary proportions when the drawing style changes. For a picture, write what it looks like, not only the number | The total height counted in heads, refining the Proportion class when the figure sits between bands | A miniature version for one picture → stays out | "about {N} heads tall" and what that looks like. Leave out unless the character is meant to have it in every picture |
| Silhouette | Tells the figure apart when it is small, dark or seen from behind, where face and colours are lost; also a check that a new outfit does not hide that shape | Only the outline of body and hair, as if filled in black | Single measures of the body → Build. The shape that clothes make → Whole Outline. How the body is held → Stance. A fixed accessory → Fixed Accessories | Say where it is wide, where it is narrow, and what shape the hair makes; vague words alone do not do. Details of build and hair as pointers. For a minor, as in Build |

## Face and Hair

Write a colour as a hue plus how light, dark or muted it is. If one item has two colours, write both and where each is.

A beard or lasting wrinkles get a row of their own here, Beard or Wrinkles; ears or congenital horns only when they are distinctive, Ears or Horns. Nose Shape and Lips are ordinary rows, not distinctive-only.

| Item | What it is for | Holds | Does not hold | How to write |
|---|---|---|---|---|
| Face Shape | Keeps the head the same person from every side, also when the hair changes | Exactly one of oval, round, square, oblong, heart, diamond, triangle, defined in appearance-design references/face-hair-structure.md, with an optional prose supplement after an em dash for jaw and chin detail | Ears → Ears. Nose form → Nose Shape. A beard → Beard. Hair that covers the outline → Hairstyle | The enum token first, then the supplement if any: "heart — narrow pointed chin". Never infer it from the hairstyle; leave undecided until settled |
| Eye Shape | Keeps the face the same person in a close view, whatever the emotion | Exactly one of almond, round, narrow, with an optional prose supplement after an em dash for tilt, lids, spacing, iris size and placement, an unusual pupil | Colour → Eye Colour. Where they look → Gaze. Eyes in an emotion → Expression | The enum token first, then the supplement if any: "almond — upturned outer corners, double lids" |
| Usual Brow Shape | The starting point that every expression moves away from and returns to; without it a passing frown can become the usual face | One shape of straight, arched, angled and one weight of thin, thick, with an optional prose supplement after an em dash for resting angle, length and distance to the lid | Brows that show a feeling → Expression | Shape then weight, without a feeling: "arched, thin — high above the lids" |
| Nose Shape | Keeps the profile and the centre of the face the same in close views | Exactly one of small, straight, aquiline, button, with an optional prose supplement after an em dash for bridge height, length and tip | A scar on it → Body Marks | The enum token first, then the supplement if any: "straight — high bridge" |
| Lips | Keeps the mouth the same person at rest, apart from expression and make-up | Exactly one of thin, full, small, wide, with an optional prose supplement after an em dash for corner shape and asymmetry | Lip colour and edge → Makeup. The mouth in an emotion → Expression | The enum token first, then the supplement if any: "full — corners slightly upturned at rest" |
| Hairstyle | Fixes the outline of the head and what falls over the face, from every side | The styling group: a hairstyle name (a visual-lexicon term where one exists) plus variant elements length_delta (shorter/as-is/longer, enum), bangs (a bangs term, or keep/none), tie (a tie term, or loose) and marks (mark terms, plus optional prose supplement); unless the character is plain, one irregular detail in marks | Colour → Hair Colour. An ornament that is always worn → Fixed Accessories. Another hairstyle for one outfit → This Outfit's Hairstyle, Makeup and Fixed Accessories | Semicolon segments, as-is and keep omitted: "bob cut; length: longer; bangs: blunt bangs; tie: loose; marks: ahoge". The side of a parting is the character's own. A variant contradicting the name wins and the name stays out of the prompt; changing styling never rewrites Hair Colour |
| Hair Colour | Keeps a large area next to the face the same, and is a fixed point for the colours of clothes | The colour group: a base colour plus any number of stacked patterns (streak/inner/gradient/split/tips), each with its colour and a placement term | Its shape → Hairstyle. The colour of an ornament → the ornament's row. Palette choice → color-design | Semicolon segments: "base black; inner: deep red at nape; streak: white at fringe". Each colour a hue plus how light, dark or muted it is; split side is the character's own. Single colour is base alone |
| Eye Colour | Keeps the irises the same in close views | The colour of the irises | The same colour repeated on the clothes → the row of the garment or accessory. Shape → Eye Shape. Pupils and highlights in an emotion → Expression | As above; if the eyes differ, each with its side |
| Skin Colour | Keeps the skin from turning lighter or darker between pictures, and shows which colours will stand out beside it | The colour of the skin | A blush → Expression, or Makeup if it is make-up. Birthmarks, freckles, a lasting tan line and scars → Body Marks | As above |
| Makeup (optional) | Separates lasting colour on the face from a blush or tiredness, so that it is neither lost nor added at random | The make-up usually worn in every outfit | Make-up of one outfit → This Outfit's Hairstyle, Makeup and Fixed Accessories. Make-up for one picture → stays out | Item, colour, place and strength. If the bare face matters, write that there is none; otherwise leave the row out |
| Ears | Keeps an unusual ear from being drawn as an ordinary one | Ears of a distinctive form, also a notched one from birth | A notch from an injury → Body Marks. An earring → Fixed Accessories, Accessory | Size, form and angle; the side if they differ |
| Beard | Keeps it from coming and going or changing length | A beard that is always there | Hair of the head → Hairstyle | Shape, length, how it is kept, and its colour if it is not that of the hair |
| Wrinkles | Keeps age or strain in a calm face from being smoothed out | Lines that stay when the face is at rest | Lines that only an emotion makes → Expression | Where they are and how deep |
| Horns | Keeps congenital horns consistent from picture to picture | Horns that grow naturally on the head | Worn horn accessories → Fixed Accessories or outfit Accessory | Shape, length, curve, material look and colour; the side if they differ |

## Body Marks

Permanent or lasting marks on the skin or body, congenital and acquired in one table. When there is none, keep the single neutral row `Body Marks`, write `none` under `Visible Feature` and `—` in the four columns after it. When marks exist, replace that neutral row with one row per mark under its own specific name (such as `mole`, `freckles`, `birthmark`, `tan line`, `tattoo`, `scar`).

Record visible appearance first: colour, edge, and surface difference from surrounding skin. When origin is known, optionally note congenital form or acquired age, healing or fading; when origin is unspecified, do not guess congenital versus acquired. Only AI-added acquired marks must trace to `Current Life`, `A Past Event` or `Identity`; user-specified and pre-existing marks are exempt and never force backstory.

| Item | What it is for | Holds | Does not hold | How to write |
|---|---|---|---|---|
| Body Marks | Default neutral row when the character has no body marks; makes "confirmed none" explicit without pre-populating blank `mole` or `scar` rows | `none` when absent; replaced by specific mark rows (`mole`, `freckles`, `birthmark`, `tan line`, `tattoo`, `scar`) when present | Worn or carried objects → Fixed Accessories. Congenital horns → Horns under Face and Hair. How an event happened → A Past Event. A fresh wound of one picture → stays out | When none: `none` under `Visible Feature` and `—` in the four columns after it. When present: size, shape, length, direction and colour, one row per mark |

| Column | What it is for | Holds | Does not hold | How to write |
|---|---|---|---|---|
| Location | Keeps the mark from moving to another spot between pictures | The part of the body, close enough to find it again | The side → Left/Right | The body part, and near which edge or point of it |
| Left/Right | Keeps it from changing sides when the view turns or a picture is mirrored | The side, from the character's own view | The side as the viewer sees it | left, right, both sides or centre |
| Quantity | Keeps a single one from being doubled, or a pair from losing one | How many there are at this place | Size → Visible Feature | A number; for what nobody counts, such as freckles, an amount such as sparse |
| Current State | Decides surface and colour in a close view: an old scar and a new one, or a faint and a dark mark, are drawn differently | Visible appearance first: colour, edge, and surface difference from surrounding skin (and whether it moves with the skin or pulls). When origin is known, optionally note congenital form or acquired age/healing/fading; when origin is unspecified, do not guess. Only AI-added acquired marks must trace to `Current Life`, `A Past Event` or `Identity`; user-specified and pre-existing marks are exempt | Its cause → A Past Event. Its basic shape → Visible Feature | Colour, edge and surface difference from surrounding skin; optional age/origin when known |

## Fixed Accessories

Things worn or carried in every outfit, including worn horn accessories (or under outfit `Accessory` if tied to one outfit). One row for each; when there are multiple, name them `Fixed Accessories (name)`. If there is none, keep the row `Fixed Accessories`, write `none` under `Visible Feature` and `—` in the four columns after it.

| Item | What it is for | Holds | Does not hold | How to write |
|---|---|---|---|---|
| Fixed Accessories | Carries over into every new outfit, and tells which hand, ear or part of the body is already taken | A thing that is worn or carried in every outfit, including worn horn accessories | A thing of one outfit → Accessory. What one outfit takes off, hides or changes → This Outfit's Hairstyle, Makeup and Fixed Accessories. Marks on the body → Body Marks | Kind, shape, colour and material; `none` when absent |

| Column | What it is for | Holds | Does not hold | How to write |
|---|---|---|---|---|
| Location | Keeps the accessory from moving to another spot between pictures | The part of the body, close enough to find it again | The side → Left/Right | The body part, and near which edge or point of it |
| Left/Right | Keeps it from changing sides when the view turns or a picture is mirrored | The side, from the character's own view | The side as the viewer sees it | left, right, both sides or centre |
| Quantity | Keeps a single one from being doubled, or a pair from losing one | How many there are at this place | Size → Visible Feature | A number |
| Current State | Decides surface and fit in a close view: a worn and a new ring are drawn differently | Wear and how it sits | Its cause → A Past Event. Its basic shape → Visible Feature | Wear, then how it sits |

## Usual Habits

The usual stance and resting expression describe what happens at rest and,
when settled, must be possible together. A selected representative pose is an
optional reusable alternative to that stance, assessed separately rather than
required in every picture. Leave unselected stance/pose and skipped requested
choices undecided; keep gaze and hand habits open unless supplied.

| Item | What it is for | Holds | Does not hold | How to write |
|---|---|---|---|---|
| Stance | Gives a full-body picture this person's stance, and other poses a base | How the body is held while standing: weight, back, shoulders, feet, arms at rest | What the hands do → Hand Habit. The build → Build. A pose of one picture → stays out | Body parts and where they are, in plain words |
| Representative Pose (optional) | Preserves an optional reusable pose without replacing the usual stance | A selected weight, shoulder, neck/head and silhouette arrangement; feet/arms where relevant | The usual default → Stance. A scene-specific action or sequence → stays out. Body proportions → Build | Visible relationships, one row per chosen variation with its own decision mark; not required in every picture. Keep skipped requested choices undecided; omit if unused |
| Gaze | Decides where head and eyes turn when a picture says nothing about it, and how the character meets other people | Where the character usually looks when someone is there, and the angle of the head | The shape of the eyes → Eye Shape. The feeling in the face → Expression below | Direction, then head. How far the lids are open stands here or in Expression, not in both |
| Expression | The face to use when a picture names no emotion; without it a default smile may appear | The usual face, when nothing happens | The shape of the brows → Usual Brow Shape. Other selected expressions → the optional Expression section | What brows, lids and mouth do, not only the name of a feeling; for a mix, name the emotions, which leads, and which part shows each |
| Hand Habit | Gives idle hands something of this person's to do, and shows which hand must be free | What the hands do again and again when idle or nervous, or as a usual action, such as a streamer's wave | How the arms rest → Stance. An action of one picture → stays out. The object they touch, in full → its own row | Which hand, what it touches and how; also when, if it is not always. One row per action |
| Unsuitable Poses and Reasons (optional) | Stops a later picture from choosing a pose that contradicts the character, and offers another. Guides only | A pose that would break the character | A pose unwanted in one picture only → stays out | The pose, the reason, and what the character does instead, all visible. No lookup, so that no later skill uses a tag of it. Leave out if there is none |

## Expression (optional)

Explicitly selected reusable expressions, each used when that variant is wanted.
The usual face stays under Usual Habits; variants do not replace it and are not
required together or in every picture. A scene's passing emotion stays out
unless the user selects it for reuse. No set or number is mandatory. Preserve
skipped requested rows as undecided; omit unused rows/section when none are wanted.

| Item | What it is for | Holds | Does not hold | How to write |
|---|---|---|---|---|
| Single Expression (optional) | Lets a picture that calls for this emotion show it in this person's way, not in the common one | An expression of one emotion | A mix → Mixed Expression | One row per expression. Leave out if unused; keep a skipped requested choice undecided |
| Mixed Expression (optional) | Keeps an intended contradiction in the face from being corrected as a mistake | An expression that mixes emotions on purpose; it is not a mistake | Two expressions at different times → a row each | One row per expression. In each part of the face write which emotion it shows, "{visible form} ({emotion})". Leave out if unused; keep a skipped requested choice undecided |

| Column | What it is for | Holds | Does not hold | How to write |
|---|---|---|---|---|
| Emotion | Tells which picture calls for this expression, and which side wins if a mix has to be simplified | The emotion; for a mix, all of them and which one leads | What the face looks like → the next three columns | One word; for a mix, "{emotion} + {emotion}, led by {emotion}" |
| Brows | Separates emotions that share a mouth or eyes, such as a calm smile and an angry one | What the brows do in this expression | Their usual shape → Usual Brow Shape | Where the inner and outer ends are |
| Eyes | Shows how strong the emotion is, and whether the eyes agree with the mouth | What lids, pupils and highlights do; also tears and a blush | Their usual shape and colour → Eye Shape, Eye Colour | What differs from the usual eyes |
| Mouth | Keeps the emotion from being overdone, such as a faint smile that becomes a grin | What the mouth does, teeth included | Lip colour → Makeup | The corners, how far it is open, what shows |

## Outfit

Keep every garment row open as undecided. The columns are the shared ordinary-character format; costume-design owns their values. Fit is fit, Material is material, Colour and Placement is colour and placement, Proportion is visible area share; each remains open here.
