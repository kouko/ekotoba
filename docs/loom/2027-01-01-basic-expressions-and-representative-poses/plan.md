# Plan: 2027-01-01-basic-expressions-and-representative-poses

intent: 2027-01-01-basic-expressions-and-representative-poses@22e85ac
spec: docs/loom/2027-01-01-basic-expressions-and-representative-poses/spec.md@53aa758
charter: 1.1

## Questions asked
- ① — what — 確認，開 PR，合併前再問我 (confirm, open PR, ask before merge)
- ② — behaviour — 拆檔＋這次一併擴充 (split impression tables into standalone half-lookup file with multiple combinations per impression; resume research to expand catalogue this round)
- ② — consequence — Resumed research round (locs construction, age/face diversity, hair-texture cases) authorized; results become catalogue entries or explicit no-source records
- ② — behaviour — expression-and-pose.md moves from character-design references to appearance-design references; character-design keeps pointer row

## Current State Evidence

- Forward: `plugin/skills/appearance-design/SKILL.md` "Methods and checks" table and "Choose and refine" — where proposals and refinement read methods today.
- Reverse: `plugin/skills/character-design/SKILL.md` "Appearance delegation" and its methods-table row — the only callers of appearance-design's design flow and check-only mode.
- Error: today's fringe/eye-spacing combination table in face-and-hair.md is marked a guess with no source; proposals can present it as if established.
- Data: ordinary character file (`templates/appearance-file.md`) — fixed section order, 4-column tables, 誰決定的 marks; expressions today live only in character-design's 表情（可省略）section.
- Boundary: this change stops at skill text + tests + README/plugin metadata; it does not touch motif-expansion, color-design, visual-lexicon, design-flow or the installed plugin cache.

## Task DAG

**W1-01 Head coordination methods in SKILL.md**  after:  acceptance: 1,2
- Files: plugin/skills/appearance-design/SKILL.md
- Test: A1 positive: head-relations; negative: unsourced-flag. A2 positive: source-status; negative: no-unverified-rules.
- Risk: method content duplication with face-and-hair.md; agent-decided to enrich existing files

**W1-02 Move expression-and-pose.md to appearance-design**  after: W1-01  acceptance: 3,4
- Files: plugin/skills/character-design/SKILL.md, plugin/skills/appearance-design/references/expression-and-pose.md
- Test: A3 positive: pointer-row; boundary: no-duplicate. A4 positive: marks-preserved; negative: no-overwrite.
- Risk: two copies drift; agent-decided to keep one copy plus a pointer

**W2-01 Update template with expression and pose rows**  after: W1-01,W1-02  acceptance: 5,6
- Files: templates/appearance-file.md
- Test: A5 positive: template-rows; boundary: old-file-read. A6 positive: text-base; negative: no-scope-creep.
- Risk: template format change could break existing files; insert rows in existing sections

**W2-02 Update fields.md to document new rows**  after: W2-01  acceptance: 5
- Files: plugin/skills/appearance-design/fields.md
- Test: A5 positive: fields-doc; boundary: old-format-doc.
- Risk: none; documentation update only

**W3-01 Create standalone impression-combinations.md catalogue**  after: W1-01  acceptance: 7
- Files: references/impression-combinations.md
- Test: A7 positive: catalogue-entries; boundary: runtime-compose.
- Risk: catalogue could become exhaustive matrix; agent-decided: bounded half-lookup

**W3-02 Resumed research feeds catalogue entries**  after: W3-01  acceptance: 8
- Files: docs/loom/research/, references/impression-combinations.md
- Test: A8 positive: research-entries; boundary: no-unverified-rules.
- Risk: research may not produce usable rules; agent-decided: explicit no-source record acceptable

## Simplicity check
- one task per module boundary — taken

## Risks
1. Method content duplication between appearance-design and face-and-hair.md — resolved by enriching existing files, not creating a compatibility matrix (agent-decided per design decision #37).
2. Expression/pose mark ambiguity — clarified in REQ-3: no identifying mark (痣/傷疤/刺青) added to expression/pose rows; 誰決定's marks follow REQ-4/REQ-5 normally (spec fix applied).
3. Research may not produce usable catalogue entries — accepted: explicit no-source record satisfies Acceptance #8.
4. Impression catalogue could expand unboundedly — guarded by research authorization constraint (Constraint #53): only locs, age/face diversity, hair-texture cases are in scope for catalogue expansion this round.