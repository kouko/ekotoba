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
| Wants a character but has no idea yet | Ask one question, who the character is, and offer a few different people; then go on |

When the user names a character, look in `characters/`. If they ask for a new one whose name has
a file, or it is unclear which they mean, ask before you design or touch a file: change the
saved one, or use another name?

`references/fields.md` defines every field of the file. Read it before you fill in the file, change
a field or add an outfit; in the detailed way, before the first question.

## The quick way (default)

1. Read the character's age, gender and era from what the user said. A rough inference is
   enough: a university student is about 20. Ask in one message for those that cannot
   be inferred, and for nothing else. Treat the answers as in the table below, and decide one only
   where it says so.
2. Work through "Make the settings" and decide everything still open but 角色標示色, marked
   AI 補的, the large shape included; include a name and a short 背景. Leave nothing 還沒決定
   unless the user wants it open.
3. Show the result as in "Show and save".

## The detailed way

Ask one question per message, about one thing. Start with age, then gender, then era, if they
cannot be inferred; go on in the order of the table in "Methods", and ask for the name last.
Skip what is already known. After each part of that table, name briefly the parts that remain and
say that 「其他都你決定」 settles them. "Questions for the user" in the methods are for this way.

| The user answers | Do |
|---|---|
| With a decision, or by choosing or mixing what you offered | Mark 你決定的 what the question was about, as the chosen offer stated it, and nothing more |
| 「不知道」 | Offer several clearly different answers, all about this question, and ask them to choose. After a second 「不知道」 to the same question, say that you decide it, and do as for 「你決定」 |
| 「你決定」 | Decide it and mark it AI 補的. If they mean all the rest, also decide what was skipped, say which, and go on as in the quick way |
| Skips it | Mark it 還沒決定 |
| 「先這樣」 | Stop asking and look up nothing more. Show the settings so far, the rest 還沒決定. If any is unsaved, ask whether to save it |

When every part has been covered, finish with "Make the settings" from step 8.

## Make the settings

Do steps 1 to 7 in your own words, from the user's idea and the methods. Their order is a default
`[own suggestion]`: a part that is already decided stays, whatever its step. Do not open the word
dataset before step 8, nor for anything you offer: beginning from its entries narrows the idea. The only
exceptions are the fashion style and what `motif-expansion` looks up for its proposals.

If the user starts from the look, derive the core and the 背景 from it. If they want no
background, leave that section out, but not the core, and put no past event or life story in
another section; features may still come from work and daily life.

A **plain character** is someone in the background of a picture, 「畫面裡的路人」, or one whom the user
wants plain, 「要很普通」. It has no core and simple clothes without 設計重點: skip steps 1 and 2
and all six checks of step 10, and add no feature for the sake of recognition. If the user asks
for richer clothes, design and check that outfit like any other. If 「普通」 describes the
person's life, role or clothes, or it is unclear what it describes, the character is not plain, unless already
settled as plain.

1. **The core first**: what the person wants, insists on and does in a conflict.
2. **Then the large shape**: the outline that body, hair and clothes make together. If the user has
   already settled all of it, keep it and think of no directions; the bare name of a garment or
   hairstyle does not settle its shape. Otherwise think of three, as in "Three directions by large
   shape"; if they gave a part, all three keep it.
   - The quick way: pick one yourself and go on; the others are shown at the end.
   - The detailed way: tell all three in words, numbered, and ask the user to choose, mix them or say
     「你決定」.

   Settle the **leading line** with the shape, as in "Shape language" in `references/body.md`. Ask no
   separate question about it: each direction names its line, and without directions you decide it.

   From here on this shape stays, and the core guides way of wearing, objects, stance and expression.
3. **背景, if wanted, and the impressions; then a special colour**, as in "A special colour": only with a concrete reason in
   this person; for a plain character, only if the user gave colour and reason.
4. **Body, face and hair.** Do not add a scar solely to make a character recognisable; prefer a distinctive form of an existing facial feature. Add a scar only when the user specifies it or the character's established circumstances give a concrete reason.
5. **Clothes.** Settle first what the character carries. Then follow `references/outfit-styling.md`, which
   sends you on to `references/costume.md`; for a plain character only "Start from identity" in the latter.
6. **The rows of the carried objects, then the place of the colours**, as in "Place of the colours".
7. **Stance and habits**, last, so that they fit the clothes and objects.
8. **Look up each detail** as in "Look words up", and say so briefly.
9. **Fill in** a copy of `templates/character-file.md`, following the notes in it. Never edit
   the files in `templates/`.
10. **Check** before you show it:
    - Every row fits its definition, 背景 has one or two sentences per cell, and every pointer leads
      to a row that holds the feature in full.
    - No value is an open choice, "A or B", every row that needs a lookup has a result, and
      every 找不到 had its second search.
    - Nothing contradicts anything else. Imagine the four usual habits all at once, in each
      outfit with what is carried. Each hand does one thing at a time, or the row says when. No
      garment hides what must be seen, such as an identifying colour, or its row says which is on
      top, or the outfit says why it is hidden.
    - The six checks are met: the three **recognition checks** of "Is the character recognised?",
      small, same white shirt and face alone; if there is a leading line, **the line check** in
      `references/body.md`; and for each outfit made or redesigned now
      **the outfit check** in `references/costume.md` and, if it has 重點色, **the accent check** in `references/colour.md`.
      If one is not, revise only what you added, look up what changed, and check
      all of step 10 again, at most two rounds. If it still fails, or only a change to something the
      user decided could meet it, change nothing more; "Show and save" says what to tell. If you change
      the large shape, the other directions must still differ from it. Leave out a check while the
      rows that would carry it are 還沒決定, and all six after 「先這樣」.

**Written once.** A feature stands in full, with its words, notes and tag, only in its own section.
Anywhere else, write a *pointer*: a short name that is clear by itself and where to look,
「{短名稱}（見「{段落或項目}」）」, without side, size, state, notes or tag. For a row named like a
section, write 見「平常的習慣」的「表情」.

**Who decided.** What the user said, or agreed to when asked about that very point, is 你決定的 and keeps
its meaning. Only the user changes it: if you see a reason to, say so and suggest a change, but do not
make it yourself. What you add or infer is AI 補的, also the exact value after 「再短一點」 or 「你決定」.
A yes to a whole character or outfit changes no mark. In a direction that the user chose or mixed, the
shape and line as you stated them are 你決定的, and in an outfit direction the style, density and most visible
item; how you join a mix, and all else you add to it, is AI 補的.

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
| Who the character is; unless plain, the core (one field per question), then the three directions | `references/concept.md` |
| Background (one field per question), impressions | `references/concept.md` |
| A special colour, then the leading colour | `references/colour.md` |
| Build, proportions, outline | `references/body.md` |
| Face, eyes, brows, hair, make-up, moles, scars, glasses | `references/face-and-hair.md` |
| Hair, eye and skin colour | `references/colour.md` |
| Unless plain: life and occasion, carried objects, style and outfit method | `references/outfit-styling.md` |
| Clothes: density, cut, details and wear; another outfit | `references/costume.md` |
| 常用色, the colours of each outfit and their places | `references/colour.md` |
| Usual stance, gaze, expression, hand habit; mixed expressions | `references/expression-and-pose.md` |
| The recognition checks, in step 10 and not as a question | `references/concept.md` |
| A sheet for an illustrator, only when asked | `references/artist-sheet.md` |

## Look words up

All lookups go through the `visual-lexicon` skill. Call it by name, or read
`../visual-lexicon/SKILL.md`, and follow its instructions; never read its data otherwise or
write a tag from memory.

When expanding an open or vague character brief into options—both **visual elements**
(hair, outfits, accessories, colours) and **non-visual traits** (personality, behavioral
principles, habits)—delegate to the **`motif-expansion`** skill by name using **Stream A
(character/performance-first)**; do not cross-read its internal files. For large character
builds (3+ categories), dispatch parallel `motif-expansion` lookups with a compact context
brief so raw lookup output stays out of the main conversation. After assembling selections,
apply **subtraction**（引き算）to keep the silhouette and the colours clear.
If `motif-expansion` cannot be used, propose the options yourself and say so in the reply.

- `find` looks up many details at once, each with a few short phrasings in Chinese, Japanese and
  English. Split a look into single details first, such as one hair length.
  Add a phrasing with the colour where a colour matters.
- `show` gives the stored description of an entry. Open it for the distinguishing features, or
  when unsure what a word means.
- `check` tells whether tags are in the dataset. Run it once on all tags before you use them.

Make your text more specific with the more exact word and its description. A word is a proposal.
Many entries hold only names and a tag; then add the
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

Look up every decided row, age, gender, 剪影 and 整套輪廓 included, except 名字, 個性, 顏色的由來,
角色標示色, 主要線條, 設計重點 without a fashion style, 不適合的姿勢和原因, rows that only point, the colour table of an outfit and the rows under 人物核心, 背景 and
可以改和不能改的; these, and a row that is 還沒決定, have —. Do not copy the dataset's own marks 已確認 and 未確認 on an entry: they are
about its sources, not the word's fit.

If `visual-lexicon` cannot be used, still finish the character, mark every row that needs a
lookup 未確認, give no tags, and say why.

## Show and save

1. Show the complete settings of a new character in the conversation first. Below them, in this order:
   - For a plain character, one short line that says you kept it plain and added nothing for recognition.
   - Unless the character is plain, one short line for the leading line: which, why and in which parts,
     or why there is none. It is also the line of the line check.
   - For each outfit made or redesigned now, except the simple clothes of a plain character, one short line
     for the outfit method: which, and whether it was drawn, with the methods in the draw, given by what
     the outfit starts from, or chosen because no draw could run; also whether the most visible item was
     drawn. If only the style was fixed, say that too. In the detailed way: the direction that was chosen.
   - One short line for each other check that was made. A recognition check: the feature that carries it and
     how it differs from others of the same kind. The outfit check: why the outfit works together, from its
     most visible item and what in the character that comes from; or the deliberate mismatch and its
     reason; and, if an outfit of a modern character has no fashion style, why, such as a uniform. The accent check: where the accent is seen and why the face still leads.
     If one is not met: say so, why, and a change you suggest. Say once that you judged
     this from the text, so it does not promise that a picture will show it.
   - Where a hidden special colour is, in one line.
   - If you picked the direction in the quick way, the two others in one sentence each: the large
     shape, its line and how it feels. Number them 2 and 3; the shown one is 1. A switch
     changes no number.
   - What was left out and why.
   - An invitation to change it and the question 「要存成檔案嗎？」, or 「要改選、修改，還是存成檔案？」 if
     other directions are listed, with the path, `characters/<name>.md`. If the name is open,
     propose one there.
2. Save only when the user agrees, or at any time when they say 「先存」: then save before further
   lookups and mark the open items 還沒決定. If the name is missing, ask for it first. Use another
   place if they name one. Give the path of the saved file. If the discussion goes on, look up
   and write each later answer at once, as in "Change a saved character"; once every part is
   covered, look up what is still 未確認, do step 10 of "Make the settings", and show the lines of
   the checks.
3. The file holds only the chosen direction. The other directions, the outfit method and the lines of the checks
   stay in the conversation.

- Never overwrite a file that is not this character's own, whatever it holds: say that the name
  is taken and ask for another. This holds for sheets and pictures too.
- In a file name, write `-` for signs it cannot hold, such as `/`, `:` or `?`.
- Never save inside this plugin's folder: an update replaces it.
- If the file cannot be written, give its whole text to copy, and the reason.
- **Another direction.** When the user switches or mixes, the same person returns. Keep the core, all
  that they decided except a direction they now give up, the special colour with its reason, and what
  you added that the new shape does not contradict, such as name, 背景 and face. If it is unclear
  whether a decided shape came from that direction, as in a saved file, keep it or ask; never drop it
  silently. Do "Make the settings" again from step 4, decide the colour places anew,
  and show the character as in 1, with the directions not used now. If
  the others are no longer in the conversation, offer new ones as in step 2 of "Make the settings", which
  differ from the present shape too, and let the user choose.
- While the character is not saved, make changes in the conversation, by the rules below, and
  show the complete settings again when the user asks or saves.

## Change a saved character

Read the file. If the user has not said what to change, ask only that. Write the change to the
file at once, unless it is another outfit, a redesign or another direction, and show each changed
item with its old and new value.
For 「試試看」 or 「先不要改檔案」 show only the changed rows, and leave the file until the user agrees.

- Change what was asked and what it directly contradicts, such as the colour table of an outfit. The
  words of a pointer change only if its short name no longer fits. The request also wins over
  不能改: update that row too. All else stays word for word, earlier outfits included.
- A changed personality or impression also changes the features that showed the old one, and the
  pointers to them; 體型 stays, only its pointer goes. A changed 背景 changes the features it explains,
  and a changed feature changes what 背景 says of it. Keep what else the user decided,
  and 個性 if it holds the word of a changed impression, and ask about it. If the user only removes
  the 背景, the look stays.
- A changed core changes the habits, way of wearing and objects that showed the old one, and the pointers
  to them; the large shape stays, and so does what else the user decided.
- A file may have no 人物核心, 主要線條, 顏色的由來, 整套輪廓 or 設計重點, such as an earlier one. Do not add them
  unasked; only an outfit made now has 整套輪廓 and, as `fields.md` says, 設計重點. An earlier file may also still use the combined `痣、傷疤與固定配件` section; preserve it when reading or editing without converting its format unless the user asks. If there is
  no 人物核心 and the user has not said whether the character is plain, judge from 身分, 個性, 背景 and
  辨識特徵 whether it was meant so; if that stays unclear, ask only this before you make an
  outfit. Directions for a file without a core start from 個性 and 背景.
  An earlier row 想要的東西或缺點 stays under 背景; if the user changes what the character wants, change
  that row.
- If the change makes something else impossible, such as short hair and the ribbon of a
  ponytail, do not invent a replacement. Keep what is still true of it with its mark, note only the
  open point as 還沒決定, and ask about it in the same reply.
- For changed rows and another outfit, set who decided each row, look it up, and repeat the
  checks above together with the rows that stay. The outfit and accent checks may revise an
  outfit made or redesigned now; otherwise the six checks change nothing here unless the user asks; if the change itself breaks one, say so.
- **A redesign** is a request to redesign a whole outfit, or to make it simpler or more ornate; a change
  of one garment or one colour is not, and uses no outfit method. Do steps 5 and 6 of "Make the settings"
  again on that outfit.
  Keep the large shape: 整套輪廓 or, if missing, the outline of the present
  garments. Take a density that the user names: 簡潔, 適中, 繁複 or words such as 「很簡單」. Otherwise go
  one step up for 「華麗一點」 or "too plain", one down for 「簡單一點」 or "too ornate", or keep the
  present one; without 設計重點, judge it from the garments. At the last step it stays: make the
  most visible item clearer in 繁複, take details away in 簡潔. `[own suggestion]` Make both
  outfit checks. If 主要線條 points to a garment that is replaced, update that place or take it out. Update
  整套輪廓 and 設計重點 only if they exist; without 設計重點, name style, density and
  most visible item in the reply. For a plain character follow "Start from identity" in `references/costume.md`
  instead. Show and write a redesign like another outfit, below.
- Another direction is made as "Show and save" says, for the outfit being discussed or the only
  one, otherwise ask which. That outfit is made now. Show it whole, and write it only after the user
  agrees. Other outfits change only where the new body or hair contradicts them; check their
  整套輪廓 and 版型.
- Another outfit is shown first, whole, with its name, both tables and the lines for its method and checks.
  Invite changes and ask whether to write it to the file, or to save the whole character if it has none.
  Write only after the user agrees, or at once if they said to skip the look, as in 「直接加進檔案」.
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
   sections, not from pointers. Begin with the overall shape, 剪影 and the 整套輪廓 of this outfit, or
   what build, hair and garments give if a row is missing; only the view, such as front and full
   body, may stand before it. Then the details. Name each garment
   with its colour, without percentages.
   Describe only what can be seen, never 角色標示色, 顏色的由來, 主要線條, 設計重點, 人物核心 or
   the story under 背景. Leave out what is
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
| めめんち | めめんち『考えて上手くなる キャラクターの作り方と描き方』, 秀和システム, 2025, ISBN 978-4-7980-7140-4 |
| 松岡 | 松岡伸治『イラスト、漫画のための配色教室』, エムディエヌコーポレーション, 2018, ISBN 978-4-8443-6826-7 |
| 配色アイデア帳 | 都外川八恵 監修『マンガキャラ＆世界観が引き立つ！配色アイデア帳』, 西東社, 2020, ISBN 978-4-7916-2851-3 |
| いずっち | いずっち『ストーリーを伝えるためのキャラクターデザイン』, ホビージャパン, 2023, ISBN 978-4-7986-3084-7 |
| 香川・馬越 | 香川久・馬越嘉彦『香川久×馬越嘉彦 バトルヒロイン作画＆デザインテクニック』, 玄光社, 2017, ISBN 978-4-7683-0856-1 |
| 鷹氏シミ | 鷹氏シミ『［イラストレーションの授業］強いキャラクターデザイン』, ビー・エヌ・エヌ, 2024, ISBN 978-4-8025-1273-2 |
| くるみつ | くるみつ『「キャラクター」のデザイン＆描き方 カラフルポップで魅せるイラスト技巧』, ホビージャパン, 2021, ISBN 978-4-7986-2594-2 |
| もくり | もくり『ファンタジー衣装の描き方』, 玄光社, 2017 |
| 佐倉おりこ | 佐倉おりこ『メルヘンでかわいい女の子の衣装デザインカタログ』, 玄光社, 2019 |
| 紅木春 | 紅木春『アジアンファンタジーな女の子のキャラクターデザインブック』, 玄光社, 2019, ISBN 978-4-7683-1178-3 |
| えびも | えびも『愛され男子の描き方』, エムディエヌコーポレーション, 2019, ISBN 978-4-8443-6841-0 |
| tia | tia『好き！を着こなすファッションイラストブック』, ボーンデジタル, 2025, ISBN 978-4-86246-632-7 |
| miya | miya『FASHION GIRLS miya ファッションイラストブック』, 2016 |
| 現代ファッション | ともわか 絵, よしかわかなめ 監修『イラストレーターのための現代ファッション大図鑑』, KADOKAWA, 2023 |
| メンズ萌え | カネダ工房・角丸つぶら『メンズ萌えキャラクターの描き方 顔・からだ編』, ホビージャパン, 2012, ISBN 978-4-7986-0375-9 |