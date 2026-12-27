# Reusable character settings through conversation — spec
intent: 2026-12-27-character-design-skill@4a07a73
confirmed-behavior: 2026-12-27 @5789b49
pre-build-review: not-required — private repository, one added skill made of instructions and templates, no dataset change and no change to an existing command

## Requirements
REQ-1 — Complete file from one sentence
  WHEN the user gives a one-sentence character idea, the skill shall show the complete character settings, with at least build, face, hair, clothes and colours, after asking only what REQ-15 requires, and WHEN the user then agrees to save, or asks to save at any time, the skill shall save them as a character file → Acceptance #1
REQ-2 — Who decided each item
  The skill shall mark every item of the character file as 你決定的, AI 補的 or 還沒決定 → Acceptance #2
REQ-3 — One question at a time
  WHILE the user has chosen the detailed discussion, the skill shall ask one question per message, and WHEN the user answers that they do not know, the skill shall offer several different directions to choose from → Acceptance #3
REQ-4 — Impressions can be seen
  WHEN the character file names an impression, such as cold or reliable, the skill shall write the visible features that show it beside it → Acceptance #4
REQ-5 — Habits
  The character file shall hold the character's usual stance, gaze, expression and hand habit, each as a visible feature → Acceptance #5
REQ-6 — Colours and marks of the body
  The character file shall hold hair, eye and skin colour, and the place, side and count of moles, scars and fixed accessories or a statement that there are none, with left and right from the character's own view → Acceptance #6
REQ-7 — One-picture content stays out
  WHEN the user gives a mood, camera or light that belongs to one picture, the skill shall leave it out of the character file and tell the user that it is for planning that picture → Acceptance #7
REQ-8 — Mixed expressions
  WHEN the user wants an expression that mixes emotions, the skill shall accept it and write which emotions it mixes and which part of the face shows each → Acceptance #8
REQ-9 — Details and tags looked up
  WHEN the skill has first decided the character's look on its own, the skill shall look up its details through `visual-lexicon`, use the more exact words and the stored descriptions of their look to make the text more specific, mark each added detail AI 補的, and keep in words a detail that has no entry; the skill shall look up every tag of the character file through `visual-lexicon` and mark it 已確認, 只是相近 or 找不到, and IF `visual-lexicon` cannot be used, THEN the skill shall mark every tag 未確認 → Acceptance #9
REQ-10 — Edits change only what was asked
  WHEN the user asks for a change to an existing character file, the skill shall change only the requested items and what they directly contradict, and shall name each changed item with its old and new value → Acceptance #10
REQ-11 — Another outfit
  WHEN the user asks for another outfit of a saved character, the skill shall first show the outfit, and WHEN the user agrees, the skill shall add it to the character file under its own name and keep the earlier outfits and the character's own settings → Acceptance #11
REQ-12 — Methods with sources
  The skill shall give a book and page or a URL for each method it contains, and shall mark a method without one as its own suggestion → Acceptance #12
REQ-13 — Sheet specifications on request
  WHERE the user asks for a design sheet or three-view specification, the skill shall give one based on the character file, and otherwise the skill shall not bring one up → Acceptance #13
REQ-14 — Lookup unchanged
  The `visual-lexicon` commands and instructions shall work as before this change → Acceptance #14
REQ-15 — Age, gender and era are asked
  IF the character's age, gender or era cannot be inferred from what the user said, THEN the skill shall ask for the missing ones before it writes the file, in the quick way too → Acceptance #15
REQ-16 — Distinct character
  WHEN the skill presents complete character settings, the skill shall make sure that they name at least one visible feature that separates this character from others of the same kind, and add one, marked AI 補的, if there is none → Acceptance #16
REQ-17 — State of a feature
  WHEN the character file holds a mole, a scar or a similar feature, the skill shall write its present state, such as an old scar healed for years and slightly paler than the skin → Acceptance #17
REQ-18 — Upper and lower clothes apart
  The character file shall hold the clothes of the upper and of the lower body as separate items, and a one-piece garment as such → Acceptance #18
REQ-19 — No drawing style
  WHEN the user mentions a drawing style, the skill shall leave it out of the character file and tell the user that it is chosen when the prompt is written → Acceptance #19
REQ-20 — A picture on request
  WHEN the user asks to see the character and the platform has an image tool, the skill shall make one front, full-body picture from the character file, with the character's usual expression and a plain background, and enter it as the reference picture only after the user approves it; without such a request the skill shall make no picture → Acceptance #20
REQ-21 — No image tool
  IF the user asks to see the character and the platform has no image tool, THEN the skill shall say so and give a description of the character that can be copied to another platform → Acceptance #21
REQ-22 — Short background
  The character file shall be able to hold a background of at most four fields, one or two sentences each: present life, one past event with the character's reaction, what these leave on the look, and optionally a want or a flaw; in the quick way the skill shall fill it in and mark it AI 補的, WHEN the user starts from the look the skill shall derive it from the look, WHEN the user does not want one the skill shall leave the whole section out, and the skill shall keep the background story out of every description meant for making a picture → Acceptance #22
REQ-23 — Colours of each outfit
  The character file shall hold, for each outfit, a colour pattern and the approximate share of each colour with the garments that carry it, counting near colours as one group; the skill shall let the user's own shares win, and, WHERE a colour or a combination of colours is an identifying feature of the character, shall keep it visible in every outfit → Acceptance #23
REQ-24 — A feature is written in full once
  The character file shall hold the full content of a feature in one section only, and wherever else the feature is named, the skill shall write a short name that is clear by itself and the section to look in → Acceptance #24
REQ-25 — Colour for name, interface and goods
  WHEN the user mentions a game, a group or goods, or asks for it, the skill shall discuss an optional character colour (角色標示色, キャラクターカラー) of one colour or a combination; the skill shall never fill it in without the user's agreement, shall keep it out of every description meant for making a picture, and shall not treat a difference from the colours on the body as a contradiction → Acceptance #25
REQ-26 — Every field is defined
  The skill shall hold, for every field of the character file, a definition of what the information is for, what it holds, what does not belong in it and how it is written, and shall have the AI read the definitions before it fills in the file → Acceptance #26

## Design decision
- One Markdown file per character, `characters/<name>.md` in the folder the user works in, unless the user names another place. It is not saved inside the plugin, because an update replaces that folder (agent-decided).
- A new character is shown in the conversation first and saved only when the user agrees or asks (user-decided), so that trying an idea leaves no file. A change to a saved character is written at once, unless the user only wants to try it (user-decided). A new outfit is mostly the AI's own invention, so it is shown first and written after the user agrees, as a new character is (user-decided 2026-12-27, after the trial conversations). Requirements that speak of the character file apply to the shown settings too.
- The file is written in the language of the conversation; tags stay as stored. Section order and fields are fixed by the template so that `concept-design` and `image-prompt` can find them (agent-decided).
- Everything of one character is in that one file, fixed features and outfits included. The v7 draft's separate constraint sheet and its `ID-vXX` / `LOOK-vXX` numbers are merged into it: two files can disagree, and outfits have names (agent-decided). This leaves two templates, not three: the character file and the artist's sheet.
- v7's `Provisional / Locked` is replaced by the three marks of REQ-2 (user-decided).
- Scars belong to the character, not to an outfit as in v7, because REQ-6 records them as fixed (agent-decided).
- Quick is the default when the user does not choose (user-decided in the intent). It leaves nothing 還沒決定 unless the user wants that.
- The seven method files come from v7 with the fixes A1–A11, B0–B4 and D of the v8 list. Scene light (v7 05 §4) is left out for `concept-design`. C1–C6 are added only as optional prompts. v8 facts carry their recorded page or URL; claims listed there as unsupported are marked as own suggestions (user-decided list).
- Method text is written in own words; no book text or picture is copied (user-decided).
- The skill calls `visual-lexicon` by name and never reads its data on its own (user-decided). It decides the look first, then looks up each detail and enriches the text from the entries, then writes the file; the same order holds for the directions it offers (user-decided). Listing entries first was rejected because it narrows the ideas. A looked-up word is a proposal and never replaces what the user decided; many entries hold only names and a tag, and then the AI adds the detail itself.
- The text file is the master. After a look at a picture, the file is changed first and the picture is made again from it (user-decided).
- The skill checks which image tool is present now, names no platform and adds no integration code (user-decided). A style for the picture may be named by the user and applies to that picture only (agent-decided).
- The image request sends the character's description off the machine. PRINCIPLES pins offline use for lookups only; the user's request to see a picture starts it, and the skill says so before the first one (user-decided).
- A short background section, all of it optional (user-decided 2026-12-27). Present life means concrete habits, money, home and people, not the job and age again; the past is one event, because no case read gave a designer a full life history except private notes. What it leaves on the look links the story to rows elsewhere in the file. A want or flaw is optional, since no source tied it to clothes. The section stands after 基本資料, and its rows need no lookup (agent-decided). Sources differ on the order, so neither background nor look must come first.
- Material of a garment is one column, 材質, which names the cloth, its thickness, softness and sheen; fit is its own column, 版型. Four narrow columns were mostly empty or repeated (user-decided 2026-12-27).
- The word and tag stay in the row of the description; a separate tag table was rejected, since it splits what belongs together (user-decided 2026-12-27).
- There is no field 代表色. The full colours already stand under hair, eyes and clothes, so that field held only one decision, which colour must survive a change of clothes, and 辨識特徵 already carries that rule. The one source found for a signature colour treats it as part of the palette. A character known by hair shape, an accessory or build needs no such colour (user-decided 2026-12-27).
- 角色標示色 is a separate, optional row under 配色, named character color and キャラクターカラー. "Assigned color" was dropped because no use of it was found, "image color" because it means both kinds of colour and can be read as the colour of a picture. The row says that it is for name, interface and goods and need not be on the body. 成員色, 應援色 and メンバーカラー mean this row; for 代表色, 形象色 or イメージカラー with no clear meaning the skill asks (user-decided 2026-12-27).
- An identifying colour that an outfit hides on purpose is named there with the reason (user-decided 2026-12-27).
- The definitions of the fields stand in one file of their own, `references/fields.md`, and the template keeps only the form; a definition in two places would drift apart (user-decided that definitions exist, agent-decided where). Each also says what the field is for: what it changes in a picture or in later work, and what goes wrong without it, so that the AI can judge what is worth writing (user-decided 2026-12-27). They define the format, so they need no outside source; methods and their sources stay in the seven method files.
- 配色 holds 常用色, the colours usually worn, without shares. Each outfit has its own small colour table with pattern and shares (user-decided 2026-12-27). Its rows only repeat colours of garments and hair, so they have no lookup (agent-decided).
- Five colour patterns are in the colour method as starting points, each with its evidence; the AI picks one by the impression and gives the reason, and may adjust it (user-decided 2026-12-27). Shares are a craft rule of thumb: neither 70:25:5 nor 60:30:10 could be traced to a study or an author.
- Near colours that read as one when the figure is small are one group with one share, and may be divided inside it. No source for this was found, so it is marked as own suggestion (user-decided 2026-12-27).
- A short name in a second place carries no tag; the tag stands where the content is. A description for a picture is written from the full sections (user-decided 2026-12-27).
- The description of a picture names each garment with its colour and does not rely on percentages, because tests of image models show weak control of numbers and colours; area shares themselves were not tested there (agent-decided).
- Examples in the method files must not be ready answers: trial characters repeated a sample face and a sample scar word for word. Where an example is needed, it shows the form for one clearly odd person (agent-decided).
- The character is never sexualised if a minor; the skill states this as a rule of its own output.
- PRINCIPLES non-negotiables 1 and 2 pin REQ-9 and REQ-12.

## Alternatives considered
- YAML or JSON character file — easier for a program, harder for the user to read and edit; the readers are AI skills.
- Leaving out the artist's sheet — two files fewer; kept because v7 already has it and the user did not drop it.
- Separate files for identity, outfits and constraints — one change would have to be made in several places.
- A picture as the master — not every platform can make one, and it cannot be edited item by item.
- A program that validates the character file — nothing reads it by program yet; the AI checks it against the template.

## Current state evidence
- Forward: N/A — no character skill exists; `plugin/skills/` holds only `visual-lexicon`
- Reverse: `plugin/skills/visual-lexicon/SKILL.md` "Find a word" and "Several ideas, themes and variants" — the lookup steps that the new skill uses; `concept-design` and `image-prompt` do not exist yet
- Error: `plugin/skills/visual-lexicon/SKILL.md` "Commands" and "When you cannot run the command" — how a lookup fails and the fallback without programs
- Data: v7 draft `/Users/kouko/Downloads/skills 3/character-design/templates/character-bible.md` — no fields for hair, eye and skin colour, marks or habits, and one field for the whole outfit
- Boundary: `plugin/skills/visual-lexicon/` is not changed; `plugin/.claude-plugin/plugin.json`, `README.md` and `tests/test_plugin.py` are the existing files that describe or check the plugin

## UI flows
Everything happens in the conversation. The AI says briefly what it is doing while it looks up tags or waits for a picture.

| Case | What the user does | What they see |
|---|---|---|
| Quick, all clear | 「幫我設計一個 30 歲左右的現代女偵探，個性很冷淡」 | The complete settings with the mark of each item, an invitation to change anything, and the question 「要存成檔案嗎？」 with the path; nothing is saved yet |
| Quick, something missing | 「幫我設計一個冷淡的偵探」 | One message that asks only for the missing age, gender or era; after the answer, the same result as above |
| Agrees to save | 「好」, or names another place | The path of the saved file |
| Save early | 「先存」 at any time | The file with the open items marked 還沒決定, and its path; the discussion goes on |
| Does not save | goes on, or ends the conversation | No file is left |
| Detailed | 「我想慢慢討論」 | One question per message; the user can answer, say 不知道 (several directions), say 你決定 (marked AI 補的) or skip (marked 還沒決定) |
| Background, quick | gives an idea, says nothing of the past | A short background in the settings, marked AI 補的, that can be changed or removed |
| Background, look first | describes only the look | A background that explains that look; the look stays as given |
| No background | 「不要背景」 | The settings without that section |
| No idea given | asks for a character without any idea | One question about who the character is, with a few directions to choose from |
| Stop early | 「先這樣」 during the discussion | The settings so far, with the open items marked 還沒決定, and the question whether to save them; from a saved file the user can continue later |
| Detail made more exact | says only 「長外套」 | The kind of coat that the AI proposes, with its collar, length and buttons marked AI 補的, and its word and tag; 「長外套」 stays 你決定的 |
| Existing file | names a character that has a file, or gives the file | The AI reads it and asks only what to change; the change is saved at once, and each changed item is shown with old and new value |
| Only trying a change | 「試試看紅頭髮，先不要改檔案」 | The changed settings in the conversation; the file stays as it was until the user agrees |
| Same name, other character | a new character whose file name is taken | The AI says so and asks whether to change the existing one or use another name; the existing file is not overwritten |
| Own colour shares | 「黑色七成，紅色三成」 | The outfit with exactly these shares, marked 你決定的, also where no pattern fits |
| Character colour | 「她是遊戲角色，對話框要用什麼顏色？」, or 「成員色」 | One or a few proposals with the reason; the chosen one stands under 配色 as 角色標示色, marked by who decided it. Without such a request the row does not appear |
| Unclear colour word | 「代表色用藍色」 | One question: a colour on the character's body, or one for name, interface and goods |
| New outfit | 「幫她加一套冬天的衣服」 | The new outfit in the conversation, with an invitation to change it and the question whether to add it to the file; nothing is written yet. After 「好」, it stands in the file under its own name; the earlier outfits stay |
| One-picture content or style | 「她站在雨中，水彩風」 | The AI says that the rain is for planning that picture and the style for writing the prompt, and that neither is in the file |
| Lookup not available | any | The character is finished; all tags are marked 未確認 and the AI says why |
| File cannot be written | any | The whole file as text in the conversation, to be copied, and the reason |
| Sheet requested | 「給繪師用的三視圖規格」 | A specification based on the character file; it never appears unasked |

Picture, only when the user asks for it:

| Case | What the user does | What they see |
|---|---|---|
| Image tool present | 「畫出來看看」 | A notice that the description goes to the platform's image service and may use its quota, then one front, full-body picture and what differs from the file; the AI says so if it could not look at the picture |
| Approved | 「可以，就用這張」 | The picture is entered as the reference picture; if the character is not saved yet, the AI asks to save it first |
| Not right | 「頭髮再短一點」 | The settings, and the file if there is one, are changed first, then one new picture is made from them; the earlier picture is not entered |
| Picture fails | the tool reports an error or a limit | The reason, and the description that can be copied; the settings stay complete |
| No image tool | 「畫出來看看」 | 「這裡沒有產圖工具」 and the description that can be copied |
| Looks changed later | changes a look after a picture was approved | The change, and a notice that the reference picture may no longer match, with an offer to make a new one |
