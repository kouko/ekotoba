# 髮型敘述結構研究（動漫／遊戲業界）

日期：2027-01-02。範圍：角色設定表髮型欄位、Danbooru 髮型標籤體系、遊戲捏臉髮型分類、產圖 prompt 髮型詞服從度。不含真實髮型設計（visagisme／剪髮理論）。六語以日文、英文為主，韓文、繁中、法文輔助；簡中僅見社群速查表，未獨立查證。

## 1. 角色設定表：髮型是一行散文，不是欄位群

日英設定表模板一致：髮型只有一欄，寫「色、長さ、形」（colour, length, shape），1–2 行。例：「こげ茶のあごまでの長さで、後ろで小さく結ぶ。前髪は本人から見て左側が焦げている」——顏色＋長度地標＋綁法＋不對稱特徵（註明人物基準左右）。繁中 PixAI 簡表同構：「髮型［顏色、長度、分線與特殊造型］」。

設定畫（三面図）承擔結構資訊，文字只記不變特徵與左右基準。業界實務沒有髮型 enum 表；結構在圖裡，文字是索引。

## 2. Danbooru 標籤體系：多軸標籤組合

標籤天然分軸，可自由疊加：

| 軸 | 例 |
|---|---|
| 顏色 | black hair、multicolored hair、gradient hair、streaked hair |
| 長度 | very short／short／medium／long／very long／absurdly long hair |
| 剪裁名 | bob cut、inverted bob、pixie cut、hime cut、wolf cut、okappa |
| 綁法 | ponytail（high/low/side）、twintails（low/short/uneven）、braid（single/twin/side/french/crown）、hair bun（single/double）、half updo、one/two side up |
| 質地 | straight／wavy／curly／drill hair、ringlets、spiked、messy |
| 前髮 | bangs、blunt／swept／parted／arched／asymmetrical bangs、hair between eyes、hair over one eye |
| 側髮／細節 | sidelocks、hair intakes、ahoge、hair flaps |

ComfyUI 髮型選擇器把這套整理成 12 類下拉（單色／複色／長度／前髮／橫後髮／馬尾／雙馬尾／編髮／アップ／カット／ドリル団子リング／その他），證明標籤體系可直接當欄位結構用。

## 3. 遊戲捏臉：前髮／後髮／綁髮三部件

日韓遊戲一致拆部件、不用髮型名：

- トーラム：前髪・後ろ髪・尻尾髪三部件組合
- ブルプロ：前髪・後ろ髪・頭頂部
- VRChat 3D 髪：前髪3×サイド3×後ろ髪4×長さ3
- Pokémon（韓文資料）：女性前머리×뒷머리組合
- Tomodachi Life：앞머리／뒷머리／세트，綁法另選（中央／兩側／側邊）

部件制的原因是 3D 資產組合，不是敘述需要；但證明「前／側／後／綁」是業界共識的拆解軸。

## 4. 產圖服從度：髮型名不等於規格

- 實測（30 款）：長度詞、綁法詞（ponytail/bun/braid）、bob/pixie cut 穩定 3/3；hime cut 僅 1/3、wolf cut 誤觸發狼圖、undercut 0/3。髮型名服從度分化大。
- PixAI 系統：髮型拆四槽 length／bangs／side hair／tie，寫序 color→length→bangs→sides→tie→accessories；名詞只指家族，模型回統計上最普通的成員，槽位填滿才消除歧義。
- 結論：髮型名當主欄位可以，但必須附槽位拆解當規格，否則變體不可控。

## 建議欄位結構

髮型以「詞條名＋四槽規格」雙層：

| 欄位 | 內容 |
|---|---|
| hairstyle_name | lexicon 詞條名（bob cut、hime cut…），可空 |
| hair_color | 主色＋複色方式（gradient/streaked/inner） |
| hair_length | 地標式：chin/shoulder/chest/waist/hip 以下，不用形容詞 |
| bangs | none/blunt/swept/parted/asymmetrical＋覆蓋程度 |
| side_hair | sidelocks 有無長度、耳後收束 |
| tie | loose/ponytail/twintails/braid/bun/half-up＋位置（high/low/side） |
| texture | straight/wavy/curly/drill/spiked/messy |
| marks | ahoge、挑染位置、左右不對稱（人物基準）散文 |

編譯規則：natural 方言寫 color→length→bangs→sides→tie→accessories 句序；danbooru 方言逐軸標籤、髮型標籤緊跟角色標籤。髮型名與槽位衝突時以槽位為準並記錄。

## 缺口

無動畫工作室一手設定表公開；服從度實測為單模型小樣本；簡中來源未獨立查證。

## 定案（2027-01-02，Chang 逐項討論）

推翻「詞條名＋四槽規格」雙層：髮型有成熟詞彙，改為髮型名為主＋四個變形要素（length_delta/bangs/tie/marks），槽位只當詞條缺席時的後備。造型與配色拆兩組正交要素；配色為 base_color＋color_pattern 可疊加（streak/inner/gradient/split/tips），因近幾年多色配置為主流。名與變形要素衝突以變形要素為準。本輪實作見 docs/loom/2027-01-02-face-hair-structure/。
