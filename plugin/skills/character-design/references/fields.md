# Fields of the character file

What each field of `../templates/character-file.md` is for, what it holds, what goes elsewhere, and how it is written. This defines a format, so it needs no outside source; the methods for choosing the content, with their sources, are in the other files of this folder.

- The sections and names are those of the template. For rows or sections marked optional, the last column, or the text above the table, says when to leave the row or section out.
- `../SKILL.md` holds the rules for all fields: "Written once" defines a *pointer*, "Who decided" the marks, "What stays out" what no field holds, and "Look words up" the last column.
- "What it is for" says what the field changes in a picture or in later work. Use it to judge what is worth writing and how exact it must be. *Guides only* means that the field shapes other fields or decisions and is not itself written into the description of a picture.
- If two rows that hold features would have the same name, each adds what it is, "Fixed Accessories (glasses)", and a pointer uses that whole name.
- Words in `{ }` show a form. Fill them from this character; never copy them.
- Older files without optional expression/pose rows, the Apparent Age / Proportion / Body Shape rows, or the Nose Shape / Lips rows remain usable unchanged; a missing axis or dimension row means it is undecided, never inferred from the others, and face or hair recorded as free prose compiles as prose with the enum dimensions open. Preserve explicitly skipped requested rows as undecided; otherwise unused optional rows may be absent. Add no migration or automatic rewrite.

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

Who the person is, before any look is decided. It guides stance, expression, way of wearing and carried objects, and never enters the description of a picture. One concrete sentence per row; no lookup.

Leave the section out for a *plain character*, as `../SKILL.md` defines it. Keep it if the user only wants no Background. If an earlier file has no such section, do not add it unasked.

| Item | What it is for | Holds | Does not hold | How to write |
|---|---|---|---|---|
| Wants | Gives stance, gaze and carried objects a direction, so that they belong to one person. Guides only | What the character wants in their life, now or in the long run | A trait word → Personality. A past event that caused it → A Past Event. A wish of one picture → stays out | One sentence that names the thing or state they want |
| Principles | Decides what the character keeps in order, wears or carries even when it is inconvenient. Guides only | What the character will not give up or do otherwise | A trait word → Personality. A habit without a principle behind it → Current Life, Usual Habits. Its cause in the past → A Past Event | One sentence that says what they always or never do |
| Response to Conflict | Guides the usual stance and expression, and how the character reacts in a later scene. Guides only | What the character does when someone or something stands against them | A trait word → Personality. A feeling that nobody could see. A conflict that has happened → A Past Event. The face in an emotion → Expression | One sentence with an action, as someone who watches would see it |

## Background (optional)

Where the look comes from. One or two sentences per cell, as plain facts. Leave the section out if the user wants no background.

| Item | What it is for | Holds | Does not hold | How to write |
|---|---|---|---|---|
| Current Life | A source of small details, such as wear on clothes, that others with the same job would not have. Guides only | How the character lives now: home, money, people, small habits, what they care about when buying things | The age and job again → Age, Identity. A gesture or a way of standing → Usual Habits | Concrete habits and circumstances, not a summary |
| A Past Event | Gives one unusual feature a cause, so that it is not decoration and later changes respect it. Guides only | One past event only, and how the character reacted to it | A life story. The mark it left → What Stays in Appearance | The event, then the reaction |
| What Stays in Appearance | Links story and look: when one changes, it shows what to change in the other. Guides only; a picture takes the features from their own sections | Which visible features come from the two rows above | A feature in full → its own section. Features that these two rows do not explain | Pointers |
| Flaws (optional) | Gives a reason for a posture or for something always carried that the rest does not explain. Guides only | One flaw | A trait that Personality already names. What the character wants → Wants | Leave out if it adds nothing to the rest |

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

The usual stance, gaze, resting expression and hand habits describe what happens
when nothing special happens and, when settled, must be possible together.
The representative pose is an optional reusable alternative, assessed
separately rather than required together with the usual stance or in every
picture. Preserve open/skipped choices and their decision marks.

| Item | What it is for | Holds | Does not hold | How to write |
|---|---|---|---|---|
| Stance | Gives a full-body picture this person's stance, and other poses a base | How the body is held while standing: weight, back, shoulders, feet, arms at rest | What the hands do → Hand Habit. The build → Build. A pose of one picture → stays out | Body parts and where they are, in plain words |
| Representative Pose (optional) | Preserves an optional reusable pose without replacing the usual stance | A selected weight, shoulder, neck/head and silhouette arrangement; feet/arms where relevant | The usual default → Stance. A scene-specific action or sequence → stays out. Body proportions → Build | Visible relationships, one row per chosen variation with its own decision mark; not required in every picture. Keep skipped requested choices undecided; omit if unused |
| Gaze | Decides where head and eyes turn when a picture says nothing about it, and how the character meets other people | Where the character usually looks when someone is there, and the angle of the head | The shape of the eyes → Eye Shape. The feeling in the face → Expression below | Direction, then head. How far the lids are open stands here or in Expression, not in both |
| Expression | The face to use when a picture names no emotion; without it a default smile may appear | The usual face, when nothing happens | The shape of the brows → Usual Brow Shape. Any other expression → the section Expression | What brows, lids and mouth do, not only the name of a feeling. If it is a mix, also the emotions, which one leads and which part shows each, in the forms of Mixed Expression and Emotion |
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

## Colour

Colours that hold for the character whatever the outfit. No shares: they stand under each outfit.

| Item | What it is for | Holds | Does not hold | How to write |
|---|---|---|---|---|
| Common Colours | Keeps new outfits looking like one person's wardrobe. Guides only; a picture takes the colours of its outfit | The colours that the character usually wears, with those of the hair and of Fixed Accessories if they are part of the look; an outfit may use others too. Until there are clothes, the leading colour | A colour that the character hides → Colour Origin. Eye and skin colour, and the exact hair colour → Face and Hair. The colours and shares of one outfit → its colour table. A colour for name, interface and goods → Character Colour | Each colour, and what kind of garment usually has it; hair and Fixed Accessories as pointers. Look up the plain colour; not found is a good result |
| Colour Origin (optional) | Tells why this colour belongs to the character, so that a new outfit or direction keeps it and can choose its place again. Guides only | One colour that means something to this character, and the concrete reason | A colour that only suits the personality, or a liking that you made up. Where it is → the row of the garment or accessory, or Hair Colour, Eye Colour, Skin Colour. A colour that people recognise the character by → Recognition Features. The event behind it in full → A Past Event | "{colour}: {reason}", one sentence, which also says whether the character shows the colour, hides it or does not care. The mark is that of the colour; a note marks a reason from the other side. No lookup. Leave out if there is no concrete reason; for a plain character, unless the user gave both colour and reason |
| Character Colour (optional) | Lets a name, a menu or goods point to the character, and tells members of a group apart. Guides only: in a picture it could colour the clothes by mistake | The colour or combination that stands for the character in name, interface and goods. Its fixed names: Character Colour, "character color", キャラクターカラー | A colour that people recognise on the body → Recognition Features. If the user wants this colour on the character, it is also a colour of the hair or a garment → that row | Each colour, then the template's words about its use. It may equal or differ from the colours on the body; a difference is no contradiction. No lookup. Leave out unless "Character colour" in `../SKILL.md` calls for it |

| Column | What it is for | Holds | Does not hold | How to write |
|---|---|---|---|---|
| Colour and Placement | Lets the same shade be chosen again for the same use, and for no other | The colour, and what it is used for; in Colour Origin, the reason in place of the use | A share → Proportion of an outfit | A hue plus how light, dark or muted it is, then the use or the reason |

## Outfit

For each outfit: one `###` heading, its table of garments and, directly below, its table of colours. Character-specific outfits stay embedded in `characters/<name>.md`. When a character wears a reusable uniform or standalone garment saved in `costumes/<name>.md`, link to that file under this heading and record only character-specific wear and styling overrides (`Usual Wear`, `This Outfit's Hairstyle, Makeup and Fixed Accessories`, and any differing details) instead of duplicating the full table.

The heading holds the outfit's own name, short and used only once, such as its use or season; while the clothes are open, its occasion or Everyday Outfit. A description of the clothes does not belong there but in the rows.

The table of garments. After Design Focus, name the kind of garment first in each row, then its visible parts:

| Item | What it is for | Holds | Does not hold | How to write |
|---|---|---|---|---|
| Whole Outline | Tells this outfit apart when the figure is small, and gives a picture description its large shape before the details | The shape that the clothes of this outfit make together over the body | The outline of body and hair → Silhouette. A single garment → its row | Say where it is wide, where it is narrow, how long it is and where it slants; vague words alone do not do. Every outfit made or added now has this row. An older outfit without it stays so unless the user asks |
| Design Focus (optional) | Tells a later change or a new picture which style the outfit keeps, which item must stay noticeable, and how plain the rest should be. Guides only; a picture takes the look from the garment rows | How much decoration the outfit has, its density; the fashion style or the mix of two, if it has one, and why it suits this character; the most visible item, or the part of it that stands out, and how the other garments support it; a line that differs from Leading Line, with its reason | The look of that item, and the reason for it → its row, Character Core, Background or Identity. The shape of the whole → Whole Outline. What people recognise in every outfit → Recognition Features | "{density}; {style}: {why it suits}; {most visible item or part}: {how other garments support it}": simple, moderate or ornate, the style if there is one, then a short name of the item or part as its row calls it. The mark is that of the item or part; a note marks a density or style from the other side. Look up only the style; — if there is none. Leave out for a plain character, unless the user asked for richer clothes |
| Upper Body | Decides neckline and sleeves, the part of the outfit that is still seen in a half-length picture | The garment of the upper body; also a long one worn over trousers or a skirt, such as a changshan, and in a row of its own a waistcoat, cardigan or other layer that stays on as part of the top | A layer that comes off as outerwear → Outerwear. The trousers or skirt → Lower Body | Kind, then collar, sleeves, length, fastening and colour |
| Lower Body | Decides the line of the legs and how freely the character can move, sit or stride | The trousers or skirt | A one-piece garment → One-Piece | Kind, then length, cut, fastening and colour |
| One-Piece | Keeps it from being drawn as a separate top and skirt | A one-piece garment: a dress, a jumpsuit, a robe worn alone. It replaces Upper Body and Lower Body; do not invent a separate lower garment | An apron → Accessory | As the two rows above. If there is none, or while the kind is open, delete this row and keep those two |
| Outerwear (optional) | Decides what is covered, and what appears when it is opened or taken off | The layer that the character takes off as outerwear, for example indoors; with One-Piece, any layer over it | What stays on under it → Upper Body, One-Piece | As Upper Body. Leave out if there is none |
| Shoes | Completes a full-body picture, and fits ground, work and height of the figure; left out, any shoe may appear | The footwear | Socks and stockings that show → Accessory | Kind, then height, sole, fastening and colour; if the character is barefoot, say so |
| Accessory (optional) | Shows what this outfit is for, and what hands, belt or shoulders carry; without its side it wanders between pictures | A thing worn or carried with this outfit, such as a hat, bag, belt, apron or tool | A thing of every outfit → Fixed Accessories | One row for each: kind, colour, place and the character's own side. Leave out if there is none |
| Usual Wear (optional) | Shows how this person treats clothes, and tells the same garments apart on two characters | How these garments are usually worn: open or closed, rolled up, new, faded or patched, and where | The garments themselves → their rows. A state in one picture, such as wet → stays out | What is seen, and on which garment. Leave out if nothing is special |
| This Outfit's Hairstyle, Makeup and Fixed Accessories (optional) | Lets this outfit break a fixed feature on purpose, without changing it for the other outfits | Only what differs in this outfit from Face and Hair, Body Marks and Fixed Accessories, also a fixed accessory that a garment hides | What stays the same → those sections | The difference in full. Leave out if nothing differs |

| Column | What it is for | Holds | Does not hold | How to write |
|---|---|---|---|---|
| Fit | Decides how far the clothes hide or follow the build, and so the outline of the dressed figure | How close or loose the garment sits, and where on the body | The kind of garment → Visible Feature. The shape of the whole outfit → Whole Outline. How stiff the cloth is → Material | A few words; — where it cannot apply |
| Material | Decides how folds fall and light reflects, so that wool is not drawn like satin; also which season the outfit suits | The cloth or other material, its thickness, softness and sheen | Colour and pattern → Visible Feature. Wear → Usual Wear | All four in one cell, "{fabric}, {thickness}, {softness}, {sheen}"; — where it cannot apply |

The table of colours. "Shares of the area" in `colour.md` says how to choose them and what counts:

| Item | What it is for | Holds | Does not hold | How to write |
|---|---|---|---|---|
| Colour Combination | Sets how calm or how strong in contrast the outfit should look, and guides which share to change if a garment changes. Guides only | The pattern of the shares, and why it fits | The single colours → the rows below | The pattern, then the reason in a few words. Also who chose the roles, if not the one who gave the shares; and why, if the outfit hides an identifying colour on purpose |
| Main Colour (largest area) | The colour that the outfit is seen as from a distance; if a picture shrinks its area, it looks like another outfit | The colour with the largest area, apart from a special colour that is Accent Colour | Which colour identifies the character → Recognition Features | Several colours of one role have one row each; near colours that form one group share a row |
| Sub Colour (optional) | Divides the outfit into clear parts | A colour that supports the main one | A small area that draws the eye → Accent Colour | As Main Colour. Leave out if the pattern has none |
| Accent Colour (optional) | Leads the eye to what should be noticed on the outfit | The colour of a small area that draws the eye; also a special colour that the character shows, on clothes, hair or skin, whatever its area | A colour that the character hides → the row of the garment or accessory, or Hair Colour, Eye Colour, Skin Colour. A colour for name, interface and goods → Character Colour. Its size → the row of what carries it | As Main Colour. Leave out if the pattern has none |

| Column | What it is for | Holds | Does not hold | How to write |
|---|---|---|---|---|
| Colour and Placement | Shows which garments share a colour, so that a change does not break the balance unnoticed | The colour in short, and the garments, hair or accessories that carry it | The exact colour → the row of the garment or accessory, Hair Colour | "{colour}: {garment}, {garment}" |
| Proportion | Lets the balance be judged and passed on. Guides only: a picture description names garments and colours, without percentages | The share of the visible area of this outfit | The numbers of the pattern: Colour Combination has — here | "about {N}%" |
| Who Decided | Shows whether the AI may rebalance the outfit without asking. Guides only | Who decided the share | Who chose the role, if someone else → Colour Combination. Who decided the colour of a garment → its row | One mark |
| Lexicon Word: Tag (Result) | Keeps the column the same in all tables; — prevents a second lookup that could disagree with the first | Nothing: the colour is looked up where the garment, accessory or hair stands | A word or tag → the row of the garment or accessory, Hair Colour | Always — |

## Can Change and Cannot Change (optional)

What a later outfit or version may change. Leave the section out if there is nothing to say beyond Recognition Features.

| Item | What it is for | Holds | Does not hold | How to write |
|---|---|---|---|---|
| Can Change | Gives a new outfit or version room, so that the AI neither copies everything nor asks about each point. Guides only | Features that may change while the character stays the same person | A change that one outfit already makes → that outfit | Pointers, and how far the change may go |
| Cannot Change | A limit to check each new outfit or version against before it is shown; only a request of the user goes beyond it. Guides only | Features that must stay | What people recognise the character by → Recognition Features; repeat it here only if the user says that it must stay | Pointers |

## Reference Image (optional)

The picture that the user approved, and no other. The character file stays the master. Leave the section out until there is one.

| Item | What it is for | Holds | Does not hold | How to write |
|---|---|---|---|---|
| Image Location | Lets a new picture be compared with the look that the user approved. Guides only | Where the picture is | A description of the picture | One path or link |
| Outfit in Image | Tells which clothes in the picture to compare, so that another outfit is not taken for an error. Guides only | Which outfit the picture shows | The garments → Outfit | The outfit's name, exactly as in its heading |
