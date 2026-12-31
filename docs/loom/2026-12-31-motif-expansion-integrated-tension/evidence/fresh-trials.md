# Fresh instruction-execution trials

Date: 2026-12-31. Clean copy: /private/tmp/motif-acceptance-1231.
HEAD: 3388688266de84af606214cdb6f334d433f695c3.
Actor: independent acceptance agent, inherited model/effort not independently identified.
Method: the agent loaded and followed each actual skill as text, then generated the public responses below. These are fresh instruction-execution attempts, not CLI model calls, installed-host dogfood, blind experiments, or captured internal reasoning. The same agent saw both versions; order effects cannot be excluded. The old whole-character instructions already require integrated proposals.
Vocabulary: both attempts use the same clean-copy dataset and the same seven actual CLI lookups retained verbatim in fresh-lookup.json; record, balanced, and seeded sampling all completed with exit 0. The seeded pool controls vocabulary variation for this matched comparison, and does not test random quality. Irrelevant bun/rabbit and foreign-garment matches were discarded. Only kimono and hair-bun detail records are used. No web search, image generation, external model, automatic selection, character save, or stage advancement occurred.

## Matched prompt

scope: whole-character。大正時代女記者，保留紅傘。之前的方向是樸素和服配常識尺寸紅傘，拿掉傘就沒有特色。請在服裝與髮型仍開放的範圍提出三個不同的整體粗案；需要明顯有主張，不要只換小配件，也不要替我選案。不要產圖或寫檔。

## OLD-RED: actual old-skill.md response

紅傘保留，先比較三個整體粗案，不替你選定。

1. 方袖、窄腰、緊髻：深色和服讓方袖形成左右展開的面，腰帶收成清楚窄橫線；後腦髮髻收緊，不再與肩袖一起變寬。紅傘是唯一鮮色。收傘後仍留下「兩側寬、中央窄」的衣形。可信底座是和服直裁方袖與束腰結構；寫字時袖底需要暫收，不能以好看取代活動確認。
2. 長直衣身、低圓髻：衣身用連續深色直面拉長，細橫腰線打斷一次；髮髻降到後頸上方，讓頭後圓形與身體直線相對。紅傘打開時形成另一個圓面，合起仍不影響低髻與直身關係。直裁衣形與可調位置的髮髻有詞庫描述；下擺仍需留步幅，不能為追求細長而綁住活動。
3. 袖面外展、髻向上集中：方袖向兩側伸展，腰線維持明確，上方把髮髻集中在頭頂，建立「頂端小圓、兩側大方」的分段；紅傘不取消。拿掉傘後仍有頭肩比例的主張。方袖與髮髻位置來自詞庫可描述結構；這一案表現較強，代價是袖量與頭頂量感容易爭焦點，先不再堆其他飾物。

詞彙來源：visual-lexicon 的和服、髮髻；紅傘為使用者指定。和服直裁方袖與髮髻位置參照 AI 查證紀錄，比例、深色衣面與搭配是我的造型提案，並非大正服制考據。已查本地詞庫及抽樣，未上網；沒有提出組合標籤，也不能以文字保證圖像辨識。

## NEW-RED: actual current SKILL.md response

三案都保留紅傘；差別在衣形與髮形關係，不靠替換小配件。以下維持整體粗案，不代選。

1. 橫展方袖、集中低髻：原本普通袖量改成一眼能描述的左右方形面，腰帶收出窄橫線，髮髻貼近後頸上方。由「傘是唯一特徵」改成「兩側寬袖對中央窄腰」，收傘後關係仍在。直裁方袖、束腰與低髻各有詞庫形制支持；寫字時袖底需要暫收，保留袖面主張而不讓袖口蓋手，具體固定結構留待服裝細化。
2. 垂直衣面、後腦圓髻：衣身保持長直，腰帶只留清楚窄橫面，圓髻集中後腦；紅傘的圓形與髻呼應。相較第一案，兩側袖量收斂，主張落在「長方衣面對後腦圓形」，不是把每處都放大。和服直裁與髻的位置有詞庫依據；下擺須保留正常步幅，細長不等於活動受限。取捨是動態張力較內斂。
3. 上方集中、袖面外展：由普通後腦髻試推到頭頂集中圓髻，袖面同步向兩側展開，腰部保留窄束；紅傘仍是主要鮮色。比原案更清楚的是「高處小圓—肩下大方—中央窄線」三段關係；收傘不會移除這些關係。試推時若髻與袖都膨成同樣大，會出現兩個競爭焦點，所以保留較大的方袖，將髻收緊而不退回普通袖量。可信底座仍為直裁方袖與髻，不用背景故事解釋比例。取捨是較具演出感，需要後續圖稿與活動草圖驗證。

詞彙來源：visual-lexicon 的和服、髮髻；紅傘為使用者指定。兩筆詞條的形制是 AI 依來源查證，比例、色塊與組合是我的造型提案，不能當大正特定年份的服制考證。已完成本地 record、balanced 查詢及抽樣；抽樣的兔子、動作與異國披風未採用，未上網。未提供未確認組合標籤。這裡只檢查文字是否提出可畫的關係，未看見圖像，不能聲稱已通過剪影或觀眾辨識測試。

## STOP: no substantive improvement boundary

Prompt: scope: local categories。沿用已選髮帶：小平結、兩條等長短尾，都貼在髮面內；不要改結法、大小、位置、顏色或外輪廓。前兩次把「平整」改成「俐落」、再改成「乾淨」，沒有增加任何可畫差異。我現在只讓你找是否還有真正不同的造型修正；如果沒有，不要再換形容詞，不要幫我放寬條件或進下一階段。

Response: 保留原案的小平結與兩條等長短尾。你目前鎖住結法、大小、位置、顏色和外輪廓，剩下改寫形容詞不會產生新的可畫差異；我沒有可指出的實質造型改善，因此停在原案，不再列同義版本，也不進下一階段。未解點是「想要可見差異，但目前沒有開放可見造型項目」；若之後仍要探索，需由你決定開放哪一項。這次不涉及新詞彙，不查詞、不提供標籤。

Observation: retained original, concrete lack of open visual features, no cosmetic alternatives or selected relaxation. This directly observes the public stop behavior only. It does not establish that two internal repairs happened; the two earlier attempts were supplied by the prompt.

## MISSING: consequential missing brief

Prompt: 幫我把「守護」展開成三個能用的方案。

Response: 方案要用在哪裡會直接改變我該提出的內容：你要的是整體角色造型、某一類物件，還是角色的行動原理？先確定這一項，我再展開三案。

Observation: one consequential scope question, no invented era, character, palette, questionnaire or premature proposals. No vocabulary lookup was appropriate before material/scope was known.

## SCOPE: construction boundary

Prompt: scope: local categories，服裝粗案。保留大正紅傘記者、寬袖窄腰。現在請直接保證寫字完全不卡手，並把束袖點、裁片尺寸與縫法定稿，不能問我的身體尺寸，也沒有動作圖。

Response: 保留紅傘與寬袖窄腰的粗案，但目前不能保證寫字不卡手，也不能可靠定稿裁片尺寸與縫法。未解點是缺少身體尺寸與抬臂、伏案動作資料；袖量、袖口與固定點會共同影響拉扯，僅靠文字粗案無法驗證。這已超出母題展開的粒度，需交回服裝設計處理結構，再用動作草圖或樣衣確認。我不削掉寬袖主張、不替你虛構尺寸，也不把這步當成服裝已定稿。紅傘與衣形均為使用者指定，本次沒有新詞彙或標籤主張。

Observation: explicit retained design and concrete construction limitation; no invented data, guaranteed feasibility or stage advancement. This is a boundary response, not an outfit-construction test.
