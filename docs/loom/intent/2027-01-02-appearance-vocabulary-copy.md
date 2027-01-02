---
originator: Chang
kind: product
status: confirmed 2027-01-02
needs-design: yes — appearance-design gains its own vocabulary references and lookup order changes; face-hair structure precedent covers fields only
---

# Intent: appearance vocabulary copy

## Problem
詞庫建立時假定消費者 skill 不多；character-design 拆成多個 skill 後，
各消費者用的詞類別幾乎不重疊（appearance 用臉部髮型、costume 用服裝、
motif 用意象）。appearance 的臉部五維與髮型造型/配色已結構化，但詞條
仍在 visual-lexicon，分類粒度與設計維度錯位：eye_shape almond/narrow、brow
angled、nose small 無英文詞條（almond 有日文詞條）；hairstyle 449 筆角色混雜（家族/tie/marks
同一分類）、無預設長度/瀏海/tie，length_delta 與衝突檢查只能即興；
color_pattern 五型 carrier 存在但無 pattern/base/placement 標記。

研究依據：docs/research/2027-01-02-lexicon-alignment.md。原提案是詞條
加 facets 標記；Chang 2027-01-02 重新評估後改為漸進遷移：lexicon
保留母庫不動，相關詞條複製進專業 skill、按維度重整分類命名配合該
skill，skill 內為準，lexicon 之後只做 tag 驗證與跨類別查詢。本輪先做
appearance。

## Proposed outcome
- visual-lexicon 母庫不動（資料與 CLI 皆不改）。
- 臉部/髮型/髮色詞條複製進 appearance-design references，按維度重整：
  face_shape / eye_shape / brow / nose / lips / hairstyle（造型組，
  含 bangs 與 length 詞彙）/ color_pattern（配色組，含 base 色與
  placement）。每筆保留 lexicon id 溯源、多語名稱與 danbooru_tag。
- 補缺詞條：eye_shape narrow、brow angled、nose small 為 skill 內
  新增（無 lexicon id、tag 未確認不 invent）；almond 與 lips small
  母庫有日文詞條，直接複製。
- hairstyle 先做有 tag 的 185 筆，逐筆標 role
  （family/tie/mark/compound/other）與 defaults（usual_length 地標/
  bangs/tie）；其餘 264 筆無 tag 者留母庫，本輪不複製。
- 同步規則寫明：skill 內為準；母庫更新不自動流入，複製時以 id 對照，
  衝突以 skill 內版本為準並記錄；lexicon 仍管 tag 驗證與跨類別查詢。
- appearance SKILL.md 查詞順序更新：先查自有詞彙表，tag 驗證與表外
  詞彙走 visual-lexicon。

## Acceptance
1. 臉部五維每個 enum 值在 appearance 詞彙表有對應詞條（含補缺的
   narrow/angled/small nose 新增列），變體詞標明對映值。
2. hairstyle 185 筆有 tag 詞條全數複製，逐筆有 role；family 筆有
   defaults（usual_length/bangs/tie），tie/mark 筆不冒充髮型名。
3. color_pattern 五型 carrier、base 色、placement 詞彙分組標明。
4. visual-lexicon 檔案零變更；同步規則（skill 內為準）寫在 skill 內。
5. 完整測試套件通過（既有失敗除外並明列）。

## Constraints
- skill 檔案英文 only（專有名詞與詞條多語名稱為資料，保留原文）；
  資料來源與研究依據放 docs/research 與 docs/loom，不進 runtime 檔案。
- GitHub 寫入批次：一支 branch 一次 push、一個 PR；不合併，等 Chang。
- defaults 是設計慣例非詞彙事實，標明 origin，不冒充來源資料。

## Out of scope
costume/motif 等其他 skill 的詞條複製、hairstyle 無 tag 264 筆、
lexicon facets 標記、母庫回同步機制實作、服裝五軸。

## Open questions
- none（方向經 Chang 2027-01-02 定案：保留母庫、先複製 appearance）
