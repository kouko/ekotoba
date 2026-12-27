# Fields of the character file

What each field of `../templates/character-file.md` holds, what goes elsewhere, and how it is written. This defines a format, so it needs no outside source; the methods for choosing the content, with their sources, are in the other files of this folder.

- The sections and names are those of the template. 可省略 means optional: the last column, or the text above the table, says when to leave the row or section out.
- `../SKILL.md` holds the rules for all fields: "Written once" defines a *pointer*, "Who decided" the marks, "What stays out" what no field holds, and "Look words up" the last column.
- Words in `{ }` show a form. Fill them from this character; never copy them.

## Columns of all tables

A column that only one section has, or that means something else there, is defined in that section.

| 欄 | Holds | Does not hold | How to write |
|---|---|---|---|
| 內容 | The fact that the row asks for | A look in full → the section of that part; here only a pointer to it | A plain fact, in a few words unless the row says otherwise |
| 看得見的特徵 | What a viewer can see in a picture. In every section above 服裝, only what is true in every outfit | A bare impression or trait → 印象, 個性. What one outfit alone has, such as a collar, a tool, a colour or a shape in the outline → that outfit, also when the user named it. If it is always worn or carried → 固定配件 | The part and its form, exact enough to draw it the same way twice. Name a colour, not only "calm colours" |
| 誰決定的 | Who decided the content of the row | How well a word fits → the last column | Exactly one of the three marks in the template's note |
| 詞彙庫的詞：標籤（結果） | The dataset's word for the content, its tag and one result | Your own description → the content of the row | As "Look words up" says; — if there is nothing to look up, or the row only points or is 還沒決定 |

## 基本資料

Who the character is, as plain facts.

| 項目 | Holds | Does not hold | How to write |
|---|---|---|---|
| 名字 | What the character is called | A title or job → 身分 | The name, with a reading or nickname if the user gives one |
| 年齡 | How old the character is, and how old they look if that differs | Signs of age on the face or body → 臉與頭髮, 體型 | A number or a narrow band; if looks and real age differ, both |
| 性別 | The character's gender | Build → 體型. Clothes → 服裝 | One word or a short phrase, as the user puts it |
| 年代與世界 | The era, the place or culture, and the level of technology or magic | The place of one picture, or a drawing style → stays out | One line |
| 身分 | The work, social position or role that others know the character by | How they live with it → 現在的生活. Its clothes and tools → 服裝, or 固定配件 | A short phrase |
| 個性 | What the character is like inside: lasting traits | How they come across to a viewer → 印象. What shows a trait → the section of that part. A mood of one picture → stays out | A few short traits; two may contradict each other |

## 背景（可省略）

Where the look comes from. One or two sentences per cell, as plain facts. Leave the section out if the user wants no background.

| 項目 | Holds | Does not hold | How to write |
|---|---|---|---|
| 現在的生活 | How the character lives now: home, money, people, small habits, what they care about when buying things | The age and job again → 年齡, 身分. A gesture or a way of standing → 平常的習慣 | Concrete habits and circumstances, not a summary |
| 一件往事 | One past event only, and how the character reacted to it | A life story. The mark it left → 在外觀上留下什麼 | The event, then the reaction |
| 在外觀上留下什麼 | Which visible features come from the two rows above | A feature in full → its own section. Features that these two rows do not explain | Pointers |
| 想要的東西或缺點（可省略） | One thing the character wants, or one flaw | A trait that 個性 already names | Leave out if it adds nothing to the rest |

## 印象

How the character comes across to someone who only sees them. It may differ from 個性: a kind person can look cold.

| 項目 | Holds | Does not hold | How to write |
|---|---|---|---|
| 印象 | One impression and the features that cause it | What sets the character apart from others → 辨識特徵 | One row per impression |

| 欄 | Holds | Does not hold | How to write |
|---|---|---|---|
| 印象 | The impression itself | A trait that does not show → 個性. A mood of one picture → stays out | One word or a short phrase |
| 看得見的特徵 | The features that give this impression | A feature in full → its own section | Pointers, never empty |
| 誰決定的 | Who decided the impression | Who decided each feature → its own section | One mark |
| 詞彙庫的詞：標籤（結果） | The word for the impression only | Words for the features → their own sections | As in all tables |

## 辨識特徵

What people recognise this character by, among others of the same kind. At least one, usually a few, the strongest first. Everything here must be visible in every outfit; an outfit that hides it on purpose says why in its own rows, for a colour under 配色組合.

| 項目 | Holds | Does not hold | How to write |
|---|---|---|---|
| 特徵 1 | The strongest feature that others of the same kind do not have: a shape, a mark, an accessory, a build, a habit or a colour | A feature that only gives an impression → 印象. The feature in full → its own section. A colour for name, interface and goods → 角色標示色 | A pointer; for a colour, see below |
| 特徵 2（可省略） | The next strongest; go on with 特徵 3 if needed | As 特徵 1 | As 特徵 1. Leave out if one is enough |
| 圖案主題（可省略） | The theme whose shapes return on the character, and what carries it in every outfit | What carries it in one outfit → that garment's row | The theme in full if it stands nowhere else, then pointers. Leave out if there is no theme |

**An identifying colour.** If people recognise the character by a colour or a combination of colours, it has a row here, with a pointer to each place: 「{短名稱}（見「髮色」「瞳色」）」. If only clothes carry it, point to 常用色. If hair shape, an accessory or build is what identifies the character, do not add a colour.

## 身體

| 項目 | Holds | Does not hold | How to write |
|---|---|---|---|
| 體型 | Height, frame, mass, limbs, and how work or habit has shaped them | The overall outline → 剪影. Head size against height → 頭身比例. How the body is held → 站姿. A scar → 痣、傷疤與固定配件 | Only the points that matter for this character; without a number, compare the height with people or things. For a minor only height, shoulders, face and limbs, in neutral words |
| 頭身比例（可省略） | The total height counted in heads | A miniature version for one picture → stays out | 「約 {N} 頭身」 and what that looks like. Leave out unless the character is meant to have it in every picture |
| 剪影 | Only the overall shape of the figure when it is filled in black | Single measures of the body → 體型. A shape that a garment makes → that outfit | The shape in a short phrase; the parts that make it, such as hair or stance, as pointers |

## 臉與頭髮

Write a colour as a hue plus how light, dark or muted it is. If one item has two colours, write both and where each is.

A beard or lasting wrinkles get a row of their own here, 鬍子 or 皺紋.

| 項目 | Holds | Does not hold | How to write |
|---|---|---|---|
| 眼型 | The eyes at rest: outline, size, tilt of the corners, lids, an unusual pupil | Colour → 瞳色. Where they look → 視線. Eyes in an emotion → 表情 | The shape first, then what is unusual in it |
| 平常的眉型 | The brows with no emotion: form, thickness, length, angle | Brows that show a feeling → 表情 | The shape only, without a feeling |
| 髮型 | Length, texture, fringe, parting, how it is tied, one irregular detail | Colour → 髮色. An ornament that is always worn → 固定配件. Another hairstyle for one outfit → 這套的髮型、妝容與固定配件 | From the overall shape to the detail; the side of a parting is the character's own |
| 髮色 | The colour of the hair, with lighter or dyed parts | Its shape → 髮型. The colour of an ornament → the ornament's row | As above |
| 瞳色 | The colour of the irises | Shape → 眼型. Pupils and highlights in an emotion → 表情 | As above; if the eyes differ, each with its side |
| 膚色 | The colour of the skin | A blush → 表情, or 妝容 if it is make-up. Birthmarks and scars → 痣、傷疤與固定配件 | As above |
| 妝容（可省略） | The make-up usually worn in every outfit | Make-up of one outfit → 這套的髮型、妝容與固定配件. Make-up for one picture → stays out | Item, colour, place and strength. If the bare face matters, write that there is none; otherwise leave the row out |
| 鬍子 | A beard that is always there | Hair of the head → 髮型 | Shape, length, how it is kept, and its colour if it is not that of the hair |
| 皺紋 | Lines that stay when the face is at rest | Lines that only an emotion makes → 表情 | Where they are and how deep |

## 痣、傷疤與固定配件

Marks of the body, and things worn or carried in every outfit. One row for each; a similar feature, such as a tattoo or horns, has a row under its own name. If there is none of a kind, keep its row, write 沒有 under 看得見的特徵 and — in the four columns after it.

| 項目 | Holds | Does not hold | How to write |
|---|---|---|---|
| 痣 | A mole | A dot of make-up → 妝容 | Size, shape and colour; moles in different places have a row each |
| 傷疤 | A scar that stays | How it happened → 一件往事. A fresh wound of one picture → stays out | Shape, length and direction |
| 固定配件 | A thing that is worn or carried in every outfit | A thing of one outfit → 配件. What one outfit takes off or changes → 這套的髮型、妝容與固定配件 | Kind, shape, colour and material |

| 欄 | Holds | Does not hold | How to write |
|---|---|---|---|
| 位置 | The part of the body, close enough to find it again | The side → 左右 | The body part, and near which edge or point of it |
| 左右 | The side, from the character's own view | The side as the viewer sees it | 左, 右, 兩側 or 中央 |
| 數量 | How many there are at this place | Size → 看得見的特徵 | A number |
| 目前狀態 | How it is now. A mark: how old it is, how its colour, edge and surface differ from the skin around it, and whether it moves with the skin or pulls. An accessory: its wear, and how it sits | Its cause → 一件往事. Its basic shape → 看得見的特徵 | Its age, then the difference that can be seen |

## 平常的習慣

What the character does when nothing special happens, each as something that can be seen. Fill the first four rows; they must be possible at the same time.

| 項目 | Holds | Does not hold | How to write |
|---|---|---|---|
| 站姿 | How the body is held while standing: weight, back, shoulders, feet, arms at rest | What the hands do → 手的習慣動作. The build → 體型. A pose of one picture → stays out | Body parts and where they are, in plain words |
| 視線 | Where the character usually looks when someone is there, and the angle of the head | The shape of the eyes → 眼型. The feeling in the face → 表情 below | Direction, then head. How far the lids are open stands here or in 表情, not in both |
| 表情 | The usual face, when nothing happens | The shape of the brows → 平常的眉型. Any other expression → the section 表情 | What brows, lids and mouth do, not only the name of a feeling |
| 手的習慣動作 | What the hands do again and again when idle or nervous | How the arms rest → 站姿. The object they touch, in full → its own row | Which hand, what it touches and how; also when, if it is not always |
| 不適合的姿勢和原因（可省略） | A pose that would break the character | A pose unwanted in one picture only → stays out | The pose, the reason, and what the character does instead, all visible. Leave out if there is none |

## 表情（可省略）

Expressions typical of the character, or asked for by the user. The usual one stands under 平常的習慣, and one that the user asks for does not replace it. An emotion of one picture stays out. Leave the section out if there are none.

| 項目 | Holds | Does not hold | How to write |
|---|---|---|---|
| 單一表情（可省略） | An expression of one emotion | A mix → 混合表情 | One row per expression. Leave out if there is none |
| 混合表情（可省略） | An expression that mixes emotions on purpose; it is not a mistake | Two expressions at different times → a row each | One row per expression. In each part of the face write which emotion it shows, 「{看得見的樣子}（{情緒}）」. Leave out if there is none |

| 欄 | Holds | Does not hold | How to write |
|---|---|---|---|
| 情緒 | The emotion; for a mix, all of them and which one leads | What the face looks like → the next three columns | One word; for a mix, 「{情緒}＋{情緒}，以{情緒}為主」 |
| 眉毛 | What the brows do in this expression | Their usual shape → 平常的眉型 | Where the inner and outer ends are |
| 眼睛 | What lids, pupils and highlights do; also tears and a blush | Their usual shape and colour → 眼型, 瞳色 | What differs from the usual eyes |
| 嘴巴 | What the mouth does, teeth included | Lip colour → 妝容 | The corners, how far it is open, what shows |

## 配色

Colours that hold for the character whatever the outfit. No shares: they stand under each outfit.

| 項目 | Holds | Does not hold | How to write |
|---|---|---|---|
| 常用色 | The colours that the character usually wears; an outfit may use others too | Hair, eye and skin colour → 臉與頭髮. The colours and shares of one outfit → its colour table. A colour for name, interface and goods → 角色標示色 | Each colour, and what kind of garment usually has it |
| 角色標示色（可省略） | The colour or combination that stands for the character in name, interface and goods. Its fixed names: 角色標示色, "character color", キャラクターカラー | A colour that people recognise on the body → 辨識特徵. If the user wants this colour on the character, it is also a colour of the hair or a garment → that row | Each colour, then the template's words about its use. It may equal or differ from the colours on the body; a difference is no contradiction. Look it up as a plain colour, without a body part or garment. Leave out unless "Character colour" in `../SKILL.md` calls for it |

| 欄 | Holds | Does not hold | How to write |
|---|---|---|---|
| 顏色和用在哪裡 | The colour, and what it is used for | A share → 比例 of an outfit | A hue plus how light, dark or muted it is, then the use |

## 服裝

For each outfit: one `###` heading, its table of garments and, directly below, its table of colours.

The heading holds the outfit's own name, short and used only once, such as its use or season. A description of the clothes does not belong there but in the rows.

The table of garments. Name the kind of garment first, then its visible parts:

| 項目 | Holds | Does not hold | How to write |
|---|---|---|---|
| 上半身 | The garment of the upper body; also a long one worn over trousers or a skirt, such as a 長衫 | A layer over it → 外套. The trousers or skirt → 下半身 | Kind, then collar, sleeves, length, fastening and colour |
| 下半身 | The trousers or skirt | A one-piece garment → 連身 | Kind, then length, cut, fastening and colour |
| 連身 | A one-piece garment: a dress, a jumpsuit, a robe worn alone. It replaces 上半身 and 下半身; do not invent a separate lower garment | An apron → 配件 | As the two rows above. If there is none, or while the kind is open, delete this row and keep those two |
| 外套（可省略） | The outer layer | What is worn under it → 上半身, 連身 | As 上半身. Leave out if there is none |
| 鞋子 | The footwear | Socks and stockings that show → 配件 | Kind, then height, sole, fastening and colour; if the character is barefoot, say so |
| 配件（可省略） | A thing worn or carried with this outfit, such as a hat, bag, belt, apron or tool | A thing of every outfit → 固定配件 | One row for each: kind, colour, place and the character's own side. Leave out if there is none |
| 平常的穿法（可省略） | How these garments are usually worn: open or closed, rolled up, new, faded or patched, and where | The garments themselves → their rows. A state in one picture, such as wet → stays out | What is seen, and on which garment. Leave out if nothing is special |
| 這套的髮型、妝容與固定配件（可省略） | Only what differs in this outfit from 臉與頭髮 and 痣、傷疤與固定配件 | What stays the same → those sections | The difference in full. Leave out if nothing differs |

| 欄 | Holds | Does not hold | How to write |
|---|---|---|---|
| 版型 | How close or loose the garment sits, and where on the body | The kind of garment → 看得見的特徵. How stiff the cloth is → 材質 | A few words; — where it cannot apply |
| 材質 | The cloth or other material, its thickness, softness and sheen | Colour and pattern → 看得見的特徵. Wear → 平常的穿法 | All four in one cell, 「{布料}，{厚薄}，{軟硬}，{光澤}」; — where it cannot apply |

The table of colours. "Shares of the area" in `colour.md` says how to choose them and what counts:

| 項目 | Holds | Does not hold | How to write |
|---|---|---|---|
| 配色組合 | The pattern of the shares, and why it fits | The single colours → the rows below | The pattern, then the reason in a few words; also why, if the outfit hides an identifying colour on purpose |
| 主色（面積最大） | The colour with the largest area | Which colour identifies the character → 辨識特徵 | Several colours of one role have one row each; near colours that form one group share a row |
| 副色（可省略） | A colour that supports the main one | A small area that draws the eye → 重點色 | As 主色. Leave out if the pattern has none |
| 重點色（可省略） | The colour of a small area that draws the eye | A colour for name, interface and goods → 角色標示色 | As 主色. Leave out if the pattern has none |

| 欄 | Holds | Does not hold | How to write |
|---|---|---|---|
| 顏色和用在哪裡 | The colour in short, and the garments or hair that carry it | The exact colour → the garment's row, 髮色 | 「{顏色}：{衣物}、{衣物}」 |
| 比例 | The share of the visible area of this outfit | The numbers of the pattern: 配色組合 has — here | 「約 {N}%」 |
| 誰決定的 | Who decided the role and the share | Who decided the colour of a garment → its row | One mark |
| 詞彙庫的詞：標籤（結果） | Nothing: the colour is looked up where the garment or hair stands | A word or tag → the garment's row, 髮色 | Always — |

## 可以改和不能改的（可省略）

What a later outfit or version may change. Leave the section out if there is nothing to say beyond 辨識特徵.

| 項目 | Holds | Does not hold | How to write |
|---|---|---|---|
| 可以改 | Features that may change while the character stays the same person | A change that one outfit already makes → that outfit | Pointers, and how far the change may go |
| 不能改 | Features that must stay | What people recognise the character by → 辨識特徵; repeat it here only if the user says that it must stay | Pointers |

## 參考圖（可省略）

The picture that the user approved, and no other. The character file stays the master. Leave the section out until there is one.

| 項目 | Holds | Does not hold | How to write |
|---|---|---|---|
| 圖片位置 | Where the picture is | A description of the picture | One path or link |
| 圖中的服裝 | Which outfit the picture shows | The garments → 服裝 | The outfit's name, exactly as in its heading |
