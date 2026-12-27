# Deeper outfits and colour placement — spec
intent: 2026-12-27-deeper-outfits-and-colour-placement@8f01c2b
confirmed-behavior: 2026-12-27 @20a7f0c
pre-build-review: not-required — private repository; instructions, one template and field definitions of one skill change; saved files stay readable, no dataset and no command changes

## Requirements
A *plain character* is a background character, or one that the user wants plain. *Density* is how much decoration an outfit has: 簡潔, 適中 or 繁複. A *special colour* is a colour that means something to this character for a concrete reason. The *standout part* is the one part of an outfit that is meant to be noticed first.

REQ-1 — Medium by default
  WHEN the user gives no density for an outfit of a character that is not plain, the skill shall use 適中 and design an outfit with at least one clear standout part and with layering or a change of cut → Acceptance #1
REQ-2 — User's density
  WHEN the user says how simple or ornate an outfit should be, the skill shall design the outfit to that density → Acceptance #2
REQ-3 — Focus is written
  WHEN the skill designs a new outfit for a character that is not plain, it shall write the density and the standout part under 設計重點 of that outfit, and keep other parts of the outfit simpler than the standout part → Acceptance #3
REQ-4 — Reasons in the character
  The skill shall give every special cut and detail that it adds a link to the work, a habit, the personality or the theme in the character settings → Acceptance #4
REQ-5 — Large shape stays
  WHEN the skill develops an outfit, it shall keep the outfit within the large shape already decided → Acceptance #5
REQ-6 — Origin of a colour
  WHEN the character has a special colour, the skill shall write the colour and its reason under 顏色的由來, and IF there is no concrete reason, THEN the skill shall leave the field out and state no liking → Acceptance #6
REQ-7 — Colour to be seen
  WHEN the character wants the special colour to be seen, the skill shall put it on a conspicuous part and write it as 重點色 → Acceptance #7
REQ-8 — Colour to be hidden
  WHEN the character wants to hide the special colour, the skill shall put it on an inconspicuous part and not write it as 重點色 → Acceptance #8
REQ-9 — Accent is visible and below the face
  WHEN an outfit of a character that is not plain has a 重點色, the character settings shall give it a place that can be seen in a small front full-body picture and that does not draw the eye more than the face → Acceptance #9
REQ-10 — User's decisions stay
  The skill shall keep every garment and colour place that the user decided, and IF a check can only be met by changing one, THEN the skill shall say which check is not met and why, and suggest a change → Acceptance #10
REQ-11 — Plain characters stay plain
  WHEN the user asks for a plain character, the skill shall keep the clothes simple and add no standout part → Acceptance #11
REQ-12 — Questions
  The skill shall ask nothing more than before in the quick way, and WHILE in the detailed way it shall ask for the density and for a special colour, one question at a time, and accept 「你決定」 → Acceptance #12
REQ-13 — Another direction
  WHEN the user picks another direction, the skill shall keep the special colour and its reason and decide its place anew on the new outfit → Acceptance #13
REQ-14 — Earlier files
  WHEN the user changes a character file that has no 設計重點 or 顏色的由來, the skill shall read and change it as asked and leave the rest word for word, without adding those fields unasked → Acceptance #14
REQ-15 — Sources
  The skill shall give a book page or a URL for every added method, and mark a method without a source as its own suggestion → Acceptance #15

## Design decision
- The one step "then the details" becomes special colour, body/face/hair, clothes, objects with colour places, stance with habits. Clothes come before stance because a bag, long sleeves or a stiff skirt change how someone stands (agent-decided; くるみつ says pose and clothes have no fixed priority, so the order is marked as own suggestion).
- Clothes are developed in stages: density, standout part, base garment, layer or large item, cut, details with blank space elsewhere, way of wearing. めめんち p.31–34 and 双木樹 p.52–56 describe this staged order. The present text stops at the base garment.
- Medium is the default density (user-decided).
- No minimum number of garments or details; a number would invite decoration without a reason (user-decided).
- Two new fields: 設計重點 in each outfit, 顏色的由來 for the person. Without them a later change or outfit cannot tell which part to keep or why a colour is there (user-decided).
- The colour place follows from what the character wants to show or hide. No source says this directly, so it is marked as own suggestion; the visibility of small conspicuous parts rests on 松岡 p.52 and 配色アイデア帳 p.57 (agent-decided).
- The outfit and accent checks join the three recognition checks under the same limit of two revisions, with one short line each in the conversation (agent-decided).
- A plain character is exempt from the new checks, as from the present ones.
- An accent that the user placed out of sight stays and gets a remark.
- The existing optional section "Places to check" is folded into the staged method instead of standing beside it, so that one list remains (agent-decided).
- PRINCIPLES non-negotiables 1 and 2 pin REQ-6, REQ-15 and the statement that the AI judges text, not a picture.

## Alternatives considered
- Only a rule "make outfits more detailed": gives no order and invites decoration on every part.
- A minimum count of layers and details: easy to check, but forces parts without a reason onto everyday characters.
- No new fields: smaller, but the reason for a standout part or colour would be lost once the conversation ends.
- Always putting the accent near the face: competes with the face, and ignores a character who hides the colour.
- Asking for density in the quick way too: adds a question to the way meant to need none.

## Current state evidence
- Forward: `plugin/skills/character-design/SKILL.md` "Make the settings" step 3 decides face, hair, clothes, objects, colours and habits at once.
- Reverse: `tests/test_character_design.py` checks fields, definitions and sources; no other skill reads the character file yet.
- Error: `references/costume.md` "Places to check" is optional and only for an ornate design; `references/colour.md` "Place of the accent" allows any place, without a check that it can be seen.
- Data: `templates/character-file.md` has no field for the standout part of an outfit or the reason for a colour.
- Boundary: the dataset, `visual-lexicon`, the artist's sheet and saved character files stay as they are.

## UI flows
```mermaid
flowchart TD
  A[Core and large shape settled] --> P{Plain character?}
  P -- yes --> Q[Simple clothes, no standout part, no new checks]
  P -- no --> B{Special colour with a concrete reason?}
  B -- yes --> C[Reason written]
  B -- no --> D[Colours from personality and theme]
  C --> E[Body, face, hair]
  D --> E
  E --> F{Density given by the user?}
  F -- yes --> I[Clothes developed to that density]
  F -- no --> H[Medium] --> I
  I --> J{What does the character want with the colour?}
  J -- seen --> K[Conspicuous part, as 重點色]
  J -- hidden --> L[Inconspicuous part, not 重點色]
  J -- does not care, or none --> M[By what should be noticed first; accent only if needed]
  K --> N[Objects, stance, habits, then words looked up]
  L --> N
  M --> N
  N --> R{Standout part clear, accent visible and below the face?}
  R -- yes --> S[Complete settings shown]
  R -- no, AI's part can change --> T[AI changes its part, at most twice] --> R
  R -- no, otherwise --> U[Says which check is not met, and suggests a change] --> S
```

| Case | What the user does | What they see |
|---|---|---|
| Quick, nothing said about clothes | says 「幫我設計一個夜市攤主，其他你決定」 | no added question; the outfit has 設計重點, for example 「適中；圍裙」, with layers or a changed cut and reasons from the character; one short line for the outfit check and one for the accent check |
| Density given | says 「衣服簡單一點」 or 「華麗一點」 | an outfit to that density, which 設計重點 names |
| Detailed | says 「我想慢慢討論」 | among the questions, one on a special colour and one on how simple or ornate the clothes should be; both accept 「你決定」 |
| Colour shown | the character is proud of a colour, or the user says so | 顏色的由來 with the reason; the colour as 重點色 on a part that is easy to notice |
| Colour hidden | the character hides a colour, or the user says so | 顏色的由來 with the reason; the colour as a small detail out of sight; 重點色 is another colour or absent |
| No special colour | gives no reason for a colour | no 顏色的由來 and no invented liking |
| User's own place | has put the accent on a wrist | the place unchanged, a remark that it is hard to see in a small picture, and a suggested change |
| Plain character | says 「畫面裡的路人」 | simple clothes; no 設計重點, 顏色的由來 unless the user gave a colour with a reason, and no new checks |
| Another direction | says 「換成第二個」 | the same special colour and reason; a new outfit with its own colour place |
| Another outfit | asks for a winter outfit | the outfit developed in the same way with its own 設計重點; the colour place decided for it; shown first, written after they agree |
| Earlier file | asks for one change | only that change; no new fields |
