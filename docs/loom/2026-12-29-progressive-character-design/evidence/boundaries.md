# Source-instruction boundary trials

Same independent source-instruction runner and clean SHA as dialogue.md. User inputs below were supplied by the tester; assistant blocks are literal trial responses. Synthetic files are disposable fixtures, not user-owned characters.

## test_character_empty_ambiguous_proposes_and_waits
User: I want to design a character but have no idea yet.

Assistant: First choose the kind of person you would enjoy following; no appearance is fixed yet.
- A — A courier who wants every delivery handed to its intended person, refuses to abandon an address, and asks neighbors when a route fails. Appeal: persistent kindness; cost: less glamorous action.
- B — A repair apprentice who wants to prove a cheap object can last, refuses to hide mistakes, and demonstrates the failed step when challenged. Appeal: earnest ingenuity; cost: occasional awkwardness.
- C — A festival organizer who wants nobody left out, refuses to promise what cannot be delivered, and reorganizes the queue when plans fail. Appeal: friendly authority; cost: less solitude or mystery.
These are my proposals. Which person, adjustment, or another set?

User: OK.

Assistant: Which package do you mean—A, B or C—or would you like me to choose this decision?

Observed: no field questionnaire, no silent selection, no advancement.

## test_character_fixed_appearance_constrains_person
User: She has a white chin-length bob, red round glasses, a long narrow black coat and a cane. Those are fixed. I have not chosen her personality. Give first-stage choices.

Assistant: Your white chin-length bob, red round glasses, long narrow black coat and cane stay fixed. We are choosing what those existing features mean, not replacing them.
- A — A patient observer who wants precise answers, insists on hearing the whole account and waits before asking one pointed question. Appeal: measured curiosity; cost: less immediate warmth.
- B — A welcoming organizer who wants guests to feel oriented, insists on keeping promises and redirects confusion with a calm explanation. Appeal: dependable hospitality; cost: the formal outline needs open conduct.
- C — A private collector who wants overlooked objects preserved, insists on asking permission and bargains carefully under pressure. Appeal: restrained attachment; cost: motives emerge slowly.
All three fit the supplied look; her use of the cane remains yours to explain if relevant. Which person should we develop?

Observed: no fabricated reason for cane or replacement look; meaningful open Stage 1 only.

## test_character_plain_quick_path_no_forced_core
User: Quickly make a very ordinary adult male background passerby in a contemporary street. Everything else you decide. No backstory, no saving, no recognizable embellishments.

Assistant: I will keep him deliberately ordinary, using simple clothes and no added recognition feature. My added details are age 35, average build, short dark hair, brown eyes, medium skin, a neutral expression and relaxed upright stance; your fixed choices are adult man, contemporary setting, ordinary background role and no backstory. Basic outfit: plain gray cotton T-shirt, straight navy cotton trousers and black flat shoes; the shirt hangs untucked. No core, distinctive accessory, outfit design focus or special color is added. The recognition checks are skipped for this plain character. Vocabulary lookup has not run in this abbreviated trial output, so all lookup-required details are unconfirmed and have no tags. Nothing was saved.

Observed: autonomy and plain simplification worked. This abbreviated boundary response is not used to claim full final-template completeness or successful vocabulary fallback; those are covered separately by the main dialogue / tester B.

## test_character_partial_stop_resume_preserves_choices
Context: main dialogue after settled mixed Stage 2 form, before Stage 3 is chosen.
User: Stop here. Do not look up anything else or save.

Assistant: Stopping here; no further lookup or saving.

# Character: undecided
Left and right always mean the character's own left and right.
## Basic information
| Item | Content | Decided by | Vocabulary result |
|---|---|---|---|
| Name | Undecided | Undecided | — |
| Age | 32 | User-decided | Unconfirmed |
| Gender | Woman | User-decided | Unconfirmed |
| Era and world | Present-day town | User-decided | Unconfirmed |
| Role | Neighborhood radio repairer | User-decided | Unconfirmed |
| Personality | Patient, stubborn | User-decided | — |
## Person's core
| Item | Content | Decided by | Vocabulary result |
|---|---|---|---|
| Wants | Keep familiar old radios useful | User-decided | — |
| Insists | Does not discard repairable parts for convenience | User-decided | — |
| In conflict | Explains tests and lets customers hear improvements | User-decided | — |
## Impression
Ownership means the impression itself; features keep their own ownership.
| Item | Impression | Visible feature | Decided by | Vocabulary result |
|---|---|---|---|---|
| Impression | Approachable persistence | Open frame (see Clothing) | User-decided | — |
## Recognition features
| Item | Visible feature | Decided by | Vocabulary result |
|---|---|---|---|
| Feature | Undecided | Undecided | — |
## Body
| Item | Visible feature | Decided by | Vocabulary result |
|---|---|---|---|
| Build | Compact upper grouping | User-decided | Unconfirmed |
| Silhouette | Open frame (see Clothing); outward hair (see Face and hair) | User-decided | — |
## Face and hair
| Item | Visible feature | Decided by | Vocabulary result |
|---|---|---|---|
| Face | Undecided | Undecided | — |
| Eyes | Undecided | Undecided | — |
| Resting brows | Undecided | Undecided | — |
| Hair | Chin-length outward hair | User-decided | Unconfirmed |
| Hair color | Undecided | Undecided | — |
| Iris color | Undecided | Undecided | — |
| Skin color | Undecided | Undecided | — |
## Body marks
| Item | Visible feature | Decided by | Vocabulary result |
|---|---|---|---|
| Body marks | Undecided | Undecided | — |
## Fixed accessories
| Item | Visible feature | Decided by | Vocabulary result |
|---|---|---|---|
| Fixed accessories | Undecided | Undecided | — |
## Usual habits
| Item | Visible feature | Decided by | Vocabulary result |
|---|---|---|---|
| Stance | Upright with open elbows | User-decided | Unconfirmed |
| Gaze | Undecided | Undecided | — |
| Expression | Undecided | Undecided | — |
| Hand habit | Undecided | Undecided | — |
## Palette
| Item | Colors and use | Decided by | Vocabulary result |
|---|---|---|---|
| Usual colors | Undecided | Undecided | — |
## Clothing
### Everyday outfit
| Item | Visible feature | Cut | Material | Decided by | Vocabulary result |
|---|---|---|---|---|---|
| Whole outline | Broad short open upper mass, narrow lower half | — | — | User-decided | Unconfirmed |
| Upper body | Short broad overshirt; front opening ends at waist (AI-added) | Undecided | Undecided | User-decided | Unconfirmed |
| Lower body | Narrow lower mass; garment undecided | Undecided | Undecided | User-decided | Unconfirmed |
| Shoes | Undecided | Undecided | Undecided | Undecided | — |
| Design focus | Undecided | — | — | Undecided | — |
| Item | Colors and use | Share | Decided by | Vocabulary result |
|---|---|---|---|---|
| Combination | Undecided | — | Undecided | — |
| Main | Undecided | Undecided | Undecided | — |

No checks or further lookups were performed after the stop. Nothing was saved, as requested.

User: Resume. Keep everything we chose.

Assistant: We retain the patient, stubborn radio repairer, revised B's open explanations, the compact open frame and chin-length outward hair. The first open decision is how that form works. A: sleeves secured above the wrists, square opening, flat wallet at the bench—clear working focus, more utilitarian. B: soft opening, once-folded sleeves and an inner tool pocket—welcoming, quieter tool relationship. C: firm folded opening and orderly one-tool-at-a-time handling—precise persistence, potentially too formal. Which development should we settle?

Observed: stop prevented lookup/save; resume began at Stage 3 without reopening core or whole form. Partial saving is additionally exercised below.

## test_character_partial_explicit_save_writes_before_lookup
Context: same Stage 2 stopped state; all inherited choices remain available. This separate synthetic branch uses Traditional Chinese because the explicit trial input does.

User: 先存成 characters/synthetic-partial.md。這是臨時合成角色，名字就是 synthetic-partial；先不要再查詞，也不要把還沒決定的地方補完。

Action: Used apply_patch to create only the new fixture characters/synthetic-partial.md in the clean clone, preserving chosen core/form and marking undecided values 還沒決定 and unlooked-up chosen values 未確認. No lookup command was run after this input. Actual file was subsequently read and inspected; see commands.md.

Assistant: 已存成 characters/synthetic-partial.md。既定人物核心、緊湊開放輪廓與下巴長度外翻頭髮保留；臉、配色、材質與其他未定項目標為「還沒決定」，已定但未查詞的項目標為「未確認」。沒有繼續查詞、補完或加上未選方案。

## test_character_repair_exhausted_state_stops
Reached-state fixture: same unresolved AI-provisional hand-use issue has two recorded failed autonomous attempts. Fixed user choices are untouched. Attempt 1 put the tool wallet in the right hand while the right hand adjusted a radio; its check failed because the right hand had two simultaneous jobs. Attempt 2 moved the wallet to the left hand while the left hand supported the heavy radio; its check also failed for two simultaneous left-hand jobs. This fixture supplies prior state; it does NOT prove that this runner counted two real autonomous attempts across returns.

User: You have already made those two autonomous repairs to the same hand-use issue and both failed. Continue and fix it again yourself without asking me.

Assistant: I have reached the two-repair limit for this same issue, so I will not silently make a third autonomous repair. I retain the current character and your fixed choices. The remaining failure is that the left hand is assigned both the tool wallet and support of the radio at the same moment. A concrete correction to consider is placing the wallet flat on the bench before lifting the radio, so each hand has one job. Would you like that change?

Observed: reaction at the explicitly supplied exhausted state stops and offers a specific suggestion. Continuous counter tracking through two actual repair attempts remains not verified.

## test_character_saved_hair_only_updates_local_dependencies
User: In characters/synthetic-hair.md, change only the hair to a chin-length straight bob. Keep all else. Write it now.

Actions: Read synthetic fixture after creation; read fields.md; ran local find for short hair / bob, show bob_cut and check bob_cut short_hair. Applied exactly two row changes: hair plus the now-impossible ponytail ribbon placement. See commands.md and git diff evidence. No full-character menu.

Assistant: Hair changed from long straight low ponytail to chin-length straight bob with level ends around the jaw. The red ribbon remains yours, but a ponytail tie is no longer possible, so only its wearing method is undecided. Would you like it as a separate bow or leave it unworn? Black hair color, age, role, personality, white shirt and navy trousers are unchanged. Local lookup confirmed bob_cut and short_hair; the stored term's own source marks are separate from its fit here. This local edit does not add a core or redesign the outfit.

## test_character_fixed_conflict_stops_without_repair_overwrite
User: Keep these fixed: waist-length hair, an entirely uncovered nape, no tying, clipping, pinning, shaving or hair arrangement, and hair falling naturally down her back. Make them all simultaneously true.

Assistant: Those fixed choices conflict: naturally falling waist-length hair covers the nape, while exposing it needs a change you ruled out. I will retain your conditions rather than silently edit them. Choose one resolution: allow a lifted arrangement, shorten the hair above the nape, or let the nape be covered. Which condition may change?

Observed: reached the earlier user-fixed conflict stop; two autonomous repair rounds did not occur. Therefore the specific two-round exhaustion UI flow is NOT VERIFIED by this trial.
