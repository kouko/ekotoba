# Fields of the character file

What each field of `../templates/character-file.md` is for, what it holds, what goes elsewhere, and how it is written. This defines a format, so it needs no outside source; the methods for choosing the content, with their sources, are in the other files of this folder.

- The sections and names are those of the template. 可省略 means optional: the last column, or the text above the table, says when to leave the row or section out.
- `../SKILL.md` holds the rules for all fields: "Written once" defines a *pointer*, "Who decided" the marks, "What stays out" what no field holds, and "Look words up" the last column.
- "What it is for" says what the field changes in a picture or in later work. Use it to judge what is worth writing and how exact it must be. *Guides only* means that the field shapes other fields or decisions and is not itself written into the description of a picture.
- If two rows that hold features would have the same name, each adds what it is, 「固定配件（眼鏡）」, and a pointer uses that whole name.
- Words in `{ }` show a form. Fill them from this character; never copy them.
- Older files without optional expression/pose rows remain usable unchanged. Preserve explicitly skipped requested rows as 還沒決定; otherwise unused optional rows may be absent. Add no migration or automatic rewrite.

## Columns of all tables

A column that only one section has, or that means something else there, is defined in that section.

| 欄 | What it is for | Holds | Does not hold | How to write |
|---|---|---|---|---|
| 內容 | Gives the other sections and later skills one fact to build on instead of guesses | The fact that the row asks for | A look in full → the section of that part; here only a pointer to it | A plain fact, in a few words unless the row says otherwise |
| 看得見的特徵 | What a picture is drawn from. Left vague, every picture fills the gap in another way | A visible lasting feature applicable across outfits, or an explicitly selected reusable expression/pose variant used only when chosen | A bare impression or trait → 印象, 個性. What one outfit alone has, such as a collar, a tool, a colour or a shape in the outline → that outfit, also when the user named it. If it is always worn or carried → 固定配件 | The part and its form, exact enough to draw it the same way twice. Name a colour, not only "calm colours" |
| 誰決定的 | Tells the AI what it may not change by itself, and the user what was invented. Guides only | Who decided the content of the row | How well a word fits → the last column | Exactly one of the three marks in the template's note |
| 詞彙庫的詞：標籤（結果） | Makes the wording more exact, and gives the skill that writes a prompt a checked tag instead of a guessed one. The word may enter a picture description, the tag and the result do not | The dataset's word for the content, its tag and one result | Your own description → the content of the row | As "Look words up" says; — if there is nothing to look up, or the row only points or is 還沒決定 |

## 基本資料

Who the character is, as plain facts.

| 項目 | What it is for | Holds | Does not hold | How to write |
|---|---|---|---|---|
| 名字 | Lets the user call the character up again, and names the saved file. Guides only | What the character is called | A title or job → 身分 | The name, with a reading or nickname if the user gives one |
| 年齡 | Sets how old face, build and posture look, and which clothes and words are fit, above all for a minor | How old the character is, and how old they look if that differs | Signs of age on the face or body → 臉與頭髮, 體型 | A number or a narrow band; if looks and real age differ, both |
| 性別 | Settles it for picture and text, so that it is not guessed from hair or clothes | The character's gender | Build → 體型. Clothes → 服裝 | One word or a short phrase, as the user puts it. `1girl` and `1boy` count people, so they are 只是相近 unless the lookup shows that they mean exactly this gender |
| 年代與世界 | Limits which garments, materials, hairstyles and objects can exist, in later outfits too | The era, the place or culture, and the level of technology or magic | The place of one picture, or a drawing style → stays out | One line |
| 身分 | Gives a reason for clothes, tools and signs of work; a later outfit can start from it. A picture shows those, not the title | The work, social position or role that others know the character by | How they live with it → 現在的生活. Its clothes and tools → 服裝, or 固定配件 | A short phrase |
| 個性 | The reason behind the choice of face, hair and habits, and a guide to how the character would act in a new situation. Guides only | What the character is like inside: lasting traits, such as speaking little, and every word that the user calls 個性 | What they want, insist on or do in a conflict → 人物核心. How they come across to a viewer, such as 冷淡 or 文靜, if the user did not place the word → 印象. What shows a trait → the section of that part. A mood of one picture → stays out | A few short traits; two may contradict each other |

## 人物核心（可省略）

Who the person is, before any look is decided. It guides stance, expression, way of wearing and carried objects, and never enters the description of a picture. One concrete sentence per row; no lookup.

Leave the section out for a *plain character*, as `../SKILL.md` defines it. Keep it if the user only wants no 背景. If an earlier file has no such section, do not add it unasked.

| 項目 | What it is for | Holds | Does not hold | How to write |
|---|---|---|---|---|
| 想要什麼 | Gives stance, gaze and carried objects a direction, so that they belong to one person. Guides only | What the character wants in their life, now or in the long run | A trait word → 個性. A past event that caused it → 一件往事. A wish of one picture → stays out | One sentence that names the thing or state they want |
| 堅持什麼 | Decides what the character keeps in order, wears or carries even when it is inconvenient. Guides only | What the character will not give up or do otherwise | A trait word → 個性. A habit without a principle behind it → 現在的生活, 平常的習慣. Its cause in the past → 一件往事 | One sentence that says what they always or never do |
| 遇到衝突怎麼做 | Guides the usual stance and expression, and how the character reacts in a later scene. Guides only | What the character does when someone or something stands against them | A trait word → 個性. A feeling that nobody could see. A conflict that has happened → 一件往事. The face in an emotion → 表情 | One sentence with an action, as someone who watches would see it |

## 背景（可省略）

Where the look comes from. One or two sentences per cell, as plain facts. Leave the section out if the user wants no background.

| 項目 | What it is for | Holds | Does not hold | How to write |
|---|---|---|---|---|
| 現在的生活 | A source of small details, such as wear on clothes, that others with the same job would not have. Guides only | How the character lives now: home, money, people, small habits, what they care about when buying things | The age and job again → 年齡, 身分. A gesture or a way of standing → 平常的習慣 | Concrete habits and circumstances, not a summary |
| 一件往事 | Gives one unusual feature a cause, so that it is not decoration and later changes respect it. Guides only | One past event only, and how the character reacted to it | A life story. The mark it left → 在外觀上留下什麼 | The event, then the reaction |
| 在外觀上留下什麼 | Links story and look: when one changes, it shows what to change in the other. Guides only; a picture takes the features from their own sections | Which visible features come from the two rows above | A feature in full → its own section. Features that these two rows do not explain | Pointers |
| 缺點（可省略） | Gives a reason for a posture or for something always carried that the rest does not explain. Guides only | One flaw | A trait that 個性 already names. What the character wants → 想要什麼 | Leave out if it adds nothing to the rest |

## 印象

How the character comes across to someone who only sees them. It may differ from 個性: a kind person can look cold. A word that the user calls 個性, as in 「個性很冷淡」, stays there with the user's mark; if it also shows, it stands here too, with its visible features.

| 項目 | What it is for | Holds | Does not hold | How to write |
|---|---|---|---|---|
| 印象 | Shows which features to keep or change when the effect should change. Guides only | One impression and the features that cause it | What sets the character apart from others → 辨識特徵 | One row per impression |

| 欄 | What it is for | Holds | Does not hold | How to write |
|---|---|---|---|---|
| 印象 | The aim against which face, clothes and colours are chosen and checked | The impression itself | A trait that does not show → 個性. A mood of one picture → stays out | One word or a short phrase |
| 看得見的特徵 | Proves that the impression can be drawn; with nothing here it is only a claim | The features that give this impression | A feature in full → its own section | Pointers, never empty |
| 誰決定的 | Shows whether the AI may choose another impression, apart from who chose the features. Guides only | Who decided the impression | Who decided each feature → its own section | One mark |
| 詞彙庫的詞：標籤（結果） | Names the exact shade of the impression, such as aloof or shy, to compare the features with | The word for the impression only | Words for the features → their own sections | As in all tables |

## 辨識特徵

What people recognise this character by, among others of the same kind. At least one, usually a few: the row 特徵 1 says which comes first; the others follow, the strongest first. Except for a plain character, every feature that carries a recognition check has a row, also one that was there before the check. Everything here but 主要線條 must be visible in every outfit; an outfit that hides it on purpose says why in its own rows, for a colour under 配色組合.

| 項目 | What it is for | Holds | Does not hold | How to write |
|---|---|---|---|---|
| 特徵 1 | What every picture and new outfit must keep in sight, so that the character is not taken for another. If space or detail is short, this stays first | The strongest feature that others of the same kind do not have and that can be seen in a small full-body picture: the outline of the hair, the build, or another large shape or area of colour that lasts. If the user names another feature as the most important, it stays here; if it is too small to be seen then, the small check is told as not met, with a suggestion. For a plain character, a feature that it already has, however small; add none for the sake of recognition | A small hair clip, a mole, an expression or another small thing that you chose → 特徵 2 or later. A feature that only gives an impression → 印象. The feature in full → its own section. A colour for name, interface and goods → 角色標示色 | A pointer; for a colour, see below |
| 特徵 2（可省略） | Still tells the character apart when the first feature is hidden, such as from behind or in a close view | The next strongest, which may be small: a mark, an accessory, a habit; go on with 特徵 3 if needed | As 特徵 1, but small things may stand here | As 特徵 1. Leave out if 特徵 1 carries every check, or for a plain character if one is enough |
| 圖案主題（可省略） | Gives new garments and ornaments a shape to repeat, so that different outfits still belong to one character. A picture shows the shapes, not the name of the theme | The theme whose shapes return on the character, and what carries it in every outfit | What carries it in one outfit → that garment's row | The theme in full if it stands nowhere else, then pointers. Leave out if there is no theme |
| 主要線條（可省略） | Lets hair, clothes and objects made later share a line with the parts already there, so that they look like one design. Guides only; a picture takes the forms from the rows of the parts | The leading line: curved, straight, pointed or a mix; why it suits this person; the parts that show it; the opposite line, if any, with its reason | The form of a part → its own row. The outline → 剪影, 整套輪廓. Motifs of a theme → 圖案主題. Another line in one outfit → 設計重點 of that outfit | 「{線條}：{原因}；{部位}（見「{項目}」）」, then the opposite line in the same way. A garment always names its outfit too: 「{部位}（見「{這套服裝的名稱}」的「{項目}」）」. No lookup. Leave out if there is no leading line |

**An identifying colour.** If people recognise the character by a colour or a combination of colours, it has a row here, with a pointer to each place: 「{短名稱}（見「髮色」「瞳色」）」. If only clothes carry it, point to 常用色. If hair shape, an accessory or build is what identifies the character, do not add a colour.

## 身體

| 項目 | What it is for | Holds | Does not hold | How to write |
|---|---|---|---|---|
| 體型 | Keeps height and mass the same from picture to picture, and decides how clothes hang and how tall the character stands beside others | Height, frame, mass, limbs, and how work or habit has shaped them | The overall outline → 剪影. Head size against height → 頭身比例. The face → 臉型. How the body is held → 站姿. A scar → 身體印記 | Only the points that matter for this character; without a number, compare the height with people or things. For a minor only height, shoulders and limbs, in neutral words |
| 頭身比例（可省略） | Keeps a child-like or a long figure from drifting to ordinary proportions when the drawing style changes. For a picture, write what it looks like, not only the number | The total height counted in heads | A miniature version for one picture → stays out | 「約 {N} 頭身」 and what that looks like. Leave out unless the character is meant to have it in every picture |
| 剪影 | Tells the figure apart when it is small, dark or seen from behind, where face and colours are lost; also a check that a new outfit does not hide that shape | Only the outline of body and hair, as if filled in black | Single measures of the body → 體型. The shape that clothes make → 整套輪廓. How the body is held → 站姿. A fixed accessory → 固定配件 | Say where it is wide, where it is narrow, and what shape the hair makes; vague words alone do not do. Details of build and hair as pointers. For a minor, as in 體型 |

## 臉與頭髮

Write a colour as a hue plus how light, dark or muted it is. If one item has two colours, write both and where each is.

A beard or lasting wrinkles get a row of their own here, 鬍子 or 皺紋; ears, a nose or congenital horns only when they are distinctive, 耳朵, 鼻子 or 角.

| 項目 | What it is for | Holds | Does not hold | How to write |
|---|---|---|---|---|
| 臉型 | Keeps the head the same person from every side, also when the hair changes | The outline of the face: its length and width, cheeks, jaw and chin | Ears, nose → 耳朵, 鼻子. A beard → 鬍子. Hair that covers the outline → 髮型 | The overall shape, then the jaw and chin |
| 眼型 | Keeps the face the same person in a close view, whatever the emotion | The eyes at rest: outline, size, tilt of the corners, lids, an unusual pupil | Colour → 瞳色. Where they look → 視線. Eyes in an emotion → 表情 | The shape first, then what is unusual in it |
| 平常的眉型 | The starting point that every expression moves away from and returns to; without it a passing frown can become the usual face | The brows with no emotion: form, thickness, length, angle | Brows that show a feeling → 表情 | The shape only, without a feeling |
| 髮型 | Fixes the outline of the head and what falls over the face, from every side | Length, texture, fringe, parting, how it is tied; unless the character is plain, one irregular detail | Colour → 髮色. An ornament that is always worn → 固定配件. Another hairstyle for one outfit → 這套的髮型、妝容與固定配件 | From the overall shape to the detail; the side of a parting is the character's own |
| 髮色 | Keeps a large area next to the face the same, and is a fixed point for the colours of clothes | The colour of the hair, with lighter or dyed parts | Its shape → 髮型. The colour of an ornament → the ornament's row | As above |
| 瞳色 | Keeps the irises the same in close views | The colour of the irises | The same colour repeated on the clothes → the row of the garment or accessory. Shape → 眼型. Pupils and highlights in an emotion → 表情 | As above; if the eyes differ, each with its side |
| 膚色 | Keeps the skin from turning lighter or darker between pictures, and shows which colours will stand out beside it | The colour of the skin | A blush → 表情, or 妝容 if it is make-up. Birthmarks, freckles, a lasting tan line and scars → 身體印記 | As above |
| 妝容（可省略） | Separates lasting colour on the face from a blush or tiredness, so that it is neither lost nor added at random | The make-up usually worn in every outfit | Make-up of one outfit → 這套的髮型、妝容與固定配件. Make-up for one picture → stays out | Item, colour, place and strength. If the bare face matters, write that there is none; otherwise leave the row out |
| 耳朵 | Keeps an unusual ear from being drawn as an ordinary one | Ears of a distinctive form, also a notched one from birth | A notch from an injury → 身體印記. An earring → 固定配件, 配件 | Size, form and angle; the side if they differ |
| 鼻子 | Keeps the profile the same | A nose of a distinctive form | A scar on it → 身體印記 | Length, bridge and tip |
| 鬍子 | Keeps it from coming and going or changing length | A beard that is always there | Hair of the head → 髮型 | Shape, length, how it is kept, and its colour if it is not that of the hair |
| 皺紋 | Keeps age or strain in a calm face from being smoothed out | Lines that stay when the face is at rest | Lines that only an emotion makes → 表情 | Where they are and how deep |
| 角 | Keeps congenital horns consistent from picture to picture | Horns that grow naturally on the head | Worn horn accessories → 固定配件 or outfit 配件 | Shape, length, curve, material look and colour; the side if they differ |

## 身體印記

Permanent or lasting marks on the skin or body, congenital and acquired in one table. When there is none, keep the single neutral row `身體印記`, write `沒有` under `看得見的特徵` and `—` in the four columns after it. When marks exist, replace that neutral row with one row per mark under its own specific name (such as `痣`, `雀斑`, `胎記`, `曬痕`, `刺青`, `傷疤`).

Record visible appearance first: colour, edge, and surface difference from surrounding skin. When origin is known, optionally note congenital form or acquired age, healing or fading; when origin is unspecified, do not guess congenital versus acquired. Only AI-added acquired marks must trace to `現在的生活`, `一件往事` or `身分`; user-specified and pre-existing marks are exempt and never force backstory.

| 項目 | What it is for | Holds | Does not hold | How to write |
|---|---|---|---|---|
| 身體印記 | Default neutral row when the character has no body marks; makes "confirmed none" explicit without pre-populating blank `痣` or `傷疤` rows | `沒有` when absent; replaced by specific mark rows (`痣`, `雀斑`, `胎記`, `曬痕`, `刺青`, `傷疤`) when present | Worn or carried objects → 固定配件. Congenital horns → 角 under 臉與頭髮. How an event happened → 一件往事. A fresh wound of one picture → stays out | When none: `沒有` under `看得見的特徵` and `—` in the four columns after it. When present: size, shape, length, direction and colour, one row per mark |

| 欄 | What it is for | Holds | Does not hold | How to write |
|---|---|---|---|---|
| 位置 | Keeps the mark from moving to another spot between pictures | The part of the body, close enough to find it again | The side → 左右 | The body part, and near which edge or point of it |
| 左右 | Keeps it from changing sides when the view turns or a picture is mirrored | The side, from the character's own view | The side as the viewer sees it | 左, 右, 兩側 or 中央 |
| 數量 | Keeps a single one from being doubled, or a pair from losing one | How many there are at this place | Size → 看得見的特徵 | A number; for what nobody counts, such as freckles, an amount such as 稀疏 |
| 目前狀態 | Decides surface and colour in a close view: an old scar and a new one, or a faint and a dark mark, are drawn differently | Visible appearance first: colour, edge, and surface difference from surrounding skin (and whether it moves with the skin or pulls). When origin is known, optionally note congenital form or acquired age/healing/fading; when origin is unspecified, do not guess. Only AI-added acquired marks must trace to `現在的生活`, `一件往事` or `身分`; user-specified and pre-existing marks are exempt | Its cause → 一件往事. Its basic shape → 看得見的特徵 | Colour, edge and surface difference from surrounding skin; optional age/origin when known |

## 固定配件

Things worn or carried in every outfit, including worn horn accessories (or under outfit `配件` if tied to one outfit). One row for each; when there are multiple, name them `固定配件（名稱）`. If there is none, keep the row `固定配件`, write `沒有` under `看得見的特徵` and `—` in the four columns after it.

| 項目 | What it is for | Holds | Does not hold | How to write |
|---|---|---|---|---|
| 固定配件 | Carries over into every new outfit, and tells which hand, ear or part of the body is already taken | A thing that is worn or carried in every outfit, including worn horn accessories | A thing of one outfit → 配件. What one outfit takes off, hides or changes → 這套的髮型、妝容與固定配件. Marks on the body → 身體印記 | Kind, shape, colour and material; `沒有` when absent |

| 欄 | What it is for | Holds | Does not hold | How to write |
|---|---|---|---|---|
| 位置 | Keeps the accessory from moving to another spot between pictures | The part of the body, close enough to find it again | The side → 左右 | The body part, and near which edge or point of it |
| 左右 | Keeps it from changing sides when the view turns or a picture is mirrored | The side, from the character's own view | The side as the viewer sees it | 左, 右, 兩側 or 中央 |
| 數量 | Keeps a single one from being doubled, or a pair from losing one | How many there are at this place | Size → 看得見的特徵 | A number |
| 目前狀態 | Decides surface and fit in a close view: a worn and a new ring are drawn differently | Wear and how it sits | Its cause → 一件往事. Its basic shape → 看得見的特徵 | Wear, then how it sits |

## 平常的習慣

The usual stance, gaze, resting expression and hand habits describe what happens
when nothing special happens and, when settled, must be possible together.
The representative pose is an optional reusable alternative, assessed
separately rather than required together with the usual stance or in every
picture. Preserve open/skipped choices and their decision marks.

| 項目 | What it is for | Holds | Does not hold | How to write |
|---|---|---|---|---|
| 站姿 | Gives a full-body picture this person's stance, and other poses a base | How the body is held while standing: weight, back, shoulders, feet, arms at rest | What the hands do → 手的習慣動作. The build → 體型. A pose of one picture → stays out | Body parts and where they are, in plain words |
| 代表姿態（可省略） | Preserves an optional reusable pose without replacing the usual stance | A selected weight, shoulder, neck/head and silhouette arrangement; feet/arms where relevant | The usual default → 站姿. A scene-specific action or sequence → stays out. Body proportions → 體型 | Visible relationships, one row per chosen variation with its own decision mark; not required in every picture. Keep skipped requested choices 還沒決定; omit if unused |
| 視線 | Decides where head and eyes turn when a picture says nothing about it, and how the character meets other people | Where the character usually looks when someone is there, and the angle of the head | The shape of the eyes → 眼型. The feeling in the face → 表情 below | Direction, then head. How far the lids are open stands here or in 表情, not in both |
| 表情 | The face to use when a picture names no emotion; without it a default smile may appear | The usual face, when nothing happens | The shape of the brows → 平常的眉型. Any other expression → the section 表情 | What brows, lids and mouth do, not only the name of a feeling. If it is a mix, also the emotions, which one leads and which part shows each, in the forms of 混合表情 and 情緒 |
| 手的習慣動作 | Gives idle hands something of this person's to do, and shows which hand must be free | What the hands do again and again when idle or nervous, or as a usual action, such as a streamer's wave | How the arms rest → 站姿. An action of one picture → stays out. The object they touch, in full → its own row | Which hand, what it touches and how; also when, if it is not always. One row per action |
| 不適合的姿勢和原因（可省略） | Stops a later picture from choosing a pose that contradicts the character, and offers another. Guides only | A pose that would break the character | A pose unwanted in one picture only → stays out | The pose, the reason, and what the character does instead, all visible. No lookup, so that no later skill uses a tag of it. Leave out if there is none |

## 表情（可省略）

Explicitly selected reusable expressions, each used when that variant is wanted.
The usual face stays under 平常的習慣; variants do not replace it and are not
required together or in every picture. A scene's passing emotion stays out
unless the user selects it for reuse. No set or number is mandatory. Preserve
skipped requested rows as 還沒決定; omit unused rows/section when none are wanted.

| 項目 | What it is for | Holds | Does not hold | How to write |
|---|---|---|---|---|
| 單一表情（可省略） | Lets a picture that calls for this emotion show it in this person's way, not in the common one | An expression of one emotion | A mix → 混合表情 | One row per expression. Leave out if unused; keep a skipped requested choice 還沒決定 |
| 混合表情（可省略） | Keeps an intended contradiction in the face from being corrected as a mistake | An expression that mixes emotions on purpose; it is not a mistake | Two expressions at different times → a row each | One row per expression. In each part of the face write which emotion it shows, 「{看得見的樣子}（{情緒}）」. Leave out if unused; keep a skipped requested choice 還沒決定 |

| 欄 | What it is for | Holds | Does not hold | How to write |
|---|---|---|---|---|
| 情緒 | Tells which picture calls for this expression, and which side wins if a mix has to be simplified | The emotion; for a mix, all of them and which one leads | What the face looks like → the next three columns | One word; for a mix, 「{情緒}＋{情緒}，以{情緒}為主」 |
| 眉毛 | Separates emotions that share a mouth or eyes, such as a calm smile and an angry one | What the brows do in this expression | Their usual shape → 平常的眉型 | Where the inner and outer ends are |
| 眼睛 | Shows how strong the emotion is, and whether the eyes agree with the mouth | What lids, pupils and highlights do; also tears and a blush | Their usual shape and colour → 眼型, 瞳色 | What differs from the usual eyes |
| 嘴巴 | Keeps the emotion from being overdone, such as a faint smile that becomes a grin | What the mouth does, teeth included | Lip colour → 妝容 | The corners, how far it is open, what shows |

## 配色

Colours that hold for the character whatever the outfit. No shares: they stand under each outfit.

| 項目 | What it is for | Holds | Does not hold | How to write |
|---|---|---|---|---|
| 常用色 | Keeps new outfits looking like one person's wardrobe. Guides only; a picture takes the colours of its outfit | The colours that the character usually wears, with those of the hair and of 固定配件 if they are part of the look; an outfit may use others too. Until there are clothes, the leading colour | A colour that the character hides → 顏色的由來. Eye and skin colour, and the exact hair colour → 臉與頭髮. The colours and shares of one outfit → its colour table. A colour for name, interface and goods → 角色標示色 | Each colour, and what kind of garment usually has it; hair and 固定配件 as pointers. Look up the plain colour; 找不到 is a good result |
| 顏色的由來（可省略） | Tells why this colour belongs to the character, so that a new outfit or direction keeps it and can choose its place again. Guides only | One colour that means something to this character, and the concrete reason | A colour that only suits the personality, or a liking that you made up. Where it is → the row of the garment or accessory, or 髮色, 瞳色, 膚色. A colour that people recognise the character by → 辨識特徵. The event behind it in full → 一件往事 | 「{顏色}：{理由}」, one sentence, which also says whether the character shows the colour, hides it or does not care. The mark is that of the colour; a note marks a reason from the other side. No lookup. Leave out if there is no concrete reason; for a plain character, unless the user gave both colour and reason |
| 角色標示色（可省略） | Lets a name, a menu or goods point to the character, and tells members of a group apart. Guides only: in a picture it could colour the clothes by mistake | The colour or combination that stands for the character in name, interface and goods. Its fixed names: 角色標示色, "character color", キャラクターカラー | A colour that people recognise on the body → 辨識特徵. If the user wants this colour on the character, it is also a colour of the hair or a garment → that row | Each colour, then the template's words about its use. It may equal or differ from the colours on the body; a difference is no contradiction. No lookup. Leave out unless "Character colour" in `../SKILL.md` calls for it |

| 欄 | What it is for | Holds | Does not hold | How to write |
|---|---|---|---|---|
| 顏色和用在哪裡 | Lets the same shade be chosen again for the same use, and for no other | The colour, and what it is used for; in 顏色的由來, the reason in place of the use | A share → 比例 of an outfit | A hue plus how light, dark or muted it is, then the use or the reason |

## 服裝

For each outfit: one `###` heading, its table of garments and, directly below, its table of colours. Character-specific outfits stay embedded in `characters/<name>.md`. When a character wears a reusable uniform or standalone garment saved in `costumes/<name>.md`, link to that file under this heading and record only character-specific wear and styling overrides (`平常的穿法`, `這套的髮型、妝容與固定配件`, and any differing details) instead of duplicating the full table.

The heading holds the outfit's own name, short and used only once, such as its use or season; while the clothes are open, its occasion or 平常服裝. A description of the clothes does not belong there but in the rows.

The table of garments. After 設計重點, name the kind of garment first in each row, then its visible parts:

| 項目 | What it is for | Holds | Does not hold | How to write |
|---|---|---|---|---|
| 整套輪廓 | Tells this outfit apart when the figure is small, and gives a picture description its large shape before the details | The shape that the clothes of this outfit make together over the body | The outline of body and hair → 剪影. A single garment → its row | Say where it is wide, where it is narrow, how long it is and where it slants; vague words alone do not do. Every outfit made or added now has this row. An older outfit without it stays so unless the user asks |
| 設計重點（可省略） | Tells a later change or a new picture which style the outfit keeps, which item must stay noticeable, and how plain the rest should be. Guides only; a picture takes the look from the garment rows | How much decoration the outfit has, its density; the fashion style or the mix of two, if it has one, and why it suits this character; the most visible item, or the part of it that stands out, and how the other garments support it; a line that differs from 主要線條, with its reason | The look of that item, and the reason for it → its row, 人物核心, 背景 or 身分. The shape of the whole → 整套輪廓. What people recognise in every outfit → 辨識特徵 | 「{密度}；{風格}：{適合的原因}；{最顯眼的單品或部位}：{其他衣服怎麼配合}」: 簡潔, 適中 or 繁複, the style if there is one, then a short name of the item or part as its row calls it. The mark is that of the item or part; a note marks a density or style from the other side. Look up only the style; — if there is none. Leave out for a plain character, unless the user asked for richer clothes |
| 上半身 | Decides neckline and sleeves, the part of the outfit that is still seen in a half-length picture | The garment of the upper body; also a long one worn over trousers or a skirt, such as a 長衫, and in a row of its own a waistcoat, cardigan or other layer that stays on as part of the top | A layer that comes off as outerwear → 外套. The trousers or skirt → 下半身 | Kind, then collar, sleeves, length, fastening and colour |
| 下半身 | Decides the line of the legs and how freely the character can move, sit or stride | The trousers or skirt | A one-piece garment → 連身 | Kind, then length, cut, fastening and colour |
| 連身 | Keeps it from being drawn as a separate top and skirt | A one-piece garment: a dress, a jumpsuit, a robe worn alone. It replaces 上半身 and 下半身; do not invent a separate lower garment | An apron → 配件 | As the two rows above. If there is none, or while the kind is open, delete this row and keep those two |
| 外套（可省略） | Decides what is covered, and what appears when it is opened or taken off | The layer that the character takes off as outerwear, for example indoors; with 連身, any layer over it | What stays on under it → 上半身, 連身 | As 上半身. Leave out if there is none |
| 鞋子 | Completes a full-body picture, and fits ground, work and height of the figure; left out, any shoe may appear | The footwear | Socks and stockings that show → 配件 | Kind, then height, sole, fastening and colour; if the character is barefoot, say so |
| 配件（可省略） | Shows what this outfit is for, and what hands, belt or shoulders carry; without its side it wanders between pictures | A thing worn or carried with this outfit, such as a hat, bag, belt, apron or tool | A thing of every outfit → 固定配件 | One row for each: kind, colour, place and the character's own side. Leave out if there is none |
| 平常的穿法（可省略） | Shows how this person treats clothes, and tells the same garments apart on two characters | How these garments are usually worn: open or closed, rolled up, new, faded or patched, and where | The garments themselves → their rows. A state in one picture, such as wet → stays out | What is seen, and on which garment. Leave out if nothing is special |
| 這套的髮型、妝容與固定配件（可省略） | Lets this outfit break a fixed feature on purpose, without changing it for the other outfits | Only what differs in this outfit from 臉與頭髮, 身體印記 and 固定配件, also a fixed accessory that a garment hides | What stays the same → those sections | The difference in full. Leave out if nothing differs |

| 欄 | What it is for | Holds | Does not hold | How to write |
|---|---|---|---|---|
| 版型 | Decides how far the clothes hide or follow the build, and so the outline of the dressed figure | How close or loose the garment sits, and where on the body | The kind of garment → 看得見的特徵. The shape of the whole outfit → 整套輪廓. How stiff the cloth is → 材質 | A few words; — where it cannot apply |
| 材質 | Decides how folds fall and light reflects, so that wool is not drawn like satin; also which season the outfit suits | The cloth or other material, its thickness, softness and sheen | Colour and pattern → 看得見的特徵. Wear → 平常的穿法 | All four in one cell, 「{布料}，{厚薄}，{軟硬}，{光澤}」; — where it cannot apply |

The table of colours. "Shares of the area" in `colour.md` says how to choose them and what counts:

| 項目 | What it is for | Holds | Does not hold | How to write |
|---|---|---|---|---|
| 配色組合 | Sets how calm or how strong in contrast the outfit should look, and guides which share to change if a garment changes. Guides only | The pattern of the shares, and why it fits | The single colours → the rows below | The pattern, then the reason in a few words. Also who chose the roles, if not the one who gave the shares; and why, if the outfit hides an identifying colour on purpose |
| 主色（面積最大） | The colour that the outfit is seen as from a distance; if a picture shrinks its area, it looks like another outfit | The colour with the largest area, apart from a special colour that is 重點色 | Which colour identifies the character → 辨識特徵 | Several colours of one role have one row each; near colours that form one group share a row |
| 副色（可省略） | Divides the outfit into clear parts | A colour that supports the main one | A small area that draws the eye → 重點色 | As 主色. Leave out if the pattern has none |
| 重點色（可省略） | Leads the eye to what should be noticed on the outfit | The colour of a small area that draws the eye; also a special colour that the character shows, on clothes, hair or skin, whatever its area | A colour that the character hides → the row of the garment or accessory, or 髮色, 瞳色, 膚色. A colour for name, interface and goods → 角色標示色. Its size → the row of what carries it | As 主色. Leave out if the pattern has none |

| 欄 | What it is for | Holds | Does not hold | How to write |
|---|---|---|---|---|
| 顏色和用在哪裡 | Shows which garments share a colour, so that a change does not break the balance unnoticed | The colour in short, and the garments, hair or accessories that carry it | The exact colour → the row of the garment or accessory, 髮色 | 「{顏色}：{衣物}、{衣物}」 |
| 比例 | Lets the balance be judged and passed on. Guides only: a picture description names garments and colours, without percentages | The share of the visible area of this outfit | The numbers of the pattern: 配色組合 has — here | 「約 {N}%」 |
| 誰決定的 | Shows whether the AI may rebalance the outfit without asking. Guides only | Who decided the share | Who chose the role, if someone else → 配色組合. Who decided the colour of a garment → its row | One mark |
| 詞彙庫的詞：標籤（結果） | Keeps the column the same in all tables; — prevents a second lookup that could disagree with the first | Nothing: the colour is looked up where the garment, accessory or hair stands | A word or tag → the row of the garment or accessory, 髮色 | Always — |

## 可以改和不能改的（可省略）

What a later outfit or version may change. Leave the section out if there is nothing to say beyond 辨識特徵.

| 項目 | What it is for | Holds | Does not hold | How to write |
|---|---|---|---|---|
| 可以改 | Gives a new outfit or version room, so that the AI neither copies everything nor asks about each point. Guides only | Features that may change while the character stays the same person | A change that one outfit already makes → that outfit | Pointers, and how far the change may go |
| 不能改 | A limit to check each new outfit or version against before it is shown; only a request of the user goes beyond it. Guides only | Features that must stay | What people recognise the character by → 辨識特徵; repeat it here only if the user says that it must stay | Pointers |

## 參考圖（可省略）

The picture that the user approved, and no other. The character file stays the master. Leave the section out until there is one.

| 項目 | What it is for | Holds | Does not hold | How to write |
|---|---|---|---|---|
| 圖片位置 | Lets a new picture be compared with the look that the user approved. Guides only | Where the picture is | A description of the picture | One path or link |
| 圖中的服裝 | Tells which clothes in the picture to compare, so that another outfit is not taken for an error. Guides only | Which outfit the picture shows | The garments → 服裝 | The outfit's name, exactly as in its heading |
