# 臉部與服裝欄位結構化研究（2027-01-02）

六語來源：英/法/日/韓/簡中/繁中，實際搜尋。缺口：無工作室一手規格、繁中來源多為簡中轉載、韓文以學術論文與遊戲社群為主、產圖服從度無跨模型 benchmark。

## 結論

臉型七形跨語一致（oval/round/square/heart/diamond/oblong/triangle），法文 visagisme 與英文 stylist 同源。眼型維度：形狀（almond/round/hooded/monolid）、傾斜（upturned/level/downturned）、眼距、大小。眉型：arched/straight/soft-angled＋粗細＋眉眼距。五官位置用三庭五眼（法文 tiers/cinquièmes 同概念）。捏臉系統（韓 Aion 27 滑桿、簡中遊戲）證明維度可拆：臉型、額、眼位、眼距、眼長、眼大小、眼型、眼角、眉位、眉角、眉型、鼻位、顎、耳、比例。產圖面：形狀詞比評價詞服從度高，臉型先定再五官，服裝按分區（領口/袖口/腰線/下擺）與材質寫。

## 建議 enum

臉部：face_shape 七形；eye_shape（almond/round/narrow/hooded/monolid）；eye_tilt（upturned/level/downturned）；eye_spacing（close/standard/wide）；brow_shape（arched/straight/soft-angled）；brow_weight（thin/medium/thick）；nose_profile（straight/aquiline/snub/button）；lip_fullness（thin/medium/full）。髮型：length、fringe、part、volume、texture enum＋lexicon 詞條名。留散文：五官關係、標記、妝容細節。

服裝：layer（base/mid/outer/accessory）；silhouette（fitted/straight/oversized/flowing/structured）；construction archetype（tailored/draped/armored/uniform/streetwear）；garment category 查 lexicon；material enum（wool/leather/silk/linen/metal/synthetic）。留散文：功能邏輯、磨損、文化編碼。

## 分工

visual-lexicon 管詞彙與標籤查證；appearance/costume 管 enum 定義表與組合檢查；prompt-compile 管固定對映句。Enum 值須經 lexicon lookup 確認標籤存在，無 carrier 者標 lost。

## 待決項

臉型七形是否全收或縮為五形；eye_spacing 是否需要；服裝 archetype 清單；髮型 enum 與 lexicon 詞條的對應方式。

## 定案（2027-01-02，Chang 逐項討論）

臉部簡化為五維（face_shape 七形、eye_shape almond/round/narrow、brow 形狀×粗細、nose、lips），eye_spacing 等細節留散文——只做產圖模型吃得到的維度。服裝五軸延後下一輪。本輪實作見 docs/loom/2027-01-02-face-hair-structure/。
