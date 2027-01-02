---
originator: Chang
kind: product
status: confirmed 2027-01-02
needs-design: yes — character-file Body fields and prompt-compile output change; no existing spec covers body proportion axes
---

# Intent: body three axes

## Problem
設定檔沒有頭身比欄位，編譯時比例資訊漏掉，產圖往 Q 版漂移。外觀年齡、頭身比例、身體剪影形狀是三個互相牽動但不同的軸，模型預設把它們綁死（低頭身＝小孩＝Q 版），少寫一欄就用預設補錯方向。正常比例的低頭身成人與 Q 版目前無法區分表達。rendering 是畫風、不算體型，不進身體資料（Chang 2027-01-02 定案）。

## Proposed outcome
appearance-design 的 Body 段新增三個 enum 欄位加散文補充：apparent_age（child/teen/young-adult/adult/middle-aged/elder）、proportion（chibi 2-3/compact 4-5.5/stylized 5.5-6.5/realistic-adult 6.5-7.5/elongated 8+）、body_shape（trapezoid/inverted-triangle/rectangle/triangle/oval/hourglass，男女共用，肩腰臀關係定義，胖瘦肌肉量散文補充）。enum 定義表在 appearance-design references/body-axes.md，含年齡頭身基準帶與組合檢查（偏離須記錄刻意或填錯）。character-design 模板同步相同列以維持檔案相容。prompt-compile 的 IR 對應三個 anchor，兩方言各有固定對映句；舊角色檔缺欄位時編譯標 open、不 invent。預計檔案：appearance-design 與 character-design 的模板與 fields 定義、appearance body.md、prompt-compile SKILL.md 與 references、tests、本 change 的 loom 文件。

## Acceptance
1. 三軸組合案例可表達且編譯正確：矮壯成人（adult＋compact＋inverted-triangle，偏離基準記錄刻意）、早熟高挑（teen＋realistic-adult＋trapezoid）、Q 版（adult＋chibi＋rectangle），兩方言對映句皆出現。
2. 舊角色檔缺三欄位時，編譯標 open、不 invent 任何一軸的值。
3. appearance 與 character 模板 Body 列一致，相容性測試通過。
4. 完整測試套件通過（既有失敗除外並明列）。

## Constraints
- skill 檔案英文 only（專有名詞除外）；資料來源不進 runtime 檔案，放 docs/loom。
- GitHub 寫入批次：一支 branch 一次 push、一個 PR；不合併。
- PR #64（image-generate）不動。

## Out of scope
image-generate、視覺 QA、舊角色檔自動遷移、rendering/style 層、Build 散文欄位本身。

## Open questions
- none
