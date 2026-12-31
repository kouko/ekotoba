# Extract Story-Free Appearance Design Skill — spec
intent: 2026-12-31-extract-appearance-design-skill@a994e85
confirmed-behavior: 2026-12-31 @317fc5a
pre-build-review: not-required — moves an existing skill domain into a new markdown skill and updates delegation and tests; no security or privacy change, no data migration, and existing character files stay valid

## Requirements

REQ-1 — Story-free appearance design
  WHEN a user asks to design only how a person looks, the appearance-design skill shall take the design from first proposals to a settled appearance without asking for a character core and without inventing any past event or life story → Acceptance #1

REQ-2 — Scope of the appearance
  The appearance-design skill shall cover face and features, hairstyle, hair/eye/skin colour, make-up, body marks, build and head-to-body proportions, the usual resting expression, and every accessory worn in all outfits wherever it sits on the body, shall design no garments, and shall leave an accessory that belongs to one outfit to costume-design; WHILE no outfit exists and the user has not said which it is, an accessory shall count as a fixed accessory that can later be reassigned to an outfit → Acceptance #2

REQ-3 — Ordinary character file that can be completed later
  WHEN the user agrees to save a standalone appearance, the appearance-design skill shall write it to `characters/<name>.md` in the existing character-file format with story and outfit items left open, and WHEN character-design later opens that file to add a story or an outfit, it shall fill the open items while keeping every settled appearance row word for word → Acceptance #3

REQ-4 — Appearance before outfit in full character design
  WHEN a full, non-plain character is designed, character-design shall settle the person and appeal, invoke appearance-design by skill name, begin outfit design only after the appearance is settled, and run the final whole-character check after the outfit is returned → Acceptance #4

REQ-5 — Text settings only
  The appearance-design skill shall produce text settings only, making no picture and writing no image prompt, and the existing picture steps of character-design shall stay unchanged → Acceptance #5

REQ-6 — Single home for the appearance methods
  The plugin shall hold the face, hair and body design methods only inside appearance-design, with no copy of them inside character-design → Acceptance #6

REQ-7 — Short paths and existing files unchanged
  WHILE a character is deliberately plain or the request is a local edit to a saved character, character-design shall stay on its existing short path without invoking appearance-design, and existing character files shall remain usable without conversion → Acceptance #7

REQ-8 — Selected by the right requests
  WHEN a user says such things as 「先設計長相」, 「先做素體」, 「先不要故事」 or 「素体を作りたい」, the appearance-design skill shall be the one selected, and WHEN a user asks for a figurine, for clothes, or for a full character with a story, it shall not be selected → Acceptance #8

## Design decision

- user-decided — The skill is named `appearance-design`; 素體／素体 is trigger wording only.
- user-decided — All accessories worn in every outfit belong to appearance-design, not only those on the head.
- user-decided — A standalone appearance is saved as `characters/<name>.md`; there is no separate appearance file type.
- agent-decided — Move `face-and-hair.md` and `body.md` from `character-design/references/` to `appearance-design/references/` with their citations; moving rather than copying is what satisfies REQ-6.
- agent-decided — Give appearance-design its own `references/fields.md` and `templates/appearance-file.md` for the character-file sections it writes, because skills may not read each other's internals. These define the shared file format, not design methods, as costume-design's `fields.md` already does. A test compares section names, row names and columns with `character-design/templates/character-file.md` so the two cannot drift.
- agent-decided — In a standalone file the 人物核心, outfit and undecided habit rows are kept as 還沒決定, and 背景 is left out. character-design treats a file with no 人物核心 as possibly a plain character, so an open core states plainly that the file is unfinished.
- agent-decided — Appearance proposals replace the current "rough whole forms" stage for the person's own form; clothing masses move to outfit design. character-design keeps `expression-and-pose.md` (stance, gaze, hand habits, expressions of emotion); appearance-design settles only the resting expression.
- agent-decided — appearance-design runs the checks that need no outfit (face alone, same white shirt, the leading line in the person's own parts) and returns the results; character-design keeps the small-figure check and the final two-way check, which need the clothes.
- agent-decided — appearance-design returns to its caller the settled rows, who decided each, hair length and drape over the shoulders, fixed head/ear/neck accessories and marks that must stay visible. These are the inputs costume-design already accepts.
- agent-decided — A request to redesign the whole look of a saved character goes through character-design, which invokes appearance-design and applies its existing rules for changing a saved file. One owner for edits to saved files avoids two sets of overwrite rules.
- user-decided — No head picture in this change; prompt formatting, image services and the head-picture check go to a separate image skill in the next change.
- agent-decided — Leave character-design's "A picture" section where it is, so no current ability disappears before the image skill exists.
- agent-decided — When asked for a picture, appearance-design says it only writes settings and points to character-design once an outfit exists, because that skill draws a clothed full-body figure and leaves out open items.
- agent-decided — Colour exploration is delegated to color-design, idea variation to motif-expansion and word lookup to visual-lexicon, all by skill name, with the existing honest fallback when one is unavailable (pinned by `PRINCIPLES.md`: correct tags, clear sources).
- Not doing: stock-character starting points, make-up chosen from personality, dataset changes, figurine design, file conversion, the image skill and head picture (intent, Out of scope).

## Alternatives considered

- A "skip the story" mode inside character-design: smaller, but the appearance could not be used on its own and character-design would grow further.
- A separate `appearances/<name>.md` file: rejected by the user's choice; the same face could end up in two diverging files.
- Leaving the methods in character-design and letting appearance-design read them: rejected because skills must not read each other's internal files.
- Copying the methods into both skills: rejected because the copies would drift and REQ-6 forbids it.
- A plain-clothes head picture inside appearance-design: rejected by the user's choice; it would add a second set of picture rules that the later image skill would have to absorb.
- Moving all usual habits to appearance-design: rejected because stance, gaze and hand habits are derived from the person's story, which this skill does not ask for.

## Current state evidence

- Forward: `plugin/skills/character-design/SKILL.md` ("Four design stages", "Methods") starts at the person and appeal and reads `references/body.md` and `references/face-and-hair.md` directly.
- Reverse: `plugin/skills/character-design/references/stage-02-exploration.md`, `stage-03-development.md`, `stage-04-refinement.md` and `concept.md` cite the two method files; `tests/test_character_design.py` reads them; `plugin/skills/color-design/SKILL.md` names a "future `appearance-design`" caller.
- Error: `plugin/skills/character-design/SKILL.md` ("Look words up") defines the fallback for unavailable lookup.
- Data: `plugin/skills/character-design/templates/character-file.md` sections 身體, 臉與頭髮, 身體印記, 固定配件, 平常的習慣 and 參考圖; field meanings in `references/fields.md`.
- Boundary: `docs/loom/intent/2026-12-31-extract-appearance-design-skill.md` (Out of scope); costume-design's own methods and file format do not change.

## UI flows

### Designing only the appearance

- UI-1 — asks for looks only, such as 「先設計長相，不要故事」, with some idea → sees about three complete looks to compare (face, hair, colours, build, resting expression, fixed accessories), each with its appeal and trade-off; no question about what the person wants or their past
- UI-2 — asks with no idea at all → still sees about three clearly different starting looks to pick, mix or reject, not a list of questions
- UI-3 — picks, mixes, adjusts or rejects a look → a pick settles it; a mix or adjustment is shown back as one revised look; a rejection brings new looks, and settled choices stay
- UI-4 — says 「先這樣」 → proposals stop and the current settings are shown, with open items marked 還沒決定
- UI-5 — waits while words are looked up → sees only finished looks or tables, not raw lookup lists
- UI-6 — designs while word lookup is unavailable → the look is still finished, the lookup column says 未確認, and one line says that lookup did not run
- UI-7 — mentions clothes while designing looks only → is told that clothes come next in outfit design; nothing about clothes is designed here
- UI-8 — names an accessory without saying whether it is always worn → it is listed as a fixed accessory, and can later be moved to one outfit

- UI-9 — asks for a picture while designing looks only → is told that this step only writes settings, and that character design can draw the character once there is an outfit

### Saving and completing later

- UI-10 — finishes a look on its own → sees the complete settings and is asked whether to save them to `characters/<name>.md`; nothing is saved before agreement, except at once on 「先存」
- UI-11 — saves under a name that another character already has → nothing is overwritten, and another name is asked for
- UI-12 — later asks to add a story or an outfit to that file → character design fills the open items and leaves the settled look unchanged; if something new conflicts with the look, it is raised as a suggestion
- UI-13 — asks to redesign the whole look of a saved character → sees new looks to choose from; the file changes only after agreement

### Full character, plain character and small edits

- UI-14 — asks for a full character → first chooses the person and appeal, then the appearance, then the outfit, and last sees the whole-character check and the save question
- UI-15 — asks for a passer-by or a deliberately plain person → gets the short path as today, with no appearance rounds
- UI-16 — asks for one small change to a saved character, such as shorter hair → sees the old and new value as today, with no appearance rounds
- UI-17 — opens a character file made before this change → it works as before, without conversion

  Paths:

  - Looks only: choose a look → save or stop. From there the user can go on to a story (character design) or clothes (outfit design).
  - Full character: person → appearance → outfit → whole-character check → save. If the check finds a problem in the look, only the appearance is reopened and other choices stay.
  - Stopping at any point keeps the choices made in the conversation; saving keeps them in the file, with open items marked.
