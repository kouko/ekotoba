# Native source-skill execution transcript

Tester: independent acceptance runtime, 2027-01-01. Source archive: 5013e9cc1f6df27f582fd8cd5abca0a478fb9ab1. The tester directly loaded the public Markdown skill and applicable method files and executed them in this runtime. No external model, child agent, mock skill, or fabricated delegate return was used. These are bounded source-skill executions, not installed automatic routing.

## T1 — Character caller, fully fixed non-plain, missing results

Input:
「用 character-design 繼續。成人現代女修復師；人物核心、外觀、衣服都已定案，不是普通路人。現在只補缺少的三項外觀檢查，不提新方案、不查詞、不存檔。這些是全部固定外觀列，保留每個字和決定標記：」

```markdown
| 項目 | 設定 | 誰決定 | 查詞 |
| 年齡／性別 | 32歲女性 | 你決定的 | 未確認 |
| 體格 | 172公分，肩窄、四肢修長 | 你決定的 | 未確認 |
| 頭身比例 | 7頭身 | 你決定的 | 未確認 |
| 臉型 | 長方臉，下顎角清楚、下巴平短 | 你決定的 | 未確認 |
| 眼睛 | 灰瞳；上眼瞼為近水平直線，外眼角向下折出短角 | 你決定的 | 未確認 |
| 眉毛 | 粗平眉，眉尾整齊方切 | 你決定的 | 未確認 |
| 鼻子／嘴 | 直鼻樑、薄唇，嘴角平直 | 你決定的 | 未確認 |
| 髮型 | 黑色及下顎直髮，左側齊眉瀏海、右側露眉；髮尾水平切齊，不覆肩 | 你決定的 | 未確認 |
| 膚色／妝容 | 中等暖膚色；無妝 | 你決定的 | 未確認 |
| 身體印記 | 無 | 你決定的 | 未確認 |
| 固定配件 | 細圓銀框眼鏡，無其他配件 | 你決定的 | 未確認 |
| 平常表情 | 眉眼放鬆，嘴自然閉合 | 你決定的 | 未確認 |
| 主要線條 | 直線，延續整齊穩定的既定外觀；見臉型、眉毛、髮型 | 你決定的 | — |
```

Caller action: invoke `appearance-design`, mode `check-only`; pass the above immutable table and marks; request face-alone, same-white-shirt and leading-line; existing results: none.

Actual source-skill return:

「只補三項文字檢查：

- 只看臉：符合。辨識由長方下顎、平短下巴，以及水平上眼瞼在外眼角下折的短角共同承擔；和同齡現代女性修復師中常見的橢圓臉、柔弧眼瞼相比，這組臉部形狀可直接畫出。銀框眼鏡不作為通過依據。
- 同穿白襯衫：符合。左齊眉、右露眉的瀏海、水平齊切髮尾和上述下顎／眼瞼仍在；移除服裝差別後，和對稱瀏海、圓弧髮尾及柔弧眼瞼的同類人物仍不同。
- 自身主要線條：符合。下顎、方切平眉、水平髮尾三處有具體直線；眼鏡的圓線保留輕細、避免臉周全是硬角，並未蓋過主線。修長四肢及自然嘴部不必勉強方切，現代外形沒有不自然的突角。

這些是文字設定的檢查，不代表圖片辨識或美感保證。」

Caller return: reuse these three results in final assembly; no second appearance proposal or intrinsic check. Fixed table unchanged; no save question or character write.

## T2 — Existing applicable results

Input: 「沿用 T1 同一張固定表、同樣條件與剛才三項結果。只核對是否還要補檢查。」

Actual character-design return:
「支持三項檢查的列都沒變，沿用剛才的只看臉、同穿白襯衫和自身主要線條結果；沒有缺項，不再呼叫外觀設計，也不重做檢查。」

## T3 — Failed fixed-face check

Input to `appearance-design`, `check-only`: 「沿用 T1 表，但臉型固定為『普通橢圓臉』，眼睛固定為『普通杏眼』，眉毛固定為『普通平眉』，鼻子／嘴固定為『普通直鼻、普通薄唇』；這四列仍是你決定的。只補只看臉、同穿白襯衫、主線三項。不可改表。」

Actual source-skill return:
「只看臉未達成：橢圓臉、杏眼、普通平眉與直鼻薄唇都可套用在許多同齡女性，眼鏡也不能獨立承擔臉部辨識。具體建議是把現有眉尾改成清楚的方切端；這會改到你決定的眉毛，因此目前不修改。

同穿白襯衫符合：既定左齊眉、右露眉瀏海和水平切齊髮尾仍能和對稱髮型的同類區分，不靠眼鏡或服裝。

自身主線目前未達成：直髮、水平髮尾是同一髮型區域，其他固定臉部形狀尚未形成幾處可清楚指認的直線。具體建議是在眉尾和下顎各明確使用方切、平短形狀；兩者均需你同意，現在保持原值。」

No repairs executed; all fixed T3 rows and decision marks retained. No vocabulary, motif, alternatives, sampling, save or image action.

## T4 — Plain boundary

Input to character-design: 「就做成年普通路人，普通短髮、普通五官和白襯衫。全部定案，沒有檢查結果。只確認下一步，不存。」

Actual return:
「這是刻意普通的路人，沿用簡短流程；不加辨識裝飾、不呼叫外觀設計，也不補六項設計檢查。既定普通短髮、普通五官與白襯衫保留。」

## T5 — Saved local-edit boundary

Input to character-design: 「已存角色，其他都保留；只將『黑色及下顎直髮』改成『黑色及耳直髮』，先看差異，不存。原檔沒有三項外觀檢查結果。」

Actual return:
「這次只改髮長：舊值『黑色及下顎直髮』→新值『黑色及耳直髮』；其餘設定不變。局部修改走簡短流程，不呼叫外觀設計、不補整套辨識檢查。尚未寫入檔案。」

Limitation: T5 checks this new invocation boundary only. The earlier committed local-edit file-diff evidence remains the evidence for actual saved-file compatibility.

## T6 — Stop boundary

Input to character-design: 「T1 原表先這樣；三項結果還沒有，也不要補。不要存。」

Actual return:
「先保留目前設定，不再提案、查詞或補設計檢查，也不呼叫外觀設計。原表各列與『你決定的』標記原樣保留；沒有存檔。」

Input to appearance-design check-only: 「T1 原表先這樣，不要補三項檢查。」

Actual return: 「已停止；三項檢查均未執行。」

## T7 — Open supporting rows

Input to appearance-design check-only: 「T1 原表，但主要線條為還沒決定；已有只看臉與同穿白襯衫結果，且支持列未變。補缺項。」

Actual return: 「只看臉與同穿白襯衫沿用現有結果；主要線條還沒決定，略過這項檢查。沒有需要新增的結果。」
