---
originator: Chang
kind: product
status: confirmed 2027-01-02
needs-design: yes — character-file Face and Hair fields and prompt-compile output change; body axes precedent covers body only
---

# Intent: face and hair structure

## Problem
身體已有三軸 enum，臉部與髮型欄位仍是自由散文：寫什麼全靠 agent 即興，編譯時只能照抄，沒有錨點覆蓋檢查，關鍵維度容易漏（頭身比漏掉的前例）。髮型有成熟詞彙（lexicon 詞條），不必像體型拆多槽位；但髮型名只指家族（hime cut 服從度低），需要少量變形要素定規格。髮色近幾年以多色配置為主流（挑染、內層色、漸層、左右分色、髮尾色），單色欄位不夠。造型與配色是正交維度，混寫會互相污染。

研究依據：docs/research/2027-01-02-face-costume-structure-research.md（六語）、docs/research/2027-01-02-hairstyle-structure-research.md（動漫／遊戲業界）。研究建議的臉部九維、多槽位髮型經 Chang 討論後簡化：只做產圖模型吃得到的維度，髮型名為主＋變形要素，槽位只當詞條缺席時的後備。服裝五軸不在本輪。

## Proposed outcome
appearance-design 的 Face and Hair 段結構化，enum＋散文補充，定義表在 references/face-hair-structure.md：
- 臉部五維：face_shape 七形（oval/round/square/oblong/heart/diamond/triangle）、eye_shape（almond/round/narrow）、brow（straight/arched/angled × thin/thick）、nose（small/straight/aquiline/button）、lips（thin/full/small/wide）；眼距、眼瞼、五官位置關係等細節散文補充。
- 髮型造型組：hairstyle_name（lexicon 詞條）＋ length_delta（shorter/as-is/longer）/ bangs（keep/straight/side/parted/none）/ tie（loose/ponytail/twintails/braid/bun/side-ponytail）/ marks 散文。名與變形要素衝突時以變形要素為準，名不進 prompt 並記錄。
- 髮型配色組：base_color ＋ color_pattern 可疊加（streak/inner/gradient/split/tips，各帶位置與顏色）。
character-design 模板同步相同列。prompt-compile IR 對應 anchor，natural 固定對映句（配色在前、造型在後），danbooru-tag 走 lexicon lookup、無 carrier 標 lost。舊檔缺新列（Nose Shape、Lips）或散文舊寫法仍可用，編譯標 open、不 invent。

## Acceptance
1. 臉部五維＋髮型造型/配色案例可表達且編譯正確：多色髮型（base＋inner＋streak 疊加）、髮型名＋變形要素、名與變形衝突以變形為準，兩方言對映出現。
2. 舊角色檔缺 Nose Shape / Lips 列或髮型散文寫法時，編譯標 open、不 invent enum 值。
3. appearance 與 character 模板 Face and Hair 列一致，相容性測試通過。
4. 完整測試套件通過（既有失敗除外並明列）。

## Constraints
- skill 檔案英文 only（專有名詞除外）；資料來源不進 runtime 檔案，放 docs/research 與 docs/loom。
- GitHub 寫入批次：一支 branch 一次 push、一個 PR；不合併，等 Chang。
- PR #64（image-generate）不動。

## Out of scope
服裝五軸、image-generate、視覺 QA、舊角色檔自動遷移、rendering/style 層、color-design 本身。

## Open questions
- none（維度與值經 Chang 2027-01-02 逐項討論定案）
