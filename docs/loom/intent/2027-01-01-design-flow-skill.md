# Intent: design-flow skill（loom 重走）

originator: kouko
kind: product
status: confirmed 2027-01-01
needs-design: yes — skill 行為多狀態（五閘門），無既有 spec 覆蓋

## Problem
design-flow 已直接實作合併（PR #55），未走 loom 流程，迭代（#56 hooks、#57 description）是否有效無從判斷。

## Proposed outcome
依 loom 站序重走：intent → spec → plan → build（驗收案例驅動修正）→ closing review（獨立 acceptance + reviewer）→ ship（新 PR，不合併）。產出可判斷效果的驗收證據。

## Acceptance
1. 觸發判斷案例（該觸發／不該觸發）逐案判定與 skill 預期一致，矛盾處修正或記錄。
2. 閘門 verdict 案例（PASS/CONCERNS/FAIL、沉默規則）判定明確。
3. Brief 成功判準可查核性案例能區分可查核與形容詞判準。
4. 獨立 reviewer 無未解 fatal/important。
5. Loom 文件（intent/spec/plan/驗收報告）隨 PR 交付；#56、#57 不動；不合併 main。

## Constraints
- caller hooks（#56）不在範圍。
- merge 由 kouko 決定。

## Out of scope
- 其他 skill 的修改、產圖、adapter。

## Open questions
- none
