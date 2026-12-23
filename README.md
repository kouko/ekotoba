# ekotoba（絵詞）

用中文、日文或英文查視覺詞彙，找到圖像生成要用的英文說法和動漫標籤（Danbooru 標籤）。
也可以只描述外觀，例如「很不屑的眼神」。

內容是一個 Claude Code plugin，包含：

- **資料集**：「基礎視覺」領域共 7,517 筆詞彙，分成 13 類，每個欄位都標明來源。
- **查詢指令** `ekotoba`：只需要 Python 3.9 或更新版本，不需要網路。
- **`visual-vocabulary` skill**：讓 agent 用上面兩者回答問題。

目前還不會產生完整的提示詞。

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

也可以在 repo 資料夾直接執行指令：

```sh
plugin/bin/ekotoba search ジト目      # 找詞彙；加上 --all 看全部
plugin/bin/ekotoba show jitome        # 看一筆的所有欄位、來源和確認狀態
plugin/bin/ekotoba check jitome       # 確認標籤是否在資料集中
plugin/bin/ekotoba sources            # 列出來源、授權和版本
```

指令只比對文字。沒有說出名稱的描述，要由 agent 換成多個短詞再查。
每個指令都可以加 `--json`，格式寫在 `plugin/ekotoba/cli.py` 開頭。

## 內容可以相信到什麼程度

- 名稱、同義詞、說明、標籤和使用次數大多取自來源。說明不互相翻譯；沒有內容的欄位留空。
- **AI 產生**：全部的分類，以及少數名稱和同義詞。查詢結果會標明「AI 產生」。
- **已確認**：畫風與質感類，以及選定的 300 個最常用標籤。目前都由 AI 檢查，不是人工檢查。
- **未確認**：其他詞彙。來源本身可能有錯，使用前請留意。

`show` 會逐欄顯示來源和確認狀態。

## 收錄規則

- 收錄描述畫面的詞：使用 1,000 次以上的一般標籤、媒材標籤，以及另外挑選的畫風與質感詞彙。
- 不收錄品質詞（例如 `masterpiece`）、網站或檔案資訊，以及畫師、角色和作品名稱。
- 收錄成人詞彙，也會出現在一般搜尋結果中。
- 排除把未成年人性化的標籤。搜尋不會列出，`check` 會顯示排除原因。

完整的判斷標準在 `inputs/judging-guide.md`，分類在 `inputs/categories.json`。

## 維護資料集

需要 [uv](https://docs.astral.sh/uv/)。通常請 agent 代為執行，在 repo 資料夾中操作。
修改的是 `inputs/`；`plugin/data/` 由程式產生，不要手動修改。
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

1. 確認新版本的授權，需要時更新 `plugin/NOTICES.md`。`amenorira` 不要更新：
   較新的版本改用其他授權。
2. 在 `inputs/sources.json` 修改該來源的 `version`，以及 `snapshots` 中的 `url` 和 `sha256`。
3. 執行 `fetch`，再執行 `rebuild`。
4. 如果重點內容因此改變，重建會停止。用 `review` 查看，確認或修正後再重建。

新出現的標籤不會自動收錄，要先由 agent 依 `inputs/judging-guide.md` 判斷，
再用 `pipeline/selection.py` 的 `record` 儲存。
Wikidata 和 Wikipedia 的內容直接存放在 `inputs/`，不由 `fetch` 更新；
要更新時，由 agent 呼叫 `pipeline/sources.py` 的 `fetch_wikidata` 和 `fetch_wikipedia`。

### 移除來源

```sh
uv run python -m pipeline.maintain remove-source boorutan
uv run python -m pipeline.maintain remove-source boorutan --apply
```

第一行只顯示會消失的內容，不做任何變更。第二行才會移除。
移除後若有重點內容需要重新確認，或有詞彙失去分類，要先處理完才能重建；
在那之前，資料集維持原狀。

候選詞和使用次數取自 `tagcomplete`。移除它之後，不能再收錄新詞彙或用 `record` 記錄判斷；
沒有分類的詞彙要用 `correct` 指定分類。

### 測試

```sh
uv run pytest
```

## 授權

各來源的授權和聲明在 [`plugin/NOTICES.md`](plugin/NOTICES.md)。
取自 Wikipedia 的說明採 CC BY-SA 4.0，另外存成一個檔案。
Danbooru wiki 的英文說明沒有再利用授權，只會由 `fetch` 存到本機的 `.local/`，不在 Git 和 plugin 中。
本專案自己的內容尚未指定授權。
