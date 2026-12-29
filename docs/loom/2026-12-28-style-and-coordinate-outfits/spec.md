# Leading line and outfit methods — spec
intent: 2026-12-28-style-and-coordinate-outfits@2e9f497
confirmed-behavior: 2026-12-29 @c1e9e7e
pre-build-review: not-required — instructions, one template row and field definitions of one skill change; saved files stay readable, no dataset, command or public contract changes

## Requirements
A *plain character* is a background character, or one that the user wants plain. The *leading line* is one kind of line or shape (curved, straight, pointed or mixed) that several parts of one character share. An *outfit method* is one of ten ways to work out a whole outfit: the person's wardrobe, lead item, silhouette, activity and occasion, ready outfit, contrast with other characters, options per part, fixed colour, reference outfit, signature carried object. A *carried object* is a weapon, tool or other thing that the character holds or wears on the body.

REQ-1 — Leading line is stated
  WHEN a new character that is not plain is designed, the skill shall write under 主要線條 the chosen line, its reason and the parts where it shows, or, IF it chooses none, leave the row out and say why below the settings → Acceptance #1
REQ-2 — Existing line first, low-key when realistic
  WHERE the user, the work or the faction already has a line style, the skill shall follow it, and WHILE the character is a realistic modern person, the skill shall show the line only in ordinary choices such as hair, neckline, cut, shoes or accessories and add no odd outline for it → Acceptance #2
REQ-3 — Style is stated
  WHEN the skill makes an outfit for a modern character that is not plain, the settings shall name the fashion style, or the mix of two, under 設計重點 and say why it suits this character → Acceptance #3
REQ-4 — The user's fixed part is kept
  WHEN the user names a style, garment, colour, reference outfit, weapon or tool, the skill shall keep it in the outfit and use the method that belongs to it, or, IF several are named, start from the one that affects the most garments and treat the rest as conditions → Acceptance #4
REQ-5 — No forced modern style
  The skill shall name no modern fashion style for a plain character, a uniform, or historical or fantasy clothes, unless the user asks for one → Acceptance #5
REQ-6 — A drawn method in the quick way
  WHEN no part of the outfit is fixed in the quick way, the skill shall leave out the methods that do not suit the character, draw one of the rest with a random program, or choose one itself IF no such program can run, and name the method and how it was chosen below the settings → Acceptance #6
REQ-7 — Directions in the detailed way
  WHEN the outfit is still open in the detailed way, the skill shall offer two or three outfit directions that each use a different method and accept 「你決定」, and the quick way shall ask no question that it does not ask today → Acceptance #7
REQ-8 — Each method has its own steps
  The skill shall hold separate steps and branches for each of the ten methods, follow those of the chosen method, and then follow the shared steps → Acceptance #8
REQ-9 — One most visible garment
  WHEN the skill makes an outfit for a character that is not plain, 設計重點 shall name the most visible item of the outfit and how the other garments support it → Acceptance #9
REQ-10 — Fits the person
  WHEN the skill makes an outfit for a character that is not plain, the settings shall hold only garments that fit this person's life, occasion and means, and at least one trace of use or personal way of wearing → Acceptance #10
REQ-11 — Carried objects can be used
  WHEN the outfit includes a carried object, the settings shall say how it is held and where it stays when not in use, and no garment shall block either → Acceptance #11
REQ-12 — Large shape is kept
  The skill shall make every outfit fit the large shape already decided → Acceptance #12
REQ-13 — Why it works together
  WHEN the skill has made an outfit for a character that is not plain, it shall say below the settings in one line why the outfit works together, or, IF one part is deliberately out of place, which part and the reason in the character → Acceptance #13
REQ-14 — User's decisions stay
  IF the skill has a reason, such as an unmet check of line, style or coordination, to change something that the user decided, THEN the skill shall leave it, say what the reason is and suggest a change → Acceptance #14
REQ-15 — One flow for everyone
  The skill shall use the same steps for male, female and neutral characters and rule out no line, style, silhouette or colour because of gender alone → Acceptance #15
REQ-16 — Another outfit, and earlier files
  WHEN the user asks for another outfit or for a redesign of a whole outfit, the skill shall use the same steps and keep the features that identify the character, and WHEN neither is asked for, it shall leave earlier files as they are → Acceptance #16
REQ-17 — Sources
  The skill shall give a book page or a URL for the leading line and for every method, say whether each is research, professional practice or convention, and mark what has no source as its own suggestion → Acceptance #17
REQ-18 — Compared before and after
  The acceptance report shall compare settings made before and after the change for the same briefs, covering a male, a female and a neutral character, one with a weapon, and one character designed several times → Acceptance #18

## Design decision
- One new file, `references/outfit-styling.md`, holds the ten methods, the choice between them and the shared steps, with sources; `costume.md` keeps cut, detail, wear, density and the outfit check. The AI reads the choice, the chosen method and the shared steps, not all ten (agent-decided: smallest reading cost that still gives each method its own flow).
- The leading line is settled with the large shape in step 2 and stands as an optional row under 辨識特徵, beside 圖案主題, because it spans body, clothes and objects (agent-decided). It grows out of the present "Shape language" section of `body.md`; no second table is added.
- In the detailed way each of the three large-shape directions names its line, so the line costs no extra question. The outfit directions replace the present question about density and standout part (agent-decided).
- Style goes into 設計重點, looked up live in `visual-lexicon`. No list of styles is copied into the skill, since the dataset already holds them and can change.
- The method and how it was chosen stay in the conversation, like the lines of the checks: a later reader needs the outcome, not the route (agent-decided).
- Drawing uses any random command that the host has. Order among fixed parts, drawing itself and the shared order after a method have no source and are marked `[own suggestion]`.
- A signature or user-fixed large object is known before the large shape is settled; every other object is a condition for the outfit. Step 6 keeps the wording of objects and the places of colours.
- A second draw settles the most visible item among three candidates, because in trial round 1 the same jacket came back under three methods (agent-decided).
- `motif-expansion` proposes styles and lead items inside the style that the user fixed, and never replaces a fixed one.
- Sourced numbers such as 7:3 or three colours are not used as pass or fail. The remark "3-colour balance" in `SKILL.md` is corrected.
- A reference outfit counts only when the user supplies it, and is then treated like anything else that the user decided. There is no separate rule about the outfits of other characters or designer pieces (user-decided 2026-12-29: the user deleted the rule against copying them).
- What the user decided, only the user changes; the AI says what it thinks. `SKILL.md` states the general rule; another place repeats it only where its own steps could be read against it (user-decided 2026-12-29). No rule is added for two decisions of the user that conflict, or for which garments a redesign may replace: each was tried once and the general rule handled it.
- Meanings of shapes are worded as tendencies: sources disagree and experimental support is limited.
- PRINCIPLES non-negotiables 1 and 2 pin REQ-17: every web claim is opened at its original page before it enters the skill.
- The outfit check gains coordination, line, shoes and carrying. It keeps the limit of two rounds.

## Alternatives considered
- Three or four starts with one shared procedure: smaller, but the user asked for a flow per method.
- One file per method: ten small files for text of which much refers to the same shared steps.
- A row for style and one for method: more fields without a reader that needs them.
- A line that every part must carry: sources warn against overuse, and realistic characters would look odd.
- Always letting the AI choose the method: it tends to repeat the first plausible one, which the user wants to avoid.
- Separate flows for men and women: no source gives a different order.

## Current state evidence
- Forward: `plugin/skills/character-design/SKILL.md` "Make the settings" step 5 sends the AI to "From base garment to design" in `references/costume.md`.
- Reverse: `tests/test_character_design.py` checks the template, field definitions, sources and file references; `concept-design` and `motif-expansion` name the skill but do not read its outfit rows.
- Error: `references/costume.md` outfit check has four lines and none about garments working together; `references/body.md` "Shape language" stops at the part rows and is never recorded.
- Data: `templates/character-file.md` 辨識特徵 has 特徵 1, 特徵 2 and 圖案主題; outfit rows 整套輪廓 and 設計重點 exist.
- Boundary: the dataset, `visual-lexicon`, `motif-expansion`, the artist's sheet, picture making and saved character files stay as they are.

## UI flows
| Case | What the user does | What they see |
|---|---|---|
| Quick, nothing fixed | says 「幫我設計一個女高中生，其他你決定」 | the complete settings with 主要線條 and, under 設計重點, the style and its reason, or no style if she wears a uniform (REQ-5), and the most visible item; below them one line each for the line, the method and how it was chosen, and why the outfit works together; then the check lines and the question about saving, as today |
| No leading line | same, and none suits the character | no row 主要線條; one line below says why |
| No random program | same, where no command can run | the same settings; the method line says that the AI chose it and did not draw |
| Detailed, line | says 「我想慢慢討論」 | the three large-shape directions as today, each now also naming its line; no separate question about the line |
| Detailed, outfit | reaches the outfit | two or three directions in words, each with its method, style, most visible item and what it says of the person; they choose, mix or say 「你決定」 |
| Something fixed | names a style, garment, colour, weapon or tool, or gives a reference outfit | an outfit built around it, the fixed part unchanged; the method line says that it started from there |
| Several fixed | names, for example, a sword and red | which one the outfit started from; both are in the outfit |
| Carried object | the character has a weapon or tool | how it is held and where it stays when not in use, under 配件 or 平常的穿法 |
| Uniform, historical or fantasy | asks for such a character | the outfit with its method and reason, without a modern style name |
| Plain character | says 「畫面裡的路人」 | the settings as today, without line, style, method or their lines |
| Deliberate mismatch | the character has a reason for it | the line about working together names the mismatched part and the reason |
| Check not met, AI's part | — | the AI changes its own part, at most twice, before it shows the settings |
| Check not met, user's part | has decided what would have to change | the settings unchanged, with which check is not met, why, and a suggested change |
| Lookup not available | the vocabulary cannot be used | the outfit is still finished; the style is marked 未確認 and the reason is given, as today |
| Another outfit | asks for a winter outfit | the new outfit with its style, method line and reason; owned clothes may return; identifying features stay; it is written after they agree |
| Redesign | asks to redesign the whole outfit | the same, for that outfit |
| One change in an earlier file | asks to change one garment or colour | only that change; no new row and no restyling |
| Save | agrees to save | the file holds line, style and most visible item; the method and the other lines stay in the conversation |

The design shows as one reply, with no separate progress display, as today.
