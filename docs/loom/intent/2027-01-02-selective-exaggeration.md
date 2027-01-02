---
originator: Chang
kind: product
status: confirmed 2027-01-02
needs-design: yes — motif-expansion proposal behaviour and appearance/costume recording prose change; no existing spec covers selective exaggeration
---

# Intent: selective exaggeration

## Problem
誇張通常不是整個物件等比放大，而是只放大某個子部位或單一維度，其餘維持常規：蝴蝶結放大垂帶長度、耳部不變；帽子放大帽簷、帽冠維持頭圍。現行 motif-expansion 的診斷是尺寸先行（cue 太小就改變 salient size），容易寫出「蝴蝶結寬 1.4 倍肩寬」這種等比放大，產圖模型把耳部一起放大成巨型翅膀。克制哪些維度、載體怎麼選、紋樣用印花還是構造形式，目前都沒有規格。

## Proposed outcome
motif-expansion 改效果先行：先命名可觀察的演出效果，再選載體（子部位、單一維度、關係、縮減、深度層級），放大只是手段之一，等比放大須刻意聲明，效果已讀得出來就不放大。載體選擇用兩問（語意契合、可讀距離）。載體深度三級跨領域適用：平面標記、平面構造或疊層、立體構造，含深度預算。克制句只在被克制部位沒有自然錨點（身體貼合、分區邊界）時必填。記錄只寫一處地標三段式：身分級在 appearance 散文、服裝級在 silhouette 地標散文。維度語意表（造型／紋樣兩大組）放 motif-expansion reference 按需讀，heuristic 明標 own suggestion。決策權沿用 appearance／costume 邊界，prompt-compile 靠既有 anchor gate，不新增層。

## Acceptance
1. 蝴蝶結案例：新敘述產出的提案寫垂帶長度錨點＋耳部常規克制，不寫整體寬度倍數；舊尺寸先行寫法不再出現於診斷表。
2. 帽子案例：寬帽簷提案可省略帽冠克制句（身體貼合錨點）；紋樣案例：圖案寫明分區後可省略其餘素面克制。
3. 深度三級可表達：同一玫瑰 motif 的印花／蕾絲貼布／立體打褶三種載體在 skill 文字中可區分，立體版記錄進 silhouette 深度地標。
4. 維度語意表 reference 存在、按需讀定位明寫、效果傾向明標 own suggestion，不進 skill 本體。
5. 完整測試套件通過（既有失敗除外並明列）。

## Constraints
- skill runtime 檔案只用英文（專有名詞除外）；來源與維護依據放 docs/loom 或 docs/research。
- 未定提案（紋樣三段式進 material/trim、焦點紋樣預設構造）帶入但標明 own suggestion。
- GitHub 寫入批次：一支 branch 一次 push、一個 PR；不合併。
- 不碰 costume 實作 branch 的 clone；與 costume 實作及 PR #70 的重疊在 PR 描述註明。

## Out of scope
prompt-compile 新增保真層、costume 四軸本身、產圖後端、舊角色檔遷移。

## Open questions
- none
