# Concept design of one picture — spec
intent: 2026-12-28-concept-design-skill@312b495
confirmed-behavior: 2026-12-28 @0333a4e
pre-build-review: not-required — private repository; one new skill of instructions, references and a template; no dataset, command or existing file format changes

## Requirements
A *picture setting* is the written design of one still picture. The *association module* is the separate document that describes the nine-cell map (曼陀羅連想法) and the marking of how common an idea is (機率標示法). A *story* is what happens at the shown moment, with what came just before and may come next. A *saved character* is a file made by `character-design`.

REQ-1 — One sentence is enough
  WHEN the user gives one sentence about a picture, the skill shall show in one reply a complete picture setting with story, feeling, composition, light, colour and details, and the two or three objects that carry the story shall each have a specific kind, its visible form, and a relation to a person or another object, while every other listed object gets one short line with its kind or material → Acceptance #1
REQ-2 — Who decided
  The skill shall keep everything the user said and mark each row 你決定的, AI 補的 or 還沒決定 → Acceptance #2
REQ-3 — Other stories
  WHEN the user has given no story and has not declined one, the skill shall add four other stories of one sentence each, two marked 常見 and two marked 少見, and all five stories shall differ in event or relationship → Acceptance #3
REQ-4 — Belongs to this story
  WHEN the skill adds a story, the setting shall contain at least one concrete thing or action that would make no sense in another of the five stories, and the reply shall name it → Acceptance #4
REQ-5 — Visible feeling
  The skill shall tie every feeling in the setting to something visible, and at least one of these shall be neither a facial expression nor the weather → Acceptance #5
REQ-6 — Switching story
  WHEN the user picks another story, the skill shall show a complete setting made anew for it and keep everything the user said → Acceptance #6
REQ-7 — One part only
  WHEN the user asks for another or a more unusual version of one part, the skill shall offer options for that part only, each marked 常見 or 少見, and after the choice shall leave unaffected rows word for word → Acceptance #7
REQ-8 — Common choices of the user stay
  WHEN the user chose a common idea, the skill shall keep it and not replace it for being common → Acceptance #8
REQ-9 — Given or unwanted story
  WHEN the user gives the story, the skill shall write that story and add no other stories, and WHEN the user wants no story, the skill shall add none and still complete feeling, composition, light, colour and details → Acceptance #9
REQ-10 — Saved characters
  WHEN the picture shows a saved character, the skill shall read that file, keep looks, personality and fixed features as they are there except where the user states another look for this picture, point to the file, and leave the file unchanged → Acceptance #10
REQ-11 — Composition and light
  The setting shall say what is seen first, what is seen next, from where the viewer looks, where the light comes from, what it lights and what stays dark, each with a reason → Acceptance #11
REQ-12 — Physical agreement
  The skill shall keep time, weather, place, light sources and actions free of contradiction, and WHERE something is unrealistic on purpose, the setting shall state the purpose → Acceptance #12
REQ-13 — Slow way
  WHILE the user wants to discuss slowly, the skill shall ask one question per message, offer different directions after 「不知道」 and decide after 「你決定」 → Acceptance #13
REQ-14 — Words
  The skill shall look words up only through `visual-lexicon`, try more exact kinds of each listed object there, such as a named chair design, describe in visible features any kind that has no tag, and mark each result 已確認, 只是相近 or 找不到, and IF that skill cannot be used THEN it shall complete the setting and mark those rows 未確認 → Acceptance #14
REQ-15 — No style or prompt
  WHEN the user mentions a drawing style or asks for a prompt, the skill shall leave it out of the setting and say that it is decided when the prompt is written → Acceptance #15
REQ-16 — Saving
  The skill shall show a new setting first and save it only when the user asks, and WHEN the user changes a saved setting, it shall change what was asked and what that directly affects, and leave the rest word for word → Acceptance #16
REQ-17 — Sources and definitions
  Every method shall carry a book page or URL or be marked as the skill's own suggestion, and every field shall have a definition and a purpose → Acceptance #17
REQ-18 — Other skills
  The existing lookup and character functions shall work as before → Acceptance #18
REQ-19 — One step away from the ordinary
  WHEN the user's idea is of the everyday world, the skill shall add at least one unusual or exaggerated thing that serves the story or the feeling, keep impossible things out of the shown setting, and let at least one of the four other stories hold something impossible, and WHEN the user asks for realism, it shall add neither exaggeration nor anything impossible, also in the other stories → Acceptance #19
REQ-20 — A world with other rules
  WHEN the user's idea goes beyond reality, the skill shall take it literally, write what differs from reality and what follows from it in a section of its own, let its additions follow from that and judge contradictions by it, list as unreasonable on purpose only what breaks that world's own rules, and offer options WHEN the user asks for more or less unreal → Acceptance #20

## Design decision
- Purpose: avoid bland pictures (user-decided). It binds only what the AI adds; the user's own common choices stay.
- Distance from reality has three steps: 罕見但可能, 誇張, 現實中不可能. The idea comes from the F value of a character design book; its numbers mix fantasy, romance and size of audience and rest on the author's judgement, so they are not used (user-decided on 2026-12-28). The user wants the idea in both skills; that everyday ideas get only the first two steps by default, and the third stays in another story, was proposed by the assistant and confirmed by the user the same day. The same three steps are meant for `character-design` in the next change.
- The section 和現實不同的地方 appears only when something is exaggerated or impossible, so ordinary settings get no empty section and later changes keep the rules of the world.
- The association module serves story, feeling and details; other parts only on request (user-decided). It is one reference file that names no field of the picture and needs no other file of this skill, so it can become a skill of its own later (possible future use raised by the user on 2026-12-28).
- One map can serve feeling and details together; story has its own. Two maps in the default way keep the wait short (agent-decided).
- The full design uses the story that is most concrete and fits the feeling, whether common or rare. Rarity alone is no reason (user-confirmed at ①).
- The conversation shows 常見 or 少見 and no numbers: the estimates are the model's own and would look like measurements (user-confirmed at ①).
- Order: reading, core, story, visible feeling and details, composition, light, colour, words, checks. No source has the whole order; it is marked as own suggestion. Its parts rest on the research record of 2026-12-28.
- Words are looked up after thinking, as in `character-design`, so that dataset entries do not narrow the ideas.
- Checks are made on the text, at most two rounds, then stated openly: title, belongs to this story, visible feeling, other readings, physical agreement (agent-decided; same limit as `character-design`).
- Specific kinds help to draw an object and to tell place and period; relations and states tell what happens. The trial in `research/01-specific-objects.md` showed both (user-decided on 2026-12-28). So the story's objects get both, the others one line, wear or repair stands in one or two places, and nothing that the view hides is written.
- A kind must fit the place, period, owner and money of the story; a famous design is not better for being famous and can steal attention. A name alone may mean nothing to an image model, so the visible form is written too.
- An exact kind is chosen after the thing itself has been decided for the story, so that the dataset does not choose the content.
- One file per picture, `scenes/<title>.md` in the user's working folder. It holds only the chosen version; other stories stay in the conversation. Saving rules follow `character-design` (agent-decided).
- A person without a file is described only for this picture; reuse is the work of `character-design`.
- Nothing limits theme, intensity or number of people (user-decided). Minors are never sexualised.
- Column habits, marks and results equal those of `character-design`, so `image-prompt` can read both. A column 為什麼 is added, because a later change needs to know what each choice serves.
- PRINCIPLES non-negotiables 1 and 2 pin REQ-14 and REQ-17.

## Alternatives considered
- Only asking for two common and two rare stories, without map or estimates: smaller; the user chose the full method, and as a separate file it is easy to remove.
- Making the association module a skill now: it would have one user, this skill, and one more hand-over; wait until a second skill needs it.
- Showing several complete settings: too long to compare, and all but one are thrown away.
- Always asking before designing: adds a stop to each request and conflicts with the confirmed default.
- Keeping this inside `image-prompt`: one setting could not serve several models.
- A separate story skill for one moment: story and frame change each other, so splitting them adds a round trip.

## Current state evidence
- Forward: N/A — no skill designs one picture; `plugin/skills/character-design/SKILL.md` "What stays out" sends mood, camera, light and place to "planning that picture".
- Reverse: `image-prompt` exists only as a draft; nothing reads a picture setting yet.
- Error: `plugin/skills/visual-lexicon/SKILL.md` says how lookups fail; `character-design` marks 未確認 then.
- Data: `plugin/skills/character-design/templates/character-file.md` is the format of a saved character.
- Boundary: the dataset, the lookup program, `character-design` and saved character files stay as they are.

## UI flows
```mermaid
flowchart TD
  A[Idea] --> B{Change of a saved setting?}
  B -- yes --> C[Asked part and what it affects] --> N
  B -- no --> D[Feeling in one sentence, what is decided and what is open]
  D --> G{Story?}
  G -- given --> L
  G -- not wanted --> L
  G -- nothing said --> K[Story chosen, four others kept] --> L[Visible feeling, few details]
  L --> M[Composition, light, colour] --> O[Words looked up] --> N{Checks met?}
  N -- yes --> P[Complete setting shown]
  N -- no, AI's part can change --> Q[AI changes its part, at most twice] --> N
  N -- no, otherwise --> R[Says what is not met and why] --> P
  P --> S{Answer}
  S -- another story --> L
  S -- one part more unusual --> T[Options for that part] --> C
  S -- a change --> C
  S -- save --> V[File written]
```

| Case | What the user does | What they see |
|---|---|---|
| Quick, one sentence | says 「下雨的夜裡，一個人在快打烊的咖啡店」 | one sentence on the feeling as understood, the complete setting with marks and reasons, what belongs only to this story, four other stories numbered 2 to 5, and the question whether to change, switch or save |
| In progress | waits | one short line before the lookups start |
| Nothing to start from | says 「幫我想一張圖」 | one question on what the picture is for or should feel like, with a few different directions |
| Objects | reads the details | two or three story objects with kind, form and relation, such as 「拱形椅背的曲木椅，是店裡唯一沒疊起的一張，微微朝向門口」; every other object in one short line |
| Story given | tells what happens | that story, no other stories |
| No story | says 「不要故事」 | a setting without story; feeling, composition, light, colour and details complete |
| Saved character | names a character with a file | the character's looks unchanged and a pointer to the file; expression and action for this picture |
| Character not found | names one without a file | is told that there is none, and gets a setting with a look for this picture only, marked AI 補的 |
| Another story | says 「用第 3 個」 | a complete setting for that story; the story just used is listed among the others; numbers do not change |
| One part | says 「光線再特別一點」 | a few options for the light only, marked 常見 or 少見; after the choice the changed rows |
| Direct change | says 「改成從店裡往外看」 | the changed rows with old and new, and what else had to change |
| More or less unreal | says 「再奇幻一點」 or 「寫實一點」 | a few options that say what would differ from reality; after the choice the changed rows |
| Unreal idea | says 「房間裡下著往上的雨」 | that rain taken literally, what follows from it in 和現實不同的地方, and additions that fit this world |
| Own common idea | wants someone looking out of the window | that idea kept, developed with details |
| Slow | says 「我想慢慢討論」 | one question per message; 「不知道」 brings directions, 「你決定」 settles it |
| Style or prompt | says 「要水彩風」 or 「給我提示詞」 | a note that this is decided when the prompt is written; the setting has no style |
| Check not met | has fixed two things that contradict each other | both kept, a remark on the contradiction and a suggested change |
| Lookup not available | works where lookups cannot run | the complete setting, those rows 未確認, and the reason |
| Save | says 「存起來」 | the path of the saved file; IF the title is taken by another picture, a question for another name; IF the file cannot be written, the whole text to copy and the reason |
| Saved setting | asks for a change of a saved picture | the file changed at once, old and new values shown; another story is shown first and written after they agree |
