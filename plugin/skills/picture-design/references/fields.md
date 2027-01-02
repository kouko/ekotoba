# Fields of the picture setting

What each field of `../templates/picture-setting.md` is for, what it holds, what goes elsewhere, and how it is written. This defines a format, so the definitions need no outside source; where a line gives a method or a claim, it names its source. The other files of this folder say how to choose the content.

- The sections and names are those of the template. 可省略 means optional: the last column, or the text above the table, says when to leave the row or section out.
- "What it is for" says what the field changes in the picture or in later work. *Guides only* means that the field shapes other fields and is not itself written into the description of a picture.
- A thing is described in full in one row only. Elsewhere write a *pointer*: a short name that is clear by itself and where to look, 「{短名稱}（見「{項目}」）」.
- Where a row name carries a number, go on counting if more are needed, but keep to the limits given here.
- Leave a field out only if it is 可省略. A field that is still open stays, marked 還沒決定.
- No field holds a drawing style, a prompt or a story that was not chosen.
- Words in `{ }` show a form. Fill them from this picture; never copy them.

## Columns of all tables

A column that only one section has is defined in that section.

| 欄 | What it is for | Holds | Does not hold | How to write |
|---|---|---|---|---|
| 內容 | Gives the picture, or the other fields, one settled fact instead of a guess | What the row asks for | The reason → 為什麼. A thing that has its own row → a pointer | Exact enough that two people would imagine the same. One choice, never "A or B" |
| 為什麼 | Tells a later change what the choice serves, so that it can be replaced by something that does the same. Guides only | What this choice does for the feeling, the story or the reading of this picture; for what the user decided, the reason they gave or, without one, what it does here | A second description of the content. A general meaning, such as "blue is sad" | One short sentence about this picture. Never empty in a decided row under 構圖 and 光線. — only where there is nothing to explain, such as a use that the user stated |
| 誰決定的 | Tells the AI what it may not change by itself, and the user what was invented. Guides only | Who decided the content of the row | Who wrote the reason. How well a word fits → the last column | Exactly one of the three marks in the template's note |
| 詞彙庫的詞：標籤（結果） | Makes the wording more exact, and gives the skill that writes a prompt a checked tag instead of a guessed one. The word may enter a picture description, the tag and the result do not | Vocabulary sought or used for this row, its tag and result; name the part it covers | Your own scene description, such as an object's relation or where light ends → the content of the row; it needs no claim of a matching or missing word | The word, its tag and one of the four results in the template's note; — for authored descriptions without a vocabulary result, pointers or 還沒決定. This does not exempt any listed object from trying more exact kinds |

## 這張圖

What the picture should achieve. Everything below is judged against it.

| 項目 | What it is for | Holds | Does not hold | How to write |
|---|---|---|---|---|
| 標題 | Lets the user call the picture up again and names the saved file. It also tests the picture: a viewer should feel at least a hint of it. Guides only | A title that carries the feeling | A list of what is in the picture. Words to be painted into it | A few words. No lookup |
| 用途（可省略） | Decides what must be clear at once and how much room is needed, as on a cover. Guides only | Where the picture will be used, and for whom | The feeling → 想要的感受. The shape of the frame → 從哪裡看 | One line. No lookup. Leave out if the user named no use; do not invent one |
| 想要的感受 | The aim of every other choice; if it is vague, the rest turns common. Guides only | What someone who looks at the picture should feel | What a person in the picture feels, if that differs → 感受 1 and on. What shows it → 看得見的東西 | One sentence about a situation that people know from life, not only a mood word. No lookup |
| 避免誤讀（可省略） | Guards against the nearest wrong mood, genre or cliché reading, and gives downstream prompt compilation an explicit ban list. Guides only | One or two specific readings, moods or tropes this picture must not slip into (\"X, but not Y\", such as gloomy without a sunset feel) | Rules that break this world on purpose → 刻意不合理的地方. A drawing style → leave out | Short phrases naming the unwanted reading and, when helpful, what could trigger it. No lookup. Leave out if no likely misreading applies |

## 故事（可省略）

What happens. The picture shows only 這一刻; the rest leaves traces in it. Leave the section out if the user wants no story, and put none into another section.

| 項目 | What it is for | Holds | Does not hold | How to write |
|---|---|---|---|---|
| 這一刻 | Fixes the one instant that is drawn, so that pose, objects and light belong to the same second | Who does what, or what has just stopped, at the shown moment | How the body is held → 動作. The hour → 時間 | One sentence with an event or a relationship. No lookup |
| 之前 | Gives the traces in the picture a cause. Guides only | What happened just before | A life story. The trace itself → the row of the person or object that shows it | One sentence. No lookup |
| 之後 | Gives the moment a direction, such as where someone looks or what lies ready. Guides only | What may come next; it may stay uncertain | An event that the picture shows → 這一刻 | One sentence. No lookup |
| 只屬於這個故事的東西 | Keeps the picture from being one that fits any story; a later change must not lose it unnoticed. Guides only | One concrete thing or action that would make no sense in another story | A thing that suits every such place, like a cup in a café. The thing in full → its own row | A pointer; 為什麼 says why another story would not have it |

## 和現實不同的地方（可省略）

The rules of this picture's world, where they are not those of reality. All later sections rest on them. Leave the section out if nothing in the picture is exaggerated or impossible.

| 項目 | What it is for | Holds | Does not hold | How to write |
|---|---|---|---|---|
| 不同的地方 1 | Keeps the world the same through later changes, and tells every check what counts as a contradiction here | One thing that is exaggerated or impossible in reality and true in this picture, whether the user or you brought it in | Something unusual but possible → its own row elsewhere. What breaks the rules of this world → 刻意不合理的地方 | 內容: the rule in one sentence, as a plain fact, not as a dream or a comparison. No lookup; the things that show it are looked up in their own rows |

| 欄 | What it is for | Holds | Does not hold | How to write |
|---|---|---|---|---|
| 看得見的結果 | Makes the rule show in the picture and not only in the text | What follows from the rule and is seen, such as what it does to things, clothes, light or how people behave | A thing in full → its own row. A result that this view hides | Pointers, never empty |

## 人物（可省略）

For each person who matters: one `###` heading with a name or a short role, used only once, and its table. What the user said of who or how many they are is noted （你決定的） in 外觀. People who are only part of the place stand under 其他物件. Leave the section out if nobody matters in the picture.

| 項目 | What it is for | Holds | Does not hold | How to write |
|---|---|---|---|---|
| 外觀 | Lets the person be drawn, and keeps a saved character the same person | For a saved character, where the file is and which outfit is worn. For anyone else, a look for this picture only: age, build, face, hair and clothes, as far as they are seen. For both, a state that only this picture has, such as wet shoulders. For a saved character also another outfit, hair or colour, but only if the user stated it for this picture | A look copied from the character file, or a change to it that the AI made up. A lasting character → a character file. A face or pose of this moment → 表情, 動作 | Saved: 「{名字}：{檔案路徑}，{服裝名稱}」, then what the user stated differently, 「只限這張圖：{不同的地方}（你決定的）」, then the state. If the user only named an outfit, details may be added, marked （AI 補的）. — in the last column if it only points. Otherwise the parts from large to small, each as something seen |
| 表情 | Shows what the person feels, if the face can be seen | Brows, eyes, mouth and where the person looks, at this moment | The usual face of a saved character → its file. The name of a feeling alone → 感受 1 and on | What each part does. If the face is hidden or too small, say what is seen instead, such as the back of the head |
| 動作 | Shows what happens, also when the face is not seen, and places people toward each other | How the body is held, what each hand does, and the distance to other people | What the event means → 這一刻. An object in full → its own row | One still moment that a body can do. Each hand does one thing |

## 看得見的感受

How each feeling can be seen. One row per feeling, the leading one first. At least one row names something that is neither a face nor the weather. A row may name several things, but each must really be described elsewhere in the file.

| 項目 | What it is for | Holds | Does not hold | How to write |
|---|---|---|---|---|
| 感受 1 | Proves that the leading feeling is in the picture and not only in the text; shows what to change if the feeling should change. Guides only | The leading feeling and what shows it | The effect on the viewer as a whole → 想要的感受 | As the columns below |
| 感受 2（可省略） | Lets a second feeling mix with the first or stand against it. Guides only | Another feeling and what shows it | The same feeling in other words | As the columns below. Leave out if one feeling is enough |

| 欄 | What it is for | Holds | Does not hold | How to write |
|---|---|---|---|---|
| 感受 | The aim against which the visible things are checked | One feeling, and whose it is: a person's or that of the place | A thing that is seen → 看得見的東西 | A short phrase, more exact than "sad" or "calm" |
| 看得見的東西 | What a viewer reads the feeling from | The posture, object, distance, light or other visible thing that shows it | A thing in full → its own row. A feeling word | Pointers, never empty; 為什麼 says how they show the feeling |

## 地點、時間與天氣

The three must be possible together, and with 光源 and 動作. A break on purpose stands under 刻意不合理的地方.

| 項目 | What it is for | Holds | Does not hold | How to write |
|---|---|---|---|---|
| 地點與年代 | Limits which objects, clothes and lamps can exist here | The kind of place, its country or culture and period, who uses it, and which part is seen | Single objects → 主要物件, 其他物件. Where the viewer stands → 從哪裡看 | From the large to the small |
| 時間 | Decides daylight and what people do at this hour | Season and hour, or a sign of it such as just before closing | What came before → 之前. The period → 地點與年代 | The time, and what in the place shows it |
| 天氣 | Decides the sky, wet surfaces and clothes | The weather, and what it does to what is seen | The light it gives → 光源. A feeling → 感受 1 and on | What is seen of it. Indoors without a view out, only its traces, or that nothing of it is seen |

## 主要物件

The two or three objects that carry the story or, without a story, the feeling. Never more: every other object stands under 其他物件. The rows 主要物件 1 to 3 go from the most to the least important.

| 項目 | What it is for | Holds | Does not hold | How to write |
|---|---|---|---|---|
| 主要物件 1 | The object that tells the most about what happens; it stays if space or detail is short | One object that would be missed if it were gone | A person → 人物. An object that only shows the place or adds a small trace → 其他物件 | As the columns below |
| 主要物件 2 | Supports the first or stands against it, so that the two together tell something | As 主要物件 1 | As 主要物件 1 | As the columns below |
| 主要物件 3（可省略） | Adds one more trace, such as of what came before | As 主要物件 1 | A repetition of what the first two tell | As the columns below. Leave out if two are enough |

| 欄 | What it is for | Holds | Does not hold | How to write |
|---|---|---|---|---|
| 種類 | Tells place, period and owner, and keeps the object from being drawn as any chair or any cup | The specific kind of the object | Its look → 看得見的樣子. A brand or a designer's name that nobody would see | What kind of thing it is, such as 曲木椅; a proper name only after it |
| 看得見的樣子 | Lets the object be drawn also by someone who does not know the name of the kind | Shape, material and colour, and wear if this is one of the few places for it | What the view hides. Where it stands and what it does → 和人或物的關係 | Two or three features that set this kind apart, the largest first |
| 和人或物的關係 | Tells what has happened; the kind alone does not | Where the object is toward a person or another object, or its state in comparison with others | A meaning that must be explained → 為什麼 | Position, direction or difference, such as 「唯一沒疊起的一張，微微朝向門口」 |

### Rules for objects

They hold for 主要物件 and 其他物件. *Our trial* is a small comparison: lists of the same objects from three scenes, in generic and in specific words. AI readers who did not know the scenes told what they learned from the lists, and AI judges ranked them. No picture was made.

- **The thing first, then its kind.** Decide what the story needs, then make it more exact. The kind must fit place, period, owner and money; a famous design is not better for being famous and may draw the eye away. `[own suggestion]`
- **Kind and form together.** In one scene of our trial the readers could name a region only from the specific kinds. A name alone may mean nothing to whoever draws, so always write the visible form too. `[own suggestion]`
- **A relation carries the story.** In our trial specific kinds did not help to tell that something had just happened; relations did: one chair not stacked, two chairs facing each other, an empty peg. So a main object always has a relation or a state. `[own suggestion]`
- **Few and chosen.** A few specific objects are enough to show a place (fukurou p.95); one that is interesting but not needed stays out (fukurou p.115).
- **Wear in one or two places of the whole picture**, where it tells something. On every object it was judged in our trial to add only length. `[own suggestion]`
- **Only what this view shows.** Leave out an underside, a closed drawer's contents or anything too small to see from 從哪裡看. `[own suggestion]`
- **Say what is there.** "No umbrella" cannot be drawn; an empty umbrella stand can. `[own suggestion]`

## 其他物件（可省略）

What else is needed to know the place. Leave the section out if the main objects already show it.

| 項目 | What it is for | Holds | Does not hold | How to write |
|---|---|---|---|---|
| 其他物件 | Makes the place believable without taking the eye from the main objects | One object, one group of equal objects, or people who only belong to the place; also a small trace that supports the story | An object that carries the story, always the one that belongs only to it → 主要物件. The room itself → 地點與年代. A lamp that gives the light → 光源 | One row and one short line each: the object with its kind or material. The rules for objects above hold here too |

## 構圖

How the eye moves through the picture. Choose it for this content; no arrangement has a fixed meaning. `[own suggestion]`

| 項目 | What it is for | Holds | Does not hold | How to write |
|---|---|---|---|---|
| 先看到什麼 | Decides what the picture is about at first sight | The one thing that is seen first, and what makes it so: size, place, light or contrast | The thing in full → its own row. Everything that matters at once | A pointer, then its size and place in the frame; 為什麼 says what the viewer should think first |
| 再看到什麼 | Lets the story open in a second step | What is found next, and what leads there | A list of all that is left | A pointer, then its place and the way to it, such as a gaze or an edge of light; 為什麼 says what it adds to the first |
| 從哪裡看 | Decides how close the viewer feels to the people, and what is visible at all | Where the viewer is: place, distance, height and direction; how much of the people is in the frame; its shape if that is settled | Where a person in the picture looks → 表情. Lens numbers without a distance | As a person standing there would say it, such as 「站在店外，隔著玻璃，和坐著的人同高」; 為什麼 says who the viewer is to these people |

## 光線

Where it is bright and dark. Must agree with 地點、時間與天氣.

| 項目 | What it is for | Holds | Does not hold | How to write |
|---|---|---|---|---|
| 光源 | Gives all light and shadow one origin, so that they agree | What gives the main light, where it is, and whether it is outside the frame, visible, or inside but hidden (gurney p.42); a weaker second one if there is one; how hard and what colour the light is | What it falls on → 照亮哪裡. A mood word such as "dramatic light" | A real thing at a real place, the strongest first; 為什麼 says why it is lit now |
| 照亮哪裡 | Decides what counts, since a viewer takes the lit part for the subject (hikari p.125) | The people, objects and surfaces that the light reaches, and where it ends | The whole picture. What is seen first for another reason → 先看到什麼 | Pointers or places; 為什麼 says why these |
| 留暗哪裡 | Takes weight from what is less important, or keeps something unknown | The parts that stay dark, and how much can still be seen there | The colour scheme → 整體配色 | Places, and how dark; 為什麼 says what the dark does here |

## 顏色

The colours of the picture as a whole, after the light. The colour of one thing stands in its own row.

| 項目 | What it is for | Holds | Does not hold | How to write |
|---|---|---|---|---|
| 整體配色 | Holds the picture together, so that not every object brings its own colour | The few colours that cover most of the picture, where each is, and how light and how strong they are | The colour of the light source → 光源. A small colour that draws the eye → 重點色. A scheme's name alone | 「{顏色}：{地方}」 for each, the largest first; 為什麼 names an effect in this picture, not a fixed meaning of a colour |
| 重點色（可省略） | Draws the eye to one small place | One colour that differs clearly from the rest, and what carries it | A colour of a large area → 整體配色 | The colour and a pointer. Leave out if light or size already leads the eye |

## 刻意不合理的地方（可省略）

What breaks the rules of this picture's own world on purpose. Leave the section out if there is nothing; an unintended contradiction is a mistake to repair, not an entry here.

| 項目 | What it is for | Holds | Does not hold | How to write |
|---|---|---|---|---|
| 不合理的地方 | Protects the break from being "corrected" later, and shows that it is no mistake | One thing that could not be so even in this world, such as a light without a source | Something unusual but possible. What the user's idea makes true, and what follows from it → 和現實不同的地方. A contradiction between two things that the user fixed without meaning it → tell the user | One row each: what it is, with pointers to the rows it touches. 為什麼 gives its purpose, never empty. No lookup |
