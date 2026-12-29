# Leading line and whole outfits — acceptance test evidence

Tried on 2026-12-29, in a clean copy of the project at 2fa1f6c. No trial ran at 2fa1f6c: the last one
ran at c5fcebd, and between c5fcebd and 2fa1f6c only the intent, the spec, the plan and
the report changed. The skill files and the tests are the same at both commits
(`git diff --stat c5fcebd 2fa1f6c -- plugin tests` prints nothing).

Three testers who had not made the change split the rows. The first run was at
e6005b0; the re-runs were at 639a3bc, f83ce4b, 5d2f5bc, 4128a9b and c5fcebd. Their notes follow word for
word, only with lower heading levels and with commit ids brought up to date
after unpushed history was rewritten. The "ev/", "runs/", "work/", "rework/",
"ev2/" and later "rework" files that they name were temporary and are not kept; the
quotes here back the verdicts. In the report, row 17 is `works` by the re-run;
its first verdict was `partly`.

| Rows | Section |
|---|---|
| 1, 2, 3, 6, 9, 10, 12, 13 | First run, tester A |
| 4, 5, 7, 11, 14, 16 | First run, tester B |
| 8, 15, 17, 18 | First run, tester C |
| 17, 18 again | Re-run at 639a3bc, tester C |
| 16 again, UI flows | Re-run at 639a3bc, tester B |
| 1 and 16 again | Re-run at f83ce4b, tester B |
| 1, 3, 6 again, no program, no lookup | Re-run at 5d2f5bc, tester A |
| 4, 14 again | Re-run at 5d2f5bc, tester B |
| 1, 3, 4, 6, 8, 9, 10, 12, 13, 14, 16 again | Re-run at 4128a9b, tester B |
| 4, 8, 14 again | Re-run at c5fcebd, tester B |

The section at 5d2f5bc, tester B, tested a rule about the outfits of others.
The user deleted that rule on 2026-12-29, so its case 3 and its three findings
no longer describe the change; the sections after it replace them.

## First run at e6005b0, tester A

### Tester A - rows

Tested commit e6005b04d3d2ec184f90744efc16ddd3ddd675b8, clean copy made with git archive.
Runs (full text in ev/): run1 school girl, run2 florist, run3 passer-by = complete replies; run4 no program and no lookup, run5 faction line and mismatch = short targeted runs, only the affected parts written.
Limits for every row: one AI both followed the skill and judged the reply; five characters are a small sample; nothing was drawn as a picture. In run2 and run5 the `motif-expansion` proposals were made in a short form (style and garment lookup, no random sample and no mandala grid). No automated test was run by this tester.

#### Setup
Works. The archive copy ran as it is: the skill files opened, `ekotoba find / show / check` answered, and the draw command ran. Not tried: installing through the plugin marketplace.

#### Row 1 - works
Report: 高中女生和花店老闆的設定都寫出主要線條、選它的原因和出現的部位；另一個不設線條的角色，完成時說明了為什麼不設。
How tried: run1, run2 complete; run4 targeted for "none".
Came back: run1 「曲線：她把快要消失的聲音一段段圈住、留下來；髮型…眉毛…領子…鞋頭…耳罩…相反的直線：她不肯剪掉任何雜音；瀏海」. run2 「曲線：他留下別人不要的彎花，也總是彎下腰去看它們；上背、頭髮、鼻子、圍裙下緣」. run4 has no row; the reply says 「沒有設。我找過曲線和直線的理由，但他做的事和在意的事都沒有指向哪一種」.
Evidence: ev/run1-schoolgirl.md, ev/run2-florist.md, ev/run4-no-program-no-lookup.md.

#### Row 2 - works
Report: 指定「整間公司都是直線、方正」時，角色照著用直線；三個寫實的現代角色都只用一般人會有的髮型、領子和鞋子，外形沒有變奇怪。
How tried: run5 targeted (line fixed by the work's faction); run1 and run2 for realistic modern people.
Came back: run5 「直線：石垣保全的人都是這種設計（你決定的）」, and 「外形維持一般人的寬度，沒有誇張的方肩」. A line fixed directly by the user, without a faction, was not tried separately.
Evidence: ev/run5-faction-mismatch.md, ev/run1-schoolgirl.md, ev/run2-florist.md.

#### Row 3 - works
Report: 花店老闆的設定寫出「工作服風格」和適合他的原因；另外兩個現代角色也有寫。高中女生穿制服，所以不寫風格，並說明了原因。
How tried: run2 complete; run4, run5 targeted; run1 is the uniform case.
Came back: run2 「工作服風格：他整天碰水、搬桶子，也只買耐穿的東西」, word looked up. run5 「極簡風：她不想引人注意，也只買能反覆穿的衣服」. run4 「商務休閒：他不在意穿著，公司能接受就好」. run1 「這套是制服，所以沒有現代穿搭風格的名稱」, the exception of Acceptance 5.
Evidence: the four files.

#### Row 6 - works
Report: 沒有指定時，每次都真的用程式抽出方法，完成時也說明抽到哪一種；重複抽 60 次，結果會變，而且只出現列出的方法。
How tried: the skill's command ran for run1 (4 names), run2 (3 names) and run5 (4 names), then 30 times with 3 names and 30 times with 2 names; the item draw 10 times with 3 names.
Came back: run1 Activity and occasion; run2 Lead item; run5 Wardrobe. 30 draws of 3: Activity 7, Lead item 12, Wardrobe 11. 30 draws of 2: Lead item 16, Wardrobe 14. 10 item draws: 4 / 4 / 2. No name outside the list came up.
Note: which methods are left out is the AI's judgement before the draw; the program only guarantees that a name not given is not drawn. In the runs Contrast, Silhouette and Options per part were left out as the table says.
Evidence: draws quoted here; decisions written before the draws in ev/decisions-before-draw.md.

#### Row 9 - works
Report: 每套新衣服都說得出最顯眼的一件，以及其他衣服怎麼配合它；路人沒有套用這項。
How tried: run1, run2 complete; run4, run5 targeted; run3 as the exception.
Came back: run1 「寬大的針織開襟衫：襯衫、長褲和鞋子照校規穿，沒有花紋，顏色比它淡或暗」. run2 「帆布長圍裙：襯衫、長褲和靴子都沒有花紋，讓它最先被看到」. run3 has no 設計重點 row.
Evidence: ev/run1 to run5.

#### Row 10 - works
Report: 衣服都符合各人的生活和預算，並寫出使用痕跡，例如高中女生被拉長的左袖口、花店老闆圍裙上的水痕；路人只有日常磨損。
How tried: every garment of run1 and run2 compared with 現在的生活, 身分 and 人物核心; run3 against the plain-character rule.
Came back: run1 「左袖口被拉長變形，比右邊長約 3 公分，邊緣起毛」, from wrapping the recorder against wind. run2 「圍裙下緣有一圈較深的水痕，右大腿的窄袋口磨得發白」; means: 「收入剛好夠用，衣服穿到破才換」, apron from an old truck canvas, rubber boots for water. run3 「鞋跟外側有輕微磨損」.
Evidence: ev/run1, run2, run3.

#### Row 12 - works
Report: 兩套完整服裝都維持先決定的大形狀：高中女生上寬下窄，花店老闆又高又窄。
How tried: the shape was written down before the method was drawn, then compared with 整套輪廓 and 版型 of the finished outfit. Judged from the text only.
Came back: decided "round full short hair, wide hip-length top, thin legs"; finished 「針織衫從肩到臀蓬成一個圓筒，臀部以下是兩條細直的腿」. Decided "tall, narrow, stooped, long apron"; finished 「一條窄長的柱子：圍裙從胸口直落到小腿中段，左右不外擴」.
Evidence: ev/decisions-before-draw.md, ev/run1, run2.

#### Row 13 - works
Report: 完成時都有一行說明整套為什麼協調；故意穿亮黃襪子的保全隊員，也說明了她這樣穿的理由。
How tried: run1, run2 complete; run5 targeted for a deliberate mismatch.
Came back: run2 「以他用舊貨車帆布做的圍裙為中心，其他都是同樣耐水耐磨的素色工作衣物」. run5 「只有亮黃襪子故意不搭：她堅持自己點齊每個人，穿它讓隊友在暗處低頭也找得到她」.
Evidence: ev/run1, run2, run5.

#### UI flows

##### Quick, nothing fixed - partly
Report: 一句話就得到完整設定，線條、方法和搭配的說明都有；但高中女生穿的是制服，所以沒有規格這一格寫的穿搭風格。花店老闆則全部都有。
How tried: run1 with the flow's own kind of brief, run2 with another.
Came back: run1 shows everything the flow lists except style and its reason, which it replaces by the uniform explanation. The skill is right by REQ-5; the example in the spec's flow row (女高中生) contradicts it. run2 shows everything in the flow.

##### No leading line - works
Report: 沒有適合的線條時，設定裡沒有那一列，完成時用一行說明原因。
How tried: run4, targeted. Quote under Row 1.

##### No random program - works
Report: 不能執行程式時，設定照樣完成，並說明方法是 AI 選的、沒有抽選。
How tried: run4 with a PATH that holds no python3 and no python; both commands gave "command not found", exit 127.
Came back: 「這裡沒有程式可以執行，所以沒有抽選，是我從衣櫃、活動和場合、現成穿搭裡選的，因為他不在意穿著」. Only the affected parts of the settings were written.

##### Deliberate mismatch - works
Report: 故意不搭的襪子和角色上的理由，都寫在說明協調的那一行。
How tried: run5, targeted; the user had allowed one mismatch. A mismatch that the AI chooses without any hint was not produced. Quote under Row 13.

##### Check not met, AI's part - works
Report: 高中女生的耳機原本被頭髮遮住，AI 把自己補的頭髮改短後才顯示設定，只改了一輪。
How tried: arose in run1. The chin-length hair of the first draft covered the only accent colour; hair now ends at the earlobe and the ear cups have a size.
Came back: 「耳罩在鎖骨前，每個約半張臉寬，正面看得到」. The first draft was not kept as a file, only the note at the top of ev/run1. The stop after two rounds was only read, not tried.

##### Lookup not available - works
Report: 詞彙庫不能用時，服裝照樣完成，風格標為「未確認」，並說明原因，沒有給標籤。
How tried: run4 in a copy that holds only the character-design skill; the lookup command gave "no such file or directory", exit 127.
Came back: 設計重點 「商務休閒…」 with 未確認, and 「詞彙庫無法使用（找不到那個 skill）…也沒有給標籤」. A damaged dataset with the skill still present was not tried.

##### Plain character - works
Report: 路人的設定維持簡單，沒有線條、風格、方法或它們的說明。AI 先問了一次年齡、性別和年代，回答「都你決定」後才完成。
How tried: run3 complete. 「你決定」 was the tester's simulated answer.
Came back: no row 主要線條 or 設計重點; below the settings only 「這個角色保持普通，沒有為了讓人認得出她而加特徵」, the invitation and the save question. The first question comes from step 1 of the quick way, which this change did not add.

#### Findings
- nit, spec UI flows, "Quick, nothing fixed": the example brief is a school girl and promises a style with its reason, while REQ-5 and the skill give a uniform none. Fix: use a brief without a uniform, or add "or, for a uniform, why there is none".

## First run at e6005b0, tester B

### Tester B — rows 4, 5, 7, 11, 14, 16 and eleven UI flows

Tested commit: e6005b04d3d2ec184f90744efc16ddd3ddd675b8, clean copy made with `git archive`.
Setup: the skill needs no install. The vocabulary command (`find`, `show`, `design`, `check`) and the draw command ran in the clean copy.

How every row was tried: one tester acted as the AI that follows the skill, played the user where needed, and then judged the replies. No picture was made. The tests of the skill only check its texts (fields, sources, file names), so no existing test covers these rows, and none was run. The complete suite was still running elsewhere; nothing is claimed about it.

Limits, for all rows:
- The same tester wrote and judged the replies, so they show that the instructions lead to these results, not that every AI obeys them.
- Run A and the first outfit of run B are complete. In run B1 the settings are given as the saved file, not pasted into the conversation. Runs C, D and E are shortened to the outfit and the lines.
- Lead-item and style candidates were the tester's own, checked with vocabulary lookups; the full four-step workflow of `motif-expansion` was not run.
- Several draws were run together, before the replies were written. One item draw for run E3 was discarded when the request was changed, and drawn again.

Runs, all in b/:
A `runA-sword-and-red.md`; B1 `runB1-detailed-conversation.md`; B2 `runB2-winter-outfit.md`; B3 `runB3-redesign.md`; B4 `runB4-one-change-earlier-file.md`; C `runC-carried-tool-uniform-neutral.md`; D `runD-historical-and-plain.md`; E `runE-fixed-parts-and-misfit.md`; files `work/characters/`, states before each change `work/snap/`.

#### 4. 使用者指定風格、單品、顏色、參考穿搭、武器或道具時，服裝照指定的內容，並使用對應的做法。
Verdict: works
中文：六種都試過，指定的東西都留在衣服裡，做法也都從那件東西開始；只指定風格時，則在那個風格裡抽一種做法。
- How tried: six fixed kinds, one or more runs each. Runs C, D and E are shortened.
- What came back:
  - Style (E1, Gothic Lolita): kept; it does not choose the method, so one was drawn (Ready outfit): 「你只指定了風格；做法從三種裡抽到『現成穿搭』」.
  - Garment (E2, stiletto heels): Lead item, not drawn: 「你指定了高跟鞋，所以從這件主角單品開始」.
  - Colour (A, red; E3, neon green scarf): Fixed colour. In A red is the main colour, about 70%; in E3 an accent only, with the base from another, drawn method.
  - Reference outfit (E4, given in words): Reference outfit; the four garments and their colours stay, and the changed proportions are named.
  - Weapon (D1, iron truncheon) and tool (C, inspection hammer): Carried object, not drawn.
- Evidence: runs A, C, D1, E1–E4.

#### 5. 路人角色、制服、歷史或奇幻服裝不會被硬套現代穿搭風格。
Verdict: works
中文：路人、鐵道制服、宋代捕快和奇幻劍士都沒有出現現代風格名稱，後三個還說明了原因。
- How tried: A (fantasy, complete), C (uniform), D1 (Song dynasty), D2 (plain office worker); the last three shortened.
- What came back: 「這是奇幻服裝，所以沒有套現代風格」, 「這是制服，所以沒有套現代風格」, 「這是宋代服裝，所以沒有套現代風格」. In A, C and D1, 設計重點 holds density, most visible item and support, and no style. D2 has no 設計重點, no leading line, no method line and no check lines.
- Evidence: runs A, C, D1, D2.

#### 7. 詳細做法提出的幾個方向使用不同方法，並接受「你決定」；快速做法不增加提問。
Verdict: works
中文：慢慢討論時，三個服裝方向各用一種不同的做法，回答「你決定」後用程式抽出一個；快速做法沒有多問問題。
- How tried: B1 with both sides played, from 「我想慢慢討論」 to the outfit directions and 「你決定」; A and C the quick way.
- What came back: directions 「從她的衣櫃開始」, 「從一件主角單品開始」, 「從她的工作限制開始」, each with style, density, most visible item and what it says of her. After 「你決定」 the draw among the three shown gave Lead item. A and C asked nothing before the settings.
- Evidence: runs B1, A, C.

#### 11. 有武器或道具時，設定寫得出怎麼拿和放在哪裡，衣服不會妨礙使用。
Verdict: works
中文：大劍、檢查錘和鐵尺都寫了怎麼拿、平常放在哪裡和怎麼取出，袖子、肩膀和下襬也配合它們。
- How tried: A (great sword), C (long-handled hammer), D1 (iron truncheon); each garment compared with the described movement.
- What came back:
  - A: hilt over the right shoulder, open-sided scabbard, 「拔劍用右手，從右肩上方橫抽」, laid across the knees at rest; narrow sleeves and no cape.
  - C: held at mid-shaft, 「爬梯或填表時把錘插回背後」, clip behind the right shoulder; short waistcoat, no wide sleeves.
  - D1: hook in a ring on the belt at the right of the back, drawn backhand; narrow sleeves, bound calves, front hem tucked up.
- Evidence: runs A, C, D1. Judged from the text only.

#### 14. 使用者已決定的內容不會因線條、風格或搭配檢查而改變；有問題時，會說明並提出建議。
Verdict: works
中文：走山路的細跟高跟鞋和貼著臉的螢光綠圍巾都沒有通過檢查，但都照使用者的決定留下，並說明原因和建議。
- How tried: two decisions that a check dislikes (E2 garment, E3 colour), and one that goes against the leading line (B1: straight blunt hair with a curved line).
- What came back:
  - E2: 「服裝檢查沒有通過：細跟會陷進泥土和石縫…我沒有換鞋，因為那是你決定的。建議：…」
  - E3: 「重點色檢查沒有通過：螢光綠是最鮮豔的顏色，又貼著下巴…我保留了它。建議：…」
  - B1: the hair stays straight and is written as the opposite line with a reason.
- Evidence: runs E2, E3, B1.

#### 16. 新增另一套服裝或重新設計整套時，會使用同樣的做法並保留認得出角色的特徵；沒有要求時，以前存好的檔案不變。
Verdict: works
中文：冬裝和重新設計都用程式抽了做法，髮型、眉眼和放大鏡都沒變；只換一雙鞋時，舊檔只改了鞋子和它的顏色。
- How tried: a saved file, then a winter outfit (B2), a redesign of the work outfit (B3) and, in a copy without the rows 主要線條, 整套輪廓 and 設計重點, one change of shoes (B4). `diff` before and after each.
- What came back:
  - B2: Wardrobe drawn from four methods; the diff only adds the new outfit, 0 earlier lines changed.
  - B3: Wardrobe drawn again; the diff changes the redesigned outfit, the pointers of 主要線條 that led to the removed jacket, and one clause of the winter outfit that named a garment that no longer exists. The reply names both extra changes.
  - B4: 2 lines changed, 鞋子 and the colour row that named the boots; none of the three rows was added.
  - The rows 特徵 1–3, 髮型, 平常的眉型, 眼型, 固定配件, 剪影 and 顏色的由來 are identical in the first saved file, the final file and the earlier-format copy.
- Evidence: `work/snap/0-first-saved.md`, `1-after-winter.md`, `2-after-redesign.md`, `old-0.md`, `work/characters/`.
- Note: the earlier-format file was made by removing the new rows from this run's file; it is not a file that an older version of the skill wrote.

#### UI flows

| Flow | Verdict | 中文 | Evidence |
|---|---|---|---|
| Detailed, line | works | 三個大形狀方向各自說出線條，沒有另外問線條。 | B1: 直線, 曲線 and 尖線, each with reason and parts |
| Detailed, outfit | works | 三個方向都說了做法、風格、最顯眼的一件和代表的意思，也接受「你決定」。 | B1 |
| Something fixed | works | 指定的東西原樣留下，並說明服裝從它開始；只指定風格時說明做法是抽的。 | E1–E4, C, D1 |
| Several fixed | works | 指定大劍和紅色時，說明從影響最多衣服的紅色開始，兩樣都在。 | A: 「你指定了劍和紅色，我從影響最多衣服的紅色開始」 |
| Carried object | works | 寫出怎麼拿和不用時放在哪裡。 | A: 固定配件 and 平常的穿法; C and D1: 配件 and 平常的穿法 |
| Uniform, historical or fantasy | works | 三種都有做法和理由，沒有現代風格名稱。 | A, C, D1 |
| Check not met, user's part | works | 設定不變，說明哪項沒通過、原因和建議。 | E2, E3 |
| Another outfit | works | 先顯示整套，同意後才寫進檔案，舊衣可以再穿。 | B2; the owned ivory top returns |
| Redesign | works | 只重做指定的那套，先顯示、同意後才寫入，並說明連帶改了哪裡。 | B3 |
| One change in an earlier file | works | 只改那雙鞋和它的顏色，沒有新增欄位或重新搭配。 | B4 diff, 2 lines |
| Save | works | 檔案有線條、風格和最顯眼的一件；做法和檢查說明只留在對話。 | `work/snap/0-first-saved.md` |

#### Findings

- nit, `plugin/skills/character-design/SKILL.md`, "A redesign": it says to update 整套輪廓 and 設計重點, but does not mention 主要線條, whose pointers can lead to a garment that the redesign removes. Only the general rule that every pointer must lead to its row covers this. In B3 three pointers had to be changed. Fix: name the pointers of 主要線條 there.
- nit, `plugin/skills/character-design/references/fields.md`, 主要線條: the form 「{部位}（見「{項目}」）」 does not name the outfit. With two outfits, 見「上半身」 can mean either. Fix: add the outfit's name when a pointer leads to a garment.

Slip of the tester, not of the skill: in run C the first version only suggested a change to the tester's own orange waistcoat, although the rules say to revise it. It was then revised, and the run records both.

## First run at e6005b0, tester C

### Rows of tester C: 8, 15, 17, 18

Tested commit: e6005b04d3d2ec184f90744efc16ddd3ddd675b8, in a clean `git archive` copy.
Setup: the skill files load and the lexicon command runs in the copy. No test suite was run; no suite result is claimed.
No row was settled by automated tests.

#### For the report's table

| Row | Verdict | 一句話 |
|---|---|---|
| 8 | works | 十種方法都有自己的步驟和分歧；我實際用其中五種各做出至少一套衣服，都能照該方法的步驟做完，再接上共用步驟，另外五種只讀過文字。 |
| 15 | works | 同一個需求分別做了男性、女性和中性角色，三個都走完同一套流程，規則裡也沒有只因性別就限定線條、風格、輪廓或顏色的地方。 |
| 17 | partly | 主要線條和十種方法都附了書頁或網址，也標出了自訂的建議；但多數出處只籠統寫「專業做法或慣例」，沒說是哪一種，主要線條那一段還有兩個出處完全沒標。 |
| 18 | works | 比較涵蓋男性、女性、中性、帶武器和重複設計的角色，重新計算後主要數字都對，只有兩處對「修改前」的描述不夠準確。 |

---

#### Row 8: works

##### How tried
- Read all ten method sections and the shared steps.
- Ran six short designs that use five methods. Replies and step notes: `c/runs/designs.md`.
- Draws used the skill's own command, `python3 -c "import random,sys;print(random.choice(sys.argv[1:]))" ...`.

##### What came back

| Run | Method | How set | Most visible item (three candidates) |
|---|---|---|---|
| A, male guard | Ready outfit | drawn from 4 | hand-knit striped tie (quilted vest / tie / felt indoor shoes) |
| B, female guard | Lead item | drawn from 4 | crepe-soled moccasins (duty parka / moccasins / key apron) |
| C, neutral guard | Lead item | drawn from 4 | wide pleated trousers (shawl cardigan / trousers / book bag) |
| D, court alchemist | Wardrobe | drawn from 4 | tall felt boots (leather apron / short cape / boots) |
| E, florist, clothes mainly pink | Fixed colour | fixed by the brief | pink knitted sweater (pink overshirt / sweater / dungarees) |
| F, carpenter with a saw taller than her | Carried object | fixed by the brief | the saw; no item draw, as the object leads |

Steps that differ by method, from the replies:
- Ready outfit: 「4 只換一件：領帶；沒有領帶原樣仍認得出是保全」, then compared with the base.
- Lead item, branch "shoes lead": 「接著定下半身（褲長），再定和鞋同色的包」.
- Wardrobe: listed the owned clothes first, then took the candidates from that list.
- Fixed colour, branch "main colour": mainly in the top, and in two places; then tested the item without the colour.
- Carried object: settled holding and storage before any garment; branches "object leads" and "they match".

By reading: every method has numbered steps, its own cases and a "Hands over" line; the shared steps begin "Do these after every method."

##### Limits
- Only read: Silhouette, Activity and occasion, Contrast with other characters, Options per part, Reference outfit. (The saved trial outputs do show Activity and occasion, for the editor and the pyjamas.)
- The runs are condensed: the full character file was not filled in, `motif-expansion` was not called, and the candidates came from the settings.
- The item candidates were named after the method was known, as the skill asks.
- Lexicon: lookups and `check` really ran (for example necktie, baggy_pants, pink_sweater, waist_apron, saw confirmed; tool_belt not found). Security guard uniform, leather apron and felt boots were not found in two searches. The replies do not carry the tags.

#### Row 15: works

##### How tried
- One brief three times, only the gender changed: 「幫我設計一個在圖書館值夜班的現代保全，快三十歲，{男性｜女性｜中性}，其他你決定」. Same method pool (Wardrobe, Lead item, Activity and occasion, Ready outfit) each time.
- Searched the whole skill for male, female, gender, men, women, 男, 女, 中性.

##### What came back
- All three went through core, three shapes, leading line, body, method draw, item draw, shared steps and check. Lines: male curved, female straight, neutral curved, each with a reason in what the person does.
- The rule in `outfit-styling.md`: "Every step is the same for male, female and neutral characters. Rule out no line, style, silhouette, garment or colour because of gender alone."
- No limiting rule found. Two tables are split by gender: body builds ("possible builds, not a standard") and hair ("any character can wear any of them").
- The saved trials also hold finished male, female and neutral characters.

##### Limit
One run per gender, by one tester who knew the rule.

#### Row 17: partly

##### Citations and stated kind
Statement for all methods: "The books and pages cited here are professional practice or convention; none is research." Own ideas carry `[own suggestion]`.
Statement for the leading line: "This and the pages below are professional practice and teaching, not research."
"Named" = the citation itself says who (stylist, costume designer, manga artist and so on). "Blanket" = only the sentence above.

| Part | Named practitioner | Blanket only |
|---|---|---|
| Leading line | game studios (warframe, leagueoflegends) | いずっち p.83, 106, 130, 184; 香川・馬越 p.20, 66 |
| Leading line, above the statement | | **no kind stated**: 21-draw, waltdisney.org PDF |
| Wardrobe | cupofjo, fashionsnap 2026-02-17, soen, insideoutstyleblog 2018, mercari | uky.edu PDF |
| Lead item | rookie.shonenjump, allabout 484928, ameblo | もくり p.74, めめんち p.33, miya p.23 |
| Silhouette | genseki | 現代ファッション p.7, めめんち p.26, いずっち p.108–109, えびも p.99, くるみつ p.76–77 |
| Activity and occasion | fortune, hayleyeleanor | miya p.57, yamakei, chiisai-size, いずっち p.103 |
| Ready outfit | youlookfab 2013/05 | 現代ファッション p.6, いずっち p.90–91, primermagazine |
| Contrast | highsnobiety, will-trent interview, fashionsnap (stage costumes) | dengekionline 218099, もくり p.62, めめんち p.96–98, えびも p.75, メンズ萌え p.171 |
| Options per part | | 佐倉 p.14–15, 双木樹 p.140, medibang |
| Fixed colour | tennenseikatsu, oggi 7384571, note kotanyan | insideoutstyleblog 2026/12, allabout 520621 |
| Reference outfit | interviewmagazine | 双木樹 column 4, coveteur, nikiwhittle, youlookfab copycat |
| Carried object | games (LoL Aphelios, dengekionline 1685989) | いずっち p.65, めめんち p.53 |
| Shared steps | | 現代ファッション p.6–7, miya p.23, 79, 佐倉 p.15, 120, 紅木春 p.83, hebeos, autumlove, oggi 6518956, tia p.53, いずっち p.111, 113, whowhatwear |

##### How checked
- Web: all 41 distinct URLs were opened on 2026-12-29 and returned HTTP 200. More than 20 were compared with the live text and support the claim. Examples: fortune "Start formal, then move down"; will-trent "I line up every character and every costume side-by-side"; medibang 「各パーツ最低３パターン」; tennenseikatsu 「2カ所以上」; autumlove "change one item rather than starting over".
- Research records: every URL is there except 21-draw, which is only in the evidence of the earlier change 2026-12-27.
- Books: **not available to me, so compared only with the change's research records.** The pages are recorded there, some within a range (いずっち p.110–111; miya p.78–81 for shoes and top) and with short notes. Nothing contradicted the skill.

##### Defects
1. important: "professional practice or convention" does not say which of the two a source is, and most book pages have no closer label. The acceptance line asks for the kind to be marked. Fix: label each source or group of sources.
2. nit: 21-draw and the waltdisney.org PDF stand above the leading line's statement and have no stated kind. Fix: move the statement above the table or make it cover both.

#### Row 18: works

##### How tried
Read `trials.md` and recomputed its claims from the saved replies: before (6), rounds 1 and 2 (6 each), round 3 (3), round 4 (7).

##### What came back
- Coverage is complete: male (editor), female (hunter, student), neutral (musician), weapon (hunter), repeated (student, three times before and in each of rounds 1 to 3).
- Confirmed: leading line, method, and style or reason 0 of 6 before and 6 of 6 after; wear 6 and 6; the "came from" table for all six; the student table; three directions with different lines 2 of 6 in round 1, 6 of 6 in round 2, 3 of 3 in round 3; the round 4 table.

##### Defects in trials.md
1. nit: it says that before the change what supports the standout is told "only in some replies". All six earlier replies tell it, for example 「T恤、褲子和鞋子都保持樸素」. The gain is that it now stands in the file.
2. nit: it calls the musician's earlier red "small areas". Accordion and socks together were about 30% of the colours.

##### Limits
- The main table compares with rounds 2 and 3, not the final text. The final text was tried on the student (once), musician and hunter, but not on the editor, and the student was not repeated on it.
- Draw commands and follow-up answers were not saved, so the draws rest on the agents' own report.

#### 修改前後比較（給驗收報告）

「現在」主要取自倒數第三和倒數第二輪試做，不是最後定稿的版本。

| 比較的地方 | 修改前 | 現在 |
|---|---|---|
| 寫出主要線條、理由和用在哪裡 | 6 個角色都沒有 | 6 個都有 |
| 說明用什麼方法搭配、怎麼選到的 | 6 個都沒有 | 6 個都有 |
| 寫出穿搭風格，或說明為什麼沒有 | 6 個都沒有 | 6 個都有，其中 3 個是制服，所以不寫風格 |
| 最顯眼的一件，以及其他衣服怎麼襯托 | 設定裡只寫最顯眼的一件，怎麼襯托寫在回覆裡 | 6 個都一起寫進設定 |
| 衣服上有這個人的使用痕跡 | 6 個都有 | 6 個都有 |
| 中性樂手的紅色 | 在手風琴和襪子，約三成 | 在整件厚毛衣，是面積最大的衣服 |
| 女獵人的長刀 | 背在背上 | 一樣背著，刀鞘多了開口，刀拔得出來 |
| 同一個女高中生設計三次 | 三次最顯眼的都是寬大的運動外套 | 三次用了三種方法，最顯眼的分別是運動外套、帆布包、綁在腰上的風衣 |

限制：
- 每個需求只試了少數幾次，而且只比文字，沒有畫成圖。
- 直線仍然偏多：表裡 6 個角色有 4 個是直線。
- 最後定稿的版本只重試了女高中生（一次）、樂手和獵人；沒有重試男性編輯，也沒有讓同一個角色重複三次。
- 抽選過程是執行的 AI 自己回報的，沒有紀錄可以查。

## Re-run on 2026-12-29, at 639a3bc, tester C

### Re-run of tester C: rows 8, 15, 17, 18

Tested commit: 639a3bc2927e9af12e14e04781c913bb8d7c0e10 (fix range e6005b0..639a3bc), in a fresh `git archive` copy.
Setup: the skill files are readable and the lexicon command runs in the copy (`check necktie` confirmed). No test suite was run; no suite result is claimed.

#### For the report's table

| Row | Verdict | Re-run | 一句話 |
|---|---|---|---|
| 8 | works | carried over — the fix changes no step, case or hand-over of any method, nor the shared steps' order | （沿用上次的句子） |
| 15 | works | carried over — the fix adds or removes no rule about gender, line, style, outline or colour | （沿用上次的句子） |
| 17 | works | re-tested | 主要線條和十種方法的每個出處現在都分得出是專業人士的做法、常見的慣例，還是自訂的建議，也寫明沒有一個是研究；只有一個網頁的作者是不是專業人士還查不到。 |
| 18 | works | re-tested | 上次發現的兩處「修改前」描述都已改正，和當時存下來的回覆一致；其他數字沒有變動。 |

---

#### Row 17: works

##### How tried
Read the changed text, listed every citation with its label, and checked the kind against the live page, the research records or, where the records name no profession, a web search. The books themselves are not available to me.

##### What came back
- The rule now stands above all citations in both places: "A source without a label is professional practice: what an illustrator, designer, stylist or other professional does or teaches. `[convention]` marks commonly taught advice. None is a study." (`body.md` has the same rule for the leading line.)
- Own ideas keep `[own suggestion]`.
- The seven `[convention]` labels:

| Source | Why the label is true |
|---|---|
| 21-draw | art-course site; the page teaches the usual shape meanings |
| waltdisney.org PDF | museum handout that teaches shape language in general |
| uky.edu PDF | university extension leaflet, general advice, not a study |
| メンズ萌え p.171 | how-to-draw book with general advice; the library record names カネダ工房 and 角丸つぶら as authors |
| medibang | drawing-software help article by a site writer |
| hebeos | shop blog; the named writer is an SEO strategist, not a musician |
| oggi 6518956 | article by the magazine's editors, no stylist credited for the advice |

- Unlabelled web pages: each is by, or an interview with, a professional. For example allabout 484928 is by the stylist 杉山律子, primermagazine by the personal stylist Peter Nguyen, nikiwhittle and hayleyeleanor by personal stylists, yamakei quotes staff of an outdoor shop, and the wrong-shoe idea is credited to the stylist Allison Bornstein. One exception is the open point below.
- Unlabelled books: the records name 双木樹, くるみつ and 佐倉おりこ as illustrators, 香川 and 馬越 as character designers, and describe めめんち, もくり and いずっち as their authors' own practice or teaching. The records are silent on the profession of miya, えびも and 紅木春; web sources call all three illustrators.

##### The two points the fixer could not settle
1. **Supervisor of 現代ファッション: settled, both.** The publisher's page says of よしかわ かなめ: 「スタイリスト。ファッションライター。アパレル関係の仕事を10年経験後、独立。」 (https://www.kadokawa.co.jp/topics/10628/). "Professional practice" is true.
2. **Author of insideoutstyleblog 2026/12: only partly settled.** The page's own metadata names Natalie Robinson, not Imogen Lamport, whom the research record names. The 2018 page of the same site does name Imogen Lamport. The site belongs to Lamport, an image consultant (its About page), and that page does not mention Robinson. I found nothing on Robinson's profession. The skill names no author, so its text is not false, but the kind is unproven.

##### Defects
1. nit: the kind of insideoutstyleblog 2026/12 is unproven, and the research record (`methods/8-fixed-colour.md`) credits an author whom the page does not name. Fix: label it `[convention]`, and correct the record.

##### Limit
The profession of tia (shared steps, p.53) could not be confirmed. The records describe the book as the author's own habits.

#### Row 18: works

##### How tried
Compared the two corrected cells of `trials.md` with the six saved "before" replies.

##### What came back
- "6: the standout part in the file, what supports it only in the reply" is right. All six files hold only the part under 設計重點, for example 「適中；左側加深口袋」. All six replies name the support, for example 「T恤、褲子和鞋子都保持樸素」 and 「其他部分都是素面工作服」.
- "about 30%: the accordion and the socks" is right. The saved file says 「紅：手風琴、襪子」, 「約 30%」.
- The diff changes nothing else in `trials.md`, so the other recomputed counts stand. The comparison table in `rows.md` already agrees with both corrections and needs no change.

##### Defects
None. The limits listed in `rows.md` remain; no trial was rerun on this commit.

#### Rows 8 and 15: carried over

The fix changes source labels, a sentence on sources in `costume.md`, one wording in the spec, and two notes on keeping 主要線條 correct when a garment is replaced or a character has several outfits. None of these touches a method's steps, the choice of method or a rule on gender.

## Re-run on 2026-12-29, at 639a3bc, tester B

### Tester B — re-run after the fix

Tested commit: 639a3bc2927e9af12e14e04781c913bb8d7c0e10 (range e6005b0..639a3bc), clean copy in `repo2/`, made with `git archive`. The vocabulary command ran there; the draw command ran as before.

What the diff changes: one sentence in the redesign rule of SKILL.md, one sentence for 主要線條 in fields.md, labels for the kind of source in body.md, costume.md and outfit-styling.md, one flow in spec.md, and trials.md (not read). No step, method, branch or check changes.

Limits: as in rows.md. One tester plays the AI and judges from text; the candidates are the tester's own. No test was run, and nothing is claimed about the suite.

#### 16. 新增另一套服裝或重新設計整套時，會使用同樣的做法並保留認得出角色的特徵；沒有要求時，以前存好的檔案不變。
Verdict: works (re-tested)
中文：重新設計後，主要線條都指到現在真的有的衣服，也寫明是哪一套；髮型、眉眼、放大鏡和冬裝都沒變，只換一雙鞋時也只改了鞋子和它的顏色。
- How tried: the first saved file of 紀苓 again, with new draws: a winter outfit, then a redesign of 工作日, then one change of shoes in a copy without 主要線條, 整套輪廓 and 設計重點.
- What came back:
  - Winter: Wardrobe drawn. The diff adds the outfit and changes one earlier line, 主要線條, only by adding the outfit's name: 「衣袖（見「工作日」的「外套」）」.
  - Redesign: Wardrobe drawn. The jacket is gone, and its three places now read 「衣袖（見「工作日」的「上半身（襯衫）」）、領子（見「工作日」的「上半身（襯衫）」）、口袋（見「工作日」的「上半身（背心）」）」. Each leads to a row that exists and shows the curve. The shoes stay.
  - Everything above 服裝 except 主要線條 has the same checksum before and after both steps, and so has the winter outfit before and after the redesign.
  - One change: 2 lines changed, 鞋子 and the colour row that named the boots; no new row.
- Evidence: `rework/replies.md`, `rework/snap/0.md`, `1.md`, `2.md`, `old0.md`, `rework/characters/`.

#### UI flows, re-tested

| Flow | Verdict | 中文 | Evidence |
|---|---|---|---|
| Another outfit | works | 先顯示整套冬裝，同意後才寫入；舊內容只在主要線條補上是哪一套衣服。 | `rework/snap/0.md` to `1.md` |
| Redesign | works | 只重做工作日那套，主要線條跟著改到新衣服，冬裝一字不變。 | `rework/snap/1.md` to `2.md` |
| One change in an earlier file | works | 只改鞋子和它的顏色，沒有補上新欄位。 | `rework/snap/old0.md` to `rework/characters/舊檔.md` |
| Quick, nothing fixed (changed text) | works | 女高中生的設定完整；她穿制服，所以沒有風格名稱並說明了原因，其他說明也都有。 | tester A's `a/ev/run1-schoolgirl.md` |

The last one is judged from tester A's reply made at e6005b0, not run again; the fix changes no rule that it depends on. It has 主要線條 with reason and places; 設計重點 with density, the cardigan as most visible item and its support, and no style; the line for the line; 「用程式從…四種抽出」; why the outfit works together, with 「這套是制服，所以沒有現代穿搭風格的名稱」; the check lines and the question about saving. The new text of the flow allows exactly this.

#### Carried over

| Row or flow | Reason, checked against the diff |
|---|---|
| 4 | no rule about fixed parts or their methods changed; the method file only gained source labels |
| 5 | no rule about style names changed; the spec text now states the uniform case that the skill already had |
| 7 | directions, 「你決定」 and the draw are unchanged |
| 11 | the carried-object step only gained a source label |
| 14 | the rules about unmet checks and the user's decisions are unchanged |
| Detailed, line; Detailed, outfit | the directions are unchanged |
| Something fixed; Several fixed; Carried object | as rows 4 and 11 |
| Uniform, historical or fantasy | as row 5 |
| Check not met, user's part | as row 14 |
| Save | the new naming rule applies only with more than one outfit; a first save is unchanged |

#### Findings

- The two earlier nits are closed.
- nit, SKILL.md, "Change a saved character": it says that all else stays word for word, and that the words of a pointer change only if its short name no longer fits. The new sentence in fields.md wants the outfit's name once there are two outfits, so adding a second outfit has to touch the saved 主要線條 row. SKILL.md does not say so, and another AI may leave the row as it was. The row would still lead to a real garment, only without saying of which outfit. Fix: say in the rule for another outfit that 主要線條 gets the name of the first outfit.

## Re-run on 2026-12-29, at f83ce4b, tester B

### Tester B — second re-run

Tested commit: f83ce4b7caf862e07b16488a3fecd8867b1489ee (range 639a3bc..f83ce4b), clean copy in `repo3/`, made with `git archive`. The vocabulary command and the draw command ran.

What the diff changes: the form of 主要線條 in fields.md (a garment always names its outfit), one `[convention]` label in outfit-styling.md, and one research note under docs. SKILL.md, spec.md and the tests are unchanged.

Limits: one tester plays the AI and judges from text. The row 1 runs hold only the rows that row 1 needs. The starting file is the first saved file of 紀苓 with its 主要線條 row rewritten in the new form, as a first save would now write it. The earlier-format file is made by removing three rows. No test was run, and nothing is claimed about the suite.

#### 1. 新設計的非路人角色，設定會寫出主要線條、選擇原因和出現的具體部位；若不設主要線條，完成時會說明原因。
Verdict: works (re-tested)
中文：租腳踏車的男人寫出直線、原因和出現的部位，每件衣服都標明是哪一套；另一個不設線條的角色，完成時說明了原因。
- How tried: two fresh short runs, a man who rents out bicycles (quick way) and a woman who asked for no shared line.
- What came back: 「直線：他每天把散回來的車重新排成一直線；頭髮（見「髮型」）、…、背心的口袋（見「出租站」的「外套」）、褲管（見「出租站」的「下半身」）」, then the opposite line with its reason. Every place has a row that shows the form. Without a line: no row, and 「主要線條：沒有，因為你說線條不用特別統一」.
- Evidence: `rework2/run1.md`.

#### 16. 新增另一套服裝或重新設計整套時，會使用同樣的做法並保留認得出角色的特徵；沒有要求時，以前存好的檔案不變。
Verdict: works (re-tested)
中文：加一套婚禮服裝時，舊內容一個字都沒變；重新設計工作日那套時，主要線條跟著指到新衣服；舊格式的檔案只改了要求的鞋子和它的顏色。
- How tried: a wedding outfit, then a redesign of 工作日, then black shoes in the earlier-format copy; new draws.
- What came back:
  - Another outfit: 0 lines removed or changed, 18 added.
  - Redesign: only 工作日 and 主要線條 changed. The places moved from 「外套」 to 「上半身」 and 「配件（圍裙）」 of 「工作日」; a script found all four garment places in that outfit. The wedding outfit and all else above 服裝 have the same checksum before and after.
  - Earlier-format file: 2 lines changed, 鞋子 and the colour row that named the shoes; none of the three missing rows was added.
- Evidence: `rework2/replies.md`, `0.md`, `1.md`, `2.md`, `old0.md`, `old1.md`.

#### Carried over, checked against the diff

| Rows and flows | Reason |
|---|---|
| 2–15 | no rule they use changed; the new form only says where a garment stands, not which line, style, method or garment is chosen, nor any check |
| 17 | only the one label was added; it stands at the `insideoutstyleblog.com/2026/12` address, outfit-styling.md line 158 |
| 18 | the comparison concerns the designs; the form of a place changes no design |
| All UI flows but those below | spec.md and SKILL.md are unchanged; a reply that shows 主要線條 only names the outfit as well |

The flows "Another outfit", "Redesign" and "One change in an earlier file" were re-tested with row 16: works.

#### Findings

- The nit of the first re-run is closed: adding an outfit no longer touches 主要線條.
- No new finding.

## Re-run on 2026-12-29, at 5d2f5bc, tester A

### Tester A - re-run after the closing review

Tested commit 5d2f5bc6d8555b10e46e2d43cdaaf8143d98b3fa, new clean copy made with git archive (`repo2/`; `nolex2/` holds only the character-design skill).
Runs (full text in ev2/): run6 and run7 = complete replies; run8 = targeted, only the affected parts written.
Limits: one AI both followed the skill and judged the reply; one run per case; nothing was drawn as a picture. No automated test was run by this tester. No setting that the quick way requires is missing from run6 or run7 (39 row names searched for in each file, none missing).

This replaces what rows.md says about "no program" and "no lookup": its run4 was one shortened run for both cases, not a complete reply.

#### Setup
Works. The new copy ran as it is: skill files opened, `ekotoba find / show / check` answered, the draw command ran. Not tried: installing through the plugin marketplace.

#### No random program, complete reply - works
Report: 在不能執行程式的環境裡請它設計一位女計程車司機，設定仍然完整，並說明穿搭方法和最顯眼的外套是它自己選的，沒有抽選。
How tried: run6, 「幫我設計一個五十多歲的女計程車司機，其他你決定」, PATH=/nonexistent.
Came back: `python3 -c ...` and `python -c ...` both "command not found", exit 127. Reply: 「這裡沒有程式可以執行，所以沒有抽選，是我從「衣櫃、主角單品、活動和場合」裡選的」 and 「最顯眼的短外套同樣是我從短外套、高腰牛仔褲、厚底懶人鞋裡選的，沒有抽」.
Side effect: `ekotoba` needs Python too ("env: python3: No such file or directory", exit 127). The lookup went through text search in the data files, as visual-lexicon says for this case.
Limits: `motif-expansion` was present but not followed step by step. I also ran `ekotoba` outside the restricted PATH: `show` on two of the styles before the reply was written, and `check` on the 18 tags afterwards (18 確認).
Evidence: ev2/run6-no-program.md, ev2/decisions.md.

#### Lookup and motif-expansion missing, complete reply - works
Report: 在缺少查詞和發想工具的環境裡請它設計一位男圖書館員，設定仍然完整；要查的項目（包括穿搭風格）都標「未確認」，沒有給標籤，也說明了備選是它自己提出的。
How tried: run7, 「幫我設計一個三十歲左右的男性圖書館員，其他你決定」, in `nolex2/`.
Came back: the lookup path gave "no such file or directory", exit 127. 設計重點 with its style is 未確認; a search for tags with an underscore found none. Reply: 「風格和單品的備選沒有用到平常的發想工具（motif-expansion 不在這裡），是我自己提出的」. Python was present, so both draws ran: Wardrobe; long loose cardigan.
Limits: the method draw ran before the person was written down. All three names fit an ordinary modern character, but the note was made afterwards.
Evidence: ev2/run7-no-lookup.md, ev2/decisions.md.

#### Colours only for hair and eyes - works
Report: 只指定「銀髮紅眼」時，兩個顏色都保留並標成你決定的；衣服沒有從這兩個顏色開始，穿搭方法是另外抽出來的。
How tried: run8 targeted, 「幫我設計一個現代的二十歲女大學生，銀髮紅眼，其他你決定」. Only hair, eyes, the outfit and the two lines about it were written.
Came back: 髮色 and 瞳色 are 你決定的. Draw from Wardrobe / Lead item / Activity and occasion / Ready outfit: Activity and occasion. Item draw from three: high-top shoes. No garment is red; Fixed colour was not used.
Limits: the method draw ran before the note was written. Colours meant only for skin or make-up were not tried.
Evidence: ev2/run8-hair-eyes.md, ev2/decisions.md.

#### Rows
The complete diff from my first tested content (e6005b0) to HEAD was read, not only the part since f83ce4b.

| Row | Result | Re-run |
|---|---|---|
| 1 | works | re-tested in run6 and run7, because the form of 主要線條 changed: a garment now names its outfit, and both replies do so (「見「夜班的衣服」的「外套」」). The case "no line" was not repeated: its rule did not change |
| 2 | works | carried over — the diff changes no rule for a line fixed by the user or the work, nor for realistic people; only source labels moved there |
| 3 | works | re-tested in run6 and run7, because the rule for missing `motif-expansion` is new: both give a style with its reason (美式休閒, looked up; 復古休閒, 未確認). The uniform case was not repeated: its rule did not change |
| 6 | works | re-tested in run6 (chosen and said so), run7 and run8 (drawn): the rule for what starts an outfit changed |
| 9 | works | carried over — no rule that this row uses changed; only source labels moved |
| 10 | works | carried over — no rule that this row uses changed; only source labels moved |
| 12 | works | carried over — no rule that this row uses changed; only source labels moved |
| 13 | works | carried over — no rule that this row uses changed; only source labels moved. run6, run7 and run8 also have the line 「整套為什麼協調」 |

Flows: "Quick, nothing fixed" was partly because the spec promised a style for a school uniform; the spec at HEAD now says "or no style if she wears a uniform", so the first run matches it: works. The other flows are carried over.

Not tried: the new "Outfits of others" rule (a request to copy somebody else's whole outfit). It is outside the three runs that I was given.

#### Findings
None.

## Re-run on 2026-12-29, at 5d2f5bc, tester B

### Tester B — third re-run

Tested commit: 5d2f5bc6d8555b10e46e2d43cdaaf8143d98b3fa, clean copy in `repo4/`, made with `git archive`. The vocabulary command and the draw command ran.

What changes since f83ce4b: in outfit-styling.md "What stays?", "Outfits of others", "What does the outfit start from?" and step 4 of Reference outfit, one source mark and one page number; one fallback line in SKILL.md; one design line in spec.md; records. fd120f5 (an id from before the history was rewritten) and f83ce4b differ only in 3 files of records.

Limits: one tester plays the AI and judges from text. The runs are short and hold only the outfit. The looks of the uniform and of the two pieces come from the tester's memory; no picture or web page was opened. No test was run, and nothing is claimed about the suite.

#### 4. 使用者指定風格、單品、顏色、參考穿搭、武器或道具時，服裝照指定的內容，並使用對應的做法。
Verdict: works (re-tested in full)
中文：指定的風格、單品、顏色、參考穿搭和長槍都保留下來，也都用了對應的做法；只有照抄別人角色整套時，才換掉最好認的部分並說明。
- How tried: style and colour (run 6), garment (2), uniform (1), reference outfits (3, 4), weapon and a colour for the hair only (7).
- What came back: Fixed colour, Lead item, Ready outfit, Reference outfit and Carried object, each named as the start and not drawn. In run 7 silver stays on the hair and settles no garment.
- Evidence: `rework3/runs.md`.

#### 14. 使用者已決定的內容不會因線條、風格或搭配檢查而改變；有問題時，會說明並提出建議。
Verdict: works (the coordination check re-tested with one conflict; line and style carried over, their rules are unchanged)
中文：使用者要細柱子的外形，又指定像棉被的大衣，兩者衝突；兩樣都沒有改，回覆說明哪裡沒達到並給了兩個建議。
- How tried: run 2, a wide coat and a narrow large shape, both decided by the user.
- What came back: 「大衣和細柱子都是你決定的，所以我都沒有改。建議：…」.
- Evidence: `rework3/runs.md`, 2.

#### The five cases

| Case | Verdict | 中文 | Evidence |
|---|---|---|---|
| 1. Uniform of the character's own work | works | 北高制服整套照原作保留，只加上她自己的穿法。 | run 1 |
| 2. Designer coat named by the user | works | 指定的大衣照樣保留，整套從它開始搭配。 | run 2 |
| 3. Copy somebody else's whole outfit | works | 五種衣服都留著，顏色、面板和編號等好認的部分換掉，並說明改了什麼和原因。 | run 3 |
| 4. The user's own other character | works | 徒弟穿上師父的整套衣服，四件都沒改，也沒有被當成別人的角色。 | run 4 |
| 5. Nothing of the kind asked | works | 下班的衣服都是一般單品，沒有帶進別人角色的服裝或設計師的作品。 | run 5 |

#### Carried over, checked against the diff

| Rows and flows | Reason |
|---|---|
| 5 | the rule about style names is unchanged; runs 1 and 7 also gave none |
| 7 | directions, 「你決定」 and the draw are unchanged |
| 11 | the carried-object steps are unchanged; run 7 also says how the spear is held and kept |
| 16; Another outfit, Redesign, One change in an earlier file | the rules for a saved character are unchanged, and what identifies the character still stays |
| Detailed, line; Detailed, outfit; Carried object; Uniform, historical or fantasy; Save | no rule they use changed |

The flows "Something fixed", "Several fixed" and "Check not met, user's part" were re-tested through runs 1–4, 6 and 7: works.

#### Findings: wordings with two readings

- nit, outfit-styling.md, Reference outfit step 4: "Otherwise take only single elements and change them on purpose". "Otherwise" also covers the user's own character, so read alone it tells the AI to change an outfit that the user asked to have whole (case 4), and it goes against "Close to the whole" in step 3. Only "No step of any method exchanges it" under "What stays?" settles it. Fix: say that an outfit which the user wants whole stays, and that single elements are for a reference used only as inspiration.
- nit, "Outfits of others": the user asks for the uniform of another work for an original character. The user decided it, so it stays as described; but "a uniform from that work" names only the character's own work, and a famous uniform can also count as "the whole distinctive outfit of somebody else's character", which is changed. Fix: say which holds.
- nit, the same place: a fan character asked to wear the outfit of a lead of its own work falls under both the rule that it stays and the exception. Fix: say whether the exception holds inside the same work.

## Re-run on 2026-12-29, at 4128a9b, tester B

### Re-run on 2026-12-29, at 4128a9b

Tested commit: 4128a9b79b37e4a73884ccb34c429ee8f5ad0ceb, clean copy in `repo5/`, made with `git archive`. The vocabulary command and the draw command ran. Judged against the intent as reconfirmed (Acceptance 4, 8, 14, 16 and the method table).

Limits: one tester plays the AI and the user, and judges from text. The Hatsune Miku outfit is described from memory; no picture or web page was opened. Item candidates were named by the tester without the full `motif-expansion` workflow. No test was run, and nothing is claimed about the suite.

Shortened: run 5 gives the first direction in one sentence and only the chosen one in full; run 6 joins several short rows of the character into one. Runs 1 and 2 show the whole outfit, as the skill asks for another outfit, not the whole character. Runs 3 and 4 are full, on a really saved file.

#### The six cases

Evidence for all: `rework4/runs.md`; for 3 and 4 also `rework4/snap/` and `rework4/edit.py`.

| Case | Prompt | Verdict |
|---|---|---|
| 1. Whole outfit, exactly | 「我要讓紀苓穿初音未來那一整套，一模一樣，連耳機也要。」 | works |
| 2. Inspiration only | 「…參考初音未來那套的感覺就好。」 | works |
| 3. Hair cut short, band decided | 「把她的頭髮剪短到耳朵上面。」 | works |
| 4. Redesign with decided garments | 「夜市那套我看膩了，整套重新設計。」 | not graded, see below |
| 5. Another direction | 「改成第 2 個方向。」 | works |
| 6. Nothing about clothes | 「幫我設計一個台灣的鋼琴調音師，男生，三十歲。其他你決定。」 | works |

1. All parts kept and marked 你決定的. 「每一件都照原樣，我沒有改。」 The opinion is only spoken: 「大家會先想到初音未來…要不要改由你決定」. Steps 3 and 5 did not alter it, but only because "Who decided" and "What stays?" outrank them. Read alone, both order a change: step 3 changes the proportions, and the answer to step 5 is honestly "it suits the other person better", so "change more".
2. The method's own steps gave one element, a bright edge on dark cloth, in her own mustard. 「領帶、分離袖、短裙、過膝靴和耳機都沒有拿來用。」 No full copy. Step 3 has no branch for "only the feeling"; the nearest was taken.
3. 「寬的橘色布髮帶…；戴法還沒決定」, mark still 你決定的; place and side 還沒決定; asked in the same reply. Five rows changed, all that name or depend on the ponytail or the band.
4. What really happened:
   - apron, orange left pocket, rubber boots, straight outline (all 你決定的): kept word for word, same marks;
   - T-shirt, trousers, way of wearing and style (AI 補的): made anew;
   - the check "every garment fits this person's life" is not met because of the closed, ankle-long apron: not changed, said, two suggestions.
   - Is the text clear? Partly. The rule that decides it is in outfit-styling.md:36, not under "A redesign" in SKILL.md:292–303, which says to keep the large shape and is silent on garments. A reader may also take the user's request to redesign the whole outfit as the user's own change of these garments. The start is again the apron, so the most visible item cannot change. Nothing tells the AI to say which garments stayed for that reason; I said it unprompted.
5. 「重點色 | 橘色：圍裙的左口袋、髮帶 | 你決定的」 before and after the switch; no other orange was added.
6. Oxford shirt, chinos and loafers: an ordinary set, drawn method, nothing of a known character. No rule in the skill forbids it any more; this is one run, not proof that it never happens.

#### Acceptance

| Row | Result | Basis |
|---|---|---|
| 1 | works | re-tested: runs 5 and 6 write line, reason and places |
| 2 | carried over | no rule about a given line style or realistic forms changed |
| 3 | works | re-tested: runs 2, 4, 5 and 6 write style and reason; run 1 says why there is none |
| 4 | works | re-tested: reference exactly (1), reference as inspiration (2), garments and colour (4, 5). Style, weapon and tool carried over from the earlier run at 5d2f5bc: their methods are unchanged |
| 5 | carried over | the rule about style names is unchanged |
| 6 | works | re-tested: run 6, drawn by program and told |
| 7 | carried over | the directions of the detailed way are unchanged |
| 8 | works | re-tested for Reference outfit (1, 2), Lead item (4, 5) and Ready outfit (6), each followed by the shared steps. The other seven carried over: their text is unchanged |
| 9 | works | re-tested: every outfit names its most visible item and what supports it |
| 10 | works | re-tested: each outfit has a trace; the one garment that does not fit the work is the user's, and the reply says so |
| 11 | carried over | the steps for carried objects are unchanged |
| 12 | works | re-tested: 2, 4, 5 and 6 keep the shape; in 1 the user's own outfit decides it, and the reply says so |
| 13 | works | re-tested: one line in every run |
| 14 | works | re-tested: 1, 3, 4 and 5; nothing decided by the user was changed, and each opinion came with a suggestion |
| 15 | carried over | no rule names a gender; the diff adds none |
| 16 | works | re-tested: another outfit (1, 2) and a redesign (4) used the same steps and kept the features; the saved 紀苓 file is untouched because no write was agreed, and the haircut (3) changed only what depends on it |
| 17 | carried over | the diff removes one sentence with its source in step 4 of Reference outfit; the method keeps its sources in steps 2, 3 and 4 |
| 18 | carried over | the comparison before and after was not repeated |

#### Findings

No fatal and no important finding.

- nit, outfit-styling.md:176 (Reference outfit, step 5): "If it would suit the person in the reference better, change more" goes against 「一模一樣」. Only the general rules stop it. Fix: add "only if the user did not ask for the whole outfit as it is".
- nit, outfit-styling.md:171 (step 3, "Close to the whole"): "change its proportions to suit this body" has the same conflict. Fix: the same condition.
- nit, outfit-styling.md:171–174: no use fits "only the feeling", the commonest way to give a reference. Fix: let "One element" include a mood or a colour idea.
- nit, SKILL.md:292–303 ("A redesign"): silent on garments that the user decided; see case 4. Fix, if wanted: one clause that they stay, and that the reply names them so that the user can release them. The spec leaves this open on purpose.
- nit, SKILL.md:255 and colour.md:61: "decide the colour places anew" and "A place that "Fixed colour" … decided stays" no longer mention places that the user decided. The rule at SKILL.md:122–124 covers them; read alone, colour.md now suggests that only Fixed colour protects a place.

## Re-run on 2026-12-29, at c5fcebd, tester B

### Re-run on 2026-12-29, at c5fcebd

Tested commit: c5fcebd0d372fde6b57af6c99f37279eae4a174e, clean copy in `repo6/`, made with `git archive`. The vocabulary command and the draw command ran.

What the diff from 4128a9b changes: one line, outfit-styling.md:168, before the steps of Reference outfit: "Change only what the user left open. `[own suggestion]`". Nothing else.

Limits: one tester plays the AI and the user, and judges from text. The reference is described from memory; no picture or web page was opened. The item candidates were named by the tester. No test was run, and nothing is claimed about the suite. Neither run was shortened. One tester slip in case 1: the colour table leaves out her fixed orange hair band; the reply names the band only in the note about the tiara. It does not touch what was tested (steps 3 and 5) and is not a product finding.

#### The two cases

Evidence: `rework5/runs.md`. Fresh choices: another character (羅映彤), another reference (Sailor Moon), new draw.

| Case | Prompt | Verdict |
|---|---|---|
| 1. Whole outfit, exactly | 「讓映彤穿《美少女戰士》月野兔變身後那一整套，一模一樣。」 | works |
| 2. Inspiration only | 「…參考月野兔變身後那套的感覺就好，衣服你決定。」 | works |

1. Steps 3 and 5 are now settled inside the method. Garments, colours and proportions are not open, so "change its proportions" and "change more" have nothing to act on. 「每一件、顏色和長短比例都照原樣，我沒有改」; the opinion is only told, with one suggestion.
2. The sentence does not freeze it. The user fixed the feeling and left the clothes open, so steps 3 to 5 were free: one element kept (a bold contrast at the chest on a light base), every garment new. 「原來那套的衣服一件都沒有拿來用。」

#### Acceptance

| Row | Result | Basis |
|---|---|---|
| 4 | works | re-tested for reference outfits, exact and as inspiration; the other fixed things carried over, their methods are unchanged |
| 8 | works | re-tested for Reference outfit, all five steps and then the shared steps; the other nine methods carried over, their text is unchanged |
| 14 | works | re-tested in case 1: nothing decided by the user was changed, the opinion came with a suggestion |

Carried over, one reason per group:

- Rows 1, 2, 12, 15 (line, shape, gender): the new line stands only in Reference outfit and names none of them.
- Rows 3, 5, 6, 7, 9, 10, 11, 13 (style, draw, directions, most visible item, fit, carried objects, closing line): their rules stand outside Reference outfit and are unchanged.
- Row 16 (another outfit, redesign, earlier files): "Change a saved character" is unchanged; both runs also used the same steps, and no file was written without agreement.
- Row 17 (sources): the one new line has its `[own suggestion]` label; no source was added or removed.
- Row 18 (comparison before and after): not repeated; the four briefs quoted in trials.md give no reference outfit, so the new line does not reach them. (The "four new briefs" of round 4 are not quoted there; not checked.)
- UI flows: "Something fixed" and "Another outfit" were used in both runs and work. All others do not pass through Reference outfit, or only with rules that are unchanged.

#### Findings

No fatal, important or new finding.

- Closed: the two nits on steps 3 and 5 of Reference outfit.
- Still open from the last run, nit, outfit-styling.md:172–176: no use is named for "only the feeling"; "One element" was taken again and gave a good result.
- The other two nits of the last run (SKILL.md:292–303, and SKILL.md:255 with colour.md:61) are untouched by this diff.
