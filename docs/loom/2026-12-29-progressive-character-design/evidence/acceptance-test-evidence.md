# Progressive character design — acceptance evidence

Tried on 2026-12-29, in a clean copy of the project at 8ca9d2b.

Tester A owns behavior for Acceptance 1–5 and all UI flows. Tester B owns
Acceptance 6–7 and the focused-test contribution to Acceptance 5. All final
Acceptance verdicts are transcribed from their fragments; row 7 uses B's
explicit evidence-based reassessment, retaining the original limitation.

Original source trials ran on 1664964. Both testers later fetched the local
root, checked out exact 8ca9d2b, repeated README setup/CLI smoke and confirmed
both skill trees and focused tests byte-identical. Their current-target
addenda preserve which results were carried over. No result is inferred from
an unrun test. The complete package suite is separately recorded as passed
at 8ca9d2b; it is not duplicated by the testers.

## 1. 技能按人物與目標、整體粗案、選案發展、細化驗證四階段運作，每階段有目的、產出及前進條件。

- How tried and captured output: dialogue.md.
- Final verdict: works. Raw tester observations and commands are retained verbatim in those artifacts.

## 2. 早期方案只包含當下決策需要的資訊，詳細設定與完整角色檔延後到細化或明確要求顯示／儲存部分結果時。

- How tried and captured output: dialogue.md and boundaries.md.
- Final verdict: works. Raw tester observations and commands are retained verbatim in those artifacts.

## 3. 每階段預設提供多個整合方案，使用者可選、調整、混合或要求重提，決定後才推進；保留先前明定內容並支援針對相關決策回看。

- How tried and captured output: dialogue.md and boundaries.md.
- Final verdict: works. Raw tester observations and commands are retained verbatim in those artifacts.

## 4. 母題展開依整體與局部問題提供候選，各案兼顧人物意圖、辨識與可信度；不強制反差，設計提案與詞彙確認分開。

- How tried and captured output: motif.md.
- Final verdict: works. Raw tester observations and commands are retained verbatim in those artifacts.

## 5. 快速完成或明確委託可由 agent 推進；已有外觀、刻意普通的角色與既有角色局部修改保留相應簡化或範圍限制。

- How tried and captured output: boundaries.md, commands.md and acceptance-structure-fragment.md.
- Final verdict: works. Raw tester observations and commands are retained verbatim in those artifacts.

## 6. 四個階段可獨立修改，主入口與共用規則一致；驗證包含舊版／新版行為比較，流程符合與美感偏好分開報告。

- How tried and captured output: acceptance-structure-fragment.md.
- Final verdict: works. Raw tester observations and commands are retained verbatim in those artifacts.

## 7. 修改僅限本次技能、直接相關說明與驗證文件；既有角色檔、詞庫、安裝版本及外部來源不改動，不發布。

- How tried and captured output: acceptance-structure-fragment.md (final reassessment and target addendum).
- Final verdict: works. Raw tester observations and commands are retained verbatim in those artifacts.

## UI-flow evidence

The 18 flow rows and their captured-output anchors are preserved in
[tester A's fragment](acceptance-behavior-fragment.md). Seventeen are works;
Repair exhausted remains not verified because only the reached-state response,
not real two-round tracking, was exercised. No assembler upgrade was made.

## Re-run on 2026-12-29, at 8ca9d2b

- Setup and source equality: [tester A addendum](acceptance-current-target.md)
  and [tester B final addendum](acceptance-structure-fragment.md).
- Acceptance 1–6 behavioral/structural observations carry over for unchanged
  source; current-target smoke, setup and scope were actually re-tested.
- Acceptance 7: bounded metadata and Git-scope audit, not a universal historical
  forensic guarantee. B's final verdict works supersedes its earlier not verified.

## Other verification

[Integration](integration.md) preserves full-suite failures, prerequisite
restoration and successful checker evidence. [Adversarial session](adversary-session.md)
retains six observed attacks with no product defect and no kept program.
The new-run lookup mismatch and n=1 per version/case limit remain in
[new-run-info.md](new-run-info.md) and B's eight-assertion comparison. No
vocabulary, speed, visual-recognition or aesthetic improvement is inferred.
