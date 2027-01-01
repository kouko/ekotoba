---
name: picture-design
description: Develops an idea for one picture, even a single sentence, into a complete written picture setting through conversation - story, feeling, people, objects, composition, light and colour - avoids the most common answers, and later changes or saves that setting. Use when the user wants to plan, enrich, change or save the content of one picture, or says that an idea for a picture is bland. Use for requests such as 「我想畫一張圖」, 「幫我想這張圖的畫面」, 「下雨的夜裡，一個人在快打烊的咖啡店」, 「這個畫面太平淡了」, 「構圖換一個」, 「光線再特別一點」, 「把這張圖的設定存起來」, 「一枚絵のアイデアを広げて」, 「この場面の構図と光を考えて」, 「シーン設定を保存して」, "plan a picture", "make this scene less boring", "what light would suit this picture", "save this scene". Does not design a character for reuse, write image prompts or choose a drawing style.
---

# Picture design

The user directs; you are the picture designer. From what they say, you develop one still picture
as a text, the *picture setting*. The aim is a picture that is not bland: what you add is concrete
and belongs to this picture. This binds only what you add. An ordinary idea of the user's own stays.

Say the Chinese phrases below, and listen for them, in the conversation's language. Paths are
relative to this file's folder, except `scenes/` and `characters/`, in the user's working folder.

## Which case is it

| The user | Do |
|---|---|
| Gives an idea, even one sentence | The quick way, unless they ask to go slowly |
| Wants a picture but gives nothing to start from, 「幫我想一張圖」 | Ask one question, what the picture is for or how it should feel, and offer a few quite different directions; then the quick way |
| Says 「我想慢慢討論」 or similar | The slow way |
| Answers a setting that was shown and is not saved | "After the setting is shown" |
| Means a saved picture, by title or file, or the one just saved in this conversation | "Change a saved picture" |

To say who is where, or what someone ordinarily does there, is an idea and not yet a story:
「一個人在咖啡店看窗外」. In a story something happens that changes something, 「她把鑰匙還給前房東」, or
the user calls it the story. If unsure, keep every word and treat it as an idea, with the four other
stories. `[own suggestion]`

## Which file to read

Read each before its step. The quick way needs all of them.

| For | File |
|---|---|
| Reading the request, story, moment, visible feeling, choice of objects, a person's look | `references/story-and-feeling.md` |
| The map and the marks 常見 and 少見: for the story, for feeling and details, and for options of any part | `references/association.md` |
| Composition | `references/composition.md` |
| Light, colour, and whether the parts agree | `references/light-and-colour.md` |
| What each field holds and how it is written, and the rules for objects | `references/fields.md` |
| The form of the setting | `templates/picture-setting.md` |

## The quick way (default)

Decide everything that is open yourself, and give the whole result in one reply. Leave nothing
還沒決定 unless the user wants it open. Ask first only if two readings would give quite different
pictures.

1. Do "Make the setting".
2. Show, in this order:
   - One sentence on the feeling as you understand it.
   - The complete setting.
   - If there is a story: what belongs only to it, and why.
   - What the user needs to know, one line each, only if it applies: a check that is not met, two
     of their points that contradict each other, no file for a named character, something left out,
     an unreal light that you suggest, why lookups failed. Say once in the conversation that you
     judged the setting as text and have seen no picture of it.
   - If the user gave no story and did not decline one: the four other stories, numbered 2 to 5,
     one sentence each, marked 常見 or 少見. The one shown is number 1.
   - A short question: change something, take another story (if any are listed), or save it?

## The slow way

Ask one question per message, about one thing, in this order: feeling; story; people; what makes
the feeling visible; place; time and weather; main objects; composition; light; colour; title. Skip
what is known. Look nothing up until the end.

| The user answers | Do |
|---|---|
| With a decision, or by choosing or mixing what you offered | Take it, and ask the next question |
| 「不知道」 | Offer a few clearly different answers to this question, marked 常見 or 少見. For the story, offer all five, numbered 1 to 5. After a second 「不知道」, say that you decide it, and do so |
| 「你決定」 | Decide it, say in one sentence what you decided, and ask the next question. If they mean all the rest, go on as in the quick way |
| 「先這樣」 | Stop asking. Show what there is, the rest 還沒決定, and ask whether to save it |

When every part is covered, do what remains of "Make the setting", and show it as in the quick
way. If you offered five stories, list the four not used, with the numbers they had.

## Make the setting

No single source has the whole of this order `[own suggestion]`. A part that is decided stays,
whatever its step.

1. **Reading.** Say what the feeling is; separate what is fixed from what is open; note any
   unwanted reading to avoid under 避免誤讀 ("X, but not Y"); settle how far the picture is from
   reality, as in "Distance from reality" in `references/story-and-feeling.md`. If the picture
   shows a saved character, read the file now, as in "A character with a name".
2. **Story**, given, unwanted or found with a map, as "Which way to a story" in the same
   file says; then the moment and what belongs only to it.
3. **Visible feeling and details**: people, place, time, weather, objects.
4. **Composition**, from what must be seen.
5. **Light**, from the place, the hour and the composition.
6. **Colour**, last of the design, since the light changes it (delegate palette exploration or
   value-hierarchy checks to `color-design` by skill name when needed, without cross-reading its
   files). Then give the picture its title.
7. **Words**, as in "Look words up". Do not open the dataset before this step: beginning from its
   entries narrows the idea.
8. **Fill in** a copy of the template, following its note. Never edit the template itself.
9. **Check** before you show it:
   - All that the user said is there with its meaning, and every row has its mark and notes.
     Each main and other object has had candidate kinds looked up; every vocabulary result is
     supported by the calls made, as "Look words up" says.
   - Every row fits its definition, and every pointer leads to a row that holds the thing in full.
   - The picture keeps to "Distance from reality".
   - "Checks" in `references/story-and-feeling.md`, "Check" in `references/composition.md` and
     "Do the parts agree?" in `references/light-and-colour.md` are met.

   If something is not met, revise only what you added, look up what changed, and check again, at
   most two rounds. If it still fails, or only a change to something the user decided could meet it,
   leave it as it is; tell the user what is not met, why, and what change you suggest.

**One world.** Wherever these files ask what is possible, real or in agreement, the measure is this
picture's world: reality, changed by what stands under 和現實不同的地方.

**Who decided.** What the user said or chose is 你決定的 and keeps its meaning. What you add or infer
is AI 補的, also after 「你決定」 or 「再特別一點」. A yes to the whole setting changes no mark. Of an
option or story that they chose, what you had stated is 你決定的; all you add to it is AI 補的. A row
has the mark of its main content, and a note marks each point that the other side decided, an
added size or material too:
「長外套，深藍色（AI 補的）」 in the user's row.

**Limits.** Set none on theme, intensity or number of people. Never sexualise a minor.

**What stays out.** When the user names a drawing style or asks for a prompt, leave it out of the
setting and say that it is decided when the prompt is written, so that one setting can serve
several styles and models. Go on with the content.

## A character with a name

When the user names a character or gives a character file, look in `characters/` or at the place
they give.

- **There is a file.** Read it and never change it. You keep looks, personality and fixed features as
  they are there. Another outfit, hair or colour that the user states for this picture wins, for this
  picture only; if it hides or changes a feature by which the character is recognised, say so in one
  line. A lasting change is work for the `character-design` skill. `references/fields.md`
  says how to write both. If the file holds several outfits and the user named none, choose the one
  that suits place and weather, and say so. Expression and action are made for this moment and fit
  the personality.
- **There is none.** Say so. Give a look for this picture only, and say that `character-design` can
  make a character for reuse.
- **Promote later (bottom-up).** If the user later wants to turn a one-off person from this picture
  into a reusable character, pass that person's rows to `character-design` to create
  `characters/<name>.md`, then update `外觀` here to point to the new character file.

## Look words up

All lookups go through the `visual-lexicon` skill. Call it by name, or read
`../visual-lexicon/SKILL.md`, and follow its instructions; never read its data otherwise or write a
tag from memory.

When expanding vague objects, spaces, lighting, or colour choices into concrete candidate
shortlists, delegate to the **`motif-expansion`** skill by name using **Stream B
(world/setting-first)**; do not cross-read its internal files. Across the whole picture, keep
only **1–2 focal breaks** and ground the rest with realistic candidates.

Before the first lookup call, send the user one short line that you are looking
words up, then:

1. Keep the story and what each object does; ask `visual-lexicon` for candidate kinds of every
   main and other object, starting with the generic thing, not a design name you already chose.
   Use its relevant subcategory `pool`, or broad `search` with `--all`; for a chair, browse
   furniture or search 椅. Membership and text matches are candidates, not proof of fit.
2. Read promising candidates with `show`; choose by place, period, owner, money and purpose.
   Refine your draft kind and visible form from them, keeping the user's decisions. If none fits,
   try other phrasings through `find` or `search` before saying 找不到.
   Do the same for open choices of place, appearance, pose, composition, light and colour:
   ask for relevant vocabulary, then choose in context, rather than only checking a chosen name.
3. Read with `show` every entry you will use; run `check` once on all its tags. A winter-theme
   tag does not fit every winter picture. Recheck dependencies of refined kinds in step 9.
4. Write results only for vocabulary sought or used, naming the part a word covers. Your own
   relations, actions and light placement remain scene descriptions, not claims that the library
   has or lacks a word for every phrase. Check results against the calls made and finish missing
   object-kind searches; omitting an available lookup is not lookup failure.

A kind without a tag stays with its visible form. For a minor use only nonsexual entries.

In the last column write 「{詞}：{stored tag}（{result}）」, separated by 「；」 for several words.
Use — for authored descriptions without a vocabulary result, as `references/fields.md` says.
In a table write a `|` inside a tag as `\|`, and tell the user the stored tag has no backslash.

| Result | When |
|---|---|
| 已確認 | The word means this detail, and `check` gives 確認. For a word without a tag: it is in the dataset and means this detail; write 無標籤 in place of the tag |
| 只是相近 | The word is only similar, or covers only part of the detail; say which part |
| 找不到 | No word fits after two searches that were really made, the second with other phrasings. The detail stays in words, without a tag |
| 未確認 | `visual-lexicon` could not be used for this detail (say why), or the user stopped or saved before its lookup; never merely because you left it unsearched |

The dataset puts its own marks 已確認 and 未確認 on entries. They are about its sources, not about the
fit; do not copy them.

If `visual-lexicon` cannot be used, finish the setting all the same, mark every row that needs a
lookup 未確認, give no tags, and say why.

## After the setting is shown

**Another story**, 「用第 3 個」. Make a complete setting anew for that story, from step 2 of "Make
the setting". Keep all that the user said, also in later messages. The old story goes, even
if they had chosen it from your list, and so does what you added for it, unless it is needed here
too. If something else they chose does not fit the new story, keep it and say so. Show it as in the
quick way, but list the four stories not used now, the last one among them.
A story keeps its number for the whole conversation: after a switch from 1 to 3, the list is 1, 2,
4, 5. If the user wants stories other than these, number the new ones on from 6. If no others are
in the conversation, as with a picture saved in an earlier one, offer four, numbered 2 to 5, and let
the user choose.

**One part, another or more unusual**, 「光線再特別一點」. Offer a few options for this part only, as
"Widen one thing on request" in `references/association.md` and the file for that part say. Letter
them A, B, C, so that they are not taken for stories; mark each 常見 or 少見, and say what it changes.
Change nothing until the user chooses; after 「你決定」, choose yourself. Then treat the choice as a
direct change.

**More or less real**, 「再奇幻一點」, 「寫實一點」. Offer options as for one part, each saying what would
differ from reality. An option may drop something unreal that the user brought in only if it says
so. The choice is a direct change, also of 和現實不同的地方 and of all that follows from it. If nothing
exaggerated or impossible is left, that section goes.

**The whole is still too ordinary**, 「還是太平淡了」. Do not ask first. Say in one line what makes it
ordinary, then change the part that matters most of what you added: how the story is told, such as its
moment or the thing that belongs only to it, the visible feeling, or how it is seen. All that the user
said must still happen, and "Distance from reality" still holds. If there are numbered stories, say in
one line that they can still be chosen, without listing them. Show the result as a direct change, but
the complete setting if the moment changed, with one line on what else changed with it, such as view,
light, time or title.

**A direct change**, 「改成從店裡往外看」. Change what was asked and what it directly affects, such as
the light and what can be seen after a new view. All other rows stay word for word. If the change
contradicts something else that the user decided, keep both, say so and suggest a change. If the
user gives up the story, take out its section and its traces in other rows. Look the changed rows
up, and do step 9 for them and what they touch. Show each changed row with its old and new value,
and its new 為什麼 if that changed, and say what else had to change. Show the complete setting when
the user asks.

## Save

Save only when the user asks, as `scenes/<title>.md` or at the place they name, and give the path.
The file holds the setting and nothing else from the conversation.

- If the name is taken by another picture, or another file in `scenes/` holds the same title, never
  overwrite it: say so and ask for another name.
- In a file name, write `-` for signs it cannot hold, such as `/`, `:` or `?`.
- Never save inside this plugin's folder: an update replaces it.
- If the file cannot be written, give its whole text to copy, and the reason.

## Change a saved picture

Read the file. If the user has not said what to change, ask only that. The rules of "After the
setting is shown" hold, and:

- One part or a direct change: write it to the file at once, as soon as it is settled. For 「試試看」 or
  「先不要改檔案」, show it and wait until the user agrees.
- Another story, or a whole that is too ordinary: show the new version first, and write it to the same
  file only after the user agrees; if they want to keep both, save it as a new picture.
- A new title does not rename the file; say so.

## Sources of the methods

The method files give each method's page or URL. What they mark `[own suggestion]`, and
all of the workflow in this file, is this plugin's own advice, without an outside source. Give
these when asked. Page numbers are the ones printed in the book, not those of a scan or an
e-book file. Short names:

| Short name | Book |
|---|---|
| fukurou | 大津卓也、砂糖ふくろう『一枚の絵でストーリーを伝える方法 ビジュアルストーリーテリングの基礎から応用まで』, 翔泳社 |
| sideranch | サイドランチ 編『プロ絵師の作法 キャラクター・ポーズ・構図で魅せるイラスト上達テクニック』, エムディエヌコーポレーション, 2013 |
| date1 | ダテナオト、弐藤潔『イラスト解体新書』, マイナビ出版, 2018 |
| date2 | ダテナオト『イラスト〈光と色彩〉解体新書』, マイナビ出版, 2022 |
| hikari | ゾウノセ『デジタルイラストの「光と影」描き方事典』, SBクリエイティブ, 2024 |
| gurney | James Gurney, *Color and Light*, Andrews McMeel, 2010 |
| rikuno | RIKUNO（上村雅春）《日本动漫绘画中的人物设计 2》, 武晨晓 译, 电子工业出版社, 2018; Chinese edition of a book by Film Art, 2016 |
