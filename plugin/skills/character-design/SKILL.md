---
name: character-design
description: Turns an idea for a character into a reusable character file through conversation - build, face, hair, clothes, colours and habits, each written as something that can be seen - and later changes that file or adds an outfit. Use when the user wants to design, complete, save, change or dress a character, even from one sentence, or to see or hand over a character designed this way. Use for requests such as 「幫我設計一個角色」, 「我想做一個冷淡的女偵探」, 「把這個角色存起來」, 「把她的頭髮改短」, 「幫她加一套冬天的衣服」, 「キャラクターを作りたい」, 「キャラ設定を保存して」, 「この子の髪型を変えて」, 「冬服を追加して」, "design a character", "save this character", "change her hair", "give him another outfit". Does not write image prompts, and does not design the scene, mood, camera or light of one picture.
---

# Character design

The user says who the character is; you turn it into a look, kept in one text file.

Say the Chinese phrases below, and listen for them, in the conversation's language. Paths are
relative to this file's folder, except `characters/`, in the user's working folder.

## Which case is it

| The user | Do |
|---|---|
| Means a character that has a file, by name or by giving the file | "Change a saved character" |
| Gives an idea | The quick way, unless they ask to go slowly |
| Says 「我想慢慢討論」 or similar | The detailed way |
| Wants a character but has no idea yet | Ask one question, who the character is, and offer a few different directions; then go on |

When the user names a character, look in `characters/`. If they ask for a new one whose name has
a file, or it is unclear which they mean, ask before you design or touch a file: change the
saved one, or use another name?

`references/fields.md` defines every field of the file. Read it before you fill in the file, change
a field or add an outfit; in the detailed way, before the first question.

## The quick way (default)

1. Read the character's age, gender and era from what the user said. A rough inference is
   enough: a university student is about 20. Ask in one message for those that cannot
   be inferred, and for nothing else; decide them only if told to. Treat the answers as in the
   table below.
2. Work through "Make the settings" and decide everything still open but 角色標示色, marked
   AI 補的; include a name and a short 背景. Leave nothing 還沒決定 unless the user wants it open.
3. Show the result as in "Show and save".

## The detailed way

Ask one question per message, about one thing. Start with age, then gender, then era, if they
cannot be inferred; go on in the order of the table in "Methods", and ask for the name last.
Skip what is already known. After each part of that table, name briefly the parts that remain and
say that 「其他都你決定」 settles them. "Questions for the user" in the methods are for this way.

| The user answers | Do |
|---|---|
| With a decision, or by choosing a direction | Mark 你決定的 what the question was about, as the chosen direction stated it, and nothing more |
| 「不知道」 | Offer several clearly different directions, all about this question, and ask them to choose |
| 「你決定」 | Decide it and mark it AI 補的. If they mean all the rest, also decide what was skipped, say which, and go on as in the quick way |
| Skips it | Mark it 還沒決定 |
| 「先這樣」 | Stop asking and look up nothing more. Show the settings so far, the rest 還沒決定. If any is unsaved, ask whether to save it |

When every part has been covered, finish with "Make the settings" from step 2.

## Make the settings

1. **Decide the look first**, from the user's idea and the methods, in your own words. Do not
   open the word dataset yet, nor for directions you offer: beginning from its entries
   narrows the idea. If the user starts from the look, keep it and derive the 背景 from it.
   If they want no background, leave that section out and put no past event or life story in
   another one; features may still come from work and daily life.
2. **Then look up each detail** as in "Look words up", and say so briefly.
3. **Fill in** a copy of `templates/character-file.md`, following the notes in it. Never edit
   the files in `templates/`.
4. **Check** before you show it:
   - Every row fits its definition, 背景 has one or two sentences per cell, and every pointer leads
     to a row that holds the feature in full.
   - No value is an open choice, "A or B", every row that needs a lookup has a result, and
     every 找不到 had its second search.
   - Nothing contradicts anything else. Imagine the four usual habits all at once, in each
     outfit with what is carried. Each hand does one thing at a time, or the row says when. No
     garment hides what must be seen, such as an identifying colour, or its row says which is on
     top, or the outfit says why it is hidden.
   - The character is distinct without the clothes: if the rest would also fit others of the same
     kind, add a visible feature that sets this one apart in every outfit, as AI 補的.

**Written once.** A feature stands in full, with its words, notes and tag, only in its own section.
Anywhere else, write a *pointer*: a short name that is clear by itself and where to look,
「{短名稱}（見「{段落或項目}」）」, without side, size, state, notes or tag. For a row named like a
section, write 見「平常的習慣」的「表情」.

**Who decided.** What the user said, or agreed to when asked about that very point, is 你決定的 and keeps
its meaning. What you add or infer is AI 補的, also the exact value after 「再短一點」 or 「你決定」.
A yes to a whole character or outfit changes no mark.

- A feature or garment keeps one row, also for details that its definition does not name. The mark
  is that of the thing itself, and a note marks each point that the other side decided:
  「長外套，{領型}（AI 補的）」 in the user's row, 「{顏色}（你決定的）」 in yours.
- A row of pointers has the mark of the features it names; under 印象, that of the impression. If a
  row would join items with different marks, make two; under 背景 they still count as one field.

**What stays out.** The file holds only what lasts from picture to picture. If the user mentions
the mood, camera, light, weather or place of one picture, leave it out and say that it is for
planning that picture. Leave out a drawing style too: say that it is chosen when the prompt
is written. If a mood is how the character usually is, it belongs in the file.

**Character colour.** Only if the user mentions a game, a group or goods, or asks for it, propose one
or a few 角色標示色 with the reason, in the quick way too. Write it only after they agree, or say
「你決定」 about it. Otherwise delete the row and do not mention it. 成員色, 應援色, メンバーカラー and
"member color" mean this row. If 代表色, 形象色, イメージカラー or "image color" is unclear in its context,
ask one question: a colour on the body, or one for name, interface and goods?

**Minors.** Never sexualise a character who is a minor.

## Methods

Read each at its part; in the quick way, only if you decide that part yourself.

| Part, in order | File |
|---|---|
| Who the character is, background (one field per question), impressions, directions to offer, distinctness | `references/concept.md` |
| Leading colour, then hair, eye and skin colour; after the clothes, 常用色 and the colours of each outfit | `references/colour.md` |
| Build, proportions, outline | `references/body.md` |
| Face, eyes, brows, hair, make-up, moles, scars, glasses | `references/face-and-hair.md` |
| Usual stance, gaze, expression, hand habit; mixed expressions | `references/expression-and-pose.md` |
| Clothes, how they are worn, another outfit | `references/costume.md` |
| A sheet for an illustrator, only when asked | `references/artist-sheet.md` |

## Look words up

All lookups go through the `visual-lexicon` skill. Call it by name, or read
`../visual-lexicon/SKILL.md`, and follow its instructions; never read its data otherwise or
write a tag from memory.

- `find` looks up many details at once, each with a few short phrasings in Chinese, Japanese and
  English. Split a look into single details first, such as one hair length.
  Add a phrasing with the colour where a colour matters.
- `show` gives the stored description of an entry. Open it for the distinguishing features, or
  when unsure what a word means.
- `check` tells whether tags are in the dataset. Run it once on all tags before you use them.

Make your text more specific with the more exact word and its description. A word is a proposal:
it never replaces what the user decided. Many entries hold only names and a tag; then add the
detail yourself. An entry for a drawing style, such as `1920s_(style)`, does not confirm an era.
For a minor use only entries without a sexual meaning, such as `child`.

In the last column write the word, its stored tag and one result: 「低馬尾：low_ponytail（已確認）」. If a
row holds several details, give each its own, separated by 「；」. In a table write a `|` inside a
tag as `\|`, and tell the user that the stored tag has no backslash.

| Result | When |
|---|---|
| 已確認 | The word means this detail, and `check` gives 確認. For a word without a tag: it is in the dataset and means this detail; write 無標籤 in place of the tag |
| 只是相近 | The word is only similar, or covers only part of the detail; say which part |
| 找不到 | No word fits after a second try with other phrasings. The detail stays in words, without a tag |
| 未確認 | It could not be looked up, or the user stopped or saved before it was |

Look up every decided row, age, gender and outline included, except 名字, 個性, 角色標示色,
不適合的姿勢和原因, rows that only point, the colour table of an outfit and the rows under 背景 and
可以改和不能改的; these, and a row that is 還沒決定, have —. Do not copy the dataset's own marks 已確認 and 未確認 on an entry: they are
about its sources, not the word's fit.

If `visual-lexicon` cannot be used, still finish the character, mark every row that needs a
lookup 未確認, give no tags, and say why.

## Show and save

1. Show the complete settings of a new character in the conversation first. Say what was left out
   and why. Invite changes and ask 「要存成檔案嗎？」 with the path, `characters/<name>.md`. If the
   name is open, propose one there.
2. Save only when the user agrees, or at any time when they say 「先存」: then save before further
   lookups and mark the open items 還沒決定. If the name is missing, ask for it first. Use another
   place if they name one. Give the path of the saved file. If the discussion goes on, look up
   and write each later answer at once, as in "Change a saved character"; once every part is
   covered, look up what is still 未確認.

- Never overwrite a file that is not this character's own, whatever it holds: say that the name
  is taken and ask for another. This holds for sheets and pictures too.
- In a file name, write `-` for signs it cannot hold, such as `/`, `:` or `?`.
- Never save inside this plugin's folder: an update replaces it.
- If the file cannot be written, give its whole text to copy, and the reason.
- While the character is not saved, make changes in the conversation, by the rules below, and
  show the complete settings again when the user asks or saves.

## Change a saved character

Read the file. If the user has not said what to change, ask only that. Write the change to the
file at once, unless it is another outfit, and show each changed item with its old and new value.
For 「試試看」 or 「先不要改檔案」 show only the changed rows, and leave the file until the user agrees.

- Change what was asked and what it directly contradicts, such as the colour table of an outfit. The
  words of a pointer change only if its short name no longer fits. The request also wins over
  不能改: update that row too. All else stays word for word, earlier outfits included.
- A changed personality or impression also changes the features that showed the old one, and the
  pointers to them; 體型 stays, only its pointer goes. A changed 背景 changes the features it explains,
  and a changed feature changes what 背景 says of it. Keep what else the user decided,
  and 個性 if it holds the word of a changed impression, and ask about it. If the user only removes
  the 背景, the look stays.
- If the change makes something else impossible, such as short hair and the ribbon of a
  ponytail, do not invent a replacement. Keep what is still true of it, mark it 還沒決定, and
  ask about it in the same reply.
- For changed rows and another outfit, set who decided each row, look it up, and repeat the
  checks above together with the rows that stay.
- Another outfit is shown first, whole, with its name and both tables. Invite changes and ask whether
  to add it to the file. Write it only after the user agrees, or at once if they already asked
  for that.
- If a visible feature changes and there is a reference picture or a saved sheet, say it
  may no longer match and offer a new one.

## A sheet for an illustrator

Only when the user asks for a design sheet or a three-view specification: follow
`references/artist-sheet.md` with a copy of `templates/artist-sheet.md`. Show it in the
conversation, and save it only when the user agrees, as `characters/<name>-設定圖規格.md` unless they
name another place. Otherwise do not mention that it exists.

A sheet, a picture or a description shows one outfit: the one being discussed, or the only one.
Otherwise ask which.

## A picture

Only when the user asks to see the character, such as 「畫出來看看」. Never offer the first one. Check
your current tools for one that makes images.

**There is one:**

1. Before the first picture, say that the description goes to the platform's image
   service and may use its quota. Their request is the permission; do not wait.
2. Make one picture from the settings: front view, full body, the usual expression, plain
   background. This view wins over a setting that does not fit it. State one stance, the body
   facing the viewer; keep from the usual habits only what fits, such as how the weight and the
   hands rest, and write a repeated habit as one still moment. If stance and hand habit cannot both
   be shown, the stance wins. Leave out the rest, such as a turned body, and tell the user
   briefly what; the settings stay as they are. Write from the full
   sections, not from pointers, and name each garment with its colour, without percentages.
   Describe only what can be seen, never 角色標示色 or the story under 背景. Leave out what is
   還沒決定, and say so.
   A style that the user names is for this picture only.
3. Look at the picture and say what differs from the settings, apart from what step 2 left out. If
   you cannot see it, say so and ask the user to compare; never describe an unseen picture.
4. Ask whether it is right. Before approval, enter nothing.
   - 「可以，就用這張」: write its place and outfit under 參考圖 in the character's file, instead of an
     earlier one. If the character is not saved yet, ask to save it first. Copy a picture from a
     temporary place beside the file; if you cannot, say that the link may stop working. If
     step 3 found differences, change the settings only if the user wants that.
   - The settings should change: change them first, and the file if there is one, then make one
     new picture from them.
   - Only the picture is wrong: keep the settings, and make one new picture if they want it.

**There is none**, or the tool fails: say so, 「這裡沒有產圖工具」 or the reason it gave. Then
give a description to copy to another platform: one paragraph in plain words with the whole
look, by every rule of step 2, also on what to leave out and to say. No model's commands, no
quality words.

## Sources of the methods

The method files give each method's page or URL and mark the plugin's own advice
`[own suggestion]`. Give these when asked. Short names:

| Short name | Book |
|---|---|
| 双木樹 | 双木樹『双木樹のキャラクターデザイン流技 世界観と個性が伝わる唯一無二のキャラづくり』, エムディエヌコーポレーション, 2025, ISBN 978-4-295-20751-1 |
| カリマリカ | カリマリカ『キャラクターイラストの引き出しを増やす ポーズと表情の演出テクニック』, 翔泳社, 2022, ISBN 978-4-7981-7329-0 |
| 360° | 中村仁聡 監修『360°どんな角度もカンペキマスター！ マンガキャラ顔・髪型・表情入門』, 西東社, ISBN 978-4-7916-2850-6 |
| ポーズの定理 | 篠房六郎『ポーズの定理』, 2021 (the imprint names no publisher or ISBN) |
