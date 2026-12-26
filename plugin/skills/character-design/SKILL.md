---
name: character-design
description: Turns an idea for a character into a reusable character file through conversation - build, face, hair, clothes, colours and habits, each written as something that can be seen - and later changes that file or adds an outfit. Use when the user wants to design, complete, save, change or dress a character, even from one sentence, or to see or hand over a character designed this way. Use for requests such as 「幫我設計一個角色」, 「我想做一個冷淡的女偵探」, 「把這個角色存起來」, 「把她的頭髮改短」, 「幫她加一套冬天的衣服」, 「キャラクターを作りたい」, 「キャラ設定を保存して」, 「この子の髪型を変えて」, 「冬服を追加して」, "design a character", "save this character", "change her hair", "give him another outfit". Does not write image prompts, and does not design the scene, mood, camera or light of one picture.
---

# Character design

The user talks to you as a director talks to a designer: they say who the character is, and
you turn it into a look. The result is one text file that every later picture of the
character can reuse. The text is complete without a picture.

Say the Chinese phrases below, and listen for them, in the conversation's language. Paths
are relative to the folder that holds this file, except `characters/`, which is in the
folder the user works in.

## Which case is it

| The user | Do |
|---|---|
| Names or gives a character that has a file | "Change a saved character" |
| Gives an idea | The quick way, unless they ask to go slowly |
| Says 「我想慢慢討論」 or similar | The detailed way |
| Wants a character but has no idea yet | Ask one question, who the character is, with a few different directions to choose from; then go on |

If you do not know whether a named character has a file, look in `characters/`.

## The quick way (default)

1. Read the character's age, gender and era from what the user said. A rough answer that
   follows from it is enough: a university student is about 20. Ask in one message for
   those that cannot be inferred, and for nothing else. Do not decide them yourself
   unless the user tells you to.
2. Work through "Make the settings" and decide everything that is still open, a name
   included. Leave nothing 還沒決定 unless the user wants it open.
3. Show the result as in "Show and save".

## The detailed way

Ask one question per message, in the order of the table in "Methods". Start with age,
gender and era if they cannot be inferred. Skip what is already known.

| The user answers | Do |
|---|---|
| With a decision, or by choosing a direction | Mark it 你決定的 |
| 「不知道」 | Offer several clearly different directions, and ask them to choose |
| 「你決定」 | Decide it and mark it AI 補的 |
| Skips it | Mark it 還沒決定 |
| 「先這樣」 | Stop asking. Show the settings so far, the rest 還沒決定, and ask whether to save them |

When every part has been covered, finish with "Make the settings" from step 2.

## Make the settings

1. **Decide the look first**, from the user's idea and the methods, in your own words.
   Do not open the word dataset yet and never begin from a list of its entries: that
   narrows the idea. The same holds for the directions that you offer.
2. **Then look up each detail**, as in "Look words up", and make the wording more exact.
   Say briefly that you are doing so.
3. **Fill in** `templates/character-file.md`, following the notes in it.
4. **Check** before you show it:
   - Every impression, such as cold or reliable, has its visible features beside it.
   - The usual stance, gaze, expression and hand habit are visible features.
   - Moles, scars and fixed accessories have place, side, count and present state, or
     say that there are none. Left and right are the character's own.
   - Upper and lower garments are separate; a one-piece garment is written as such.
   - An expression that mixes emotions names them, and which part of the face shows
     each. An intended mix is not a mistake.
   - Nothing contradicts anything else.
   - The character is distinct: if the description would also fit others of the same
     kind, add a visible feature that sets this one apart, marked AI 補的.

**Who decided.** What the user said is 你決定的 and keeps their meaning; what you inferred
or added is AI 補的. When you add details to something the user decided, give them a row of
their own below it: 「外套：長外套」 stays 你決定的, and 「外套的細節：立領、長度到膝蓋、
雙排扣」 is AI 補的. Under 印象 the mark is for the impression only; each of its features
also stands in its own section, with its own mark there. The same feature has the same
words and mark wherever it is repeated.

**What stays out.** The file holds only what is true of the character in every picture. If
the user mentions the mood, camera, light, weather or place of one picture, leave it out
and say that it is for planning that picture. If they mention a drawing style, leave it out
and say that it is chosen when the prompt is written. If a mood is how the character
usually is, it belongs in the file.

**Minors.** Never sexualise a character who is a minor.

## Methods

Read a file when you reach its part, not all of them at once. In the quick way, read
those whose part you have to decide yourself.

| Part, in order | File |
|---|---|
| Who the character is, impressions, directions to offer, distinctness | `references/concept.md` |
| Main colours, then hair, eye and skin colour; again after the clothes for the shares and the accent | `references/colour.md` |
| Build, proportions, outline | `references/body.md` |
| Eyes, brows, hair, make-up, moles, scars, glasses | `references/face-and-hair.md` |
| Usual stance, gaze, expression, hand habit; mixed expressions | `references/expression-and-pose.md` |
| Clothes, how they are worn, another outfit | `references/costume.md` |
| A sheet for an illustrator, only when asked | `references/artist-sheet.md` |

## Look words up

All lookups go through the `visual-lexicon` skill. Call it by name, or read
`../visual-lexicon/SKILL.md` and follow it. Its instructions govern how to search, quote
and choose; never read its data in another way or write a tag from memory.

- `find` looks up many details at once, each with a few short phrasings in Chinese,
  Japanese and English. Split a look into single details first: one kind of collar, one
  hair length, one gesture. Add a phrasing with the colour where a colour matters.
- `show` gives the stored description of an entry. Open it for the details that matter
  most, such as the distinguishing features, or when you are unsure what a word means.
- `check` tells whether tags are in the dataset. Run it once on all tags that are about to
  go into the file.

Use the more exact word, and what its description says about the look, to make your text
more specific. A word is a proposal: it never replaces what the user decided. Many entries
hold only names and a tag; then add the detail yourself.

In the last column write the word, its stored tag and one result: 「低馬尾：low_ponytail
（已確認）」. If a row holds several details, give each its own, separated by 「；」.

| Result | When |
|---|---|
| 已確認 | The word means this detail, and `check` gives 確認. For a word without a tag: it is in the dataset and means this detail; write 無標籤 in place of the tag |
| 只是相近 | The word is only similar, or covers only part of the detail; say which part |
| 找不到 | You looked it up, and no word fits after a second try with other phrasings. The detail stays in words, without a tag |
| 未確認 | It could not be looked up, or was saved before it was |

Look up every row whose last column is not —, age, gender and outline included. The results
say how well a word fits your detail. The dataset's own marks 已確認 and 未確認 on an entry
are about its sources; do not copy them here.

If `visual-lexicon` cannot be used, finish the character all the same, mark every row that
would have a word 未確認, give no tags, and say why.

## Show and save

A new character is shown first. Nothing is written until the user agrees.

1. Show the complete settings in the conversation. Say what was left out and why. Invite
   changes, and ask 「要存成檔案嗎？」 with the path, `characters/<name>.md`.
2. Save when the user agrees, or at any time when they say 「先存」, with the open items
   marked 還沒決定. Use another place if they name one. Give the path of the saved
   file, and go on if the discussion is not finished. If they do not agree, write nothing.

- If the name is already used by another character, say so and ask whether to change that
  one or use another name. Never overwrite it.
- Never save inside this plugin's folder, because an update replaces it.
- If the file cannot be written, give the whole file as text to copy, and the reason.
- While the character is not saved, make changes in the conversation: show each changed item
  with its old and new value, and the complete settings again when the user asks or saves.

## Change a saved character

Read the file. If the user has not said what to change, ask only that.

- Change what was asked and what it directly contradicts, such as the same hair colour
  under 辨識特徵. Everything else stays word for word.
- A changed item is 你決定的 if the user decided it. Look up its words and tags again.
- Write it to the file at once, and show each changed item with its old and new value.
- 「試試看」 or 「先不要改檔案」: show the changed settings and leave the file as it is until
  the user agrees.
- Another outfit gets its own name and its own table beside the earlier ones. The earlier
  outfits and the character's own settings stay as they are.
- If a visible feature changes and the file has a reference picture, say that the picture
  may no longer match and offer to make a new one.

## A sheet for an illustrator

Only when the user asks for a design sheet or a three-view specification: read
`references/artist-sheet.md` and fill in `templates/artist-sheet.md`. Otherwise do not
mention that it exists.

## A picture

Only when the user asks to see the character, such as 「畫出來看看」. Never offer the first
one. Look at the tools you have now for one that makes images.

**There is one:**

1. Before the first picture, say that the character's description goes to the platform's
   image service and may use its quota. Their request is the permission; do not wait.
2. Make one picture from the settings: front view, full body, natural expression, plain
   background, one outfit. If the user names a style, use it for this picture only.
3. Look at the picture and say what differs from the settings. If you cannot see it, say so
   and ask the user to compare; never describe a picture you did not see.
4. Ask whether it is right.
   - 「可以，就用這張」: write its path or link under 參考圖 in the character's file. If the
     character is not saved yet, ask to save it first. Before approval, enter nothing.
   - Something should change: change the settings first, and the file if there is one, then
     make one new picture from them.

**There is none**, or the tool fails: say so plainly, 「這裡沒有產圖工具」 or the reason it
gave. Then give a description to copy to another platform: one paragraph in plain words with
the whole look and one outfit, and the same view, expression and background as above. Add no
commands or quality words of a particular model.

## Sources of the methods

The method files give a page or a URL for each method, retold in our own words, and mark the
plugin's own advice `[own suggestion]`. Give these when the user asks. Short names:

| Short name | Book |
|---|---|
| 双木樹 | 双木樹『双木樹のキャラクターデザイン流技 世界観と個性が伝わる唯一無二のキャラづくり』, エムディエヌコーポレーション, 2025, ISBN 978-4-295-20751-1 |
| カリマリカ | カリマリカ『キャラクターイラストの引き出しを増やす ポーズと表情の演出テクニック』, 翔泳社, 2022, ISBN 978-4-7981-7329-0 |
| 360° | 中村仁聡 監修『360°どんな角度もカンペキマスター！ マンガキャラ顔・髪型・表情入門』, 西東社 |
| ポーズの定理 | 篠房六郎『ポーズの定理』 |
