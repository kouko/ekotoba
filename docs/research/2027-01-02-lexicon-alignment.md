# Lexicon 欄位對齊設計（盤點與提案）

日期：2027-01-02。範圍：visual-lexicon 詞條結構 vs appearance-design
臉部五維、髮型造型組、髮型配色組。

> 定案註記（2027-01-02，Chang）：本筆記原提案為詞條加 facets 標記。
> 重新評估後改為漸進遷移——lexicon 保留母庫不動，相關詞條複製進
> 專業 skill、按維度重整分類命名，skill 內為準，lexicon 之後只做
> tag 驗證與跨類別查詢。理由：character-design 拆成多個 skill 後，
> 各消費者用的詞類別幾乎不重疊。第一輪先做 appearance
> （docs/loom/intent/2027-01-02-appearance-vocabulary-copy.md）。
> 盤點數字以實作時資料為準，兩處更正：eye_shape 的 round 有詞條
> （round eyes），almond/narrow 無；lips 的 thin/wide 有詞條，
> small 無（櫻桃小口為近義變體）。

## 1. 現況盤點

### 1.1 詞條結構

每筆詞條固定欄位：`id / domain / category / subcategory /
secondary_categories / names{zh,ja,en} / synonyms / descriptions /
danbooru_tag / tag_aliases / usage_count / search_forms`。
每個值帶 provenance 包裝 `{value, source, origin, confirmed_by}`。
**沒有任何欄位記錄「這個詞屬於哪個設計維度」或「預設槽位值」**；
最接近的是 subcategory（分類），但分類粒度與設計維度不一致（見下）。
CLI `show/search --json` 直接輸出詞條，新增欄位會自動暴露。

相關分類規模（visual-basics 全體 15,045 筆）：

| subcategory | 筆數 | 有 danbooru_tag | 對應設計欄位 |
|---|---:|---:|---|
| face/face-shape | 25 | 0 | face_shape |
| face/eye-shape | 107 | 89 | eye_shape（部分） |
| face/eyebrows | 47 | 18 | brow |
| face/nose | 20 | 0 | nose |
| face/mouth | 95 | 76 | lips（部分） |
| hair/hairstyle | 449 | 185 | hairstyle_name |
| hair/bangs | 71 | 51 | bangs 變形要素 |
| hair/colour | 52 | 45 | base_color / color_pattern |
| hair/length | 10 | 8 | length_delta 參照 |
| hair/texture | 93 | 41 | marks（散文） |

### 1.2 逐維度缺口

**face_shape（七形）**：七形詞條齊全（oval/round/square/oblong/
heart/diamond/triangle face，ek-015291–015297），但全無 tag、
subcategory 未確認。其餘 18 筆多為中文造型詞（瓜子臉、國字臉、
高級臉…）或無英文名，與七形是近義/文化變體關係，目前無對映，
查到也無法回填 enum。

**eye_shape（almond/round/narrow）**：**三個 enum 值都沒有詞條**。
face/eye-shape 107 筆大多是狀態/表情（closed eyes、half-closed、
symbol-shaped pupils）與傾斜詞（tsurime/tareme，屬散文補充）。
設計維度與詞庫分類在此完全錯位。

**brow（straight/arched/angled × thin/thick）**：straight、arched、
thin 詞條存在但無 tag；thick 有 tag（thick_eyebrows）；**angled
無詞條**（v-shaped_eyebrows 是表情不是靜態形）。其餘 40 筆多為
狀態（furrowed、raised）或特殊形（hikimayu、unibrow）。

**nose（small/straight/aquiline/button）**：button nose 有詞條；
straight 只有中文「直鼻」；aquiline 近義詞一串（Roman/hooked/
弓鼻）未歸一；**small 無詞條**（蒜頭鼻是反義方向）。全分類無 tag。

**lips（thin/full/small/wide）**：只有 full 有對應（thick_lips）；
thin/small/wide 無詞條。face/mouth 其餘是動作/狀態（open mouth、
parted lips），與靜態唇形維度無關。

**hairstyle_name**：449 筆是最大缺口。問題有三：
1. **角色混雜**：同一分類混了髮型家族（bob cut、hime cut）、
   tie 本身（ponytail、twintails、braid、hair bun）、marks
   （ahoge）、複合式（braided ponytail）。選到 tie 詞當 name，
   與 tie 變形要素重複或衝突，現在無標記可判。
2. **無預設值**：詞條不記 usual length / 預設瀏海 / 預設 tie，
   所以 length_delta「相對通常形」與 bangs keep 都只能靠 agent
   即興判斷，衝突檢查（變形 vs 名定義形）也無依據。
3. 僅 185/449 有 tag，其餘編譯時 lookup 必然 not found。

**bangs 變形要素（keep/straight/side/parted/none）**：hair/bangs
71 筆是細分詞彙（blunt/parted/swept/crossed/asymmetrical…），
與五值 enum 是多對一關係（blunt→straight、swept→side、
parted→parted），目前無對映表；細分詞應進 marks 散文而非取代 enum。

**color_pattern（streak/inner/gradient/split/tips）**：對齊最好的一組。
五型 carrier 詞條全有 tag：streaked_hair、colored_inner_hair、
gradient_hair、split-color_hair、colored_tips；base 色詞條齊全。
缺的是標記「哪筆是 pattern、哪筆是 base 色、哪筆是傘形詞
（two-tone/multicolored）」，以及 placement 詞彙（dyed_bangs、
colored_sidelocks、single_hair_streak 屬 placement 細分）。

**length_delta**：hair/length 10 筆是絕對地標（short/medium/long/
very long…），length_delta 是相對值；兩者之間缺「髮型名 usual
length 地標」這座橋，補上後 delta 可換算成絕對長度詞進 prompt。

## 2. 對齊設計提案

原則沿用既定分工：詞庫不搬家，lexicon 管詞彙、appearance 管
定義表、prompt-compile 管對映句。對齊 = 在詞條上加一層
**facet 標記**，讓查詞結果能直接預填設計欄位。

### 2.1 新增欄位 `facets`（可選，provenance 包裝）

```json
"facets": {
  "value": {
    "dimension": "face_shape",        // 或 eye_shape/brow/nose/lips/
                                      // hairstyle/bangs/colour/length
    "enum_value": "oval",             // 對應 enum 值；近義詞填最接近值
    "role": "family",                 // hairstyle 專用：family/tie/
                                      // bangs/texture/mark/colour-pattern
    "defaults": {                     // hairstyle family 專用
      "usual_length": "chin",         // 地標：ear/chin/shoulder/chest/waist/hip
      "bangs": "straight",
      "tie": "loose"
    },
    "defining": ["length", "bangs"]   // 哪些槽位是定義形，衝突時名退出 prompt
  },
  "source": "ekotoba", "origin": "manual", "confirmed_by": null
}
```

- 無 facet 的詞條照舊運作；facet 是加值層，不破壞既有查詢。
- `origin: manual` 區分設計判斷與來源事實；預設值是設計慣例，
  不是詞彙事實，provenance 必須誠實標。
- CLI `show/search/pool --json` 輸出 facets；appearance 查詞後
  以 defaults 預填槽位，使用者改槽位即覆寫，衝突依既有規則
  （變形為準、名退出 prompt），`defining` 讓衝突判定可機械化。

### 2.2 替代方案（不推薦）

- **對映表放 appearance skill**：詞彙知識散落兩處，costume/motif
  查不到，違反分工。
- **把相關詞條搬進 appearance**：同上，且詞庫查詢（同義詞、
  tag check）功能喪失。
- **只用 subcategory 對映**：粒度不符（eye-shape 107 筆只有
  3 筆該對映），無法承載 defaults。

## 3. 工作量分期

| 期 | 內容 | 規模 | 性質 |
|---|---|---|---|
| P0 | facets schema、CLI 輸出、驗證測試 | 程式 | loom 實作一輪 |
| P1 | 臉部五維標記＋補缺詞條（eye 三值、angled、small nose、lips 三值） | ~30 筆標記＋~8 筆新詞條 | 人工判斷為主 |
| P2 | color_pattern/base/placement 標記、bangs 多對一對映 | 52＋71 筆 | 多為機械對映 |
| P3 | hairstyle role 分類＋family defaults | 449 筆；先做有 tag 的 185 筆，其餘留無 facet | 最大宗，需逐筆判斷 usual_length/bangs/tie |

P3 是主要成本：185 筆 family defaults 每筆要定三個預設值，
無法全自動（詞條 descriptions 可輔助初判，但需人工確認，
confirmed_by 流程照 dataset 既有規則）。

## 4. 待決

1. facets 放詞條內（本提案）或獨立 sidecar 檔（dataset 更新時
   免 merge 衝突，但查詢要 join）。
2. P3 範圍：只做有 tag 的 185 筆，或全 449 筆。
3. 缺詞條（eye_shape 三值等）補進 lexicon，或只在 appearance
   定義表留 enum、不建詞條（編譯 lookup 會 not found 並標 lost）。
4. usual_length 地標粒度：六段（ear–hip）或沿用 hair/length
   既有詞（short/medium/long/very long）。
