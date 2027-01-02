# Plan: 2027-01-01-basic-expressions-and-representative-poses

intent: 2027-01-01-basic-expressions-and-representative-poses@1e8b168
spec: docs/loom/2027-01-01-basic-expressions-and-representative-poses/spec.md@4718172
charter: 1.1

## Questions asked
- ① — what — 確認，開 PR，合併前再問我 (confirm, open PR, ask before merge)
- ② — behaviour — 拆檔＋這次一併擴充 (split impression tables into standalone half-lookup file with multiple combinations per impression; resume research to expand catalogue this round)
- ② — consequence — Resumed research round (locs construction, age/face diversity, hair-texture cases) authorized; results become catalogue entries or explicit no-source records
- ② — behaviour — expression-and-pose.md moves from character-design references to appearance-design references; character-design keeps pointer row

- ①/② — language — skill 原始檔用英文（除了專有名詞跟knowhow概念可以用英文或日文）；角色檔跟隨對話語言＋必要的日文原詞＋原始標籤
- ③ — close-out — go 如果沒有問題就直接合併

## Current State Evidence

- Forward: `plugin/skills/appearance-design/SKILL.md` "Methods and checks" table and "Choose and refine" — where proposals and refinement read methods today.
- Reverse: `plugin/skills/character-design/SKILL.md` "Appearance delegation" and its methods-table row — the only callers of appearance-design's design flow and check-only mode.
- Error: today's fringe/eye-spacing combination table in face-and-hair.md is marked a guess with no source; proposals can present it as if established.
- Data: ordinary character file (`templates/appearance-file.md`) — fixed section order, 4-column tables, 誰決定的 marks; expressions today live only in character-design's 表情（可省略）section.
- Boundary: this change stops at skill text + tests + README/plugin metadata; it does not touch motif-expansion, color-design, visual-lexicon, design-flow or the installed plugin cache.

## Task DAG

**W1-01 Head coordination methods through the appearance entry**  after:  acceptance: 1,2
- Files: plugin/skills/appearance-design/SKILL.md (entry), plugin/skills/appearance-design/references/face-and-hair.md, tests/test_appearance_design.py
- Test: A1 positive: head-relations; negative: unsourced-flag. A2 positive: source-status; negative: no-unverified-rules.
- Risk: method content duplication with face-and-hair.md; agent-decided to enrich existing files

**W1-02 Adapt expression and pose ownership without story requirements**  after: W1-01  acceptance: 3,4
- Files: plugin/skills/appearance-design/SKILL.md (entry), plugin/skills/character-design/SKILL.md, plugin/skills/character-design/references/stage-02-exploration.md, plugin/skills/character-design/references/stage-03-development.md, plugin/skills/character-design/references/stage-04-refinement.md, plugin/skills/character-design/references/expression-and-pose.md → plugin/skills/appearance-design/references/expression-and-pose.md, tests/test_appearance_design.py, tests/test_character_design.py
- Test: A3 positive: pointer-row; boundary: no-duplicate. A4 positive: marks-preserved; negative: no-overwrite.
- Risk: adapt inherited biography prompts to visible optional choices; fix moved relative links and define book source short-titles; keep one method owner, delegate through its public entry

**W2-01 Save optional expressions and pose in the ordinary-file contract**  after: W1-01,W1-02  acceptance: 5,6
- Files: plugin/skills/appearance-design/templates/appearance-file.md, plugin/skills/character-design/templates/character-file.md, plugin/skills/appearance-design/references/fields.md, plugin/skills/character-design/references/fields.md, tests/test_appearance_design.py
- Test: A5 positive: template-and-field-rows; boundary: old-file-read. A6 positive: text-base; negative: no-scope-creep.
- Risk: agent-decided: templates and their field definitions are one ordinary-file contract; insert optional rows in existing sections, preserving old files and distinguishing reusable variants from defaults

**W3-01 Create standalone impression-combinations.md catalogue**  after: W1-01,W3-02  acceptance: 7
- Files: plugin/skills/appearance-design/references/impression-combinations.md, plugin/skills/appearance-design/references/face-and-hair.md, plugin/skills/appearance-design/SKILL.md (entry), tests/test_appearance_design.py
- Test: A7 positive: catalogue-entries; boundary: runtime-compose.
- Risk: catalogue could become exhaustive matrix; agent-decided: bounded half-lookup

**W3-02 Resumed research feeds catalogue entries**  after:  acceptance: 8
- Files: docs/loom/research/, plugin/skills/appearance-design/references/impression-combinations.md, tests/test_appearance_design.py
- Test: A8 positive: research-entries; boundary: no-unverified-rules.
- Risk: research may not produce usable rules; agent-decided: explicit no-source record acceptable

**W4-01 Publish matching skill documentation and release metadata**  after: W1-02,W2-01,W3-01,W3-02  acceptance: 6
- Files: README.md, README.zh-TW.md, README.ja.md, plugin/.claude-plugin/plugin.json, .claude-plugin/marketplace.json
- Test: A6 positive: documented-text-base; boundary: no-image-promise.
- Risk: agent-decided: follow existing release/version conventions only; installed caches remain untouched

**W5-01 Repair English source and localized shared-file contract**  after: W4-01  acceptance: 4,5,9
- Files: plugin/skills/appearance-design/ (entry SKILL.md), plugin/skills/character-design/SKILL.md (entry), their directly affected references/templates, tests/test_appearance_design.py, tests/test_character_design.py
- Test: A4 positive: fixed-localized-rows; negative: no-migration. A5 positive: complete-template-definitions; boundary: older-localized-file. A9 positive: English-source-localized-output; negative: exact-Japanese-term-and-tag.
- Risk: agent-decided: restore complete committed field semantics before canonical translation; preserve every applicable HEAD case, use semantic legacy compatibility without rewriting saved data, and re-run language-affected evidence

**W6-01 Keep concept-template fixtures owned by their unchanged language**  after: W5-01  acceptance: 9
- Files: tests/test_concept_design.py (test entry and fixture inputs)
- Test: A9 positive: unchanged-concept-template-states; negative: foreign-canonical-enum-coupling.
- Risk: construction-level integration fix: concept tests borrow language-specific MARKS/RESULTS from character tests; use literals independently defined by the unchanged concept template, retain every assertion and generic parsing helper

## Simplicity check
- one task per module boundary — taken

## Risks
1. Method content duplication between appearance-design and face-and-hair.md — resolved by enriching existing files, not creating a compatibility matrix (agent-decided per spec REQ-1/REQ-2).
2. Expression/pose mark ambiguity — clarified in REQ-3: no identifying mark (痣/傷疤/刺青) added to expression/pose rows; 誰決定's marks follow REQ-4/REQ-5 normally (spec fix applied).
3. Research may not produce usable catalogue entries — accepted: explicit no-source record satisfies Acceptance #8.
4. Impression catalogue could expand unboundedly — guarded by research authorization constraint (the intent Constraints and spec REQ-8): only locs, age/face diversity, hair-texture cases are in scope for catalogue expansion this round.

## Handoff repair
- Agent-decided: corrected missing and shortened paths to existing plugin locations; W1-01 owns relational method content, not duplicated entry prose. No user-visible requirement changed. W3-02 research precedes final W3-01 catalogue population; research and unrelated expression work may run independently, producer/consumer edits stay sequential. Existing protected tests: tests/test_appearance_design.py and tests/test_character_design.py; preserve all exercised stop, ownership, save and handoff cases, extending expression ownership coverage only for the confirmed change.

## Independent acceptance coverage
- Exercise three complete candidates and compare concrete face/feature/full-hair relations; check every supplied fixed value and decision mark through refinement, stop, early save and character-design continuation. Include plain, dense and no-impression briefs; reports distinguish text assessment from image evidence.
- Validate every local source target introduced or rewritten by this change. Independently inspect three method-to-source mappings covering face, hair and makeup; catalogue entries expose sourced construction separately from authored impression interpretations and counterexamples.
- Exercise expression and pose selection, skip, pause, ordinary-file save, existing-name refusal, older file continuation and variant-not-default behavior. Use the existing focused test files for structural contracts; cold acceptance owns conversation quality, not string tests.

- W1-02 caller discovery: three character stage references directly read the moved method. Migrate those callers to the same public appearance entry, preserving their story/outfit/one-picture boundaries; retaining a duplicate or crossing sibling internals would defeat the single-owner decision.
- Agent-decided: merged template rows and matching field definitions into W2-01 because they form one ordinary-file contract and must agree; removed the duplicate W2-02 task rather than temporarily publishing contradictory field guidance. Release documentation follows the existing three-language README set; plugin metadata has no version field, so no new versioning scheme is introduced.

- Handoff confirmation continuity: 2caa86d restores the canonical confirmation record and the previously answered PR-opening authorization; no Acceptance outcome changed, merge still requires a later answer, and no task retry or review episode is reset. The spec identity @53aa758 hashes the spec excluding its own confirmation line; it is a content fingerprint, not a promise that git cat-file can resolve an object.
- Shared-method clarification: current motif-expansion whole-character exploration permits early targeted vocabulary lookup and sampling; its category Mandala recipe is not a mandatory whole-character stage. The present change preserves that public contract rather than implementing the earlier session explanation literally.

## Language scope continuity
- The user directly settled source English versus conversation-language files on 2027-01-02. The earlier fixed-English-output proposal was rejected and was not written to the intent. This task implements the direct clarification, not that rejected proposal.
- The user separately authorized merge after verification; that later decision supersedes the historical ask-before-merge entry above. No review, acceptance or package-test step is skipped.
- Incoming translation patch was preserved outside the repository before repair. The 11 focused failures / 44 passes expose malformed definition tables, lost fields, inconsistent labels and test-translation errors. These defects are construction-level changes within the shared-file contract, not grounds to reduce coverage.
- The previous acceptance attempt ended at a host usage limit before returning any report. It establishes no passing rows. New language obligations require fresh acceptance of the new content; the prior source-only adversarial reading is retained only for unchanged behavior.

## Integration fixture boundary
- New integration observation on 9e74d2a: full suite returned 1 failed / 1268 passed because the unchanged Chinese concept template imported the now-English character-template MARKS/RESULTS fixtures. W5 source-contract behavior and its 55 focused cases passed. W6 owns only concept-test fixture inputs at its existing test entry; it changes no product source, language outcome or W5 case and resets no earlier retry count.
- The defect class is cross-template language-specific fixture coupling. Search covered all test_character_design imports in tests plus the changed character fixture definitions; only tests/test_concept_design.py imports MARKS/RESULTS. Generic parsers remain shared because their behavior is language-neutral. The original concept commit said marks and lookup results equal the character file. Their semantic states still agree; canonical source languages now differ, so sharing literal fixture words no longer serves that reason. Preserve each subject's exact expected data while retaining the language-neutral helpers.
