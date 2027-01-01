---
name: character-design
description: Turns an idea for a character into a reusable character file through conversation - build, face, hair, clothes, colours and habits, each written as something that can be seen - and later changes that file or adds an outfit. Use when the user wants to design, complete, save, change or dress a character, even from one sentence, or to see or hand over a character designed this way. Use for requests such as "design an aloof detective", "add a winter outfit", "design a character", "save this character", "change her hair", "give him another outfit". Does not write image prompts, and does not design the scene, mood, camera or light of one picture.
---

# Character design

The user says who the character is; you turn it into a look, kept in one text file.

Source instructions and canonical field names are English; proper names and domain know-how concepts may stay English or Japanese. For new character files, write headings, descriptions, labels, decision marks and lookup results in the conversation language. Retain necessary Japanese original terms as words, separately from exact stored dataset tags in the existing lexicon cell; never translate or invent tags. When reading, editing or continuing an existing file, preserve its labels, fixed values and ownership marks verbatim, with no automatic language migration.

Use the conversation language for dialogue and recognize equivalent requests in that language. Paths are
relative to this file's folder, except `characters/`, in the user's working folder.

## Which case is it

| The user | Do |
|---|---|
| Means a character that has a file, by name or by giving the file | "Change a saved character" |
| Gives an idea, wants to go slowly, or has no idea yet | Start at the first meaningful open stage below |
| Explicitly asks for quick completion or delegates all remaining decisions | Traverse the applicable stages internally, then show the selected character |

When the user names a character, look in `characters/`. If they ask for a new one whose name has
a file, or it is unclear which they mean, ask before you design or touch a file: change the
saved one, or use another name?

`references/fields.md` defines every field of the file. Read it before you fill in the file, change
a field or add an outfit.

## Four design stages

The stages and their order are `[own suggestion]`: they replace quick-by-default
completion and field-by-field questioning. Read only the current stage and its
needed methods. Each stage owns its purpose, output, progression and return:

| Stage | Module |
|---|---|
| Person and appeal | `references/stage-01-intent.md` |
| Settle appearance through `appearance-design` | `references/stage-02-exploration.md` |
| Develop clothing after appearance | `references/stage-03-development.md` |
| Refine and verify | `references/stage-04-refinement.md` |

Keep a brief account in the conversation of user-fixed choices, AI-provisional
choices and what is still open. Enter the first relevant open stage; summarize
fully fixed stages without making alternatives. A garment or hairstyle name
alone does not settle its shape. Existing looks constrain proposals; infer the
person from them without replacing them to fit an invented story.

## Shared decisions

These rules govern every stage and outfit proposal. `[own suggestion]`

- Where choices matter, offer about three integrated proposals at comparable
  roughness. Each has a stable label, its appeal, concrete differences and a
  tradeoff or open issue. Give only what is needed to choose now. Do not ask the
  user to assemble separate goals, traits, hair and clothes. A dimension table
  is optional when proposals are hard to distinguish or the user asks.
- Wait for the user's selection, adjustment, rejection or delegation. A clear
  selection settles the stated package and permits the next relevant stage.
  A generic "good" after a menu does not select: ask which, or whether to delegate.
  "I do not know" invites new concrete packages; repeating it does not grant permission
  to choose. Reject-all produces new current-stage packages from the feedback.
- If the user skips a decision, mark it undecided, do not choose it, and go to the
  next open decision that does not depend on it.
- For an adjustment or mix, integrate it into one proposal, name what remains
  and what changed, distinguish the user's chosen parts from your joins, and
  stay at that decision until the revised package is settled. Do not treat
  “B, but less gloomy” as permission to begin the next stage.
- "you decide" about this part delegates only this decision: choose it, mark your
  additions AI-added, and resume user selection at the next open stage.
  "you decide everything else" or an explicit request for quick completion delegates the
  remainder; work through the stages without waits, retaining all fixed choices.
  It does not authorize saving or image generation.
- Preserve accepted intent and form in later proposals. AI-provisional details
  may be revised when they obstruct the intent: name why and the affected parts.
  A needed change to a user-fixed choice is a proposal, never a silent edit.
  Return only to the relevant decision, retaining unrelated choices; do not
  restart the whole design. Conflicting fixed choices stay until the user
  chooses a concrete resolution.
- "pause here" stops proposals and further lookup. Show current settings in the
  existing format with unresolved parts undecided; ask about saving if unsaved.
  "save now" uses the save rules below before further lookup. Resume at the first
  relevant open decision with accepted choices intact; ask for missing context
  only if it is no longer available. Do not store stage logs or unused menus.

A **plain character** is a background passerby, "a passerby in the picture", or someone
explicitly wanted plain, "keep them plain". Use a simple applicable path without a
core, three whole directions or features added for recognition; simple clothes
have no Design Focus. Skip the six design checks below. If richer clothes are requested,
design and check that outfit normally. Ordinary daily life, a job or ordinary
clothes alone do not make a character plain; clarify only if the distinction
matters and remains unclear.

If no background is wanted, omit Background and invent no past event or life story
elsewhere; keep the core unless plain. Work and daily life may still explain
features. Do not add a scar solely to make a character recognisable; prefer a distinctive form of an existing facial feature. Add a scar only when the user specifies it or the character's established circumstances give a concrete reason.

## Final assembly and checks

After refinement is settled, look up decided details as in "Look words up",
then fill a copy of `templates/character-file.md` following its notes. Never edit
the templates. A partial show/save may happen earlier with unresolved marks.

Before showing completed settings, check:

- Every row fits its definition, Background has one or two sentences per cell, and
  every pointer leads to a row holding the feature in full.
- No decided value remains "A or B"; every row needing lookup has a result and
  every not found had a second search.
- The finished description supports the selected main appeal and retains all
  user-fixed conditions. Rows agree. Compare the usual habits and each selected
  expression/pose variant separately in each outfit with its
  carried objects. Each hand does one thing at a time, or says when. Clothing
  does not hide what must show, or names the layering or deliberate hiding.
- The six applicable design checks: obtain or reuse the same-white-shirt,
  face-alone and leading-line results under "Appearance delegation"; run the small-figure
  recognition check in `references/concept.md`; the outfit check returned
  by `costume-design` for each outfit made or redesigned now (and verified here
  in the bidirectional integration check); and the accent check in
  `references/colour.md` if it has Accent Colour.

For an unmet check, revise only AI-added choices, look up changes and recheck
the affected dependencies plus overall consistency. Allow at most two
autonomous repair rounds per unresolved issue, also across returns. User-requested
revisions are new inputs, not silent retries. After two rounds, or if passing
requires changing a user-fixed choice, stop repairs: retain it and report the
failed point and a concrete suggestion in "Show and save". Leave a check out
while its supporting rows are undecided, and all six after "pause here".
Text checks do not establish image recognition or aesthetic quality.

**Written once.** A feature stands in full, with its words, notes and tag, only in its own section.
Anywhere else, write a *pointer*: a short name that is clear by itself and where to look,
"{short name} (see {section or item})", without side, size, state, notes or tag. For a row named like a
section, write "Expression in Usual Habits".

**Who decided.** What the user said, or agreed to when asked about that very point, is user-decided and keeps
its meaning. Only the user changes it: if you see a reason to, say so and suggest a change, but do not
make it yourself. What you add or infer is AI-added, also the exact value after "a little shorter" or "you decide".
A yes to a whole character or outfit changes no mark. Explicit selection of a current-stage
package makes only the values actually stated in that package user-decided, including core,
shape, palette or material where stated. In a mix, only the parts specifically chosen are
user-decided; how you join them, inferred details and all else you add remain AI-added.
Selecting refinement is not consent to save.

- A feature or garment keeps one row, also for details that its definition does not name. The mark
  is that of the thing itself, and a note marks each point that the other side decided:
  "long coat, {collar} (AI-added)" in the user's row, "{colour} (user-decided)" in yours.
- A row of pointers has the mark of the features it names; under Impression, that of the impression. If a
  row would join items with different marks, make two; under Background they still count as one field.

**What stays out.** The file holds lasting settings and an explicitly selected
reusable expression/pose repertoire. Variants are alternatives for later use,
not states required in every picture or all at once; preserve the resting
expression separately. If the user mentions
the mood, camera, light, weather or place of one picture, leave it out and say that it is for
planning that picture. Leave out a drawing style too: say that it is chosen when the prompt
is written. If a mood is how the character usually is, it belongs in the file.

**Character colour.** Only if the user mentions a game, a group or goods, or asks for it, propose one
or a few Character Colour with the reason, including delegated completion. Write it only after they agree, or say
"you decide" about it. Otherwise delete the row and do not mention it. Member colour, support colour, メンバーカラー and
"member color" mean this row. If representative colour, イメージカラー or "image color" is unclear in its context,
ask one question: a colour on the body, or one for name, interface and goods?

**Minors.** Never sexualise a character who is a minor.

## Methods

Read a method when the current decision needs it. These are domain tools, not
a second workflow. Their question lists are prompts for constructing packages;
ask a separate field question only when its missing fact blocks the current decision.

| Needed method | File |
|---|---|
| Person, core, whole directions, background and impressions | `references/concept.md` |
| A special colour, then the leading colour | `references/colour.md` |
| Build, proportions, face, hair, make-up, marks, fixed accessories and hair/eye/skin colour | Invoke `appearance-design` by skill name (see "Appearance delegation") |
| Unless plain: life and occasion, carried objects, style, outfit method, cut, details and wear; another outfit | Invoke `costume-design` by skill name (see "Costume delegation") |
| Common Colours, the colours of each outfit and their places | `references/colour.md` |
| Basic expressions, mixed expressions and representative pose | Invoke `appearance-design` by skill name (see "Appearance delegation") |
| Story-led gaze and hand habits | Apply the settled person and "Shared decisions"; preserve returned appearance choices |
| Recognition checks, during final checks rather than as a question | `references/concept.md` |
| A sheet for an illustrator, only when asked | `references/artist-sheet.md` |

## Appearance delegation

After the person and appeal are settled, invoke `appearance-design` by skill name
for open appearance choices. Never cross-read its internal files. Pass the person,
appeal, world, fixed and open choices, decision marks and desired roughness. It
owns appearance proposals, optional basic expressions and representative pose,
motif expansion, palette exploration and the checks
that need no outfit. Begin outfit design only after the appearance is settled.
Keep returned appearance rows word for word with their decision marks; pass its
hair length/drape, fixed accessories and must-show marks to costume design.
This includes returned expression/pose rows and their decision marks: reuse
them without asking the same choice again. If only expressions or pose remain
open, delegate that bounded choice with the settled appearance immutable;
request no new whole-look alternatives. Preserve open/skipped rows too.
Character-design retains story-led gaze/hand habits and narrative acting;
one-picture states stay in that picture's planning, not this reusable file.

Plain characters and local edits to saved characters keep their existing short
paths without invoking `appearance-design`. Already fully-fixed looks need no
new proposals. Reuse existing applicable results for the unchanged supporting
rows. Invoke `appearance-design` in `check-only` mode for missing applicable
results before final assembly, including directly supplied fully-fixed non-plain
looks. Pass immutable fixed rows and decision marks, the requested face-alone,
same-white-shirt and leading-line checks, and any existing results. Skip this
invocation for plain characters, local saved-character edits, checks with open
supporting rows, and all checks after "pause here". Retain fixed rows on failure
and report the unmet point and suggestion under the existing repair limit.
A whole-look redesign of a saved character invokes
`appearance-design` here; show the revised settings and write only after agreement.
If final integration reveals an appearance problem, reopen only that appearance
decision through `appearance-design`, keeping unrelated choices and the existing
repair limit; a user-fixed change remains a suggestion until agreed.

## Costume delegation

When designing a new character's outfit, adding another outfit, or redesigning a whole outfit for a saved character, invoke the `costume-design` skill by name. Never cross-read its internal files.

Pass these handoff guardrails with the request:

1. **Visual hierarchy and density budget**: keep the face leading, name the main focal point, and give the outfit's density budget (simple / moderate / ornate).
2. **World, realism, body, and palette alignment**: pass era/world, realism level, build and proportions, leading line (`Leading Line`), hair/eye/skin colours, and fixed accessories (`Fixed Accessories`).
3. **Neck/collar/shoulder boundary constraints**: note hair length/drape over the shoulders, fixed head or ear accessories, and body marks (`Body Marks`) that must stay visible.
4. **Bidirectional integration check**: when `costume-design` returns the outfit, `character-design` runs the final bidirectional integration check during assembly — confirming the shrunk silhouette, that the face still leads, and that no garment or strap unexpectedly hides required features.

**Storage**: character-specific outfits stay embedded in `characters/<name>.md` (preserving existing file compatibility). If the character wears a reusable uniform or standalone garment saved in `costumes/<name>.md`, link to that file in the character's `Outfit` section and record only character-specific wear and styling overrides instead of copying the full garment table.

**Exemptions**: plain characters (simple clothes with no Design Focus) and local edits to a single garment or colour on a saved character stay on `character-design`'s simplified or local path without full `costume-design` delegation.

## Look words up

All lookups go through the `visual-lexicon` skill. Call it by name, or read
`../visual-lexicon/SKILL.md`, and follow its instructions; never read its data otherwise or
write a tag from memory.

Appearance exploration and its `motif-expansion` call belong to `appearance-design`;
outfit variation belongs to `costume-design`. Keep raw lookup output out of the
conversation and remove surplus competing cues during integration. Plain
characters, already fully-fixed looks, and local edits to saved characters do
not trigger whole-character motif expansion or sampling.

Design proposals are not verified vocabulary. Early lookup is allowed only when
it helps the current choice, such as understanding a fashion style; defer
exhaustive row lookup until refinement is settled. "pause here" and "save now" follow
"Shared decisions" instead.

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

In the last column write the word, its stored tag and one result: "low ponytail: low_ponytail (confirmed)". If a
row holds several details, give each its own, separated by 「；」. In a table write a `|` inside a
tag as `\|`, and tell the user that the stored tag has no backslash.

| Result | When |
|---|---|
| confirmed | The word means this detail, and `check` confirms the stored tag. For a word without a tag: it is in the dataset and means this detail; write no tag in place of the tag |
| partial match | The word is only similar, or covers only part of the detail; say which part |
| not found | No word fits after a second try with other phrasings. The detail stays in words, without a tag |
| unconfirmed | It could not be looked up, or the user stopped or saved before it was |

Look up every decided row, age, gender, Silhouette and Whole Outline included, except Name, Personality, Colour Origin,
Character Colour, Leading Line, Design Focus without a fashion style, Unsuitable Poses and Reasons, rows that only point, the colour table of an outfit and the rows under Character Core, Background and
Can Change and Cannot Change; these, and a row that is undecided, have —. Do not copy the dataset's own marks confirmed and unconfirmed on an entry: they are
about its sources, not the word's fit.

If `visual-lexicon` cannot be used, still finish the character, mark every row that needs a
lookup unconfirmed, give no tags, and say why.

## Show and save

1. Show the complete settings of a new character in the conversation first. Below them, in this order:
   - For a plain character, one short line that says you kept it plain and added nothing for recognition.
   - Unless the character is plain, one short line for the leading line: which, why and in which parts,
     or why there is none. It is also the line of the line check.
   - For each outfit made or redesigned now, except the simple clothes of a plain character, one short line
     for the outfit method: which, why it suits the selected direction and the most visible item.
     If optional random inspiration was used, say so; it does not decide against the character.
   - One short line for each other check that was made. A recognition check: the feature that carries it and
     how it differs from others of the same kind. The outfit check: why the outfit works together, from its
     most visible item and what in the character that comes from; or the deliberate mismatch and its
     reason; and, if an outfit of a modern character has no fashion style, why, such as a uniform. The accent check: where the accent is seen and why the face still leads.
     If one is not met: say so, why, and a change you suggest. Say once that you judged
     this from the text, so it does not promise that a picture will show it.
   - Where a hidden special colour is, in one line.
   - For delegated completion, briefly name the relevant alternatives considered without
     turning the final file into a menu or inventing unused directions for fixed stages.
   - What was left out and why.
   - An invitation to change it and the question "Save to a file?", or "Choose another, adjust, or save to a file?" if
     other directions are listed, with the path, `characters/<name>.md`. If the name is open,
     propose one there.
2. Save only when the user agrees, or at any time when they say "save now": then save before further
   lookups and mark the open items undecided. If the name is missing, ask for it first. Use another
   place if they name one. Give the path of the saved file. If the discussion goes on, look up
   and write each later answer at once, as in "Change a saved character"; once every part is
   settled, look up what is still unconfirmed, do "Final assembly and checks", and show the lines of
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
  you added that the new shape does not contradict, such as name, Background and face. If it is unclear
  whether a decided shape came from that direction, as in a saved file, keep it or ask; never drop it
  silently. Return to the affected stage under "Shared decisions", integrate the
  change and revisit only dependent form, clothing and colour placement. If old
  alternatives are unavailable, propose relevant new ones against the retained
  character. A revised or mixed package waits until settled.
- While the character is not saved, make changes in the conversation, by the rules below, and
  show the complete settings again when the user asks or saves.

## Change a saved character

Read the file. If the user has not said what to change, ask only that. Write the change to the
file at once, unless it is another outfit, a redesign or another direction, and show each changed
item with its old and new value.
For "try it" or "do not edit the file yet" show only the changed rows, and leave the file until the user agrees.

For an unfinished appearance-only file, fill only the requested open story or
outfit items marked undecided. Preserve every settled appearance row word for word,
including AI-added rows and decision marks. Build a compatible core from that
look rather than changing it to fit a new story; raise a conflict as a suggestion.
Use the first relevant open stage without repeating settled appearance choices.

- Change what was asked and what it directly contradicts, such as the colour table of an outfit. The
  words of a pointer change only if its short name no longer fits. The request also wins over
  Cannot Change: update that row too. All else stays word for word, earlier outfits included.
- A changed personality or impression also changes the features that showed the old one, and the
  pointers to them; Build stays, only its pointer goes. A changed Background changes the features it explains,
  and a changed feature changes what Background says of it. Keep what else the user decided,
  and Personality if it holds the word of a changed impression, and ask about it. If the user only removes
  the Background, the look stays.
- A changed core changes the habits, way of wearing and objects that showed the old one, and the pointers
  to them; retain the large shape unless an AI-provisional part conflicts, and keep what else the user decided.
- A file may have no Character Core, Leading Line, Colour Origin, Whole Outline or Design Focus, such as an earlier one. Do not add them
  unasked; only an outfit made now has Whole Outline and, as `fields.md` says, Design Focus. An earlier file may also still use the combined `痣、傷疤與固定配件` section; preserve it when reading or editing without converting its format unless the user asks. If there is
  no Character Core and the user has not said whether the character is plain, judge from Identity, Personality, Background and
  Recognition Features whether it was meant so; if that stays unclear, ask only this before you make an
  outfit. Directions for a file without a core start from Personality and Background.
  An earlier row 想要的東西或缺點 stays under Background; if the user changes what the character wants, change
  that row.
- If the change makes something else impossible, such as short hair and the ribbon of a
  ponytail, do not invent a replacement. Keep what is still true of it with its mark, note only the
  open point as undecided, and ask about it in the same reply.
- For changed rows and another outfit, set who decided each row, look it up, and repeat the
  checks above together with the rows that stay. The outfit and accent checks may revise an
  outfit made or redesigned now; otherwise the six checks change nothing here unless the user asks; if the change itself breaks one, say so.
- **A redesign** is a request to redesign a whole outfit, or to make it simpler or more ornate; a change
  of one garment or one colour is not, and uses no outfit method or full `costume-design` delegation.
  Invoke `costume-design` by skill name with the four handoff guardrails in "Costume delegation"
  for that outfit only.
  Keep the large shape: Whole Outline or, if missing, the outline of the present
  garments. Take a density that the user names: simple, moderate, ornate or words such as "very simple". Otherwise go
  one step up for "more ornate" or "too plain", one down for "simpler" or "too ornate", or keep the
  present one; without Design Focus, judge it from the garments. At the last step it stays: make the
  most visible item clearer in ornate, take details away in simple. `[own suggestion]` Run both
  outfit checks (with the bidirectional integration check here). If Leading Line points to a garment that is replaced, update that place or take it out. Update
  Whole Outline and Design Focus only if they exist; without Design Focus, name style, density and
  most visible item in the reply. For a plain character stay on the simplified path without
  full `costume-design` delegation. Show and write a redesign like another outfit, below.
- Another direction is made as "Show and save" says, for the outfit being discussed or the only
  one, otherwise ask which. That outfit is made now. Show it whole, and write it only after the user
  agrees. Other outfits change only where the new body or hair contradicts them; check their
  Whole Outline and Fit.
- For another outfit, first offer integrated outfit packages under "Shared decisions", using only the
  development and refinement decisions of this outfit, and wait. Skip this wait if the user delegates,
  wants a quick result, has already described the outfit, or says to skip the look. `[own suggestion]`
  Once settled, show it whole, with its name, both tables and the lines for its method and checks.
  Invite changes and ask whether to write it to the file, or to save the whole character if it has none.
  Write only after the user agrees, or at once if they said to skip the look, as in "add it directly to the file".
- If a visible feature changes and there is a reference picture or a saved sheet, say it
  may no longer match and offer a new one.

## A sheet for an illustrator

Only when the user asks for a design sheet or a three-view specification: follow
`references/artist-sheet.md` with a copy of `templates/artist-sheet.md`. Show it in the
conversation, and save it only when the user agrees, as `characters/<name>-artist-sheet.md` unless they
name another place. Otherwise do not mention that it exists.

A sheet, a picture or a description shows one outfit: the one being discussed, or the only one.
Otherwise ask which.

## A picture

Only when the user asks to see the character, such as "show me a picture". Never offer the first one. Check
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
   sections, not from pointers. Begin with the overall shape, Silhouette and the Whole Outline of this outfit, or
   what build, hair and garments give if a row is missing; only the view, such as front and full
   body, may stand before it. Then the details. Name each garment
   with its colour, without percentages.
   Describe only what can be seen, never Character Colour, Colour Origin, Leading Line, Design Focus, Character Core or
   the story under Background. Leave out what is
   undecided, and say so.
   A style that the user names is for this picture only.
3. Look at the picture and say what differs from the settings, apart from what step 2 left out. If
   you cannot see it, say so and ask the user to compare; never describe an unseen picture.
4. Ask whether it is right. Before approval, enter nothing.
   - "yes, use this picture": write its place and outfit under Reference Image in the character's file, instead of an
     earlier one. If the character is not saved yet, ask to save it first. Copy a picture from a
     temporary place beside the file; if you cannot, say that the link may stop working. If
     step 3 found differences, change the settings only if the user wants that.
   - The settings should change: change them first, and the file if there is one, then make one
     new picture from them.
   - Only the picture is wrong: keep the settings, and make one new picture if they want it.

**There is none**, or the tool fails: say so, "no image tool is available here" or the reason it gave. Then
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
