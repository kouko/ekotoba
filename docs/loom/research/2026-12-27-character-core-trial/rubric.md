# 未標示方法的文字設計檢查

你是角色設計審閱者。只讀 common.md、本 rubric.md 與 blind-candidates.json；不知道也不要猜測每組生成方法。不要讀其他輸出、label-map.json、來源方法檔、搜尋網路或派其他代理。不生圖。不修改候選。

這是創作方法小型試驗，未經人類評選，不要宣告某組品質冠軍或量化機率效果。檢查的是「這些文字實際提供哪些可執行設計」，不是模擬看見不存在的圖。

每組提出：
- core_fit：是否保留同一人物、年齡與情境；引候選id具體描述偏離，或說未見明顯偏離。
- concept_diversity：是否只是常見校服／髮型換裝，或視覺概念與物件使用確實不同；舉證兩例及重複。
- recognition_limits：哪些辨識只靠動作、道具或微小差異，不能當跨圖固定身份；注意 without_prop 欄位仍依賴道具的矛盾。
- strongest_candidate_id：選本組最值得畫出來檢查的一案，理由是大尺度外形、可見臉部細節、生活物件有用途與核心相容，綜合取捨。它不是客觀冠軍，只是機器預選。必須原樣選擇，不拼接其他案。
- reason 及 caveat：各一短段。

全體結論只回答：能否看到明顯優劣、缺什麼證據、下一個最小驗證，不使用細分數或百分比。

保存 /private/tmp/ekotoba-character-core-trial/blind-review.json，格式 {"groups":[{"label":"A", "core_fit":"...", "concept_diversity":"...", "recognition_limits":"...", "strongest_candidate_id":1,"reason":"...","caveat":"..."}],"overall":"..."}。每組約300中文字，總結約150字。最後只回路徑、選出的候選id及主要限制。
