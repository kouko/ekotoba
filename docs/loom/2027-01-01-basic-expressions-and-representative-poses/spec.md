# Integrated head coordination, expressions, pose and impression catalogue — spec
intent: 2027-01-01-basic-expressions-and-representative-poses@1e8b168
pre-build-review: required — changes a public skill contract (appearance-design entry, delegation in character-design, ordinary character-file template), and the intent materially rewrote the acceptance list from the codex session's earlier draft
confirmed-behavior: 2027-01-02 @4718172

## Requirements

REQ-1 — Coordinated head methods in proposals
  WHEN appearance-design produces whole-look proposals or a refinement, the skill shall describe how face shape, feature placement and the complete hairstyle relate (coverage of brows/eyes, side-hair framing, silhouette), name the visible consequence of each choice, and mark each method's source status (sourced, own suggestion, or unverified hypothesis) instead of presenting impression tables as rules → Acceptance #1

REQ-2 — Sourced methods with conditions
  WHERE new or rewritten method content exists in appearance-design's reference files, the skill shall attribute every method to a local research document or book short-title with its applicability condition and limitation, and no method shall state an unverified number as an industry rule → Acceptance #2

REQ-3 — Optional basic expressions and representative pose
  WHEN the user wants expressions or a representative pose, the skill shall offer them inside the existing propose→select→refine flow without a new mandatory stage: expressions describe visible brow/eye/mouth changes, the pose describes weight, shoulders and silhouette; the user may choose, adjust, skip (requested rows stay undecided) or pause; no identifying mark (mole, scar or tattoo) is added to expression/pose rows; decision-ownership marks follow REQ-4/REQ-5 as normal; no count is forced → Acceptance #3

REQ-4 — Choices and marks preserved
  WHEN the user refines, asks to pause or save now, or continues into character-design, every user-settled value and its existing user-decided/AI-added/undecided ownership mark, in the saved file language shall carry forward unchanged, no question repeats a settled choice, and no existing file is overwritten without agreement → Acceptance #4

REQ-5 — Ordinary character file saves the extension
  WHEN settings are shown or saved, the ordinary character file shall hold the chosen basic expressions and the representative pose as ordinary rows (single/mixed expressions in the Expression section, stance/pose under Usual Habits, with labels localized to the conversation), open items stay explicitly undecided in the file language, older saved files stay usable, and varying expressions/pose are not recorded as a required-every-picture state → Acceptance #5

REQ-6 — Text-only base positioning kept
  WHERE the change operates, it shall stay a text appearance base prioritizing head and full hairstyle, with no story, garment, scene acting, continuous action, image generation or medical-device scope, and no text check claimed as image-recognition proof → Acceptance #6

REQ-7 — Impression catalogue as a standalone half-lookup file
  WHERE impression→feature combination guidance exists, it shall live in a standalone reference file read at impression or proposal time; the same impression shall hold at least two coexisting combination entries with distinct sources, each entry naming its source, applicability condition and counterexample; proposals still combine at run time rather than returning a catalogue row verbatim → Acceptance #7

REQ-8 — Resumed research feeds the catalogue
  WHEN the resumed research round (locs construction, age/face diversity, hair-texture cases) concludes, each topic shall yield at least one new catalogue entry, or an explicit entry recording that sources were checked and none support a usable rule → Acceptance #8

REQ-9 — English source instructions and multilingual character files
  WHEN skill instructions or character files are read, proposed, saved or continued, the skill shall use English source instructions and canonical template/field labels while permitting English or Japanese proper names and domain know-how concepts; present character-file headings and descriptions in the conversation language, retain necessary Japanese original terms separately from exact stored dataset tags, never translate or invent tags, and preserve existing file labels, fixed values and ownership marks verbatim without automatic migration → Acceptance #9

## Design decision

- Language boundary is user-decided on 2027-01-02 in the current conversation: source instructions and canonical templates are English; proper names and know-how concepts may be English/Japanese. Character files follow the conversation language, retain useful Japanese original terms and exact dataset tags in distinct fields. Existing files and fixed values/marks are preserved verbatim, with no forced language migration.
- The inherited translation damaged field definitions and dropped template sections. Restore their full semantics from the committed pre-translation contract before translating canonical labels; preserve every still-applicable existing test case rather than deleting it. This is a substantive added language obligation, not a reset of earlier task retries. Prior structural/source evidence still applies where unchanged; localized save/continuation and source-text evidence must be re-run.
- Skill-text change only: appearance-design SKILL.md + references/ + template, and the matching lines in character-design (methods table row, delegation paragraph, expression-and-pose ownership note). No new skill, no dataset pipeline, no checker script.
- Impression→feature tables move out of `face-and-hair.md` into a standalone half-lookup file (planned `references/impression-combinations.md`): per impression, multiple coexisting combination entries, each with source, applicability condition and counterexample; the design flow still composes looks at run time from catalogue + relational methods, never returns a row verbatim (user-decided at spec clarification 2027-01-01: user chose split + expansion this round; motivation — the user raised concern about proposal convergence; the incoming benchmark cites a study, but this change has not reproduced it or measured local proposal diversity).
- Resumed research round authorized at the same clarification: locs construction, age/face diversity, hair-texture cases; results become catalogue entries or explicit no-source records. Research runs through loom-design:design-research and lands in docs/loom/research/ before catalogue edits (agent-decided sequencing).
- Head coordination enters as method content in `references/face-and-hair.md` (relations, not a face-type×hair-type matrix): R8 preserve/emphasize/soften choice, R9 focal-cue coordination, R10 reinforce-vs-offset, fringe-coverage↔brow visibility, side-hair framing vs jaw/cheek, silhouette-from-head-shape, cross-angle self-consistency notes — each with source status and counterconditions from the research records (agent-decided: the research's recommended starting shape is method enrichment of existing files; the research explicitly rejected a compatibility matrix and a retrieval engine; the standalone catalogue is the boundary-respecting form of the tables the research declined to make exhaustive).
- Expressions/pose enter the existing flow rather than a new stage: appearance-design owns designing them (brows/eyes/mouth basics; stance weight/shoulders/silhouette); character-design keeps narrative acting and one-picture states. The method file `expression-and-pose.md` moves from character-design references into appearance-design references, and character-design keeps a pointer row in its methods table (agent-decided: one copy of the method, matching how face-and-hair was moved at the split; the intent's file table listed both skills as adjustable).
- The template gains no required rows: single/mixed expression rows and a representative-pose row are optional, inserted in Usual Habits / Expression sections that already exist; fields.md updated to match (agent-decided: intent accepts template updates; ordinary-file format unchanged otherwise).
- design-flow stays untouched: caller wiring for it is a separate open question recorded in research, not this change (agent-decided: intent scopes this change to appearance-design + character-design continuity).
- motif-expansion call contract unchanged (agent-decided: no evidence a compact-request change is needed; research leaves it open).
- Check-only mode, pause/save requests, saving consent, repair limit, vocabulary lookup rules all unchanged — the new content rides the existing paths.

## Alternatives considered

- Keep current impression tables only (smallest diff) — rejected: the confirmed intent's Acceptance #1/#2 require sourced relational methods, which the current table explicitly lacks.
- Standalone expression/pose skill — rejected: the intent confirmed one appearance flow; a second skill would split the design conversation again, the exact pain the intent names.
- New compatibility-matrix dataset for impression→full looks — rejected: research record 2027-01-01-appearance-knowledge-system.md's alternatives table declines it (maintenance, false precision, no evidence).
- Move expression-and-pose.md and also duplicate a summary in character-design — rejected: two copies drift; the split precedent keeps one copy plus a pointer.
- Build the catalogue as an exhaustive face-type×hair-type matrix or retrieval engine — rejected again at spec time: the user's chosen form is a bounded half-lookup file (per-impression entries with sources/conditions), not all-pairs coverage; exploration retains bounded seeds, relational composition and the existing whole-character motif contract. Targeted vocabulary lookup and sampling remain available; the category-specific Mandala recipe is not imposed on whole-character work, and no statistical-diversity guarantee is claimed.

## Current state evidence

- Forward: `plugin/skills/appearance-design/SKILL.md` "Methods and checks" table and "Choose and refine" — where proposals and refinement read methods today.
- Reverse: `plugin/skills/character-design/SKILL.md` "Appearance delegation" and its methods-table row — the only callers of appearance-design's design flow and check-only mode.
- Error: today's fringe/eye-spacing combination table in face-and-hair.md is marked a guess with no source; proposals can present it as if established.
- Data: ordinary character file (`templates/appearance-file.md`) — fixed section order, shared tables and ownership marks; the initial expression-only ownership gap is retained as the pre-implementation baseline.
- Boundary: this change stops at skill text + tests + README/plugin metadata; it does not touch motif-expansion, color-design, visual-lexicon, design-flow or the installed plugin cache.

## UI flows

- UI-1 — asks appearance-design for looks (with or without a stated impression) → about three whole looks, each showing face-feature-hair relations with the visible consequence of choices (what the fringe leaves visible, how side hair frames the jaw), trade-offs, and the source status of any atypical method claim.
  - case | what the user does | what they see
    | no impression given | AI proposes three coordinated looks directly |
    | impression given (e.g. 清冷) | AI compares distinct ways the impression can hold (different face/hair compositions), not one typical template with swapped hair |
    | fully fixed look supplied | no new proposals; check-only path returns check results only |
- UI-2 — picks, mixes or adjusts → one integrated revision showing what was retained vs changed, marks kept; generic assent asks which; reject-all brings new looks from feedback.
- UI-3 — asks for basic expressions or a representative pose → offered in the same conversation: visible brow/eye/mouth descriptions per expression; pose as weight/shoulder/silhouette; counts not forced; skipping leaves requested rows undecided in the file language.
- UI-4 — asks to pause → proposals and lookup stop; current settings shown with open items honestly marked.
- UI-5 — asks to save now or agrees to save → ordinary character file written with chosen expressions and pose rows; no overwrite of an existing file without agreement; name requested if missing.
- UI-6 — continues into character-design → settled appearance rows (incl. expressions and pose) carried word for word with marks; outfit design starts after; no re-asking of settled choices; expressions/pose not recorded as required-every-picture.
- UI-7 — a text check runs (face alone / same white shirt / leading line) → report names the carrier feature or the unmet point with a concrete suggestion; text result never claimed as image-proof.
- UI-8 — an impression-based look is proposed (e.g. 清冷) → the AI consults the impression catalogue: entries for that impression come from distinct sources with their conditions; the returned looks are run-time compositions showing how they differ structurally, not catalogue rows copied out; if the catalogue holds no usable entry for an impression, the AI says so and composes from relational methods with source status marked.

- UI-9 — a Traditional Chinese conversation produces Traditional Chinese headings/descriptions with necessary Japanese terms retained and original tag bytes unchanged; Japanese and English conversations use their own file language. Source instructions/templates remain English. Continuing an older localized file preserves its existing rows and marks without migration. Missing or partial term matches retain their honest lookup status.
