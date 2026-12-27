# Person and large shape before details — spec
intent: 2026-12-27-character-core-and-large-shape@5054029
confirmed-behavior: 2026-12-27 @0a4a13a
pre-build-review: not-required — private repository; instructions, one template and field definitions of one skill change; saved files stay readable, no dataset and no command changes

## Requirements
A *plain character* is a background character, or one that the user wants plain. The *core* is what the character wants, what they insist on and what they do in a conflict. A *large shape* is the overall outline that body, hair or clothes make, as seen when the whole figure is small.

REQ-1 — Core of the person
  WHEN the user gives a character idea that is not for a plain character, the skill shall write 想要什麼, 堅持什麼 and 遇到衝突怎麼做 in the character settings, before it decides the look → Acceptance #1
REQ-2 — Quick way compares three
  WHEN the overall shape is still open in the quick way, the skill shall show one complete character and one sentence for each of two other directions with a different large shape, and WHEN the user picks one of those, the skill shall show the complete character in that direction → Acceptance #2
REQ-3 — Detailed way lets the user choose
  WHEN the overall shape is still open in the detailed way, the skill shall offer three directions with different large shapes and let the user choose one, mix them or leave the choice to the AI → Acceptance #3
REQ-4 — Directions differ in large shape
  The skill shall make every two of the three directions differ in the large shape of body, hair or clothes, not only in colour, small accessories or expression → Acceptance #4
REQ-5 — Shapes are written
  The character settings shall say under 剪影 where body and hair are wide and narrow and what shape the hair has, and shall say under 整套輪廓 of every outfit what shape the clothes make → Acceptance #5
REQ-6 — First feature shows when small
  WHEN the character is not a plain character, the skill shall give as 特徵 1 a feature that can be seen in a small full-body picture → Acceptance #6
REQ-7 — Same white shirt
  WHEN the character is not a plain character, the character settings shall hold features of hair and face that tell the character apart from others in the same white shirt → Acceptance #7
REQ-8 — Face alone
  WHEN the character is not a plain character, the character settings shall hold at least one feature of the face, other than an expression, that tells the character apart when only the face is seen → Acceptance #8
REQ-9 — User's decisions stay
  The skill shall keep every look that the user decided while it compares directions and checks the character, and IF a check can only be met by changing such a look, THEN the skill shall say which check is not met and why, and suggest a change → Acceptance #9
REQ-10 — Plain characters stay plain
  WHEN the user asks for a plain character, the skill shall offer no three directions and add no feature for the sake of recognition → Acceptance #10
REQ-11 — Only the chosen direction is saved
  WHEN the character is saved, the skill shall write only the chosen direction to the file → Acceptance #11
REQ-12 — Shape first in a picture description
  WHEN the skill writes a description for a picture, it shall describe the overall shape before the details and leave out the core → Acceptance #12
REQ-13 — Earlier files
  WHEN the user changes a character file that has no 人物核心 or 整套輪廓, the skill shall read and change it as asked and leave the rest word for word, without adding those fields unasked → Acceptance #13
REQ-14 — Sources
  The skill shall give a book page or a URL for every added method, and mark a method without a source as its own suggestion → Acceptance #14

## Design decision
- The order becomes core, then three large shapes, then details. The present order fills in the first plausible look; the trial 「女高中生 其他你決定」 left only two small hair clips to tell the character apart (user-decided).
- 人物核心 is a section of its own after 基本資料, with three rows. It takes over the want from the 背景 row 想要的東西或缺點, which becomes 缺點（可省略）, so nothing is written twice (user-decided). A plain character has no such section. A user who wants no background still gets the core, since it holds no past event (agent-decided).
- The core guides stance, expression, way of wearing and objects. It never enters a picture description (user-decided).
- 剪影 keeps its place and gets a stricter definition; the shape that clothes make gets the row 整套輪廓 in each outfit, because only body and hair survive a change of clothes (user-decided).
- Look before lookup stays: directions are made without opening the dataset.
- A direction differs by a changed outline, not by a fixed list of shapes. The six drawn forms show that outlines can be told apart, but they are exaggerated and drawn by one hand, so they are not offered as ready answers (agent-decided).
- The three checks replace the present single check "distinct without the clothes". p.138 of 双木樹 compares characters in the same white shirt, not without clothes; the wording in the concept method is corrected. The shrunken-figure check rests on p.54–55 and the Young Jump interview with 田中一行; the face check is the plugin's own suggestion, with the Jump Rookie interview as support for clear eye and brow shapes (agent-decided).
- After the checks the AI tells the user in one short line per check which feature carries it. These lines stay in the conversation (agent-decided).
- If a check still fails after two revisions of what the AI added, the AI stops, shows the settings and says which check is not met; endless revision was rejected (agent-decided).
- Everyday characters are covered without exaggeration: a clear difference in outline, hair and face is enough. No amount of ornaments is required (agent-decided).
- Another direction chosen after the character was saved is shown first and written only after the user agrees, like another outfit, since it replaces most of what the AI added (agent-decided).
- A new outfit gets 整套輪廓 also in an earlier file, because the row belongs to the asked-for outfit; earlier outfits stay as they are (agent-decided).
- Asking the AI for probabilities, a read-aloud check by another agent and generated comparison pictures are out of scope (intent).
- The three research texts that the intent cites are committed with the change; the other trial files stay out (agent-decided).
- PRINCIPLES non-negotiables 1 and 2 pin REQ-14 and the wording of what the checks can show: the AI judges text, not a picture.

## Alternatives considered
- Checks only, without the core: three rows fewer, but later outfits and scenes would not find why the character looks so.
- One new section for shape, holding body, hair and clothes: the outfit's part would be wrong after a change of clothes.
- Saving the two other directions: a later reader could mix them with the chosen one.
- Always asking the user to choose, in the quick way too: adds a question to the way meant to need none.
- A list of basic forms to pick from: repeats the same six answers, as earlier ready examples did.
- Loading the checks from the artist's sheet: that file is read only when a sheet is asked for, which is why they did not run.

## Current state evidence
- Forward: `plugin/skills/character-design/SKILL.md` "Make the settings" step 1 decides one look directly; "The quick way" step 2 decides everything still open.
- Reverse: `tests/test_character_design.py` checks fields, definitions and sources; `concept-design` and `image-prompt` do not exist yet, so no other skill reads the file.
- Error: `SKILL.md` "Make the settings" step 4 only asks whether the character is distinct without the clothes; the silhouette and reduced-size checks stand in `references/artist-sheet.md`, which is loaded only for a sheet.
- Data: `templates/character-file.md` rows 想要的東西或缺點 and 剪影; the outfit tables have no row for the whole outline.
- Boundary: the dataset, `visual-lexicon`, the artist's sheet and its template stay as they are.

## UI flows
```mermaid
flowchart TD
  A[Gives a character idea] --> B{Plain character?}
  B -- yes --> K[Settings as today, no directions, no recognition checks]
  B -- no --> C[AI settles the core]
  C --> D{Overall shape decided by the user?}
  D -- yes --> J[AI fills in the details]
  D -- no, quick --> G[AI picks one of three]
  D -- no, detailed --> I[User chooses, mixes, or leaves it to the AI]
  G --> J
  I --> J
  J --> L{Three checks met?}
  L -- yes --> M[Complete settings shown]
  L -- no, AI's part can change --> N[AI changes its part, at most twice] --> L
  L -- no, otherwise --> O[Says which check is not met, and suggests a change] --> M
  M --> P[User changes, saves, or picks another direction]
  P -- another direction --> J
```

| Case | What the user does | What they see |
|---|---|---|
| Quick, shape open | says 「幫我設計一個女高中生，其他你決定」 | the complete character with 人物核心, then one line per check naming the feature that carries it, then the two other directions in one sentence each, then 「要改選、修改，還是存成檔案？」 |
| Quick, another direction | says 「換成第二個」 | the complete character in that direction; the core and everything the user decided are unchanged |
| Detailed, shape open | says 「我想慢慢討論」 | one question at a time about the core, then three directions in words: where each is wide and narrow, its hair, and how it feels; they choose, mix or say 「你決定」 |
| Shape decided | gives the build, hair and clothes that make the shape | no three directions; their shape is kept |
| Shape partly decided | gives, for example, only long straight hair | three directions that all keep the long straight hair |
| Plain character | says 「畫面裡的路人」 or 「要很普通」 | the settings without 人物核心, directions or checks |
| Check not met, user's part | has decided everything that could change | the settings unchanged, with which check is not met, why, and a suggested change |
| Save | agrees to save | a file with the chosen direction only; the path is given |
| Another direction after saving | asks to switch | the new version first; it is written only after they agree. If the other directions are no longer in the conversation, new ones are offered |
| Earlier file | asks for one change | only that change; no new fields |
| Another outfit | asks for a winter outfit | the outfit with its 整套輪廓; the body and hair outline stays |
| Picture or description | asks to see or copy it | a description that begins with the overall shape; no core |
