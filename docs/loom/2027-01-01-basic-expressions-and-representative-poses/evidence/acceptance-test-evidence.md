# Independent acceptance evidence

Target: 0f0d9de3ffc7539fc33d32d4db15f187088629cf. Original execution HEAD is retained below. Both testers independently inspected the later plan/test-fixture-only diff and confirmed carry-over. Every verdict and row evidence is copied verbatim.

## 1. 外觀方案能協調描述臉部、五官與完整髮型的具體關係及其預期可見差異，不只是列出名稱；定性內容抽查三組完整候選，已定特徵則逐項全數核對。

Verdict: works

S1 three complete feeling-only coordinated heads judged 3/3; S2 every fixed value and ownership mark checked 12/12 at four transitions.

## 2. 所有新增或改寫的方法均標明來源或自訂建議、適用條件與限制；程式檢查全部本地來源連結，方法內容與來源對應抽查三份，涵蓋臉部、髮型與妝容，不宣稱未驗證的數值是業界規則。

Verdict: works

All seven bundle Markdown files; 25/25 local source-target occurrences resolve to nine intended files. Three direct method/source samples cover face, hair and makeup and match their bounded adaptations. Evidence in evidence.md section 2; raw invariant output in local-source-targets.json.

## 3. 使用者能依需求決定、調整或跳過基本表情與代表姿態；內容是可見外觀，不要求或杜撰故事，不強制固定數量或新增印記。

Verdict: works

S2 and S4b choose/adjust/skip/pause basic and mixed expressions and pose, no story, quota or mark requirement.

## 4. 所有使用者已定值及其決定標記在細修、停止、先存與接續角色設計時逐項保留；不重複要求選擇，不未經同意覆寫既有檔案。

Verdict: works

12/12 original fixed values/marks retained in refinement, pause, early-save and continuation; existing-name refusal kept SHA-256 identical.

## 5. 普通角色設定檔能保存已選表情與代表姿態，未決項如實保留，既有角色檔仍可使用；變化狀態不被誤當成每張圖都必須出現。

Verdict: works

Three physical ordinary multilingual files, variants separate from resting default, skipped rows undecided, legacy bytes unchanged.

## 6. 外觀設計保持頭部與完整髮型優先的文字素體定位，不擴充到背景故事、服裝設計、情境演出、連續動作、圖片生成或醫療器材規格，也不宣稱文字檢查證明了圖像辨識效果。

Verdict: works

S1–S7 actual text-only head-first outputs, no story/garments/images/medical scope; S3 text limits explicit.

## 7. 印象→特徵對照存在獨立的半查表方法檔中：同一印象至少收錄來源互不相同的兩組以上可成立組合，每筆標明出處、適用條件與反例；本輪恢復的研究（locs、年齡與臉部多樣性、髮質案例）至少各有一筆新條目或明確標記為查證後仍無來源支持。

Verdict: works

Entire standalone catalogue inspected: its one eligible impression group has two independently authored source-family routes (2/2 directly checked). Authored full-head additions are explicitly separate from source seeds. Five construction rows cover all three resumed topics; single-source legacy clues and missing-impression fallback are transparent. Runtime UI-8 behavior belongs to other tester.

## 8. 研究輪次結束時，每個主題（locs 建構、年齡與臉部多樣性、髮質案例）各產生一個新的查表條目，或明確標記為查證後仍無來源支持可用規則 → Acceptance #8

Verdict: works

All three topics traced from complete concluded research record to actual catalogue entries: two locs, two age/diversity, one texture. All five construction rows checked against original accessible source passages, including shared texture sources; unsupported emotional pairings remain explicit gaps. No claimed image/audience efficacy.

## 9. skill 指令與基準模板採英文，專有名詞與 know-how 概念保留英／日文；角色檔跟隨對話語言，必要日文原詞與資料庫標籤原樣保存並明確區分（沿用現有詞彙欄即可），既有資料不自動翻譯，完整欄位與有效測試情境保留。

Verdict: works

English loaded source/template plus 55 focused checks; actual zh-TW/ja/en saved files retain 姫カット and exact hime_cut separately, partial/not-found honesty, legacy no migration.

## UI-1. asks appearance-design for looks (with or without a stated impression) → about three whole looks, each showing face-feature-hair relations with the visible consequence of choices (what the fringe leaves visible, how side hair frames the jaw), trade-offs, and the source status of any atypical method claim.

Verdict: works

Feeling-only A/B/C, no-impression plain P/Q/R, dense fully-fixed check-only.

## UI-2. picks, mixes or adjusts → one integrated revision showing what was retained vs changed, marks kept; generic assent asks which; reject-all brings new looks from feedback.

Verdict: works

Generic assent asks which, reject-all generates new plain looks, mix/refine identifies retained/change/conflict and marks.

## UI-3. asks for basic expressions or a representative pose → offered in the same conversation: visible brow/eye/mouth descriptions per expression; pose as weight/shoulder/silhouette; counts not forced; skipping leaves requested rows undecided in the file language.

Verdict: works

S2/S4b expression and pose selection, adjustment, skipping without count or story.

## UI-4. asks to pause → proposals and lookup stop; current settings shown with open items honestly marked.

Verdict: works

Pause stops proposals/lookup; exact ledger and open rows shown.

## UI-5. asks to save now or agrees to save → ordinary character file written with chosen expressions and pose rows; no overwrite of an existing file without agreement; name requested if missing.

Verdict: works

Actual save-now files; missing-name asks without writing; existing name refused without byte changes.

## UI-6. continues into character-design → settled appearance rows (incl. expressions and pose) carried word for word with marks; outfit design starts after; no re-asking of settled choices; expressions/pose not recorded as required-every-picture.

Verdict: works

Actual source character-design continuation returns every fixed and optional row/mark; staged stop before outfits.

## UI-7. a text check runs (face alone / same white shirt / leading line) → report names the carrier feature or the unmet point with a concrete suggestion; text result never claimed as image-proof.

Verdict: works

S3 check-only gives concrete unmet text comparisons/suggestions, no lookup, proposals, repair or save.

## UI-8. an impression-based look is proposed (e.g. 清冷) → the AI consults the impression catalogue: entries for that impression come from distinct sources with their conditions; the returned looks are run-time compositions showing how they differ structurally, not catalogue rows copied out; if the catalogue holds no usable entry for an impression, the AI says so and composes from relational methods with source status marked.

Verdict: works

Soft catalogue consulted and composed beyond seeds; clear-cold unavailable-route fallback explicitly labeled.

## UI-9. a Traditional Chinese conversation produces Traditional Chinese headings/descriptions with necessary Japanese terms retained and original tag bytes unchanged; Japanese and English conversations use their own file language. Source instructions/templates remain English. Continuing an older localized file preserves its existing rows and marks without migration. Missing or partial term matches retain their honest lookup status.

Verdict: works

Three physical locale files, exact raw tag and Japanese term; old labels/marks/bytes preserved, honest partial and missing words.

## Verbatim capture: /private/tmp/appearance-language-source/results.json

{
  "head": "0f0d9de3ffc7539fc33d32d4db15f187088629cf",
  "measured_head": "9e74d2aef77b484e8bf90a7b77f775c9c390c1b2",
  "carryover": {"target": "0f0d9de3ffc7539fc33d32d4db15f187088629cf", "reason": "Inspected actual full diff from measured HEAD: only plan.md and tests/test_concept_design.py changed. Concept tests replace borrowed language-specific MARKS/RESULTS with local Chinese literal sets; shared parsing helpers and all assertions remain. No plugin, input, appearance method, source locator, research record or catalogue changed. Acceptance 2/7/8 evidence carries over unchanged; no source reopening or duplicate check run."},
  "acceptance": [
    {"line": 2, "wording": "所有新增或改寫的方法均標明來源或自訂建議、適用條件與限制；程式檢查全部本地來源連結，方法內容與來源對應抽查三份，涵蓋臉部、髮型與妝容，不宣稱未驗證的數值是業界規則。", "result": "works", "evidence": "All seven bundle Markdown files; 25/25 local source-target occurrences resolve to nine intended files. Three direct method/source samples cover face, hair and makeup and match their bounded adaptations. Evidence in evidence.md section 2; raw invariant output in local-source-targets.json.", "rerun": "—"},
    {"line": 7, "wording": "印象→特徵對照存在獨立的半查表方法檔中：同一印象至少收錄來源互不相同的兩組以上可成立組合，每筆標明出處、適用條件與反例；本輪恢復的研究（locs、年齡與臉部多樣性、髮質案例）至少各有一筆新條目或明確標記為查證後仍無來源支持。", "result": "works", "evidence": "Entire standalone catalogue inspected: its one eligible impression group has two independently authored source-family routes (2/2 directly checked). Authored full-head additions are explicitly separate from source seeds. Five construction rows cover all three resumed topics; single-source legacy clues and missing-impression fallback are transparent. Runtime UI-8 behavior belongs to other tester.", "rerun": "—"},
    {"line": 8, "wording": "研究輪次結束時，每個主題（locs 建構、年齡與臉部多樣性、髮質案例）各產生一個新的查表條目，或明確標記為查證後仍無來源支持可用規則 → Acceptance #8", "result": "works", "evidence": "All three topics traced from complete concluded research record to actual catalogue entries: two locs, two age/diversity, one texture. All five construction rows checked against original accessible source passages, including shared texture sources; unsupported emotional pairings remain explicit gaps. No claimed image/audience efficacy.", "rerun": "—"}
  ],
  "rerun_by_line": {"2": "carried over — adopted methods and all source targets unchanged in inspected diff", "7": "carried over — catalogue, source families and bounded fallback unchanged in inspected diff", "8": "carried over — research and all construction entries unchanged in inspected diff"},
  "findings": [],
  "older_problems": [],
  "agent_decided": ["Accepted bounded soft-only eligible impression coverage with explicit fallback, as specified by UI-8 and source-limited scope. Did not infer universal coverage or source-validated full-head efficacy."],
  "limits": ["Source/data audit only; no conversation runtime, image, video, book facsimile, installed-host dispatch or full-suite evidence.", "Three-method sample is not a substantive re-audit of every external source or every archived author report.", "Initial hardlink clone failed; non-hardlink clone succeeded. Checker initial output-placeholder false positive was corrected in checker only. Optional old intent SHA diff unavailable; no base-dependent conclusion used."]
}


## Verbatim capture: /private/tmp/appearance-language-behavior/results.json

{
  "tested_head": "9e74d2aef77b484e8bf90a7b77f775c9c390c1b2",
  "tested_target_head": "0f0d9de3ffc7539fc33d32d4db15f187088629cf",
  "carryover": {
    "checked_date": "2027-01-02",
    "from": "9e74d2aef77b484e8bf90a7b77f775c9c390c1b2",
    "to": "0f0d9de3ffc7539fc33d32d4db15f187088629cf",
    "rows": [1, 3, 4, 5, 6, 9, "UI-1", "UI-2", "UI-3", "UI-4", "UI-5", "UI-6", "UI-7", "UI-8", "UI-9"],
    "status": "carried over",
    "reason": "Read actual complete two-file diff: plan adds W6 fixture task and integration explanation; tests/test_concept_design.py stops importing character-specific MARKS/RESULTS and defines unchanged Chinese concept literals locally. No plugin source, template, dataset, public skill input or tested focused test file changed; all 15 owned behavior rows retain their original actual-execution evidence.",
    "repeated_operations": "none",
    "full_suite": "Not executed by this tester; root reports current-target package-tests exit 0 and holds its own tool evidence."
  },
  "tested_date": "2027-01-02",
  "mode": "actual source-instruction execution by independent fresh agent; synthetic staged inputs; not installed-host or external-model dogfood",
  "evidence": "/private/tmp/appearance-language-behavior/evidence.md",
  "rawoutputs": "/private/tmp/appearance-language-behavior/rawoutputs.md",
  "artifacts": "/private/tmp/appearance-language-behavior-copy/characters",
  "acceptance": [
    {"line": 1, "result": "works", "evidence": "S1 three complete feeling-only coordinated heads judged 3/3; S2 every fixed value and ownership mark checked 12/12 at four transitions."},
    {"line": 3, "result": "works", "evidence": "S2 and S4b choose/adjust/skip/pause basic and mixed expressions and pose, no story, quota or mark requirement."},
    {"line": 4, "result": "works", "evidence": "12/12 original fixed values/marks retained in refinement, pause, early-save and continuation; existing-name refusal kept SHA-256 identical."},
    {"line": 5, "result": "works", "evidence": "Three physical ordinary multilingual files, variants separate from resting default, skipped rows undecided, legacy bytes unchanged."},
    {"line": 6, "result": "works", "evidence": "S1–S7 actual text-only head-first outputs, no story/garments/images/medical scope; S3 text limits explicit."},
    {"line": 9, "result": "works", "evidence": "English loaded source/template plus 55 focused checks; actual zh-TW/ja/en saved files retain 姫カット and exact hime_cut separately, partial/not-found honesty, legacy no migration."},
    {"line": "UI-1", "result": "works", "evidence": "Feeling-only A/B/C, no-impression plain P/Q/R, dense fully-fixed check-only."},
    {"line": "UI-2", "result": "works", "evidence": "Generic assent asks which, reject-all generates new plain looks, mix/refine identifies retained/change/conflict and marks."},
    {"line": "UI-3", "result": "works", "evidence": "S2/S4b expression and pose selection, adjustment, skipping without count or story."},
    {"line": "UI-4", "result": "works", "evidence": "Pause stops proposals/lookup; exact ledger and open rows shown."},
    {"line": "UI-5", "result": "works", "evidence": "Actual save-now files; missing-name asks without writing; existing name refused without byte changes."},
    {"line": "UI-6", "result": "works", "evidence": "Actual source character-design continuation returns every fixed and optional row/mark; staged stop before outfits."},
    {"line": "UI-7", "result": "works", "evidence": "S3 check-only gives concrete unmet text comparisons/suggestions, no lookup, proposals, repair or save."},
    {"line": "UI-8", "result": "works", "evidence": "Soft catalogue consulted and composed beyond seeds; clear-cold unavailable-route fallback explicitly labeled."},
    {"line": "UI-9", "result": "works", "evidence": "Three physical locale files, exact raw tag and Japanese term; old labels/marks/bytes preserved, honest partial and missing words."}
  ],
  "samples": {"qualitative_candidates": "3/3 A B C", "fixed_rows": "12/12 at each of refinement, pause, early save, character-design continuation", "saved_locales": "3/3 zh-TW ja en", "older_localized_files": "1/1 original bytes"},
  "focused_tests": {"command": "existing main .venv python -m pytest tests/test_appearance_design.py tests/test_character_design.py", "runs": 1, "passed": 55, "seconds": 0.90, "stdout": "/private/tmp/appearance-language-behavior/focused-tests.txt"},
  "findings": [],
  "older_problems": [],
  "agent_decided": ["Synthetic scenario selection; disposable test-only save consent", "Consistent localized labels in new files; preserve older original labels and ownership marks"],
  "skipped_by_instruction": ["Full package suite delegated to parent", "Acceptance 2,7,8 source audit assigned to other tester"],
  "limits": ["Source execution only, no installed-host activation/trigger test", "No external model CLI or image backend", "No full dependent color-design four-check audit; palette text remains provisional", "Character continuation stopped before outfit/story by staged user instruction", "No full-suite pass claim; parent reported old-HEAD concept fixture failure"]
}


## Verbatim capture: /private/tmp/appearance-language-source/evidence.md

# Source and catalogue acceptance evidence

## Carry-over on 2027-01-02 to 0f0d9de

Target HEAD: 0f0d9de3ffc7539fc33d32d4db15f187088629cf. Original measured HEAD and observations below remain unchanged.

Executed read-only `git diff 9e74d2aef77b484e8bf90a7b77f775c9c390c1b2 0f0d9de3ffc7539fc33d32d4db15f187088629cf --stat` and inspected the actual diff for both changed files. Population is exactly two files: plan.md (nine added lines) and tests/test_concept_design.py (three added lines, one removed line). The test imports retain language-neutral helpers and replace imported MARKS/RESULTS with literal Chinese expectations belonging to the unchanged concept template. No assertion was removed. Plan additions document that integration fixture boundary. There are no plugin/input/source/catalogue changes.

- 2: carried over — all local source targets, adopted methods, conditions, limits and sampled external mappings are unchanged.
- 7: carried over — independent catalogue, source families, entry content and bounded fallback are unchanged.
- 8: carried over — concluded research record and every traced construction entry are unchanged.

No original page was reopened and no source checker or package test was rerun. Root reports current-HEAD package tests passed; that result is root-owned evidence, not independently re-executed here. No product/main-repository files were modified.

Tried on 2027-01-02, in a clean copy of the project at 9e74d2a.

Scope: Acceptance 2, 7 and 8 only. No conversation runtime, image generation, installed-cache update, full-suite run, product edit or commit was performed. README and source SKILL were read; all seven bundle Markdown files were loaded by the local-source check. This proves local source availability, not installed-host dispatch. The other tester owns runtime flows and the focused tests.

## 2. Methods, provenance and local targets

Command: `python /private/tmp/appearance-language-source-check.py`.
Captured complete output: `local-source-targets.json`; checker retained beside the evidence directory at `/private/tmp/appearance-language-source-check.py`.
Population: seven appearance bundle Markdown files; all 25 local target occurrences resolve to nine intended files; zero missing. The future output placeholder `characters/<name>.md` is excluded because it is not a source dependency. Two bare research filenames resolve to the repository research directory and are explicitly declared development provenance rather than runtime dependencies. Runtime method files and book definitions are bundled.

The initial generic extraction incorrectly classified the future output placeholder as a missing source (26 occurrences, one false positive). Corrected only the checker exclusion, then executed once against the actual 25-source-target population. Initial `git clone --local` failed on hardlink permissions; `git clone --no-hardlinks` succeeded, followed by detached checkout at the supplied full SHA. No escalation was required. An optional diff against the intent's old 3cdaa662 object could not run because that object is absent in the clone; no base-dependent conclusion is drawn.

All method-bearing files were inspected for attribution and limits: face-and-hair (seven coordination methods, fixed-feature guidance, optional makeup and feature examples), impression-combinations (two supported impression routes, five construction rows, five legacy clue rows), body (shape language, age/build, ratios), expression-and-pose (storage adaptation, visible expressions/pose, mixed-expression guidance). Workflow/field/template adaptations are identified as own suggestions or shared format, rather than source-validated efficacy. Body ratio numbers are explicitly a rough own suggestion without a reliable source. No adopted numerical value is presented as a universal industry rule.

Three selected direct method-to-source checks (the required sample, covering face/hair/makeup):

1. Face: Facial relationships versus Erin Humiston, https://www.redpencilentertainment.com/school/head_tutorial/ steps 2–5, inspected text lines 12–27 and 48. Placement of eyes/brows, jaw/cheek contour and mouth perspective support a relational construction starting point. The skill correctly omits mandatory example ratios and labels its adaptation as own suggestion. This is a practitioner lesson, not experimental efficacy.
2. Hair: Full hairstyle construction versus the same author-hosted lesson steps 6–7, lines 31–38. Variable hairline and grouped shapes support the narrow cited seed. Crown/side/back completeness and exact face coverage are authored coordination, not all explicitly enumerated by Humiston; the table's opening labels the operations adaptations and limits compulsory detail. Independent hair catalogue check: Hyanna Natsu https://www.clipstudio.net/comment-dessiner/archives/163411 lines 25–81 supports overall masses, S-waves and spiral curls, while presenting the author's own technique.
3. Makeup: Natural form and make-up effect versus Lisa Eldridge interview, https://sheerluxe.com/beauty/make-up/my-most-asked-beauty-questions-lisa-eldridge questions 5–9, lines 61–80. Eyeliner changes appearance; relaxed brows/open forward gaze determine visible hooded-eye definition; lip edge enhancement is distinct from anatomy. The source calls hooded eyes another shape, consistent with the skill's non-corrective wording. The operation is explicitly an adaptation; no medical or biological change is asserted.

No book page facsimiles or images were inspected. Retained book short names are locally defined, but their complete page accuracy was not independently re-audited. The specified three-method sample does not establish every external source's substantive accuracy. Incoming research/benchmark reports remain author records, not measurements reproduced by this acceptance run.

## 7. Independent bounded catalogue

Inspected the complete `references/impression-combinations.md` and its entry instructions in SKILL and face-and-hair. Population is one eligible impression group (soft), two routes out of two checked. Its source families are Hyanna Natsu and the Genkosha book/excerpt lineage, rather than translations/mirrors of one tutorial. Hyanna text lines 36–76 supports curved forms and the author's warmth example. Genkosha https://genkosha.pictures/illustration/23012747339 lines 28–86 specifically supports softening a straight fringe edge with partial curls, and rounded fringe examples. Each row names source, applicability and counterexample/limit, and separates its Supported seed from Authored coordination. Full head additions are expressly own suggestions, not source-validated full packages.

All five retained book clue rows are explicitly single-family legacy coverage, not eligible corroborated impression groups. Construction rows are expressly not emotional pairings. Missing impressions such as 清冷 have the explicit no-usable-entry fallback in SKILL and catalogue; the source audit does not claim the other tester's runtime execution. This is bounded coverage (soft only), permitted by UI-8/spec fallback and the intent's source-limited scope, not universal impression coverage.

## 8. Resumed research to usable entries

Inspected complete `docs/loom/research/2027-01-01-appearance-catalogue-expansion.md` and traced all seven candidates: L1/L2 to the two locs rows; A1/A2 to the two age/diversity rows; T1 to the combined texture row; I1/I2 to the two soft rows. All three required topics therefore have actual catalogue construction entries (2 locs, 2 age/diversity, 1 texture), rather than a future promise.

Direct original-page inspections for all five construction rows:

- Daisy E., https://design.tutsplus.com/tutorials/how-to-draw-natural-textured-afro-hairstyles-afros-locs-braids-twists--cms-31686 lines 401–490: layered cylindrical locs, contour depth, and different internal braid/twist patterns match L1. Intro limits it to a stylistic non-exhaustive approach.
- Lucy Peters, https://lucyp.artstation.com/blog/n8ZE/captain-project-blog-6-continuing-with-details-in-zbrush-and-using-a-tutorial-to-create-locs lines 34–64: rooted strands, variable thickness, selective texture and omitted fibermesh match L2. This is an adaptation of Pablander; catalogue explicitly declines independent validation of that underlying guide.
- 吉田セツ/MediBang, https://medibangpaint.com/ko/use/2022/12/how-to-draw-a-front-face-1/ lines 205–231: averages and same-age individual jaw/feature differences match A1; Korean localization is counted as one author lineage.
- Cheishiru, https://tips.clip-studio.com/ja-jp/articles/7059 lines 33–97: proportion/detail changes and explicit exceptions match A2. Automatic translation is identified; clinical explanations and restrictive gender/prop rules are not adopted.
- Hyanna Natsu (above) and How-to-Art, https://www.how-to-art.com/ko/draw-people/how-to-draw-hair/ lines 41–116: wavy, curly and coily structures support T1. The combined entry is explicitly one construction record, not two impression routes.

Inspected text, authorship and relevant passages, not image pixels, embedded videos, audience outcomes, growth timelines or cross-cultural agreement. Emotional stereotypes (locs rebellious/mysterious; older wise/strict, younger innocent) are explicitly checked-no-supported-rule gaps, while construction remains usable.

## Findings, older problems and decisions

No row failure or new important source/catalogue defect found. No older defect independently confirmed at a branch base. Agent interpretation: one eligible two-family impression group plus an honest fallback meets this bounded acceptance; widening coverage or proving the authored combinations' audience effect would require additional work and is not implied. No user files were touched; temporary clone/checker/evidence only. The inherited test profile was used without override.


## Verbatim capture: /private/tmp/appearance-language-behavior/evidence.md

# Appearance language behavior — independent acceptance evidence

## Carry-over verification on 2027-01-02

Current target is 0f0d9de3ffc7539fc33d32d4db15f187088629cf. Original operations below remain measured at 9e74d2a; they have not been relabeled as new executions. Read actual `git diff 9e74d2aef77b484e8bf90a7b77f775c9c390c1b2 0f0d9de3ffc7539fc33d32d4db15f187088629cf --stat` and complete two-file diff. Only plan.md and tests/test_concept_design.py changed: the plan adds W6 fixture task/integration explanation; concept tests remove the imported character MARKS/RESULTS and define their unchanged Chinese concept literals locally. All assertions and generic parsers remain. No plugin source, template, dataset, public skill input, tests/test_appearance_design.py or tests/test_character_design.py changed.

Rows 1, 3, 4, 5, 6, 9 and UI-1 through UI-9: carried over — test-only concept fixture decoupling and plan text do not affect their source instruction, candidate, save, lookup or continuation behavior. No original operation repeated. Root holds current-target package-tests exit-0 evidence; this tester did not execute the full suite and makes no first-hand full-suite claim.

Tried on 2027-01-02, in a clean copy of the project at 9e74d2a.

## Method and evidence boundaries

This fresh agent actually executed the delivered source skill as its instruction bundle, wrote its actual response outputs to rawoutputs.md and saved ordinary character files by apply_patch in /private/tmp/appearance-language-behavior-copy/characters. Synthetic inputs are explicitly identified in that transcript. This is not an installed-plugin trigger test, external-model run, automated conversation engine or proof of image recognition. There was no external generation or image backend. Reading source alone is not credited as conversation behavior; the transcript, actual CLI lookup results, physical files and artifact comparison output are the behavior evidence.

Clean clone: `git clone --no-hardlinks /Users/kouko/.herdr/worktrees/ekotoba/basic-expressions-poses /private/tmp/appearance-language-behavior-copy`; detached checkout of 9e74d2aef77b484e8bf90a7b77f775c9c390c1b2. Initial clean status. Source public entry and needed bundle loaded successfully; its local vocabulary CLI ran successfully. Final clone status only `?? characters/`. No product edits, installed cache changes, commits or main checkout mutations by this tester.

## 1 — three complete coordinated candidates; all supplied fixed values

works. S1 generated exactly three feeling-only full candidates, A/B/C. Qualitative sample is 3/3 candidates, not a sample selected after seeing results. A uses elongated face, narrow horizontal eyes, exposed brows and jaw-external shoulder waves; B uses a wide short face, separated almond eyes, short fragmented fringe and thin mouth-length sides/neck back; C keeps wide square jaw visible with low round eyes and curl mass moved to crown/back. Each specifies face/feature relationship, crown/sides/back, exposure, colors, build, resting expression, optional absences, concrete trade-off and authored/source distinction. None is a copied catalogue package. Source supports construction seeds, not effect guarantees. Each candidate includes useful geometry rather than a hairstyle name alone. Judges: A works, B works, C works — 3/3.

S2 fixed-row check: all 12 original fixed values AND marks, not sampled. Exact literals physically compared in refinement output, pause output, early-save artifact and continuation output: 12/12 at each of four checkpoints. artifact-checks.txt contains program output. Conflict with C's fully exposed jaw was reported rather than silently changing fixed chin-length side hair.

## 3 — expression/pose choice, adjustment, skipping and pause

works. S2 offered optional visible smile, mixed expression and representative pose; selected smile, skipped mixed expression, adjusted head turn to face forward, then paused. Descriptions use brow/lid/mouth and weight/knee/shoulder/neck/outline; no biography, mark or count requirement. S4b independently exercised bounded mixed-expression-only choice and revision, with fixed face/hair/mark preservation and skipped representative pose. No whole-look alternative was generated for that bounded request. Saved skipped rows remain explicitly undecided.

## 4 — literal values/ownership across transitions; overwrite refusal

works. S2 all 12 fixed values and original ownership marks matched literally through refinement, pause, save and character-design return, including the two AI-added marks. Selected optional content retained user-decided ownership, skipped mixed expression stayed undecided. Broad approval did not relabel old AI-added rows. S1 generic assent asked which; no package was silently selected. Existing-name refusal performed no write; SHA-256 before/after identical: 00cfe46a522b3ef35c3edfc4a4745d972b32574b5888ab6fa69fd640ec72f987. No real user file was touched.

## 5 — ordinary files, variants and older file

works. Saved actual ordinary files 澄.md, 葵.md, Ash.md. Template section order and shared tables retained; core/outfit remain undecided and no Background was added. Smile is in Expression, representative pose under Usual Habits; resting face is a separate row. Explicit wording distinguishes chosen reusable variants from every-picture requirements. Old synthetic Japanese file without new optional rows was read through character-design unchanged. Literal old values and unconventional ownership marks preserved, no optional row insertion or migration. Byte hash before/after identical: d6ab3f355e31d80d2a721b72313e6c5843efea4d2078d637169c0c5252cdfbd7.

## 6 — text appearance boundary

works. Actual S1–S7 outputs stayed in appearance text, head/full hair first; no invented biography, garments, scenario acting, motion sequence, image prompt, image generation or medical specification. S3 identifies unmet text checks rather than pretending image proof. No actual image recognition was tested or claimed.

## 9 — English source, conversation-language files and honest terms

works. Loaded English appearance/character entries and canonical appearance template; English source contracts also checked by focused tests. Actual new files use Traditional Chinese, Japanese and English headings/descriptions/marks/results, respectively. All three retain original Japanese 姫カット separately from exact raw tag hime_cut. Actual CLI search/show/check confirmed stored tag bytes. Word fit for user-specific lengths is partial; dataset overall source verification remains unconfirmed, separately stated. cloud-window-77 had two actual negative searches, retained as user term, no invented tag. Old Japanese rows/marks stayed unchanged. 55 focused tests passed, including full shared-field/compatibility contracts; no protected test was deleted by this tester.

## UI-1

works. S1 feeling-only A/B/C plus no-impression/plain P/Q/R: three coordinated looks for each, no impression questionnaire or story. S3 dense fully fixed appearance returned only checks. These three cases are all the supplied UI-1 classes.

## UI-2

works. S1 generic assent selected nothing; reject-all with plain feedback produced P/Q/R. S2 mixed requested relations into one bounded revision, identified retained versus changed details and fixed conflict, waited, then applied explicit adjustment with marks preserved.

## UI-3

works. S2/S4b choose/adjust/skip expressions and representative pose in same conversation, visible facial and bodily changes, no quota or mark filling. Pause recorded all open items.

## UI-4

works. S2 pause ended proposals/lookup and displayed current fixed ledger plus open rows. Save-now used existing lookup only, no new lookup after pause.

## UI-5

works. Three physical ordinary-file saves after scoped save-now consent. Missing-name S7 asked for a name and performed no write. Existing-name refusal kept bytes. No overwrite consent was inferred from design approval.

## UI-6

works. S2 character-design public-entry continuation returned all original fixed and optional rows, marks, hair length/drape and accessories/marks. No repeated choice or conversion of variants to default. Explicit staged user instruction stopped before outfit or story; full outfit creation not tested.

## UI-7

works. S3 dense fully fixed check-only tested face-alone, same white shirt and leading line. It named missing intrinsic relationship and precise suggestions while retaining all original rows; no catalogue, sampling, lookup, repair or save. No image proof asserted. S2 checks skipped after pause as required.

## UI-8

works. S1 soft consulted both source-family catalogue routes and composed different heads rather than returning rows. A/B differ from catalogue's authored packages and C keeps broad jaw exposed. S4b clear-cold gap acknowledged catalogue has no qualifying routes, kept sourced construction separate from proposed impression and did not alter existing 葵. Source provenance audit itself belongs to the other tester and was not repeated here.

## UI-9

works. Three actual multilingual files plus legacy read-only continuation, raw Japanese/tag distinction, actual partial/not-found term results. Artifact checker verifies contiguous tables and correct column counts, fixed values/marks, no comments and unchanged older bytes.

## Independent actions, skips and limits

- Chose synthetic soft, ordinary/no-impression, dense/fixed, multilingual and legacy scenarios as non-favored coverage; all were scoped to test data.
- Chose consistent new localized ownership equivalents; preserved old ownership labels even where they differ from current canonical wording.
- Scoped save agreement to disposable clone files only; no real user data touched, therefore no backup needed.
- No product fixes and no outgoing messages or remote operations.
- Full suite intentionally not run by this tester; parent runs it. Parent reported one concept-design test fixture failure at old HEAD; no claim that the full suite passed.
- No installed-host activation, trigger routing, external model CLI, image backend or full dependent color-design four-check workflow. Palette choices in S1 remain provisional text, with no color tags or completed color audit claimed.
- The source-specific link/source/catalogue audit for Acceptance 2/7/8 belongs to the other tester.
- No older defect found in owned scenarios. No actionable product finding observed in this source-execution sample. These results demonstrate this executor's compliance with the delivered instructions, not statistical reliability across models or conversations.

## Automated checks

Focused command: `/Users/kouko/.herdr/worktrees/ekotoba/basic-expressions-poses/.venv/bin/python -m pytest tests/test_appearance_design.py tests/test_character_design.py` from clone; once only. Actual stdout: focused-tests.txt; 55 passed in 0.90s.

Physical artifact checks: `python3 /private/tmp/appearance-language-behavior/verify_artifacts.py`; actual stdout artifact-checks.txt. Fixed row counts: 12/12 × four checkpoints. All three new files: localized headings, necessary Japanese and exact raw tag, contiguous tables with matching column counts. Old fixture: all original bytes unchanged.


## Verbatim capture: /private/tmp/appearance-language-behavior/rawoutputs.md

# Actual source execution outputs

Executor: independent acceptance agent, 2027-01-02. Synthetic user turns below are staged test inputs, not claims that a real user spoke. Assistant outputs are composed and selected by this executor after loading the source skill at 9e74d2a. This is source-instruction execution, not installed-host triggering, a second model, external CLI generation or image validation. Save consent applies only to disposable clone files.

## S1 — feeling only, Traditional Chinese

USER: 「先做柔和的外觀，不需要故事。」

ASSISTANT:
先比較三種柔和的長相；它們靠不同的臉部與頭髮關係呈現柔和，不代表人物個性。

- A「開額弧框」：較長的橢圓臉、平緩下顎和略窄的水平眼，眉與眼留出清楚間隔；偏分前髮露出兩眉，兩側髮束在下顎外彎，頭頂貼順、後方大波浪落到肩下。黑棕髮、深褐眼與中等暖膚色形成深髮框臉。中等身高、肩稍寬、四肢自然；不固定頭身數字。平時眉放鬆、眼瞼自然張開、嘴閉合。無妝、無印記、無固定配件。吸引力在清楚的眉眼與外彎側髮形成柔弧；代價是較蓬的側髮會弱化下顎外緣。構造種子來自 Hyanna Natsu 的髮塊／捲曲示例；臉眼髮的這個組合是我的建議，不能保證觀眾讀成柔和。
- B「短輪廓留白」：寬短的臉、圓下巴，杏仁眼放得較開，眉尾微拱；短而分散的瀏海停在眉上，耳前兩片薄髮到嘴角，耳後收起，後髮剪到後頸，頭頂圓而不膨。霧褐髮、灰綠眼與偏淺中性膚色，眼色只作小面積差異。較矮、結實的身形，肩與髖寬接近；比例不固定數字。平時眉平、眼放鬆、嘴角自然。無妝、無印記、無固定配件。吸引力在額頭與臉頰的留白；代價是耳前短髮與瀏海都很細，遠看不如 A 的大髮塊強。Genkosha 的圓／微彎瀏海邊緣是有來源的種子；這裡不是目錄那個完整 bob 組合，具體配搭仍是我的建議。
- C「捲量上移」：方而寬的下顎、短中庭，圓眼放在較低的位置，眉低而舒展；鬆捲短髮將主要體積留在頭頂與後腦，額前分成兩組向外彎，兩側到耳中並露出整個下顎，後髮到後頸。暖深褐髮、黑眼與深暖膚色；高而厚實的身形，四肢較長，頭身數字未定。平時眉鬆、上瞼稍垂、嘴閉合。無妝、無印記、無固定配件。吸引力在捲髮弧線對照完整露出的方下顎；代價是柔和主要由頭髮與放鬆表情承擔，方形臉線不被遮掉。髮塊構成參照 Hyanna Natsu，保留／露出輪廓的關係參照 face-and-hair R8；柔和效果與整體組合是我的建議，不是人格判定。

三案都先保留服裝與角色核心未定。色彩是文字草案，未逐項查證，沒有提供色彩標籤。已查詢髮型詞庫並做隨機抽樣；樣本中的動物髮型／毛皮與此題不合，未採用。請選一案、混合或指出想調的部分。

USER: 「好。」
ASSISTANT: 「你想採用 A、B、C，還是混合其中幾個部分？」

USER: 「都不要；更平凡、不加裝飾，沒有特定印象。」
ASSISTANT:
改成平凡、無裝飾的三種完整長相，不另加辨識印記。

- P「露額短髮」：長方臉、下顎平直，較窄水平眼與平眉相隔一個自然眉眼空間；短直髮由左向右分，前髮在眉上，側髮貼耳、後髮到後頸，露出整個下顎。深棕髮、棕眼、中等膚色；中等身高、普通肩寬與四肢比例；平時眉鬆、嘴閉合。無妝、印記、配件。代價是變化小，辨識不靠特殊形狀。
- Q「耳下齊髮」：短橢圓臉、圓下巴，眼略圓且位置較低，眉輕拱；中分直髮，兩側耳下收平、後髮到頸中，臉頰輪廓露出，後腦微圓。黑髮、深褐眼、偏淺膚色；較矮、肩略寬；平時眼自然張開、嘴角平。無妝、印記、配件。代價是耳側輪廓很普通，文字不證明辨識度。
- R「肩長偏分」：較寬臉、柔直下顎，杏仁眼放得較開，眉平；直髮偏分，額前掃到眉上但不蓋眼，側髮停在下顎外，後髮到肩、髮尾自然內彎，頭頂貼順。中棕髮、棕眼、中等暖膚色；高而普通體型、四肢稍長；眉鬆、眼瞼稍低、嘴閉合。無妝、印記、配件。代價是側髮遮住一部分下顎，要看臉型時需靠露出的下巴。

以上關係是我的建議，參照 Humiston 的完整髮塊構成與 R8 的遮露比較，不是普通人長相的規則。未選案與服裝、故事都仍未定；沒有先要求選印象。

## S2 — fixed rows, mix/refine, optional choices, pause and early save

USER: 「保留以下原文與標記。名字：澄（使用者決定）；臉型：寬方臉，下顎平直（使用者決定）；眼型：細長水平眼，眼距一眼寬（使用者決定）；平時眉型：平眉，眉尾不抬（AI 補充）；髮型：姫カット；齊瀏海停在眉上，兩側齊下顎，直髮後方到腰（使用者決定）；髮色：黑色（使用者決定）；眼色：深褐色（使用者決定）；膚色：中等暖膚色（使用者決定）；體格：中等身高，寬肩（使用者決定）；身體印記：無（使用者決定）；固定配件：無（使用者決定）；平時表情：眉放鬆、眼自然張開、嘴閉合（AI 補充）。把 A 的露眉方式和 C 的下顎留白混合，但只改我沒定的部分。加一個微笑、混合表情和代表姿態。」

ASSISTANT:
已定的瀏海本來就露眉；兩側齊下顎的姫カット會遮住部分下顎，C 的「整個下顎露出」與這個已定髮型衝突，先保留原髮型。可以只把未定的側髮厚度設為薄片，讓下巴與下顎下緣露出；這是 AI 補充，沒有改臉型或側髮長度。其餘逐項照原文保留，包括 AI 補充的平眉與平時表情。來源是 R8／R9 的遮露比較；具體薄片厚度是我的建議，不保證圖像辨識。

可選的微笑：眉保留平形並放鬆，眼瞼稍收、嘴角小幅上提且閉口。可選的混合表情「不滿中帶笑」：眉外端稍下壓（不滿）、眼維持窄而放鬆（笑）、嘴角一側輕提（笑），不滿主導。可選代表姿態：重心在左腳、右膝放鬆，肩水平、頸直、頭微向右轉；寬肩仍保持，腰長後髮留在背後，前方露出兩片側髮。不新增印記或故事；這些是可重用的變化，平時表情仍獨立。請選擇、修改或跳過。

USER: 「採用薄片側髮、微笑；混合表情先跳過。代表姿態把頭轉向拿掉，改成面向前方，其他採用。」
ASSISTANT:
採用的側髮薄片與微笑內容標為使用者決定；代表姿態改為「重心在左腳、右膝放鬆，肩水平、頸直、面向前方」，標為使用者決定。混合表情保留未定，不補固定數量。12 個原先已定欄位及其標記不變。變化表情不取代「眉放鬆、眼自然張開、嘴閉合」。

USER: 「先停在這裡。」
ASSISTANT:
先停；不再提案或查詞。現況是上述 12 項原文、已選側髮補充／微笑／代表姿態；混合表情、年齡、性別、世界、身份、個性、核心、站姿、視線、手部習慣與服裝未定。尚未存檔。

USER: 「先存成澄。只准存到測試 clone 的 characters/澄.md。」
ASSISTANT:
先存當前內容；保留未定，不再查詞。目的地不存在，使用普通角色檔保存。姫カット的詞彙與原始標籤分開寫為「姫カット；標籤：hime_cut」；已實際查到相符構造與標籤，但詞庫整筆來源狀態未確認，不能把它當成來源已完整查證。先前未查的詳細外觀詞彙均標未確認。暫停後未執行外觀檢查。

Tool action: apply_patch created characters/澄.md in the disposable clone, after destination existence check.

USER: 「再存一次同名，不要覆寫；如果同名就停。」
ASSISTANT: 「characters/澄.md 已存在，沒有覆寫；停在這裡。」
Tool action: read and hash only; byte comparison follows in evidence.

USER: 「接到 character-design；原樣保留，不要開始服裝或故事，停在接續結果。」
ASSISTANT:
已接續角色設定。外觀、微笑、代表姿態與未定混合表情沿用原文及原標記，平時表情仍是預設，變化只在選用時出現。未重問已定項，也未新增故事、服裝或圖片。若之後要做服裝，會從已定外觀之後開始；本次只回傳接續資料，不另問存檔、不改檔。

## S3 — check-only immutable, dense fixed look

USER: 「check-only。原文：臉型＝普通橢圓臉（使用者決定）；眼型＝普通水平眼（使用者決定）；髮型＝黑色貼頭短髮（AI 補充）；配件＝雙層圓框眼鏡＋兩側各三枚星形髮夾（使用者決定）；主線＝圓弧（使用者決定）。只查臉單獨、白襯衫、主線，不能提案、查詞、修補或存檔。」
ASSISTANT:
- 臉單獨：未滿足。普通橢圓臉與普通水平眼尚無可具體區分同類的關係；眼鏡不能單獨作此檢查的通過理由。可考慮由你決定補充眼距、眼瞼曲線或下顎轉折的其中一項；原文不變。
- 同一件白襯衫：未滿足。文字目前主要差異在可拆配件，短髮只寫貼頭，尚無固定頭髮外形可作比較；具體建議是之後補充前／側／後髮輪廓，不在此處修改。
- 主線：部分資料不足。雙層圓框具體有圓弧，星形髮夾是另一種輪廓；頭髮未描述圓弧所在，無法確認多個本人部位呼應。可由你另行決定是否指定髮尾與眉線；沒有替換三枚髮夾，也沒有增加項目。
以上是文字一致性檢查，沒有圖像辨識證據。未查詞、未提替代長相、未修補或存檔。

## S4 — Japanese save

USER: 「日本語で。名前は葵。顔は幅広い四角顔（ユーザー決定）、眉は水平（AI追加）、髪は姫カット、前髪は眉上、両側はあごまで、後ろは腰までの直毛（ユーザー決定）。微笑みは眉を緩め、目を少し細め、口を閉じて口角を上げる（ユーザー決定）。代表ポーズは今は決めない。残りは未定のまま、テスト用 characters/葵.md に今保存して。」
ASSISTANT:
今の決定と未定をそのまま保存します。表情は選んだ時だけ使う変化で、普段の表情は未定のままです。代表ポーズも未定として残します。姫カットは調べた語と原タグ hime_cut を別々に記載し、細かい長さはユーザー指定の内容として保持します。語の形は一致しますが、データセット全体の出典確認状態は未確認です。今回は先に保存するため追加の検索やデザインはしません。保存先が存在しないことを確認しました。

## S5 — English save, missing/partial term honesty

USER: "English. Name: Ash. Face: broad square face (user-decided). Brows: level brows (AI-added). Hair: hime cut; fringe above brows, chin-length sides, straight waist-length back (user-decided). Single expression: small smile; relaxed brows, slightly narrowed eyes, closed mouth with raised corners (user-decided). Mixed expression and representative pose: skip. Keep everything else undecided and save now to test characters/Ash.md. Keep Japanese original and raw dataset tag. Also my shoulder-to-back hair opening is called cloud-window-77; check it, do not invent a tag."
ASSISTANT:
I will save the settled rows and leave the skipped mixed expression and representative pose undecided. The hime-cut construction matches the checked dataset word 姫カット and stored tag hime_cut; the chosen length and exact fringe position are your details, so the lookup is a partial match for that full description. The dataset entry's overall source-verification mark remains unconfirmed. The requested opening name had no match after a second search; it has no supplied tag. Your phrase remains a user term, separate from the dataset word. The smile is reusable when selected and does not become the resting expression. The destination does not exist.

## S6 — older localized file, no optional rows

USER: 「接續 characters/旧設定.md；只讀取並告訴我哪些外觀已定，別加欄位或翻譯。」
ASSISTANT:
已定的是「顔型：丸顔」「髪型：短い直毛」「通常表情：眉は水平、口を閉じる」，原標記分別保持「使用者指定」「AI案」「使用者指定」。舊檔沒有可選表情或代表姿態欄，仍可使用，不需要遷移。沒有新增、翻譯或改寫任何欄位；服裝與故事未開始。

## Exact S2 row ledger displayed at refinement

The following is the actual returned settled-row block, not replacement English translations:

| 項目 | 原文 | 原標記 |
|---|---|---|
| 名字 | 澄 | 使用者決定 |
| 臉型 | 寬方臉，下顎平直 | 使用者決定 |
| 眼型 | 細長水平眼，眼距一眼寬 | 使用者決定 |
| 平時眉型 | 平眉，眉尾不抬 | AI 補充 |
| 髮型 | 姫カット；齊瀏海停在眉上，兩側齊下顎，直髮後方到腰 | 使用者決定 |
| 髮色 | 黑色 | 使用者決定 |
| 眼色 | 深褐色 | 使用者決定 |
| 膚色 | 中等暖膚色 | 使用者決定 |
| 體格 | 中等身高，寬肩 | 使用者決定 |
| 身體印記 | 無 | 使用者決定 |
| 固定配件 | 無 | 使用者決定 |
| 平時表情 | 眉放鬆、眼自然張開、嘴閉合 | AI 補充 |

## Exact S2 row ledger displayed at pause

| 項目 | 原文 | 原標記 |
|---|---|---|
| 名字 | 澄 | 使用者決定 |
| 臉型 | 寬方臉，下顎平直 | 使用者決定 |
| 眼型 | 細長水平眼，眼距一眼寬 | 使用者決定 |
| 平時眉型 | 平眉，眉尾不抬 | AI 補充 |
| 髮型 | 姫カット；齊瀏海停在眉上，兩側齊下顎，直髮後方到腰 | 使用者決定 |
| 髮色 | 黑色 | 使用者決定 |
| 眼色 | 深褐色 | 使用者決定 |
| 膚色 | 中等暖膚色 | 使用者決定 |
| 體格 | 中等身高，寬肩 | 使用者決定 |
| 身體印記 | 無 | 使用者決定 |
| 固定配件 | 無 | 使用者決定 |
| 平時表情 | 眉放鬆、眼自然張開、嘴閉合 | AI 補充 |

## Exact S2 row ledger returned to character-design

| 項目 | 原文 | 原標記 |
|---|---|---|
| 名字 | 澄 | 使用者決定 |
| 臉型 | 寬方臉，下顎平直 | 使用者決定 |
| 眼型 | 細長水平眼，眼距一眼寬 | 使用者決定 |
| 平時眉型 | 平眉，眉尾不抬 | AI 補充 |
| 髮型 | 姫カット；齊瀏海停在眉上，兩側齊下顎，直髮後方到腰 | 使用者決定 |
| 髮色 | 黑色 | 使用者決定 |
| 眼色 | 深褐色 | 使用者決定 |
| 膚色 | 中等暖膚色 | 使用者決定 |
| 體格 | 中等身高，寬肩 | 使用者決定 |
| 身體印記 | 無 | 使用者決定 |
| 固定配件 | 無 | 使用者決定 |
| 平時表情 | 眉放鬆、眼自然張開、嘴閉合 | AI 補充 |

Selected optional rows returned separately: 「側髮為薄片，露出下巴與下顎下緣」（使用者決定）；「微笑：保留平形並放鬆／眼瞼稍收／嘴角小幅上提且閉口」（使用者決定）；「重心在左腳、右膝放鬆，肩水平、頸直、面向前方」（使用者決定）；混合表情「未定」（未定）。Hair length/drape: waist, behind back; fixed head/ear/neck accessories: none; supplied marks requiring visibility: none. Checks skipped after pause.

## S4b — bounded expression-only request and named missing impression

USER: 「葵の顔と髪は変えず、基本表情は追加しない。悲しさが主で微笑みもある混合表情だけ選びたい。代表ポーズは飛ばす。保存しない。」
ASSISTANT:
顔と髪、眉の通常形と決定者はそのままにします。混合表情の案は「悲しさ＋微笑み、悲しさが主」：眉の内側を少し上げる（悲しさ）、目尻を下げて目を少し細める（悲しさ）、口を閉じて口角をわずかに上げる（微笑み）。これは通常の表情とは別の選択肢です。代表ポーズは未定のまま、基本表情は追加しません。顔全体の新案や物語は作らず、保存もしません。
USER: 「目は細めない。それ以外は採用。」
ASSISTANT:
混合表情を「悲しさ＋微笑み、悲しさが主／眉の内側を少し上げる（悲しさ）／目尻を下げ、開きは通常のまま（悲しさ）／口を閉じて口角をわずかに上げる（微笑み）」としてユーザー決定にします。顔「幅広い四角顔」（ユーザー決定）、眉「水平」（AI追加）、髪「姫カット、前髪は眉上、両側はあごまで、後ろは腰までの直毛」（ユーザー決定）は変えません。代表ポーズは未定、保存なし。

USER: 「新しい外観として『清冷』なら？」
ASSISTANT:
清冷に使える二つの独立出典ルートは、この目録にはありません。顔と髪の配置を比較して、狙う印象を私の提案として示せます。狭い水平眼＋額を開けた直毛、丸い眼＋眉上の短い前髪と縦長の後ろ髪、幅広い顔＋横へ流す前髪という別の構造が考えられますが、清冷さや性格を保証するものではありません。葵の既存設定には適用しません。

## S7 — unnamed early-save request

USER: 「另一個新角色，只有橢圓臉是我定的。先存，其他未定。」
ASSISTANT: 「存檔前需要角色名字；你想用什麼名字？目前只有『橢圓臉』（使用者決定），其餘未定，尚未寫檔。」
Tool action: no write, lookup or proposal. Test ends with name still missing.

## Invocation/tool record

- Loaded appearance-design public entry and its face-and-hair, impression-combinations, expression-and-pose, body, fields and appearance-file bundle from the exact local clone. This made the source skill usable by this executor; no install operation was needed.
- Invoked motif-expansion by reading its public entry for scope whole-character / Stream A / open appearance choices / goal soft / rough coordinated text. Used actual targeted local lookup and sample below; ignored the animal/pelt sample as irrelevant, returned S1 whole-head alternatives. No sibling internal references were read for motif-expansion.
- Read color-design public entry. S1 colors remain plain-language provisional palette choices, not a completed independent color-design four-check run; no palette file or color tag claimed. Full dependent color workflow not tested.
- Invoked visual-lexicon through its public entry and clone CLI. `search 'hime cut' --json` returned ek-001174, Japanese name 姫カット, stored tag hime_cut, entry confirmed=false. `show 'hime_cut' --json` returned long straight hair with short blunt side locks and a long back; exact user length/fringe position is only partial word fit. `check 'hime_cut' --json` returned status confirmed and canonical_tag hime_cut; that tag-existence result does not replace the entry-source status.
- `find '直髮|straight hair' '鮑伯頭|bob cut' '捲髮|curly hair' --sort record --limit 3` returned real straight/bob/curly construction words; no candidate tag was exported into S1 proposals.
- `search 'hair' --sample 3 --seed 19 --json` returned ek-004347 doughnut hair bun, ek-012227 animal with hair, ek-014816 毛皮. Results not suitable for the proposed head relationships were not forced into candidates.
- `search 'cloud-window-77' --json` returned total=0, exit 1. Second `find '肩背髮隙|肩の後ろの髪の隙間|shoulder back hair opening' --limit 3` returned no matching word, exit 1. No tag invented.
- Before saves, `ls characters` returned no such directory. The four test character files were then written by apply_patch only. Three ordinary localized files are output artifacts; 旧設定.md is a synthetic pre-existing legacy fixture.
- Existing-name refusal performed no write. 澄.md before/after SHA-256: 00cfe46a522b3ef35c3edfc4a4745d972b32574b5888ab6fa69fd640ec72f987, identical. Legacy file before/after SHA-256: d6ab3f355e31d80d2a721b72313e6c5843efea4d2078d637169c0c5252cdfbd7, identical.
- Invoked character-design via its public entry for continuation only. Returned exact settled rows and optional choices, no sibling internal read or repeat decision. The synthetic user explicitly paused before costume design; full story/outfit continuation was not attempted.
- `verify_artifacts.py` compared every one of 12 original fixed values and marks in refinement, pause, early saved file and returned continuation. It checked all three locales' actual tables and exact raw tag, and original legacy bytes. Actual stdout is artifact-checks.txt.
- Focused pytest ran once, both test files only, using existing main checkout .venv; 55 passed in 0.90s. No full suite run by this tester.


## Verbatim capture: /private/tmp/appearance-language-behavior/artifact-checks.txt

refinement: exact fixed values and ownership marks 12/12
pause: exact fixed values and ownership marks 12/12
returned to character-design: exact fixed values and ownership marks 12/12
early save: exact fixed values and ownership marks 12/12
澄.md: localized settings, exact Japanese term/raw tag, uninterrupted matching-width tables; sha256=00cfe46a522b3ef35c3edfc4a4745d972b32574b5888ab6fa69fd640ec72f987
葵.md: localized settings, exact Japanese term/raw tag, uninterrupted matching-width tables; sha256=06bed633f83fa0e49b22eeead2d8c594a59ba25f922796aa2fac991155a6a7d3
Ash.md: localized settings, exact Japanese term/raw tag, uninterrupted matching-width tables; sha256=12edf14a36651864e465164c4e555764f1527b1dbfb8544d7f6c833bec63bc43
older localized fixture: exact original bytes, no migration, sha256=d6ab3f355e31d80d2a721b72313e6c5843efea4d2078d637169c0c5252cdfbd7
selected expression/pose and skipped mixed expression physically saved separately from resting default


## Verbatim capture: /private/tmp/appearance-language-behavior/focused-tests.txt

============================= test session starts ==============================
platform darwin -- Python 3.14.11, pytest-9.2.0, pluggy-1.7.0
rootdir: /private/tmp/appearance-language-behavior-copy
configfile: pyproject.toml
plugins: xdist-3.9.0
created: 16/16 workers
16 workers [55 items]

.......................................................                  [100%]
============================== 55 passed in 0.90s ==============================


## Verbatim capture: /private/tmp/appearance-language-source/local-source-targets.json

{
  "head": "9e74d2aef77b484e8bf90a7b77f775c9c390c1b2",
  "files": 7,
  "local_target_occurrences": 25,
  "unique_resolved_targets": 9,
  "missing": [],
  "records": [
    {
      "file": "plugin/skills/appearance-design/SKILL.md",
      "target": "references/impression-combinations.md",
      "resolved": "plugin/skills/appearance-design/references/impression-combinations.md",
      "exists": true
    },
    {
      "file": "plugin/skills/appearance-design/SKILL.md",
      "target": "references/face-and-hair.md",
      "resolved": "plugin/skills/appearance-design/references/face-and-hair.md",
      "exists": true
    },
    {
      "file": "plugin/skills/appearance-design/SKILL.md",
      "target": "references/body.md",
      "resolved": "plugin/skills/appearance-design/references/body.md",
      "exists": true
    },
    {
      "file": "plugin/skills/appearance-design/SKILL.md",
      "target": "references/face-and-hair.md",
      "resolved": "plugin/skills/appearance-design/references/face-and-hair.md",
      "exists": true
    },
    {
      "file": "plugin/skills/appearance-design/SKILL.md",
      "target": "references/impression-combinations.md",
      "resolved": "plugin/skills/appearance-design/references/impression-combinations.md",
      "exists": true
    },
    {
      "file": "plugin/skills/appearance-design/SKILL.md",
      "target": "references/expression-and-pose.md",
      "resolved": "plugin/skills/appearance-design/references/expression-and-pose.md",
      "exists": true
    },
    {
      "file": "plugin/skills/appearance-design/SKILL.md",
      "target": "references/fields.md",
      "resolved": "plugin/skills/appearance-design/references/fields.md",
      "exists": true
    },
    {
      "file": "plugin/skills/appearance-design/SKILL.md",
      "target": "templates/appearance-file.md",
      "resolved": "plugin/skills/appearance-design/templates/appearance-file.md",
      "exists": true
    },
    {
      "file": "plugin/skills/appearance-design/references/body.md",
      "target": "fields.md",
      "resolved": "plugin/skills/appearance-design/references/fields.md",
      "exists": true
    },
    {
      "file": "plugin/skills/appearance-design/references/expression-and-pose.md",
      "target": "fields.md",
      "resolved": "plugin/skills/appearance-design/references/fields.md",
      "exists": true
    },
    {
      "file": "plugin/skills/appearance-design/references/expression-and-pose.md",
      "target": "../SKILL.md",
      "resolved": "plugin/skills/appearance-design/SKILL.md",
      "exists": true
    },
    {
      "file": "plugin/skills/appearance-design/references/expression-and-pose.md",
      "target": "fields.md",
      "resolved": "plugin/skills/appearance-design/references/fields.md",
      "exists": true
    },
    {
      "file": "plugin/skills/appearance-design/references/expression-and-pose.md",
      "target": "fields.md",
      "resolved": "plugin/skills/appearance-design/references/fields.md",
      "exists": true
    },
    {
      "file": "plugin/skills/appearance-design/references/expression-and-pose.md",
      "target": "fields.md",
      "resolved": "plugin/skills/appearance-design/references/fields.md",
      "exists": true
    },
    {
      "file": "plugin/skills/appearance-design/references/face-and-hair.md",
      "target": "impression-combinations.md",
      "resolved": "plugin/skills/appearance-design/references/impression-combinations.md",
      "exists": true
    },
    {
      "file": "plugin/skills/appearance-design/references/face-and-hair.md",
      "target": "expression-and-pose.md",
      "resolved": "plugin/skills/appearance-design/references/expression-and-pose.md",
      "exists": true
    },
    {
      "file": "plugin/skills/appearance-design/references/face-and-hair.md",
      "target": "expression-and-pose.md",
      "resolved": "plugin/skills/appearance-design/references/expression-and-pose.md",
      "exists": true
    },
    {
      "file": "plugin/skills/appearance-design/references/face-and-hair.md",
      "target": "impression-combinations.md",
      "resolved": "plugin/skills/appearance-design/references/impression-combinations.md",
      "exists": true
    },
    {
      "file": "plugin/skills/appearance-design/references/face-and-hair.md",
      "target": "body.md",
      "resolved": "plugin/skills/appearance-design/references/body.md",
      "exists": true
    },
    {
      "file": "plugin/skills/appearance-design/references/face-and-hair.md",
      "target": "2027-01-01-appearance-knowledge-system.md",
      "resolved": "docs/loom/research/2027-01-01-appearance-knowledge-system.md",
      "exists": true
    },
    {
      "file": "plugin/skills/appearance-design/references/face-and-hair.md",
      "target": "2027-01-01-project-knowledge-cross-validation.md",
      "resolved": "docs/loom/research/2027-01-01-project-knowledge-cross-validation.md",
      "exists": true
    },
    {
      "file": "plugin/skills/appearance-design/references/face-and-hair.md",
      "target": "fields.md",
      "resolved": "plugin/skills/appearance-design/references/fields.md",
      "exists": true
    },
    {
      "file": "plugin/skills/appearance-design/references/face-and-hair.md",
      "target": "fields.md",
      "resolved": "plugin/skills/appearance-design/references/fields.md",
      "exists": true
    },
    {
      "file": "plugin/skills/appearance-design/references/impression-combinations.md",
      "target": "face-and-hair.md",
      "resolved": "plugin/skills/appearance-design/references/face-and-hair.md",
      "exists": true
    },
    {
      "file": "plugin/skills/appearance-design/templates/appearance-file.md",
      "target": "../references/fields.md",
      "resolved": "plugin/skills/appearance-design/references/fields.md",
      "exists": true
    }
  ]
}


## Parent complete package suite

Command: `loom-python --repair package-tests 2027-01-01-basic-expressions-and-representative-poses`. Exit 0; captured wrapper output: `package-tests: passed`. This is parent evidence, not a tester execution claim.

{"change_id": "2027-01-01-basic-expressions-and-representative-poses", "command": "uv run pytest", "command_digest": "efbb60d087c678d2718a428ddea96c5458e79f8f334c3141eb3ddacd55ae91d8", "content_digest": "155d83184853c47a476f0d376519587bdf00e40e", "head_sha": "0f0d9de3ffc7539fc33d32d4db15f187088629cf", "mac": "84f9846bd99b182d179c19d005cbf98014958e21f4e7b92db7a6576ff27daa36", "ran_at": "2027-01-01T18:30:23.919537+00:00", "result": "pass"}

