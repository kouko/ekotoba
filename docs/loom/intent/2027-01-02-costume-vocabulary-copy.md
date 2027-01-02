---
originator: Chang
kind: product
status: confirmed 2027-01-02
needs-design: yes — costume-design gains its own vocabulary references and lookup order changes; appearance vocabulary copy (#70/#72) is the precedent
---

# Intent: costume vocabulary copy

## Problem
詞庫建立時假定消費者 skill 不多；character-design 拆成多個 skill 後，
各消費者用的詞類別幾乎不重疊。appearance 已先行複製臉部/髮型詞條
（#70，經 #72 合併）。costume 的四軸（layer / silhouette / category /
material，#71）已定案：category 無 enum，單品名是詞條，形狀變形
（fit / 長度 / 袖型 / 領型）是獨立詞條，狀態留散文。但詞條仍在
visual-lexicon 的 clothing 分類（4,324 筆、3,299 筆有 tag），分類
粒度與四軸錯位：wearing-state 是穿著狀態不是單品；816 筆是顏色
變體且基底詞條存在（white_shirt 之於 shirt），顏色不是 costume 軸；
詞條沒有 part 與 usual layer 標記，layer × part 矩陣選詞只能即興。

Chang 2027-01-02 定案漸進遷移：lexicon 保留母庫不動，相關詞條
複製進專業 skill、按該 skill 維度重整，skill 內為準，lexicon 之後
只做 tag 驗證與跨類別查詢。本輪做 costume，Chang 明確同意繼續
處理 clone 並完成 PR。

## Proposed outcome
- visual-lexicon 母庫不動（資料與 CLI 皆不改）。
- 有 tag 的服裝詞條複製進 costume-design references，按服裝家族群組分檔
  （head / torso / whole outfit / lower / accessories /
  details-material），part 欄標矩陣部位，每筆保留 lexicon id、多語名稱、danbooru_tag，
  並標 part、usual layer（L0–L3 設計慣例預設，非詞彙事實）、role
  （item / variant / detail / accessory / whole outfit /
  material-pattern）。變形詞條獨立成列，不做笛卡兒積。
- 不複製：無 tag 1,025 筆（編譯 lookup 本來就過不了，留母庫）；
  wearing-state 與狀態標記詞 249 筆（狀態散文，toggle 管切換）；顏色變體且基底
  詞條存在的 816 筆（顏色屬 color-design，基底詞條已複製）。
  複製 2,234 筆，排除數逐項記錄可稽核。
- 同步規則寫明：skill 內為準；母庫更新不自動流入，複製時以 id
  對照，衝突以 skill 內版本為準並記錄；lexicon 仍管 tag 驗證與
  跨類別查詢。分類修正進產生器分類表再重新產生，未分類新詞由
  產生器報告，不靜默當單品。
- costume SKILL.md 查詞順序更新：先查自有詞彙表，tag 驗證與表外
  詞彙走 visual-lexicon。

## Acceptance
1. 複製集合 = 有 tag clothing 詞條扣 wearing-state 與顏色變體
   （基底存在者），逐筆有 id、名稱、tag、part、usual layer、role；
   計數與母庫子分類總數對帳。
2. 變形詞條（cropped / oversized / sleeveless 等形狀變形）獨立成列
   標 role variant；狀態詞不在表中；顏色變體不在表中而基底在。
3. visual-lexicon 檔案零變更；同步規則（skill 內為準）寫在 skill 內。
4. 完整測試套件通過（既有失敗除外並明列）。

## Constraints
- skill 檔案英文 only（專有名詞與詞條多語名稱為資料，保留原文）；
  資料來源與研究依據放 docs/research 與 docs/loom，不進 runtime 檔案。
- GitHub 寫入批次：一支 branch 一次 push、一個 PR；不合併，等 Chang。
- usual layer 是設計慣例非詞彙事實（layer 本來就按用途指派），
  標明 origin，不冒充來源資料。
- 與 PR #73（selective exaggeration，碰 costume silhouette 地標散文）
  避開同檔：本輪不改 references/costume.md。

## Out of scope
motif 等其他 skill 的詞條複製、無 tag 1,025 筆、design/material 與
design/fashion-style（材質通名與風格詞，非 costume 單品詞彙）、
lexicon facets 標記、母庫回同步機制實作、機械隨機抽選 CLI。

## Open questions
- none（方向經 Chang 2027-01-02 定案：保留母庫、逐 skill 複製；
  本輪 costume 並明確同意處理 clone）
