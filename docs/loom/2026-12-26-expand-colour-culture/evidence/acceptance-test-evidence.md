# Colour names and colour combinations — acceptance test evidence

Tried on 2027-01-01, in a clean copy of the project at 60a3554.

Setup: clean clone checked out at 2e840d5 (first run), later re-cloned at 60a3554
for the 2027-01-01 re-run below; `claude plugin marketplace add <copy>` and
`claude plugin install ekotoba@ekotoba` into an empty `CLAUDE_CONFIG_DIR` (both succeeded).
The commands below ran the installed `skills/visual-lexicon/bin/ekotoba` with Python 3.12.11.
The chat questions used `claude -p --plugin-dir <copy>/plugin --setting-sources project`,
with web tools and editing tools disallowed. No web page was fetched.

Tests run (only the ones covering these rows, never the whole suite):

- `uv run pytest -q tests/test_cli_colours.py tests/test_colours_command.py tests/test_colour_records.py tests/test_plugin.py docs/loom/2026-12-26-expand-colour-culture/evidence/probes/test_ids_against_trunk.py` -> 110 passed.
- `uv run pytest -q tests/test_real_dataset.py -k 'snapshot or listed or twice or word_list or colour or held_word or combination' -rs` -> 17 passed, 1 warning: "789 of 1967 listed colours wait for research: chinese colour 165, japanese colour 365, korean colour 57, european colour 196, european combination 5, chinese combination 1".

## 1. 用中文、日文或英文（韓國色名也可用韓文）能查到中國、日本、韓國與歐洲常用的色名……也包括各文化的基本顏色
- How I tried it: `search` for 朱紅, 靛藍, 赭色, vermilion, indigo, ochre, 朱色 and the basic colours in Chinese, Japanese, English and Korean; a script that searched every name and reading of every colour entry inside its subcategory; a script that searched every `common` word of the word list that is pending or left out.
- What came back: the three example words come first (ek-016977, ek-016978, ek-016979). 1737 queries, 0 misses. Every culture's red, white, black, yellow and blue/green is found by Chinese, Japanese-kanji and English words, except that Korean White/백색 (ek-017114) and Black/흑색 (ek-017115) are not found by 白/黑 (the separate entries 하양 and 검정 are).
- Gaps: no colour entry at all is returned for 67 Chinese, 22 Korean colour words plus 청홍, and 8 European colour words plus 4 combinations that are marked `common` in the word list and are pending or left out. Chinese pending ones include 墨灰, 孔雀綠, 寶石綠, 寶石藍, 松柏綠, 柳綠, 槐花黃綠; left-out ones include 藤黃, 黛藍, 竹月, 湖藍, 象牙白. Common pending rows: chinese 12, european 11 colours and 4 combinations, korean 1 (some of these are found under an entry of another row, e.g. 孔雀藍, 杏色, 檸檬黃).
- Kana and spacing: `あか`, `しろ`, `くろ`, `あお` return no colour (0 results in colour-name/japanese); `흰색`, `빨간색`, `검은색` return nothing in colour-name/korean. `zhū hóng` finds 朱紅 but `zhu hong` does not; `Shu-iro` finds 朱色 but `shuiro` does not; `akaneiro` finds nothing.
- Evidence: command output; `test_every_listed_colour_is_held_left_out_or_reported_as_pending` (warning above).

## 2. 查看色名時，可以看到命名由來、地區、年代、歷史背景、文化意義、色相、明暗與鮮豔度、和相近色的差別，以及附來源的參考色碼
- How I tried it: `show ek-016977`, `ek-016978`, `ek-016979`, `ek-016999`, `ek-016993`; counted filled fields in the built data; counted `reference_colour` rows in `inputs/records/research.jsonl`.
- What came back: every line of the row is printed, with sources and a mark; a field without a source reads （無資料）. Of 768 colour names: description 768, region 621, name origin 421, history 333, period 323, reading 257, cultural meaning 49, **reference colour 0**. `inputs/records/research.jsonl` holds 0 `reference_colour` rows. Every `show` prints `參考色碼：（無資料）`. 288 of 768 are 已查證 as a whole.
- The display of a hex value marked as reference works with invented data: `test_show_colour_fields` passed.
- Evidence: command output; counts from `plugin/skills/visual-lexicon/data/records-terms.jsonl`.

## 3. 可以查到配色組合……並能從配色查到單色、從單色查到配色；各家說法不同時並列
- How I tried it: `show ek-017817` (紫村濃), then `show ek-016993` (紅色, one of its members); counts over all 259 combinations.
- What came back: name origin, region, period, history, look, two 組成顏色 lines (two accounts, each with its source) with ids of member colours; ek-016993 lists 用於配色 including 紫村濃（ek-017817）. 238 combinations have at least one member linked to a colour entry; 1001 of 1620 member places are linked. Name origin is filled for 3 of 259, cultural meaning for 10; 32 of 259 are 已查證 as a whole.
- Evidence: command output; `test_show_lists_used_in`, `tests/test_colour_records.py`, `test_every_listed_colour_...` passed.

## 4. 可以依朝代名稱或年份，加上地區，列出色名與配色組合，年代不明的會標為未知
- How I tried it: `colours --region china --period 唐`, `--region japan --year 1780`, `--region japan --period 江戶 --combinations`, `--region korea --period 朝鮮 --combinations`, `--region europe --year 1500`, `--region france --year 1780`, `--region china --year -500`, `--region japan`.
- What came back: exit 0; groups 當時流行 / 當時已有 / 可能已有 / 年代未知 / 較晚才有紀錄. Tang China: 86 names, 0 / 11 / 0 / 72 / 3. 年代未知 is followed by （只表示年代資料不足以判斷，不表示不適合）. France 1780 adds that 26 names belong to all of Europe and are not listed.
- Evidence: command output; `tests/test_colours_command.py` passed.

## 5. 原有的詞彙擴充後仍然可以查到，編號不變
- How I tried it: compared the built data of the branch base a697167 (main) with 5ce66ab entry by entry; looked up 300 randomly chosen old entries by tag or name; `show sepia`.
- What came back: 15393 old entries, 0 ids missing, 0 entries that lost a name, synonym, tag, alias or search form, 0 main subcategories changed; 300 lookups, 0 misses; sepia is still ek-002254 and gained 歐洲 as a secondary category.
- Evidence: script output; `test_no_entry_lost_or_changed_what_the_snapshot_holds`, `test_no_colour_stands_twice_in_one_culture`, probe `test_selection_ids_taken_on_trunk_name_the_same_word` passed.

## 6. 色名與配色組合各自是一個大類，底下分華語、日本、韓國、歐洲與跨文化，可以依文化瀏覽
- How I tried it: `pool --subcategory` for all ten subcategories.
- What came back: colour names 155 / 295 / 193 / 125 / **0 cross-cultural** (prints 找不到相符的子分類詞彙, exit 1); combinations 24 / 154 / 7 / 69 / 5.
- Evidence: command output; `test_load_culture_subcategories` and the other tests of `tests/test_colour_records.py` passed.

## 7. UI flow: looking up by command, offline
- How I tried it: rows 1 to 6 above, then: search of an unheld word; `colours` without region; `--region mars`; `--period 唐` for japan; `--period 攝政` for europe; `--year abc`; `--year 0`; year with period; `--region international` with and without `--combinations`; `--json`; a copy of the plugin with one data file moved away.
- What came back: unheld word: 找不到相符的詞 and what to try, exit 1. Missing or unknown region: the accepted regions, exit 2. Unknown dynasty: Japan's eras, exit 2. 攝政: `britain-regency` and `france-regence`, exit 2. Bad year or year with period: one message with both rules, exit 2. `international`: 找不到相符的詞, exit 1. JSON: same content. Missing file: names `visual-basics-colour-name.jsonl`, asks to reinstall or update, exit 2.
- Evidence: command output; `tests/test_cli_colours.py`, `tests/test_colours_command.py` passed.

## 8. UI flow: asking the agent in chat
- How I tried it: four fresh `claude -p` sessions: 「唐代的中國可以用哪些顏色？」, 「茜色是什麼顏色？」, 「詞彙庫裡有沒有『量子極光紫』這個色名？」, and 茜色 again with the colour-name data file moved out of a copy of the plugin.
- What came back: (a) the same groups and counts as row 4 (11 / 72 / 3), marks and periods, sources; (b) Japan's 茜色 and China's 茜 side by side, sources, says no hex value is held; (c) 「沒有，資料集中找不到」, related words named as different colours; (d) names the damaged file, says to reinstall or update, adds nothing from memory.
- Evidence: the four replies, captured in the test session.

## Word list: counts

| culture and kind | added | held | left out | pending |
|---|---|---|---|---|
| chinese colour | 155 | 0 | 78 | 165 |
| japanese colour | 295 | 0 | 0 | 365 |
| korean colour | 193 | 0 | 27 | 57 |
| european colour | 124 | 1 | 1 | 196 |
| chinese combination | 24 | 0 | 5 | 1 |
| japanese combination | 154 | 0 | 24 | 0 |
| korean combination | 7 | 0 | 2 | 0 |
| european combination | 69 | 0 | 13 | 5 |
| cross-cultural combination | 4 | 1 | 1 | 0 |

Entries in the built data: 768 colour names (125 in the European subcategory, one of them sepia as a secondary place) and 259 combinations.

## Every listed word left out, with its recorded reason

- chinese colour 丁香色: 萌典 404；搜尋「丁香色 中國傳統色」沒有打開到描述此色的頁面
- chinese colour 丁香褐: 搜尋未見描述；南村輟耕錄卷11的維基文庫網址 404
- chinese colour 凝脂: 只有搜尋摘要，打開的頁面沒有把凝脂當色名描述
- chinese colour 半見: 急就篇維基文庫 404；打開的頁面沒有描述此色
- chinese colour 品藍: 萌典無詞條，搜尋沒有描述此色的頁面
- chinese colour 妃色: 只見商業文章；中國傳統色彩條目只列妃紅、楊妃色、湘妃色，沒有妃色
- chinese colour 影青: 只找到瓷器（青白瓷）頁面，沒有把影青當色名的頁面
- chinese colour 扶光: 打開的頁面只指太陽或僅列名，沒有描述顏色
- chinese colour 景泰藍: 打開的頁面講工藝（已有 ek-009008），沒有當色名的說明
- chinese colour 朱草: 搜尋沒有描述此色的頁面
- chinese colour 梔子: 打開或搜到的頁面沒有把梔子當中國色名描述
- chinese colour 檀色: 漢典沒有回應；萌典檀口只講嘴唇
- chinese colour 水色: 查過：漢典（只釋「水面呈現的色澤」）、萌典、維基百科（重定向至水藍）、中英日維基詞典、Weblio（水色頁屬日中方向）、中英日網路搜尋（中國傳統色 出處）；沒有可靠頁面把水色說明為中國色名
- chinese colour 湖藍: 查過：漢典、萌典、維基百科、中英日維基詞典、Weblio、中英日網路搜尋（湖蓝 词典、湖蓝色、lake blue）及 AAT-Taiwan 網站搜尋；只有百科類、色票與網文，沒有可靠頁面描述此色
- chinese colour 漢白玉: 查過：漢典、Wiktionary、萌典；各頁都把漢白玉說明為一種白色大理石（建材），不是顏色名
- chinese colour 火磚紅: 查過：漢典、萌典、維基百科、中英日維基詞典、Weblio、中英日網路搜尋（火砖红 词典、firebrick）；只見色票與配色站，色值互相矛盾；Weblio 砖红 僅指耐火煉瓦
- chinese colour 煙紅: 查過：漢典、萌典、維基百科、中英日維基詞典、Weblio、中英日網路搜尋（烟红 汉语大词典）；只見豆瓣、知乎、論壇彙編與色票站
- chinese colour 玳瑁黃: 搜尋「玳瑁黄 颜色 传统色 释义」、「玳瑁黄 珊瑚红 石榴红 传统色 釉」；漢典 404、萌典與 Wiktionary 無詞條。沒有可靠頁面描述此色
- chinese colour 石榴裙: 是紅裙（衣物）而非顏色名：萌典、漢典、Wiktionary 都釋為紅色的裙子；搜尋「石榴裙 石榴红 唐代 红裙 染料」
- chinese colour 竹月: 搜尋「竹月 竹青 中国传统色」、「竹月 色名 淡蓝色 ...」；漢典只釋為「竹林间映照的月色」，非色名；Wiktionary、萌典無詞條
- chinese colour 粉綠: 搜尋「粉绿 颜色 浅绿 释义 词典」與另一中英查詢；漢典只有「白粉和黛墨」的意思，萌典、Wiktionary、Weblio 無色名詞條
- chinese colour 紫棠: 搜尋「紫棠 颜色 紫棠色 释义 ...」與日文查詢；漢典 紫棠／紫棠色／紫膛 404、萌典與 Weblio 無詞條。搜尋只見不可靠的語言學習頁
- chinese colour 緗葉: 漢典只解作「淺黃色的葉子」，不是色名；另查萌典、コトバンク、網路搜尋「緗色 緗葉 名稱由來」
- chinese colour 艾綠: 查過萌典、中文維基（條目與搜尋）、漢典，以及英日中網路搜尋（含名稱由來）；查「艾色 艾綠 龍泉青瓷」，只見「艾青」為青瓷別稱，漢典「艾色」是美貌義，無可靠頁面描述此色
- chinese colour 苔綠: 查過萌典、中文維基（條目與搜尋）、漢典，以及英日中網路搜尋（含名稱由來）；只有維基顏色列表的「苔蘚綠」，名稱不同；無可靠頁面用「苔綠」
- chinese colour 茄紫: 查過萌典、中文維基（條目與搜尋）、漢典，以及英日中網路搜尋（含名稱由來）；維基「唐三彩」只把茄紫列為釉色之一，沒有色相描述；另查「茄皮紫 葡萄紫 荸薺紫 釉色」與コトバンク「茄子紺」
- chinese colour 草莓紅: 查過萌典、中文維基（條目與搜尋）、漢典，以及英日中網路搜尋（含名稱由來）；無可靠頁面（維基搜尋遇 429，條目與漢典查無）
- chinese colour 草黃: 查過萌典、中文維基（條目與搜尋）、漢典，以及英日中網路搜尋（含名稱由來）；漢典無條目，網路搜尋未見可靠頁面（維基搜尋遇 429）
- chinese colour 荸薺紫: 查過萌典、中文維基（條目與搜尋）、漢典，以及英日中網路搜尋（含名稱由來）；查「荸薺紫 紫褐 荸薺皮色」，未見可靠頁面（維基搜尋遇 429）
- chinese colour 菘藍: 查過萌典、中文維基（條目與搜尋）、漢典，以及英日中網路搜尋（含名稱由來）；維基「菘蓝」與 AAT 只講植物及染料，沒有把菘藍當色名
- chinese colour 葡萄酒紅: 查過萌典、中文維基（條目與搜尋）、漢典，以及英日中網路搜尋（含名稱由來）；漢典、萌典無條目，網路搜尋未見可靠頁面（維基搜尋遇 429）
- chinese colour 蒼綠: 查過：萌典、Weblio（苍绿、苍绿色）、コトバンク均無條；網路搜尋「蒼綠 中國傳統色 顏色 名稱由來」「蒼緑 中国の伝統色 Chinese colour cang lü」。沒有描述此色的可靠頁面；中文維基百科、維基詞典、漢典拒絕程式讀取（403），未再嘗試
- chinese colour 蒼青: 查過：萌典、Weblio（苍青、苍青色）、コトバンク均無條；網路搜尋「蒼青 中國傳統色 顏色 由來」「蒼青 cangqing Chinese traditional colour」。沒有描述此色的頁面；中文維基百科、維基詞典、漢典拒絕程式讀取（403），未再嘗試
- chinese colour 蔥倩: 查過：萌典（蔥倩無條；蔥蒨為草木青翠貌，非色名）、Weblio、コトバンク；網路搜尋「蔥倩 顏色 傳統色」「蔥倩 漢語詞典 congqian」。沒有把蔥倩說明為色名的頁面；中文維基百科、維基詞典、漢典拒絕程式讀取（403），未再嘗試
- chinese colour 蔥青: 查過：萌典、Weblio（葱青、葱青色）、コトバンク均無條；網路搜尋「蔥青 傳統色 顏色 古代服飾」「葱青 congqing Dream of the Red Chamber」。沒有描述此色的頁面；中文維基百科、維基詞典、漢典拒絕程式讀取（403），未再嘗試
- chinese colour 薄荷綠: 查過：萌典、Weblio、コトバンク無條；AAT-Taiwan 300311421 拒絕程式讀取（401），未再嘗試；網路搜尋「薄荷綠 顏色 名稱由來」「薄荷色 中国語 薄荷绿 词典」只有設計、商業網站；中文維基百科、維基詞典、漢典拒絕程式讀取（403），未再嘗試
- chinese colour 薑黃: 查過：萌典、コトバンク（姜黄只是植物）、Weblio（姜黄只譯植物；姜黄色無釋義）、AAT-Taiwan 300265650 拒絕程式讀取（401）；網路搜尋「薑黃色 傳統色」「turmeric yellow jianghuang 姜黄色 词典」。沒有把它說明為色名的可靠頁面；中文維基百科、維基詞典、漢典拒絕程式讀取（403），未再嘗試
- chinese colour 薰衣草紫: 查過：萌典、Weblio、コトバンク無條；清華大學出版社試讀本未見；網路搜尋「薰衣草紫 顏色 名稱由來 lavender purple」「ラベンダー色 中国語 薰衣草紫」。只有設計網站與別的文化的薰衣草色；中文維基百科、維基詞典、漢典拒絕程式讀取（403），未再嘗試
- chinese colour 藕絲秋半: 查過：萌典、Weblio、コトバンク無條；聯合出版、中華書局、清華大學出版社試讀本未見；網路搜尋「藕絲秋半 中國傳統色 由來」「藕絲秋半 ousi qiuban Chinese colour」。沒有頁面；中文維基百科、維基詞典、漢典拒絕程式讀取（403），未再嘗試
- chinese colour 藤黃: 查過：萌典（藤黃是植物與樹脂，可製黃色顏料，未說是色名）、コトバンク藤黄、Weblio（ガンボジ）、JAANUS node/588、PIGMENT TOKYO；AAT-Taiwan 300012939 拒絕程式讀取；網路搜尋「藤黃 中國傳統色 顏料」「藤黄 中国絵画 顔料 tenghuang」。只有顏料說明，沒有頁面把藤黃用作中國色名；中文維基百科、維基詞典、漢典拒絕程式讀取（403），未再嘗試
- chinese colour 蘇方: 萌典無「蘇方」「蘇枋色」條，「蘇木」只是植物與染料（也稱蘇坊）；コトバンク「蘇方」「蘇芳」是日本色名；AAT-Taiwan 回應 401；搜尋「蘇方 蘇芳色 中國傳統色」「蘇枋色 唐代 服色」「蘇木 紅色染料 故宮」，未見把它當中國色名的可讀頁面；另以網路搜尋一次以上；中文維基對本批腳本回應 403，未再請求
- chinese colour 蘋果紅: 萌典、コトバンク（含中日辞典）無詞條；搜尋中、日文皆無色名說明。Fondation Baur（https://fondation-baur.ch/de/103）只把「苹果紅」列為豇豆紅（peach bloom）釉的中文別稱之一，建議主代理考慮作為豇豆紅的同義詞；另以網路搜尋一次以上；中文維基對本批腳本回應 403，未再請求
- chinese colour 蜜合: 萌典、コトバンク無「蜜合」「蜜合色」條；搜尋「蜜合色 紅樓夢」中、英及詞語解釋三次，只見小說原文引用與未具名說法；另以網路搜尋一次以上；中文維基對本批腳本回應 403，未再請求
- chinese colour 螺子黛: 萌典：古代畫眉的黑綠色顏料（螺黛），是化妝材料，沒有頁面把它當色名；搜尋「螺子黛 畫眉」與英文 eyebrow pigment；另以網路搜尋一次以上；中文維基對本批腳本回應 403，未再請求
- chinese colour 蟹殼青: 萌典、コトバンク無「蟹殼青」「蟹甲青」；萌典只有「蟹青：像蟹殼一樣的青灰色」（中日辞典「蟹青」亦同），但無頁面說兩名是同一色。主代理若認可蟹青即蟹殼青，可用這兩頁收錄；另以網路搜尋一次以上；中文維基對本批腳本回應 403，未再請求
- chinese colour 豆沙色: 萌典「豆沙」只解作豆餡，中日辞典同；コトバンク無「豆沙色」；搜尋「豆沙色 中國傳統色」「豆沙色 詞語解釋」未見色名說明；另以網路搜尋一次以上；中文維基對本批腳本回應 403，未再請求
- chinese colour 象牙白: 萌典、コトバンク（含中日辞典）無「象牙白」；コトバンク「象牙色」是日語詞；AAT-Taiwan 回應 401；搜尋中、英文兩次只見對譯詞典。萌典另有「牙色：淡黃如象牙的顏色」，名稱不同；另以網路搜尋一次以上；中文維基對本批腳本回應 403，未再請求
- chinese colour 象牙黃: 萌典、コトバンク無「象牙黃」「牙黃」；搜尋「象牙黃 中國傳統色」「象牙黄 词语解释」未見說明。萌典另有「牙色」，名稱不同；另以網路搜尋一次以上；中文維基對本批腳本回應 403，未再請求
- chinese colour 鉛白: 查過萌典、コトバンク、中文維基（條目與搜尋）及中文／英文網路搜尋（含名稱由來與中日英名）；中文維基「鉛白」、コトバンク「鉛白」只述白色顏料本身，萌典無詞條；沒有頁面把它當中國色名（コトバンク「鉛白色」是日語詞）
- chinese colour 銀硃: 不另立條目：萌典明言「銀硃」是「銀朱」的別名，列為 colour:zh_yinzhu 的異名
- chinese colour 銅綠: 查過萌典、コトバンク、中文維基（條目與搜尋）及中文／英文網路搜尋（含名稱由來與中日英名）；另查「銅綠色」與中文維基「銅綠色」（404）；萌典、維基「碱式碳酸铜」只述銅鏽物質與顏料，沒有頁面當色名描述。既有 ek-006611「銅綠」是 patina 表面質感，非此色
- chinese colour 銅青: 查過萌典、コトバンク、中文維基（條目與搜尋）及中文／英文網路搜尋（含名稱由來與中日英名）；另查「銅青色」；コトバンク只解作銅鏽（緑青），維基「碱式碳酸铜」列為別名；沒有頁面當色名
- chinese colour 雄黃: 查過萌典、コトバンク、中文維基（條目與搜尋）及中文／英文網路搜尋（含名稱由來與中日英名）；另查「雄黃色」（萌典 404）；萌典、中文維基只述礦物；コトバンク「雄黄色」是日本的色名，不能支持中國色
- chinese colour 雌黃: 查過萌典、コトバンク、中文維基（條目與搜尋）及中文／英文網路搜尋（含名稱由來與中日英名）；萌典只述礦物（檸檬黃）與塗改文字義；コトバンク色名「雌黄」是日本以藤黃（植物樹脂）為準的色，非中國礦物色；沒有中國色名頁面
- chinese colour 雞蛋黃: 查過萌典、コトバンク、中文維基（條目與搜尋）及中文／英文網路搜尋（含名稱由來與中日英名）；另查「蛋黃色」「蛋黃釉」；萌典無詞條，只有拍賣行形容黃釉「色近蛋黃」（屬比喻），沒有可靠頁面當色名
- chinese colour 霜色: 中文網搜（色名／中國傳統色）、英日網搜（frost colour, 中国の伝統色）、中文維基搜尋、萌典兩岸版（404）、コトバンク「霜色」（404）；沒有頁面說明此色
- chinese colour 霽紅: 萌典 霽紅／祭紅（404）、コトバンク 霽紅（字通只作「陶器の釉の色」，無色相）與 祭紅／紅釉（404）、中文維基搜尋與紅釉瓷條目（404）、中英日網搜（含故宮）；找到的紅色說明只在拍賣行、收藏者詞彙表、網文，不屬可靠來源。可另找博物館頁面補查
- chinese colour 霽藍: 不另立條目：與霽青是同一釉色，收在 colour:zh_jiqing。中文維基〈清光緒霽青象耳啣環琮式瓶〉說霽青又名「霽藍」，〈霽青描金游魚轉心瓶〉說明清藍釉習稱「霽藍」，後人稱「霽青」；兩頁同站，只算一個來源。另查萌典（404）、中英網搜
- chinese colour 青梅: 中文網搜、英日網搜（qingmei, 中国の伝統色）、中文維基搜尋；沒有頁面把青梅當色名
- chinese colour 青蓮: 萌典 青蓮（只述睡蓮）與 青蓮色（404）、コトバンク 青蓮色／蓮青（404）、中文維基搜尋（僅紙鈔「青蓮色調」等用例，無色相說明）、中日英網搜
- chinese colour 青雘: 萌典 雘（赤色石脂，非青雘）與 青雘（404）、コトバンク 青雘（404）、中文維基（丹青等只述礦物顏料）、中英日網搜；沒有頁面當色名描述
- chinese colour 鞓紅: 萌典 鞓（皮帶）與 鞓紅（404）、コトバンク 鞓紅（404）、中文維基搜尋（0 筆）、中英日網搜；只找到作牡丹品種名（paeo.de 轉述歐陽脩《洛陽牡丹記》英譯），沒有作色名的頁面
- chinese colour 鞠衣: 萌典 鞠衣／鞠塵（404）、コトバンク 鞠衣（404）、中文維基搜尋、中日英網搜；只見王后六服（衣服）之名，沒有頁面當色名
- chinese colour 韎韐: 萌典（古代武士祭服，蔽膝）與 韎（茜草染革、赤色）、コトバンク（404）、中文維基搜尋、中日英網搜；是服飾名，不是色名
- chinese colour 香蕉黃: 中文網搜、英日網搜（banana yellow, バナナ色）、中文維基搜尋、コトバンク 香蕉色（404）；只有現代設計色與 Pantone，沒有中國色名頁面
- chinese colour 駝褐: 中文網搜（元代 褐色）、英日中網搜（輟耕録）、中文維基搜尋、コトバンク 駝褐（404）；沒有頁面述及
- chinese colour 騂剛: 萌典只作紅色硬土與赤紅色的牛，不作色名；搜尋「騂剛 赤色 牛 周代 犧牲 毛色」與 "xinggang red Book of Songs" 只見牲牛，無色名用法
- chinese colour 鬱金裙: 唐詩中的裙子用語，搜尋「鬱金裙 鬱金色 唐代 染色」與 "Tang turmeric-dyed skirt yujin colour"，萌典、コトバンク無詞條，打開的頁面沒有把它當色名描述
- chinese colour 鮭紅: 萌典、コトバンク無詞條；維基百科顏色列表只列名稱與網頁色值（Salmon），無描述；搜尋「鮭紅色 名称由来 salmon pink」無中文色名的可靠描述
- chinese colour 鮮綠: 萌典無詞條；搜尋「鮮綠 顏色 辭典 中国传统色 bright green」沒有找到描述此中文色名的頁面
- chinese colour 鴨卵青: 萌典、コトバンク無詞條（鴨蛋青、蛋青是另外的詞）；搜尋「鴨卵青 釉色 瓷器」與 "duck egg blue-green glaze yaluanqing" 無可靠頁面用此名
- chinese colour 鶴頂紅: 萌典指鶴的頂冠與毒物，維基百科指含硫砒霜，字通的鶴頂是丹頂；搜尋「鶴頂紅 顏色名」與 "crane crest red colour" 沒有作色名的描述
- chinese colour 鷹背褐: 搜尋「鷹背褐 麝香褐 輟耕錄 寫像訣」與 "eagle's back brown Yuan"，萌典無詞條，沒有打開到描述此色的可靠頁面
- chinese colour 麝香褐: 搜尋「鷹背褐 麝香褐 輟耕錄 寫像訣」與 "musk brown Yuan"，萌典無詞條，沒有打開到描述此色的可靠頁面
- chinese colour 黃丹: 中文維基百科黃丹僅為消歧義頁，顏色義指日本的黄丹；萌典無詞條；搜尋「黃丹 色名 鉛丹 中國 袍服」未見中國色名的描述
- chinese colour 黛紫: 萌典、コトバンク無詞條；搜尋「黛紫 黛藍 傳統色 黛色」與 "dai blue-black 黛紫" 只有匿名部落格，清華大學出版社試讀只講黛這種畫眉礦物
- chinese colour 黛藍: 萌典、コトバンク無詞條；搜尋「黛紫 黛藍 傳統色 黛色」與 "dai blue-black 黛蓝" 只有匿名部落格，清華大學出版社試讀只講黛這種畫眉礦物
- chinese combination 相生間色: 唯一找到的列舉在中文維基「五方色」的「在朝鮮的發展」一節，屬韓國說法（已作為상생간색收錄）；搜尋「相生間色 靘 纁 硅 黻 黯」及英文維基未見中國來源
- chinese combination 相克間色: 同上：中文來源只在朝鮮一節列「相剋間色」；其五色即五間色（已收五間色），不另立
- chinese combination 文: 只有《考工記》一句定義青與赤；萌典「文章」「章」等詞條未給此配色義，不算通行名稱
- chinese combination 章: 只有《考工記》一句定義赤與白；萌典「章」未給此配色義，不算通行名稱
- chinese combination 繡: 《考工記》只說五采備，未列出組成色；通行義是刺繡。搜尋「黼黻文章 青與赤謂之文」、萌典「繡」
- chinese colour 膚色: 萌典與維基百科指人的皮膚顏色，不是一個固定的色名；搜尋「膚色 顏色名 肉色 中國傳統色」與 "skin colour colour name" 未見作色名的可靠頁面
- japanese combination 薄: same set as 芒 (すすき): Sengoku Daimyo heads it "Susuki (also usu)" and kariginu 薄 has the colours and season of 芒; entered once as 芒. searched ja: 襲の色目 薄 女房装束; en: Sengoku Daimyo kasane no irome
- japanese combination 紺白幕: no source states which colours belong to it (only the name suggests them). searched ja: 紫白幕/紺白幕/黄黒幕 (浅黄幕 query and 紫白幕 query); found only Wikipedia 幕, which names it among 斑幕 without stating its colours, and rental-shop pages (not sources)
- japanese combination 紫白幕: no source states which colours belong to it (only the name suggests them). searched ja: 紫白幕/紺白幕/黄黒幕 (浅黄幕 query and 紫白幕 query); found only Wikipedia 幕, which names it among 斑幕 without stating its colours, and rental-shop pages (not sources)
- japanese combination 黒黄幕: no source states which colours belong to it (only the name suggests them). searched ja: 紫白幕/紺白幕/黄黒幕 (浅黄幕 query and 紫白幕 query); found only Wikipedia 幕, which names it among 斑幕 without stating its colours, and rental-shop pages (not sources)
- japanese combination 五色吹流し: no page names it as a colour set: the pages found (HugKum, Wikipedia 吹流し) only describe the streamer of carp banners as having five colours
- korean colour 명황색: No prose definition. Searched 우리말샘 and ko.wiktionary (no entry), no 복식사전 page (only listed by name in its 황색 article), web search in Korean; mins01 list and Korean Color Atlas give name, value and gloss only.
- korean colour 행황색: No prose definition. Searched 우리말샘, ko.wiktionary, 복식사전, web search in Korean; only mins01 list, atlas gloss and a forum repost (not usable).
- korean colour 토황색: No prose definition. Searched 우리말샘, ko.wiktionary, 복식사전 (name listed only), web search in Korean; a garment record names a 토황색 jacket without describing the colour.
- korean colour 지황색: No prose definition. Searched 우리말샘, ko.wiktionary, 복식사전 (지황 listed by name only), web search in Korean; only mins01 list and atlas gloss.
- korean colour 취람색: No prose definition. Searched 우리말샘, ko.wiktionary, 복식사전, web search in Korean, two university theses; list entries only.
- korean colour 양람색: No prose definition. Searched 우리말샘, ko.wiktionary, 복식사전, web search in Korean, two university theses; list entries only.
- korean colour 청현색: No definition. encykorea 빛깔 names it among colour names taken from nature or objects but does not describe it; 우리말샘, ko.wiktionary and 복식사전 have no entry.
- korean colour 연람색: No prose definition. Searched 우리말샘, ko.wiktionary, 복식사전, web search in Korean, two university theses; list entries only.
- korean colour 벽람색: No prose definition. Searched 우리말샘, ko.wiktionary, 복식사전, web search in Korean, two university theses; list entries only.
- korean colour 숙람색: No prose definition. Searched 우리말샘, ko.wiktionary, 복식사전, web search in Korean, two university theses; list entries only.
- korean colour 명록색: No prose definition. Searched 우리말샘, ko.wiktionary, 복식사전, web search in Korean; only mins01 list and atlas gloss.
- korean colour 춘유록색: No prose definition. Searched 우리말샘, ko.wiktionary, 복식사전, web search in Korean; only list entries.
- korean colour 진초록색: No prose definition. Searched 우리말샘, ko.wiktionary, 복식사전, web search in Korean; only mins01 list and atlas gloss.
- korean colour 흑록색: No prose definition. Searched 우리말샘, ko.wiktionary, 복식사전, web search in Korean; only list entries.
- korean colour 흑청색: No prose definition. Searched 우리말샘, ko.wiktionary, 복식사전, web search in Korean; only list entries.
- korean colour 청벽색: No prose definition. Searched 우리말샘, ko.wiktionary, 복식사전, web search in Korean; only list entries.
- korean colour 연지회색: No prose definition. Searched 우리말샘, ko.wiktionary, 복식사전, web search in Korean; only mins01 list and atlas gloss.
- korean colour 홍람색: No colour definition. 우리말샘, ko.wiktionary, ko.wikipedia, 복식사전 (no page); web search in Korean for the word and hanja; web search in English/Japanese with romanisation and hanja; 홍람 found only as a name of safflower, not of this colour; mins01 value list only.
- korean colour 벽자색: No definition. 우리말샘, ko.wiktionary, ko.wikipedia, 복식사전 (no page); web search in Korean for the word and hanja; web search in English/Japanese with romanisation and hanja; only 벽색 (another colour) and list values.
- korean colour 휴색: No description of the colour. 우리말샘, ko.wiktionary, ko.wikipedia, 복식사전 (no page); web search in Korean for the word and hanja; web search in English/Japanese with romanisation and hanja; encykorea 빛깔 only lists the name; 우리말샘 has 휴칠 (lacquering), which is not tied to this colour name.
- korean colour 담주색: No definition. 우리말샘, ko.wiktionary, ko.wikipedia, 복식사전 (no page); web search in Korean for the word and hanja; web search in English/Japanese with romanisation and hanja; only list mentions (a paper table, a crowdfunding page).
- korean colour 흑홍색: No definition. 우리말샘, ko.wiktionary, ko.wikipedia, 복식사전 (no page); web search in Korean for the word and hanja; web search in English/Japanese with romanisation and hanja; only the mins01 value list.
- korean colour 군청: 不另立條目：우리말샘對「군청」和「군청색」的釋義相同，只差字尾「색」，列為 colour:korean_guncheongsaek 的異名。另查韓文維基、英文與韓文維基詞典、韓文網搜（詞源）及 2005 年 KS 色名新聞稿
- korean colour 보라: 不另立條目：우리말샘對「보라」和「보라색」的釋義相同，只差字尾「색」，列為 colour:korean_borasaek 的異名。另查韓文維基、英文與韓文維基詞典、韓文網搜（詞源）及 2005 年 KS 色名新聞稿
- korean colour 연분홍: 不另立條目：우리말샘對「연분홍」和「연분홍색」的釋義相同，只差字尾「색」，列為 colour:korean_yeonbunhongsaek 的異名。另查 2005 年 KS 色名新聞稿
- korean colour 분홍: 不另立條目：우리말샘對「분홍」和「분홍색」的釋義相同，只差字尾「색」，列為 colour:korean_bunhongsaek 的異名。另查 2005 年 KS 色名新聞稿
- korean colour 연두: 不另立條目：韓文維基詞典對「연두」和「연두색」的釋義相同，只差字尾「색」，列為 colour:korean_yeondusaek 的異名。另查 2005 年 KS 色名新聞稿
- korean combination 오채: 民俗大百科列為오방색的別名（已有 ek-016982），民族文化大百科列為단청的別名；不是另一組顏色
- korean combination 청홍: no set name in general use: the one page found only speaks of ‘청·홍’ wrapping paper for weddings
- european colour ottanio: A variant of teal (colour:teal_eu), whose row of the word list already names it. it.wikipedia Ottanio calls it teal in English and gives no origin of the Italian word; Treccani vocabolario/ottanio has no entry; no zh or ja page found. Searched: it.wikipedia, treccani, "colore ottanio origine del nome petrolio ottano", "ottanio colore significato etimologia dizionario", "オッタニオ 色 イタリア".
- european combination Blu e giallo di Deruta/Faenza maiolica: 沒有找到把藍黃兩色作為固定名稱的配色；搜尋 "maiolica di Deruta Faenza colori blu e giallo" 並讀 it.wikipedia Maiolica
- european combination Figure rosse / nere (red-figure, black-figure): 紅繪與黑繪是陶瓶彩繪技法名稱，不是配色名稱；讀 en.wikipedia Red-figure pottery，搜尋 "ceramica greca figure nere figure rosse"
- european combination Pompeian red and black wall scheme: 沒有通用的配色名稱，只有第三樣式用黑、紅大色面的描述；讀 en.wikipedia Pompeian Styles，搜尋 "Pompeii red and black backgrounds Third Style"
- european combination Bauhaus colour-form correspondence: 是顏色與形狀的對應理論（黃三角、紅方、藍圓），沒有配色名稱；搜尋 "Bauhaus Kandinsky gelbes Dreieck rotes Quadrat blauer Kreis"
- european combination Le Corbusier architectural polychromy: 名稱指 43 色與 63 色的色彩系統，不是一組固定配色，來源也未列全部色名；讀 ru.wikipedia，搜尋 "Polychromie Architecturale 1931 1959"
- european combination Lowicz stripes: pasiak łowicki 是條紋布名稱，顏色隨時期改變，沒有固定的一組色；讀 pl.wikipedia Strój łowicki，搜尋 "pasiak łowicki kolory pasów"
- european combination Kalocsa embroidery colours: 是刺繡工藝名稱，不是配色名稱（該頁列有約六個主色各兩階）；讀 hu.wikipedia Kalocsai hímzés，搜尋 "Kalocsa embroidery colours"
- european combination Matyó embroidery colours: 是刺繡工藝名稱，不是配色名稱；讀 hu.wikipedia Matyó hímzés，搜尋 "Matyó embroidery colours"
- european combination Vyshyvanka red and black: 紅黑是烏克蘭刺繡常見色，未見作為配色名稱的用法（各地配色不一）；讀 uk.wikipedia Вишиванка，搜尋 "Ukrainian vyshyvanka red and black"
- japanese combination 中村座式定式幕: 定式幕 (ek-017768) already holds this order of the Nakamura-za as one of its colour sets
- japanese combination 市村座式定式幕: 定式幕 (ek-017768) already holds this order of the Ichimura-za as one of its colour sets
- japanese combination 紫裾濃威: one hue graded from pale to deep, not a set of colours; read kotobank 紫裾濃 and 威し
- japanese combination 四房: no page read uses this name for the four tassels; read kotobank 青房, gendai.media and en.wikipedia Dohyō
- japanese combination 莟紅梅: same set as existing つぼみ梅 (紅梅 over 蘇芳/濃蘇芳); https://costume.iz2.or.jp/color/531.html gives 莟紅梅 紅梅/蘇芳, usable as an alias and second account for つぼみ梅
- japanese combination 面柳: only ikiya.jp and spark-a.com (author unknown; not sources) found; searched kotobank.jp and the web for the name with 襲の色目, and the saved ja.wikipedia 襲の色目 / 色目 and kariginu tables
- japanese combination 葉桜: only ikiya.jp and spark-a.com (author unknown; not sources) found; searched kotobank.jp and the web for the name with 襲の色目, and the saved ja.wikipedia 襲の色目 / 色目 and kariginu tables
- japanese combination 破菖蒲: only ikiya.jp and spark-a.com (author unknown; not sources) found; searched kotobank.jp and the web for the name with 襲の色目, and the saved ja.wikipedia 襲の色目 / 色目 and kariginu tables
- japanese combination 根菖蒲: only ikiya.jp and spark-a.com (author unknown; not sources) found; searched kotobank.jp and the web for the name with 襲の色目, and the saved ja.wikipedia 襲の色目 / 色目 and kariginu tables
- japanese combination 花菊: only ikiya.jp and spark-a.com (author unknown; not sources) found; searched kotobank.jp and the web for the name with 襲の色目, and the saved ja.wikipedia 襲の色目 / 色目 and kariginu tables
- japanese combination 比金襖: only ikiya.jp and spark-a.com (author unknown; not sources) found; searched kotobank.jp and the web for the name with 襲の色目, and the saved ja.wikipedia 襲の色目 / 色目 and kariginu tables
- japanese combination 苦丹色: only ikiya.jp and spark-a.com (author unknown; not sources) found; searched kotobank.jp and the web for the name with 襲の色目, and the saved ja.wikipedia 襲の色目 / 色目 and kariginu tables
- japanese combination 橘: only ikiya.jp and spark-a.com (author unknown; not sources) found; searched kotobank.jp and the web for the name with 襲の色目, and the saved ja.wikipedia 襲の色目 / 色目 and kariginu tables; kotobank has only 花橘, an existing entry
- japanese combination 柳重: kotobank 柳襲 is the existing 柳 entry; the separate 淡青/淡青 account of 柳重 is only on ikiya.jp / spark-a.com
- japanese combination 山吹: same set as existing 花山吹: kotobank 山吹襲 gives 薄朽葉/黄 and equates it with はなやまぶき
- japanese combination 菖蒲重: same name and set as existing 菖蒲 (costume.iz2.or.jp/color/458.html calls 菖蒲 菖蒲重; kotobank 菖蒲襲 萌葱/濃紅梅 is already a row there); the 菜種/萌黄 account is only on ikiya.jp / spark-a.com
- japanese combination 菊重: kotobank 菊 (菊襲) is the existing 菊 entry; the 白/淡紫 pairing under 菊重 is only on ikiya.jp / spark-a.com; kotobank 菊重ね is a women's layering with several accounts
- japanese combination 枯野: same set as existing 枯色: kotobank 枯色 says the kasane name is 枯野; kotobank 枯野 gives 黄/薄青 (or 白), usable as alias and further accounts of 枯色
- japanese combination 森田座式定式幕: same set as existing 定式幕
- european combination Household Division blue-red-blue: No name for the set found: footguards.ca calls blue, red, blue a tie in the Royal Racing Colours; searched the page and en.wikipedia Household Division.
- european combination Royal racing colours (purple and scarlet): No name in general use stated: theheraldrysociety.com describes the registered colours of H M The Queen (purple, gold braid, scarlet sleeves) as one owner's racing colours.
- european combination Rothschild racing colours: One family's registered racing colours with variants per member; rothschildarchive.org pages returned 404; read tbheritage.com, searched 'Rothschild racing colours'; no page read names the set.
- european combination Trois crayons: A drawing technique with black, red and white chalk, not a named colour combination (same ruling as red-figure pottery).
- cross-cultural combination yellow-black hazard stripes: the pages 警戒色 (ja), Hazard symbol and Barricade tape (en) give the colours but no general name of the set

## Re-run on 2026-12-31, at 2e840d5

- 1: carried over — fix diff only docs, product unchanged
- 2: carried over — fix diff only docs, product unchanged
- 3: carried over — fix diff only docs, product unchanged
- 4: carried over — fix diff only docs, product unchanged
- 5: re-tested — entry-id probe re-ran against moved trunk (main=052599e), 0 clashes; full data comparison vs trunk 0 clashes, 0 renamed, 0 search-form losses
- 6: carried over — fix diff only docs, product unchanged
- 7: carried over — fix diff only docs, product unchanged
- 8: carried over — fix diff only docs, product unchanged

## Re-run on 2027-01-01, at 60a3554

Why: trunk (`origin/main`) merged PR #51 (13 Korean wuxia stock characters, ids
ek-016977–ek-016989), which this branch had also used for its colour entries.
The fix merged trunk and renumbered all 1,025 new colour ids by +13
(ek-016977–ek-018001 -> ek-016990–ek-018014). Everything below ran in a fresh
clone checked out at 60a3554 (`/private/tmp/claude-501/s/722786487150/scratchpad/retest-60a3554`),
with `main` set to trunk 3379a90. Scripts and raw outputs for this run are in
the session scratchpad (`verify_shift_total.py`, `verify_checks_ms.py`,
`retest_check3.py`, `run_row1.py`, `run_groups.py`, `run_row7.py`,
`run_chat.py`, `run_chat_q4.py`, `check_korean.py` and their `*.txt` outputs).

- 1: re-tested — `search` via `run_row1.py`: 朱紅 -> ek-016990, 靛藍 -> ek-016991, 赭色 -> ek-016992 (first hit); every culture's basic colours still found first (紅 ek-016993, 赤 ek-017011, 빨강 ek-017395, White ek-017127, red ek-017138, ...); earlier gaps unchanged: kana あか/しろ/くろ/あお 0 hits, 흰색/빨간색/검은색 0 hits, `zhu hong` finds only ek-009929, `akaneiro` nothing. The "search every listed word" script of the first run was not re-run; its gaps are data (word list), not ids.
- 2: re-tested — `show ek-016990/016991/016992` print every field line with sources, 參考色碼：（無資料）; counts over 768 colour names (incl. sepia secondary): name_origin 421, regions 621, periods 323, history 333, readings 257, cultural meaning 49, visual traits 768, reference_colour 0 — identical to the first run.
- 3: re-tested — `show ek-017830` (紫村濃, was ek-017817) shows two 組成顏色 accounts with members 紅色（ek-017006）、紫（ek-017282）; `show ek-017006` (紅色, was ek-016993) lists 用於配色 including 紫村濃（ek-017830）; script recount: 238 of 258 new combinations have a linked member, 1001 of 1620 member places linked, 0 dangling — identical to the first run.
- 4: re-tested — the nine `colours --region/--period/--year` queries re-ran (`cli-groups.txt`, `cli-rows-4-6.txt`); group counts identical to the first run (Tang China 86 = 0/11/0/72/3, Japan 1780 290 names, Japan 江戶 128 combos, Korea 朝鮮 7 combos, Europe 1500 60, France 1780 19 = 0/8/2/7/2 plus 「另有 26 個色名屬於整個歐洲…」 line re-captured in full (`france-1780-full.txt`), China -500 86, Japan no period 290).
- 5: re-tested — probe `test_ids_against_trunk.py` passed at 60a3554 (main=3379a90). Full renumber audit `verify_shift_total.py` + `verify_checks_ms.py`: selection.jsonl old colour id +13 -> same key for 1025/1025; new ids ek-016990–ek-018014; ids ek-016977–ek-016989 are now the 13 `type:*_ko-modern` keys; vs trunk 16987 shared ids, 0 key clashes, trunk's 13 keys unchanged; research.jsonl (26,667 rows), source-quotes (16,721), source-paraphrases (547), word-list.jsonl and the four built colour files all equal to the pre-fix tree after shifting ids (+ nested member ids); records-types and stock-characters gained exactly the 13 Korean rows, identical to trunk; snapshot.json: 0 lost, 0 changed, exactly the 13 Korean ids added; manifest hashes changed only for the 5 renumbered data files; entry ids unique across 18 name-bearing files (18,010 ids, 0 duplicates), ids ek-016977–016989 exist only as stock characters. checks.jsonl has the same 21,224 keys after the shift, 0 missing/extra, and identical result/independent/reason; hashes are unchanged except on 236 colour_sets keys whose value carries member colour ids (414 rows, 424 checks) — the hash covers the value, so shifting member ids changes it; each new hash recomputes from its research row (`pipeline/records.py` research_hash), 0 mismatches (21,595 of 21,599 match, the same 4 stale rows before and after the fix).
- 6: re-tested — `pool --subcategory` for all ten subcategories: colour names 155/295/193/125/0 (cross-cultural exit 1 找不到相符的子分類詞彙), combinations 24/154/7/69/5 — identical to the first run.
- 7: re-tested — the error flows re-ran (`cli-row-7.txt`): unknown word exit 1; no region, --region mars, wrong dynasty, ambiguous 攝政, --year abc, --year 0, year+period exit 2 with the same messages; international exit 1; --json same content; missing data file names visual-basics-colour-name.jsonl and asks to reinstall, exit 2 — all identical to the first run.
- 8: re-tested — plugin installed from the 60a3554 clean copy into an empty CLAUDE_CONFIG_DIR (marketplace add + install succeeded, version 60a355422d21); four fresh `claude -p` sessions answered as before: Tang China 86 names with 11 當時已有 + 3 combos + 72 unknown; 茜色 Japan/China side by side with sources; 量子極光紫 「沒有，資料集中找不到」; with the colour-name data file removed the session names the missing file and suggests reinstalling. (In `-p` mode the agent read the data files directly because the CLI was not approved; same pattern as the first run.)

Korean wuxia words from trunk: `show ek-016977..ek-016989` all exit 0, each a 角色典型 with subcategory 韓國現代作品與大眾文化; searching each of the 13 Korean names returns its id first (고수 total 2, others total 1), stock_character origins ['ko-modern'].

Carried over from the first run: nothing — every row was re-run at 60a3554.

## Requirements change 2027-01-01 (episode reopen)

The round-3 review closed the first episode NON_CONVERGENT. On 2027-01-01 the user
confirmed three new obligations in the intent (commit 85a0d46): check rows align
with research rows one by one wherever a key is partly verified (a wholly
unverified batch that honestly publishes 未查證 stays); the colour-field maintenance
behaviour is tested; the guide's Names rule states the per-place boundary. This
reopens the review episode
with fresh reviewers (Round 1 of a new episode); the plan records it as W3-01 and
plan Risk 6. Evidence above still holds for the requirements it tested: word lists,
entry ids, user-visible lookup output and the entry-id probe are unchanged by the
fix; the acceptance test is run again at the fix commit because the 已查證 mark
changes for the rows that gain checks. The spec's `confirmed-behavior` line is
re-pinned to the confirmed text (`2027-01-01 @b2b1259`), as a changed requirement
recomputes it. The adversary of the reopened Build round found two further defects
in the fix round (ko readings refused at the CLI parse gate; the Names rule's
enforcing test blind to original name forms), fixed by a later commit; the
acceptance test runs again on that content.
