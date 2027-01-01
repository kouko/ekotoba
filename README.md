# ekotoba（絵詞）

用中文、日文或英文查視覺詞彙，找到圖像生成要用的英文說法和 Danbooru 標籤。
也可以只描述外觀，例如「很不屑的眼神」。
另外可以用對話設計角色，存成能重複使用的文字設定；也可以把一句畫面想法，發展成一張圖的完整文字設定。

內容是一個 Claude Code plugin，包含：

- **資料集**：每個欄位都標明來源，分成三個領域：
  - 「基礎視覺」共 15,045 筆詞彙，分成 17 類，包含畫風、構圖、打光、設計、服裝、髮型、色名和配色組合。
  - 「視覺創作者」共 1,373 位創作者，說明作品看得見的特徵。
  - 「角色典型」共 1627 筆典型，是觀眾熟悉的人物類型，例如蛇蠍美人，依 15 種文化來源分類，記錄個性與行為、常見樣子、可以改的部分，
    以及故事作用與觀眾預期。女僕這類既是職業又是典型的詞，兩邊都查得到，是同一筆。
- **查詢指令** `ekotoba`：只需要 Python 3.9 或更新版本，不需要網路。
- **`visual-lexicon` skill**：讓 agent 用上面兩者回答問題。兩者都在它的資料夾 `plugin/skills/visual-lexicon/` 中，
  只複製這個資料夾也能查詢。
- **`character-design` skill**：先定人物與魅力，再由 `appearance-design` 定案外觀，接著由 `costume-design` 設計服裝，最後做整體檢查；
  每階段先提整合方案，等你選擇或調整後再前進，明確委託或要求快速完成時才自行推進。
  細化定案後用 `visual-lexicon` 查詢詞彙與標籤；你同意後才存檔，位置是目前資料夾的 `characters/<名字>.md`。
- **[`appearance-design`](plugin/skills/appearance-design/SKILL.md) skill**：只設計人物的長相與體型，不需要故事，也不設計服裝；
  涵蓋臉與五官、髮型與髮瞳膚色、妝容、身體印記、比例、平常的神情，以及每套衣服都會戴的固定配件。
  只產出文字設定，你同意後存成一般角色檔 `characters/<名字>.md`，故事與服裝可之後補上；也供 `character-design` 呼叫。
- **`costume-design` skill**：為角色或獨立想法設計與修改服裝（含追加新服裝、輪廓／細節層次與 `visual-lexicon` 詞彙與標籤查詢）；
  供 `character-design` 呼叫，也可單獨使用。
- **`color-design` skill**：提供橫向配色設計與換色比較（支援純氣氛、初期概念、已鎖定單品／角色換色 Colorways 與多人小隊色票），內建 6 個專業參考模組、4 層可疊加策略、`1～N` 色彈性與四項檢查；附離線開源色票庫（1,609 組色票＋372 個日／中傳統色，`bin/palette` 支援條件篩選、`--sample` 機械隨機抽樣與色名／HEX 反查，由 `pipeline/palettes.py` 純標準庫 ETL 確定性貼標建置）；單檔存為 `palettes/<名稱>.md`（精簡 inline HTML 比例條＋灰階明度條＋純 Markdown 表格），也可由 `costume-design` 與 `character-design` 以技能名稱呼叫。
- **`concept-design` skill**：把一句畫面想法發展成一張圖的文字設定，包含故事、感受、物件、構圖、光線和顏色，
  並標明哪些是你決定的、哪些是 AI 補的。沒有說故事時，另外附上四個一句話故事供你改選。
  可以使用已存好的角色，並用 `visual-lexicon` 查詢標籤。你要求時才存檔，位置是目前資料夾的 `scenes/<標題>.md`。
- **`motif-expansion` skill（モチーフ展開）**：獨立、嚴格封裝的備選展開層，支援視覺元素（以 `visual-lexicon` 為第一參考來源，可補充使用者輸入與網路搜尋）與非視覺設定（個性、行動原理、習慣）。先定義核心名詞（`記号化`、`掛け合わせ／ギャップ`、`ケレン味・嘘`、`リアリティ vs リアリズム`、`引き算`）；局部類別通常提供三個整合候選，整體角色則依當下階段提供多案，每案共檢底座一致性、辨識與表現張力，供 `appearance-design`、`costume-design` 與 `concept-design` 呼叫。

資料集有 1012 筆畫風紀錄，其中 149 種常用畫風的歷史背景、特徵、必要條件和慣用技法都已依來源查證；
還有 43 種畫風只查證了特徵。另有 2614 個構圖、打光、攝影、配色、色名、設計、服裝、頭髮和化妝詞彙，以及 133 位創作者已查證。其餘的特徵敘述標為「未查證」。

設計詞彙包含建築、室內、產品與時尚的設計風格，造型、材質與表面處理，以及建築構件、室內元素、家具、燈具、布料和花紋。
部分通用的詞（例如茅草屋頂）會說明各地的差異，並連到目前已收錄、關係也查證過的地區版本。
鏡頭、攝影與配色詞彙包含鏡頭與光學效果、對焦、曝光、濾鏡、底片與沖印、相機種類、特殊拍攝手法和取景視角，以及配色方法與調色。
頭髮詞彙共 739 筆，包含男女髮型、日本與中國的傳統髮式、瀏海、髮長、燙髮與髮質、髮色和鬍型；部分日文名稱取自四本髮型書，並附書名與頁碼。
其中 426 筆的外觀說明已查證，部分也寫出由來；來源不足的說明標為「未查證」。
創作者包含藝術家、建築師、設計師、發明者、公司和團體等角色，並連到他們創造的技術或設計的作品。

色名（例如朱紅）和配色組合各分成華語、日本、韓國、歐洲與跨文化。同名的顏色在每個文化各有一筆，
記錄命名由來、地區、年代、歷史背景、文化意義、外觀和參考色碼；配色組合列出組成的顏色。來源沒有說明的欄位留空。
這兩類的查詢方式已經可用，詞彙還在收錄，所以目前可能查不到。

目前還不會產生完整的提示詞，畫面設定也不包含提示詞和畫風。

## 安裝

repo 是私有的，所以這台電腦的 Git 要能讀取它。在終端機執行：

```sh
claude plugin marketplace add kouko/ekotoba
claude plugin install ekotoba@ekotoba
```

已經有本機副本時，第一行可以改用資料夾路徑，例如 `claude plugin marketplace add ./ekotoba`。
安裝後重新開啟 Claude Code。

更新到最新版本：

```sh
claude plugin marketplace update ekotoba
claude plugin update ekotoba@ekotoba
```

## 使用

直接在對話中問：

- 「ジト目 是哪個標籤？」
- 「很不屑的眼神有哪些詞？」
- 「`jitome` 是真的標籤嗎？」
- 「幫我檢查這些標籤：`dappled_sunlight`、`neon_light`、`cat ears`」
- 「攝影有哪些畫風？」
- 「即可拍的照片有什麼特徵？」
- 「新海誠的畫面有什麼特色？」
- 「有哪些室內設計風格？」
- 「茅草屋頂在各地有什麼不同？」
- 「石版印刷是誰發明的？」
- 「長焦拍出來是什麼樣子？」
- 「三角配色是什麼？」
- 「唐代的中國可以用哪些顏色？」
- 「咖啡店有哪些相關的詞？」
- 「咖啡店有哪些變種？」
- 「有哪些歐美犯罪片裡的反派典型？」
- 「幫我替這些畫面找詞：留聲機、空椅子、起霧的玻璃」
- 「幫我設計一個 30 歲左右的現代女偵探，個性很冷淡」
- 「先設計長相，先不要故事」
- 「素体を作りたい」
- 「幫她加一套冬天的衣服」
- 「我想畫一張圖：下雨的夜裡，一個人在快打烊的咖啡店」
- 「光線再特別一點」

也可以在 repo 資料夾直接執行指令：

```sh
plugin/skills/visual-lexicon/bin/ekotoba search ジト目      # 找詞彙；加上 --all 看全部
plugin/skills/visual-lexicon/bin/ekotoba find '留聲機' '空椅子|椅子|chair'   # 一次查多個想法，同一個想法的幾種說法用 | 隔開
plugin/skills/visual-lexicon/bin/ekotoba show 'jitome'      # 看一筆的所有欄位、來源和確認狀態
plugin/skills/visual-lexicon/bin/ekotoba styles             # 六個畫風大類各有多少已查證和未查證的畫風
plugin/skills/visual-lexicon/bin/ekotoba styles 攝影        # 列出一個大類的畫風；加上 --all 也列出未查證的
plugin/skills/visual-lexicon/bin/ekotoba styles --group 技法    # 列出技法；也可以用「風格」或「概念」
plugin/skills/visual-lexicon/bin/ekotoba design             # 七個設計分類各有多少已查證和未查證的詞
plugin/skills/visual-lexicon/bin/ekotoba design 建築風格    # 列出一個設計分類的詞；加上 --all 也列出未查證的
plugin/skills/visual-lexicon/bin/ekotoba types              # 角色典型的文化來源、故事作用和常見題材，各有多少筆
plugin/skills/visual-lexicon/bin/ekotoba types --origin 歐美現代作品與大眾文化 --role 對手 --genre 犯罪   # 列出符合全部條件的典型
plugin/skills/visual-lexicon/bin/ekotoba colours --region japan --year 1780   # 列出一個地區的色名，依年代分組；--year 可以換成 --period 江戶
plugin/skills/visual-lexicon/bin/ekotoba colours --region china --combinations   # 改列配色組合
plugin/skills/visual-lexicon/bin/ekotoba pool --subcategory colour-name/japanese   # 依文化瀏覽色名；配色組合用 colour-combination/japanese
plugin/skills/visual-lexicon/bin/ekotoba search 新海誠 --domain visual-creators   # 創作者要指定領域才會列出
plugin/skills/visual-lexicon/bin/ekotoba search 建築師 --domain visual-creators   # 列出某個角色的創作者
plugin/skills/visual-lexicon/bin/ekotoba check 'jitome' 'cat ears' '>:)'   # 檢查一個或多個標籤是否在資料集中
plugin/skills/visual-lexicon/bin/ekotoba sources            # 列出來源、授權和版本
```

建築構件、室內元素、家具、燈具、布料和花紋不在 `design` 的清單中，用 `search` 查詢。
鏡頭、攝影技法與配色詞彙沒有專用的清單，也用 `search` 查詢。
`show` 會列出詞彙的發明者或設計者、地區版本和通用詞，以及創作者的角色和作品；沒有記錄的就不列出。

`types` 的條件可以用中文名稱或代號，每種最多給一次；加上 `--sample 5` 隨機挑選最多 5 筆。
`types --unmarked` 列出故事作用和常見題材都沒有標記的典型。沒有典型符合全部條件時，結束代碼是 1；條件不存在或用法錯誤時是 2。

`colours` 一定要用 `--region` 指定地區；年份寫成整數，西元前寫成負數，`--year` 和 `--period` 只能用其中一個。
指定年代時，結果分成當時流行、當時已有、可能已有、年代未知和較晚才有紀錄；「年代未知」只表示資料不足，不表示不適合。
該地區沒有收錄任何詞時，結束代碼是 1；地區、朝代或年份無法使用時是 2，並列出可用的地區或朝代。

`find` 給每個想法各自的結果，最多列出 5 個詞和它們的分類；沒有相符的詞時寫明「找不到對應的詞」。
每個想法都要用單引號括住。
詢問主題的相關詞或變種時，由 agent 列出具體的事物，再用 `find` 查詢；是否相關、有哪些變化方向，都是 AI 的判斷。

`check` 會依輸入順序，給每個標籤一個結果。
每個標籤都要用單引號括住，否則 shell 會處理 `>:)`、`|_|`、`?` 這類標籤中的符號，可能漏掉標籤而不報錯。
不要用雙引號，shell 仍會執行其中的 `$(...)`。標籤中的每個單引號寫成 `'\''`，例如 `'valentine'\''s_day'`。
以 `--` 開頭的標籤放在單獨的 `--` 之後，`--json` 放在它前面。
檢查後，請核對結果的數量與輸入的標籤數量是否相同。

- **確認**：標籤或它的別名在資料集中，並列出資料集中的寫法。這不代表該筆詞彙的每個欄位都「已確認」。
- **候選**：標籤不在資料集中，但有寫法或名稱相近的詞，最多列出 5 個。這些詞未獲確認。
- **找不到**：資料集中沒有這個標籤，也沒有相近的詞。這不代表標籤不存在。

全部都是「確認」時，結束代碼是 0；有任何一個不是時是 1；用法錯誤或資料集損壞時是 2。

指令只比對文字。沒有說出名稱的描述，要由 agent 換成多個短詞再查。
每個指令都可以加 `--json`，格式寫在 `plugin/skills/visual-lexicon/ekotoba/cli.py` 開頭。

## 內容可以相信到什麼程度

- 名稱、同義詞、說明、標籤和使用次數大多取自來源。說明不互相翻譯；沒有內容的欄位留空。
- **AI 產生**：全部的分類，以及少數名稱和同義詞。查詢結果會標明「AI 產生」。
- **已確認**：名稱、分類和標籤經過檢查，包括原有的畫風與質感詞彙、先前選定的 300 個常用標籤（之後新增的常用標籤不在內），
  以及常用畫風和它們的技法、創作者，還有選定的構圖、打光、攝影、配色與頭髮詞彙。目前都由 AI 檢查，不是人工檢查。
- **未確認**：其他詞彙，以及上述詞彙中來源還不足以確定的名稱等內容。來源本身可能有錯，使用前請留意。
  個別內容是否已確認，以 `show` 在每個值後面的標示為準。

畫風、構圖、打光、攝影、配色、設計、頭髮詞彙和創作者的研究內容，包括創作者的角色，另有一組標示：

- **已查證**：由 AI 比對至少兩種語言的獨立來源，不是人工檢查。色名與配色組合的地區、年代、讀音、參考色碼和組成顏色，
  有一個來源就可以。色名的外觀、歷史背景、命名由來和文化意義找不到兩種語言的來源時，有一個可靠來源（列在
  `inputs/records/reliable-sites.jsonl`）支持並經另一個 AI 核對也算；整筆要外觀和歷史背景都已查證，才算「已查證」。
- **人工修正**：由使用者決定的內容。
- **未查證**：沒有比對其他來源，或找到的來源不符合上面的條件，可能有錯。畫風和創作者的特徵大多取自 comfyui-stylebook，角色大多由 AI 判斷；
  許多設計、攝影、配色與頭髮詞彙只有名稱，還沒有外觀說明。

角色典型也用「已查證」和「未查證」。清單中的「已查證」表示文化來源以外的每一項都查證過；`show` 則逐項標示。
目前所有典型的 4765 項內容中有 71 項已查證，每一項都查證過的典型只有武旦。
未查證的項目仍會列出網頁，但內容可能有錯。文化來源只是分類，沒有另外查證。

設計者或發明者有爭議，或由多人共同完成時，`show` 會附上「歸屬說明」。

`show` 會逐欄顯示來源和狀態。查證用的網頁旁附上「來源原句」；網頁明文禁止轉載時，
改附「來源改寫（非原文）」；網頁無法提供這兩者時，會寫明原因。
只用來支持畫風大類、慣用技法、創作者、角色、作品、地區版本、原文名稱或「無必要條件」的網頁沒有收集原句，只列出連結。

## 收錄規則

- 收錄描述畫面的詞：使用 1,000 次以上的一般標籤、媒材標籤，以及另外挑選的畫風與質感、設計、攝影、配色、服裝和頭髮詞彙。
- 一般標籤的使用次數取四份標籤清單中的最高值；媒材標籤和另外挑選的詞彙不看使用次數。
  較新收錄的一般標籤顯示最高的次數和它的來源清單，先前收錄的詞彙保留原本顯示的次數。
- 不收錄品質詞（例如 `masterpiece`）、網站或檔案資訊，以及畫師、角色和作品的標籤。
- 角色典型只收詞本身就帶有觀眾固定預期的人物類型，不要求有固定外形。單純的職業和親屬稱謂不算典型，留在原有分類。
- 創作者另外存放，只記錄角色、作品和作品看得見的特徵，不收錄私人經歷。一般搜尋只顯示有幾位創作者相符。
- 收錄成人詞彙，也會出現在一般搜尋結果中。

完整的判斷標準在 `inputs/judging-guide.md`，分類在 `inputs/categories.json`。

## 維護資料集

需要 [uv](https://docs.astral.sh/uv/)。通常請 agent 代為執行，在 repo 資料夾中操作。
修改的是 `inputs/`；`plugin/skills/visual-lexicon/data/` 由程式產生，不要手動修改。
修改 `inputs/` 後，要重建才會生效：

```sh
uv run python -m pipeline.maintain fetch     # 取得指定版本的來源檔案；第一次使用時需要網路
uv run python -m pipeline.maintain rebuild   # 重建並檢查；檢查未通過時，資料集不變
uv run python -m pipeline.maintain review    # 列出需要你決定的項目
```

以下的 `--by user` 表示由你決定；AI 自己決定的改用 `--by ai`。

### 修正內容

```sh
uv run python -m pipeline.maintain correct jitome names --language zh --set 鄙視眼 --by user
uv run python -m pipeline.maintain correct jitome synonyms --language zh --remove 冷眼 --by user
uv run python -m pipeline.maintain correct jitome names --language zh --undo --by user
```

修正在重建後仍會保留。最後一行撤回第一行的修正。

### 捨棄來源中的錯誤文字

捨棄後，該欄位改用下一個來源的內容。先算出來源原文的 SHA-256；原文是簡體時，要用簡體計算：

```sh
printf '%s' '平眼' | shasum -a 256
```

再寫一個檔案，例如 `drops.jsonl`，每行一項：

```json
{"key": "jitome", "field": "synonyms", "language": "zh", "source": "wangjue520", "hash": "e0085a206a91943df5d280382373da5ff91fc83e89a56ca8eb08ddb73e43e09c", "reason": "wrong"}
```

```sh
uv run python -m pipeline.maintain drop --file drops.jsonl
uv run python -m pipeline.maintain drop --file drops.jsonl --undo
```

最後一行是恢復使用。

### 確認內容

```sh
uv run python -m pipeline.maintain confirm jitome names --language ja --value ジト目 --by user
uv run python -m pipeline.maintain confirm jitome --by user
```

第一行確認一個值。第二行只列出這筆詞彙所有待確認的內容和一個 `--hash`；
檢查後加上那個 `--hash` 再執行一次，才會儲存。內容日後改變時，會自動變回未確認。

### 更新來源

1. 確認新版本的授權，需要時更新 `plugin/skills/visual-lexicon/NOTICES.md`。`amenorira` 不要更新：
   較新的版本改用其他授權。
2. 在 `inputs/sources.json` 修改該來源的 `version`，以及 `snapshots` 中的 `url` 和 `sha256`。
3. 執行 `fetch`，再執行 `rebuild`。
4. 如果重點內容因此改變，重建會停止。用 `review` 查看，確認或修正後再重建。

新出現的標籤不會自動收錄，要先由 agent 依 `inputs/judging-guide.md` 判斷，
再用 `pipeline/selection.py` 的 `record` 儲存。
Wikidata、Wikipedia 和 comfyui-stylebook 的內容直接存放在 `inputs/`，不由 `fetch` 更新。
要更新前兩者時，由 agent 呼叫 `pipeline/sources.py` 的 `fetch_wikidata` 和 `fetch_wikipedia`。

### 查證畫風、詞彙和創作者

研究結果、核對結果、來源原句和改寫存放在 `inputs/records/`。查證由兩個 agent 分工，
一個研究，一個核對，做法寫在 `inputs/records/guide.md`。
常用畫風、選定的構圖、打光、攝影、配色、設計、服裝與頭髮詞彙，或常用畫風提到的創作者有未查證的內容時，重建會停止；
用 `review --kind record` 查看。

### 移除來源

```sh
uv run python -m pipeline.maintain remove-source boorutan
uv run python -m pipeline.maintain remove-source boorutan --apply
```

第一行只顯示會消失的內容，不做任何變更。第二行才會移除。
移除後若有重點內容需要重新確認，或有詞彙失去分類，要先處理完才能重建；
在那之前，資料集維持原狀。

一般標籤的候選詞取自四份有使用次數的清單：`tagcomplete`、`tagdb-updater`、`amenorira` 和 `wangjue520`。
移除其中一份後，次數取自剩下的清單。但移除 `tagcomplete` 之後，不能再收錄新詞彙或用 `record` 記錄判斷；
沒有分類的詞彙要用 `correct` 指定分類。

### 新增詞彙

```sh
uv run python -m pipeline.maintain add-words words.jsonl
uv run python -m pipeline.maintain add-words words.jsonl --no-rebuild
```

`words.jsonl` 每列一個詞，要有 `key`、存在於 `inputs/categories.json` 的 `subcategory`、
至少一種語言的 `names` 與 `visual_traits`，以及 `references`（網址是 http、https 或
`urn:isbn:<ISBN>#page=<頁碼>`，同一列不重覆）。`historical_background` 有填就要 zh、ja、en
三語皆非空。名稱與同義詞除了 zh、ja、en 也可用 ko（韓文），只有韓文名稱的詞也能收錄；
敘述文字維持 zh、ja、en。只有帶 `type` 的列收 `synonyms`；沒有 `type` 的詞，同義詞要在之後用
`uv run python -m pipeline.maintain correct <編號> synonyms --language <語言代碼> --add <詞> --by ai|user` 加上。任何一列不合格式就整份拒絕、`inputs/` 不變。沒有 `type` 的列遇到資料集已有的詞，
只補缺少語言的外形與背景，列中的名稱不會寫入（沒有可補的就跳過）；有 `type` 的列才會一併補缺少的名稱。
要為既有詞設定某個語言的名稱，用
`uv run python -m pipeline.maintain correct <編號或 Danbooru 標籤> names --language <語言代碼> --set <名稱> --by user`，重建後生效。
`--no-rebuild` 只寫入 `inputs/`，不自動重建。
完整欄位與網路、掃描書頁兩種來源模式見 [`.agents/skills/enrich-lexicon/SKILL.md`](_.agents/skills/enrich-lexicon/SKILL.md)。

### 測試

```sh
uv run pytest
```

## 授權

各來源的授權和聲明在 [`plugin/skills/visual-lexicon/NOTICES.md`](plugin/skills/visual-lexicon/NOTICES.md)。
取自 Wikipedia 的說明採 CC BY-SA 4.0，另外存成一個檔案。
查證紀錄另外附有各網頁的短引文，包括 Wikipedia 條目，存放在 `plugin/skills/visual-lexicon/data/records-*.jsonl`。
Danbooru wiki 的英文說明沒有再利用授權，只會由 `fetch` 存到本機的 `.local/`，不在 Git 和 plugin 中。
本專案自己的內容尚未指定授權。
