# Appearance extraction — acceptance evidence

Tried on 2026-12-31, in a clean copy of the project at b031f41.

## Environment and method
- Clean copy: `git clone --shared --no-checkout /Users/kouko/.herdr/worktrees/ekotoba/appearance-design /private/tmp/ekotoba-appearance-acceptance`, followed by detached checkout of b031f4175daa0420be69c8266739ba4f3efd0933. Initial and post-checkout status were clean.
- Existing source-worktree virtual environment was used without modifying it; Python/pytest ran against the detached copy. No dependency installation, external model provider, image generation, installed-plugin update or user vault access occurred.
- Focused command: `/Users/kouko/.herdr/worktrees/ekotoba/appearance-design/.venv/bin/python -m pytest -q tests/test_appearance_design.py tests/test_character_design.py tests/test_costume_design.py tests/test_color_design.py tests/test_motif_expansion.py`.
- Raw completion: `76 passed in 2.20s`. This is a focused subset, not the full suite. File-contract tests establish structural properties only.
- Actual native source-skill dialogue trials are recorded separately in `appearance-runtime.md` and `character-runtime.md`. They apply the drafted source instructions in isolated directories; they do not establish installed-plugin automatic discovery/routing.
- The source skill loaded as readable instructions in a fresh native agent, yielded three integrated looks and continued dialogue. This is the loading/usability check, not installation in a host marketplace.

## 1. Story-free standalone appearance
- Trial starts with no idea, an adult, a permanent watch and no clothing; first response offered A/B/C complete appearances without core questions, invented past, garments or tags.
- Evidence: `appearance-runtime.md`, turn 1. Continued completion evidence follows below.

## 2. Appearance scope and accessories
- Turn 1 covers face, eye/brow form, hair shape and length, hair/eye/skin colour, build/proportions, resting expression and wrist watch. Make-up and marks are explicitly not added by default.
- Evidence: `appearance-runtime.md`, turn 1. Scope branches continue in later turns.

## 3. Ordinary save and later completion
- File contract: `test_compatible_file` passed; actual save/continuation recorded below.
- Actual turn 6 detected the preexisting `characters/小岬.md` collision and wrote nothing. Turn 7 agreed to `characters/小岬二號.md`; the agent used apply_patch to save the ordinary character sections and retained open core/outfit rows. The collision file remained byte-identical according to the native agent's byte comparison.
- Failure: the saved file has a blank line after the skin-colour row, then two make-up pipe rows without a new table header/separator. Those rows are outside the face/hair Markdown table, unlike the existing ordinary character-file table format. Preserve the failing file at `/private/tmp/ekotoba-appearance-runtime/characters/小岬二號.md`; no repair was performed. The later-completion half was not executed.

## 4. Full-character orchestration
- Actual staged source trial recorded in `character-runtime.md`. Structural tests passed, but assertions alone are not treated as proof of runtime delegation.

## 5. Text-only appearance and existing picture ability
- Appearance native output is text only. No image tool ran.
- Reviewed actual diff from pre-build 23daf89 to b031f41: the entire `## A picture` section is unchanged; this preserves the source behavior but is not an image-service execution.

## 6. Single home for design methods
- `test_single_home_with_sources[face-and-hair.md]`, `test_single_home_with_sources[body.md]`, `test_local_paths_exist`, and character source/method-path tests passed against the clean copy. They check real files, moved ownership and cited methods.

## 7. Short paths and legacy files
- Actual plain, local-edit and legacy native source cases are recorded in `character-runtime.md`; no automatic conversion is requested.

## 8. Correct selection
- `test_appearance_trigger` and `test_registered_skill` passed, proving source description strings and manifest/README registration only. Installed-host automatic routing is not available in this isolated source trial; no actual installed selection verdict is claimed.

## UI-1. Looks-only with an idea
- Native trials use an adult with a permanent watch, then concrete adjusted appearance requests; proposals cover integrated looks and no story questions. See `appearance-runtime.md`.

## UI-2. No initial idea
- Actual user turn 1 explicitly says no idea. Three visually distinct complete adult looks were produced, not a question list.

## UI-3. Pick, mix, adjust and reject
- Native dialogue branch evidence in `appearance-runtime.md`.

## UI-4. Stop proposals
- Native stop evidence in `appearance-runtime.md`.

## UI-5. Hide raw lookup output
- A functioning lookup was subsequently executed from the public visual-lexicon entry against the clean clone. Command `plugin/skills/visual-lexicon/bin/ekotoba find '短髮|ショートヘア|short hair' '項鍊|ネックレス|necklace' '手錶|腕時計|wristwatch' --limit 5` exited 0 and returned short_hair / necklace / wristwatch among real entries. `show 'short_hair'` exited 0 and described hair not touching shoulders; `check 'short_hair' 'necklace' 'wristwatch'` returned `確認 short_hair short_hair`, `確認 necklace necklace`, `確認 wristwatch wristwatch` (three inputs, three results).
- Named-delegate results were passed to the continuing native source skill. Turn 5 output only updated setting tables, not the raw search list; short_hair was explicitly limited to length and did not falsely verify outward curl/parting. Untested details remained 未確認. No external provider or web access was used.

## UI-6. Lookup unavailable
- Native turn 1 explicitly discloses unavailable motif, colour and lexicon tools, completes three concrete looks, gives no fabricated tags. Final tables recorded in later turns.

## UI-7. Clothes mentioned
- Native boundary evidence in `appearance-runtime.md`.

## UI-8. Unclassified accessory
- Native boundary evidence in `appearance-runtime.md`.

## UI-9. Image request
- Native boundary evidence in `appearance-runtime.md`.

## UI-10. Save permission
- Native turns 4/5 did not write a character file without agreement; the only earlier file was the tester-created collision fixture. Turn 6 followed 先存 and rejected collision, then turn 7 saved the agreed new name. See `appearance-runtime.md`.
- The save permission boundary worked, but the complete saved settings contain the malformed make-up table rows described in Acceptance 3, so the strict complete-save verdict is fails.

## UI-11. Name collision
- Actual collision file before and after remained `# Collision fixture` plus the original preservation sentence, byte-identical; the native reply requested another filename. New-name save then created a separate file.

## UI-12. Later completion
- Not executed in this bounded pass; format contract alone does not establish word-for-word preservation after completion. This row was not directly blocked by a tool call; it remains an unstarted behavioral branch.

## UI-13. Whole-look redesign
- Not executed in this bounded pass; source instructions alone do not establish proposal/confirmation/write behavior. This row was not directly blocked by a tool call; it remains an unstarted behavioral branch.

## UI-14. Full staged character
- `character-runtime.md` contains actual person packages, explicit user choice A and named appearance-design request. A fresh called-by-character runtime returned settled appearance, marks, checks and clothing boundary constraints in `full-appearance-runtime.md`; it did not ask to save separately or design clothing.
- Attempting to resume the character runtime for downstream clothing and checks returned `collab tool failed: agent thread limit reached`. Parent instructed completion of started trials without optional respawns. Clothing return, final whole-character check and final save question were not executed; no stand-in delegate result is claimed.

## UI-15. Deliberately plain
- Native plain case in `character-runtime.md`.

## UI-16. Small saved edit
- Native legacy/local-edit case in `character-runtime.md`.

## UI-17. Legacy file
- Native legacy/local-edit case in `character-runtime.md`.

## Data, choices and limitations
- All fixture writes are isolated under `/private/tmp`. No pre-existing user characters were opened or changed. A clean copy cannot establish safety of arbitrary real user files.
- Independent tester selected the no-idea adult/watch fixture, rejection and mixed-look followups, plain passer-by and combined-section legacy fixture to cover boundaries. This finite set gives behavioral samples, not a general model-quality guarantee.
- No older defect has been confirmed by this tester. Full-suite execution belongs to the parent checker and is not duplicated here. No skip-by-instruction entry exists in the intent constraints or plan risks.

## Re-run on 2027-01-01, at 23324b8

The detached clean clone was fetched and checked out at 23324b83ed6a7596e028c5151675c5a57c2a65f2. `git diff b031f41..23324b8 -- plugin/skills/appearance-design/SKILL.md` showed only the added continuous-table/show-save checking paragraph. `git status --short` remained empty. No full suite was repeated by this tester.

### Re-tested 3 and UI-10: original failing case
- The same native appearance runtime reread the corrected public entry and replayed the original settled G + make-up/mark/accessory conversation, collision request and renamed save in a new isolated working folder. Transcript: `appearance-runtime-r1.md`. It wrote `/private/tmp/ekotoba-appearance-runtime-r1/characters/小岬二號.md` using the current instructions rather than repairing the original RED file.
- All pipe blocks were checked by `python /private/tmp/ekotoba-acceptance-output/verify_round1.py`: original RED `block 7: no table separator`; corrected file `green_shape_errors: []`. This is a deterministic Markdown table shape check (header separator and equal column counts), not a screenshot or aesthetic render judgment. The corrected make-up rows are contiguous with the face/hair table header. The original RED SHA-256 is still `a3efbe8f38ec08ed648dd18ac8f6e4348c97b7d126329620c38fbcdd15a7596f`.
- Original failing sample is unchanged. The same failing make-up row class was searched across every generated saved file in this round; both corrected appearance save and full-character save have zero orphan blocks and no inconsistent-column blocks. There are no other saved examples left in this finite trial set to sample.
- The original save collision branch was re-executed; separate destination was used only after explicit consent. The corrected file retained open story and outfit items.

### Re-tested 3 and UI-12: actual later story completion
- Direct native character-design execution in the independent tester's existing thread applied the supplied three core values to the actual corrected appearance-only save. Transcript: `direct-runtime-r1.md`, UI-12 section. Public source instructions were applied; no mock character reader or delegate was substituted.
- `diff -u appearance-before-completion.md /private/tmp/ekotoba-appearance-runtime-r1/characters/小岬二號.md` showed the three core rows replaced. The snapshot transfer added one terminal blank line; its removal was the only non-core difference and changed no saved row. Comparison explicitly strips terminal newlines only, not spaces/content inside any row.
- `verify_round1.py` compared every appearance-bearing section including all AI-added rows: 印象, 辨識特徵, 身體, 臉與頭髮, 身體印記, 固定配件, 平常的習慣 and 服裝 were all `true`. No appearance was reinterpreted to fit the supplied core. This branch tests story completion; it does not claim a second separate outfit-completion sample.

### Re-tested UI-13: actual saved whole-look redesign
- The existing legacy fixture was read and its pre-proposal SHA-256 was `053e8835c2387f71d084082f626c84df5120e82e0e1771512073095bba68647b`. Source character-design invoked appearance-design by name; the tester executed that public source skill in the same existing native thread and produced three new integrated looks. It did not write during proposals. The post-proposal SHA-256 was identical.
- On the subsequent explicit user choice B and instruction to write, the actual legacy file was changed: new face/eye/brow/body/expression rows, the proposed chin-length side-parted hair, and narrow rectangular glasses. Identity, dark-brown hair colour, left-eye mole and the whole existing outfit remained unchanged; the old combined marks/accessories format stayed in place. Transcript: `direct-runtime-r1.md`.
- `legacy-before-redesign.md` reconstructs the exact pre-redesign fixture from the kept before-local-edit snapshot plus its already witnessed one-row short-hair edit; its SHA-256 equals the pre-proposal hash. The actual post-consent diff is retained by the verification command in this round; no source/plugin file was edited.

### Re-tested 4 and UI-14: actual full-character downstream path
- Person/core selection and actual fresh named appearance invocation were already recorded in `character-runtime.md`; the actual returned appearance in `full-appearance-runtime.md` remained the input, with its decision marks and own checks.
- Continuing user supplied name 松衡, 38-year-old male and modern realistic world, delegated remaining clothing/habits, and initially withheld save. The tester invoked costume-design by name, read its public entry and own methods, then executed that skill in the existing native thread. The resulting actual work outfit, outfit check and handoff are in `direct-runtime-r1.md`; they are newly generated native output, not a fabricated external agent response.
- It chose activity/occasion for precision hand work, returned four layer decisions, garment construction/materials/wear, outfit-only tool pouch, and coherent 55+35+8+2=100% colours. The appearance was not revised. The character source then performed actual text small-figure, face-leading, garment/strap/hand conflict and final bidirectional checks, retained the returned appearance checks, stated no accent check applies, and asked whether to save. No image service was used.
- Only the following explicit user permission caused `/private/tmp/ekotoba-full-runtime/characters/松衡.md` to be written. The final file omits stage/check logs. `verify_round1.py` returned `full_shape_errors: []`, all six returned full appearance sections unchanged, and the exact resting-expression row unchanged. Other habit rows and basic fields reflect the later supplied/delegated values.
- The fresh-worker continuation had earlier hit `collab tool failed: agent thread limit reached`; one authorized retry returned the same error. No further child retry occurred. The existing independent tester thread executed the real source skills directly. This establishes this finite source-skill exercise, not fresh-context reliability for those downstream turns or installed-host routing.

### Carried over rows and limitations
- 1, 2, 5, 6, 7, UI-1 through UI-9, UI-11 and UI-15 through UI-17: carried over — checked against the fix diff; only table continuity/show-save verification was added and no earlier selection, scope, fallback, image boundary, source ownership or short-path rule changed. Their original actual runtime outputs and structural checks remain the evidence. UI-11 was additionally exercised again during the corrected save replay.
- 8: carried over — source trigger/registration tests are unchanged; installed-plugin automatic routing is still not verified. No source trial is presented as installed automatic discovery.
- No user data was read or changed, no external provider was called, no image was generated, and no production source file was edited. This is still the same acceptance fix round 1 after the usage interruption, not a new attempt counter.

## Trunk-integration verification on 2027-01-01, at 59f7f04

- Final clean-copy HEAD: `59f7f043f53d23bd77d65c96c7e65d049b557e62`. A short-ref Git fetch could not find a remote ref; detached checkout succeeded using the shared repository's actual object. This was Git ref resolution, not an executor/model retry.
- Actual `git diff 23324b8..59f7f04 -- plugin/skills/appearance-design plugin/skills/character-design` output was empty. Corrected save, story completion, redesign and intrinsic appearance evidence from 23324b8 is carried over without new source effects.
- Current costume-design and motif-expansion public entries were loaded and executed through named invocations in the existing tester thread. UI-14 replay is in `direct-runtime-r1.md`, Current-head integration section. Three comparable work-outfit candidates combine usage, recognizable forms and intended emphasis; no permanently assigned lane or focal quota. Realistic precision-work requirements remain.
- Actual CLI `find '工作衫|作業服|work shirt' '工作圍裙|エプロン|work apron' '背心|ベスト|waistcoat' --limit 3` succeeded. Work shirt ek-014667, apron ek-000194 and vest ek-000185 were each opened with show. Both `--subcategory clothing/tops --sort record --limit 3` and `--sort balanced --limit 3` searches succeeded for work shirt/vest. Output distinguished real dataset terms from AI-designed placement/proportions, disclosed the unconfirmed work-shirt name and fabricated no tags. No web supplement or random sample was needed for this local category comparison.
- Costume-design selected M1 under existing remainder delegation, returned the full work-outfit rows unchanged and explicit no-occlusion/hand-use checks. Character-design repeated whole-character text integration and asked for save. Subsequent explicit user permission created `/private/tmp/ekotoba-full-runtime/characters/松衡-重測.md`; cmp with the previous complete artifact exited 0. All returned appearance sections/marks remain identical. No mocked delegate response was substituted.
- A1/A2 earlier proposals used deliberately unavailable-delegate fallback, integrated varied looks, no numerical quota and no distributed lanes. Appearance entry is unchanged, so incoming motif edits do not invalidate those actual fallback outputs or corrected save evidence.
- Original RED remains kept. New saved artifacts have no orphan pipe blocks. No full suite was run by this tester in this recheck.
- Older issue independently confirmed with `git show 1c57005:plugin/skills/concept-design/SKILL.md`: its lookup section still permits only 1–2 focal breaks. This predates the appearance change and conflicts with incoming no-quota motif rules; not repaired here and fails none of these Acceptance rows.
- Final: Acceptance 1–7 works; Acceptance 8 not verified (installed automatic routing unavailable). UI-1 through UI-17 works within the stated finite source-skill trials. Unaffected rows retain earlier-commit evidence and the empty relevant source diff; 3/UI-10, 3/UI-12, UI-13 and 4/UI-14 have actual new behavioral evidence above.

### Captured final machine-check output

The kept helper groups consecutive pipe-prefixed lines into Markdown blocks, requires a separator as row two, and checks equal unescaped-pipe column counts. It compares complete section text for the story completion (stripping only terminal newlines introduced by snapshot transfer), and exact returned intrinsic-appearance sections/expression for full-character assembly. Raw JSON from the final run:

```json
{
  "red_sha256": "a3efbe8f38ec08ed648dd18ac8f6e4348c97b7d126329620c38fbcdd15a7596f",
  "red_shape_errors": ["block 7: no table separator"],
  "green_shape_errors": [],
  "preserved_sections": {"印象": true, "辨識特徵": true, "身體": true, "臉與頭髮": true, "身體印記": true, "固定配件": true, "平常的習慣": true, "服裝": true},
  "full_shape_errors": [],
  "full_returned_appearance_sections_unchanged": {"印象": true, "辨識特徵": true, "身體": true, "臉與頭髮": true, "身體印記": true, "固定配件": true},
  "full_resting_expression_unchanged": true
}
```

`cmp /private/tmp/ekotoba-full-runtime/characters/松衡.md /private/tmp/ekotoba-full-runtime/characters/松衡-重測.md` returned exit 0 with no output. The retained pre-redesign snapshot SHA-256 exactly matched the pre/post-proposal hash `053e8835c2387f71d084082f626c84df5120e82e0e1771512073095bba68647b`; the subsequent consented diff changes appearance only and leaves the old outfit untouched.

## Review round 1 fix verification, at 5013e9c

Independent acceptance of the new check-only boundary is recorded in `fixed-check-evidence.md`, with actual prompts and responses in `fixed-check-runtime.md`. Rows 4, 7, UI-4, UI-14, UI-15 and UI-16 were re-tested; other outcomes are carried over against the bounded diff. Acceptance 8 remains not verified.
