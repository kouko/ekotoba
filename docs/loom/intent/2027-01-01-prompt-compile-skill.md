---
originator: Chang
kind: product
status: confirmed 2027-01-01
needs-design: yes — new skill surface with visible prompt/mapping output, no existing spec covers compilation
---

# Intent: prompt-compile skill

## Problem
角色與設定檔是文字，生圖工具吃的是 prompt。手動轉換時身份特徵容易漂移、遺失的欄位沒人知道，標籤還可能憑記憶捏造。

## Proposed outcome
新增 prompt-compile skill：設定檔先建中間表示（identity anchors 逐字凍結、scene 可變、forbidden drift），再輸出 natural 或 danbooru-tag（Illustrious/NoobAI 家族）一種方言，附對映表逐欄標記對映／改寫／遺失。身份錨點覆蓋率 100% 才交付。預計檔案：plugin/skills/prompt-compile/ 下 SKILL.md、references 兩篇、templates 對映表，tests/test_prompt_compile.py，本 change 的 loom 文件。

## Acceptance
1. 真實形狀角色檔試跑：兩方言皆交付，身份錨點覆蓋率 100% 有紀錄。
2. 方言格式案例：natural 無 negative 欄位且排除正面改寫；danbooru-tag 無 Pony score 標籤、無 BREAK、品質標籤屬 Illustrious 家族。
3. 遺失明示案例：hex、層次順序、左右歸屬、guides-only 欄位的遺失或改寫都在對映表出現，無靜默消失。
4. 未驗證標籤明標「詞庫未收；標籤未確認」，不捏造標籤；還沒決定欄位列 open 不編譯。
5. image-generate 不在本 change 實作，skill 明文不產圖。

## Constraints
- 兩方言上限：natural 與 danbooru-tag Illustrious/NoobAI 家族。
- 研究依據為 branch 上 docs/research/ 五篇筆記。

## Out of scope
image-generate、Pony／Midjourney 方言、視覺 QA、caller hooks。

## Open questions
- none
