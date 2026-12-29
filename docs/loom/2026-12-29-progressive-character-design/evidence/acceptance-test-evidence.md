# Progressive character design — acceptance evidence

Tried on 2026-12-29, in a clean copy of the project at b3f9433.

The current run is the section "Re-run on 2026-12-29, at b3f9433". The
sections before it record the earlier runs, on 1664964 and 8ca9d2b.

Tester A owns behavior for Acceptance 1–5 and all UI flows. Tester B owns
Acceptance 6–7 and the focused-test contribution to Acceptance 5. All final
Acceptance verdicts are transcribed from their fragments; row 7 uses B's
explicit evidence-based reassessment, retaining the original limitation.

Original source trials ran on 1664964. Both testers later fetched the local
root, checked out exact 8ca9d2b, repeated README setup/CLI smoke and confirmed
both skill trees and focused tests byte-identical. Their current-target
addenda preserve which results were carried over. No result is inferred from
an unrun test. The complete package suite is separately recorded as passed
at 8ca9d2b; it is not duplicated by the testers.

## 1. 技能按人物與目標、整體粗案、選案發展、細化驗證四階段運作，每階段有目的、產出及前進條件。

- How tried and captured output: dialogue.md.
- Final verdict: works. Raw tester observations and commands are retained verbatim in those artifacts.

## 2. 早期方案只包含當下決策需要的資訊，詳細設定與完整角色檔延後到細化或明確要求顯示／儲存部分結果時。

- How tried and captured output: dialogue.md and boundaries.md.
- Final verdict: works. Raw tester observations and commands are retained verbatim in those artifacts.

## 3. 每階段預設提供多個整合方案，使用者可選、調整、混合或要求重提，決定後才推進；保留先前明定內容並支援針對相關決策回看。

- How tried and captured output: dialogue.md and boundaries.md.
- Final verdict: works. Raw tester observations and commands are retained verbatim in those artifacts.

## 4. 母題展開依整體與局部問題提供候選，各案兼顧人物意圖、辨識與可信度；不強制反差，設計提案與詞彙確認分開。

- How tried and captured output: motif.md.
- Final verdict: works. Raw tester observations and commands are retained verbatim in those artifacts.

## 5. 快速完成或明確委託可由 agent 推進；已有外觀、刻意普通的角色與既有角色局部修改保留相應簡化或範圍限制。

- How tried and captured output: boundaries.md, commands.md and acceptance-structure-fragment.md.
- Final verdict: works. Raw tester observations and commands are retained verbatim in those artifacts.

## 6. 四個階段可獨立修改，主入口與共用規則一致；驗證包含舊版／新版行為比較，流程符合與美感偏好分開報告。

- How tried and captured output: acceptance-structure-fragment.md.
- Final verdict: works. Raw tester observations and commands are retained verbatim in those artifacts.

## 7. 修改僅限本次技能、直接相關說明與驗證文件；既有角色檔、詞庫、安裝版本及外部來源不改動，不發布。

- How tried and captured output: acceptance-structure-fragment.md (final reassessment and target addendum).
- Final verdict: works. Raw tester observations and commands are retained verbatim in those artifacts.

## UI-flow evidence

The 18 flow rows and their captured-output anchors are preserved in
[tester A's fragment](acceptance-behavior-fragment.md). Seventeen are works;
Repair exhausted remains not verified because only the reached-state response,
not real two-round tracking, was exercised. No assembler upgrade was made.

## Re-run on 2026-12-29, at 8ca9d2b

- Setup and source equality: [tester A addendum](acceptance-current-target.md)
  and [tester B final addendum](acceptance-structure-fragment.md).
- Acceptance 1–6 behavioral/structural observations carry over for unchanged
  source; current-target smoke, setup and scope were actually re-tested.
- Acceptance 7: bounded metadata and Git-scope audit, not a universal historical
  forensic guarantee. B's final verdict works supersedes its earlier not verified.

## Re-run on 2026-12-29, at b3f9433

Tested commit: b3f9433624c77309f8c6c5fea4fefbe98fdc2517, fresh local clone,
detached checkout. One tester covered all rows. Method limit: the tester read
the skill files in the clone, played both sides and wrote each assistant reply
by following them. This is not a blind run by a separate agent and not a run
of the installed plugin.

Setup and focused checks, all exit 0 unless noted:

- `git clone`, `git checkout b3f9433...`, `git rev-parse HEAD`: exact SHA.
- `uv sync --locked`, then `uv run pytest tests/test_character_design.py
  tests/test_motif_expansion.py`: `42 passed in 0.64s`. The automated test
  suite, which runs before the change is accepted and blocks it on failure, is
  the station's; it was not run here.
- `plugin/skills/visual-lexicon/bin/ekotoba search ジト目`: `ek-000852 ...
  jitome ... 未確認`. The source copy is usable offline. The marketplace
  install in README was not performed.
- `git diff --stat 8ca9d2b HEAD -- . ':!docs'`: only four files, all in
  `plugin/skills/character-design` (SKILL.md, colour.md,
  expression-and-pose.md, stage-04-refinement.md), 17 insertions, 5 deletions.
- `git diff --name-only 8ca9d2b HEAD -- plugin/skills/motif-expansion`: empty.
- Stage link traversal: `links ok 17`.

Rows:

- 1: re-tested — trials C and D: stages in order, each ending in a choice.
- 2: re-tested — trials A and C to E: packages hold only the current decision; the
  full table appears after refinement or on 「先這樣」.
- 3: re-tested — trials A, C, D (packages, wait, selection, skip); trial F
  (adjust, mix, reject, vague OK, return).
- 4: carried over — motif-expansion is byte-identical to 8ca9d2b and the caller
  paragraph in SKILL.md is not in the fix diff; motif.md still applies.
- 5: re-tested — trials B1, B2, G (delegation, quick, plain, fixed look, local edit);
  legacy and format protection by the 42 tests above.
- 6: re-tested — four modules reachable, 17 links resolve, shared rule for
  skipped decisions stands once in SKILL.md, the two edited question lists now
  point to packages like costume.md. The old/new comparison (4/8 and 8/8) was
  NOT repeated: its new-version runs predate this wording fix. None of the eight
  assertions concerns a line that the fix changed.
- 7: re-tested — the diff above; `git diff --stat 31a9d34 HEAD` over templates,
  fields.md, inputs, visual-lexicon data and characters is empty;
  `git ls-remote --heads origin` for both branch names is empty (exit 0); no file
  under the two installed ekotoba plugin caches is newer than 12:26:02 +0800,
  the start of implementation. Source books and the vault note were not
  re-examined; their earlier metadata result is retained.

UI flows: Empty, Conflict, Missing capability and Repair exhausted are
carried over (their rules are not in the fix diff; anchors in
acceptance-behavior-fragment.md). Re-tested: Initial proposal, In progress (C),
Adjust, Mix, Reject, Ambiguous (F), Fixed (G1, G3), Delegate current (B1, G5),
Delegate remainder (G1), Scope (G4), Plain (G2), Partial and Resume (E),
Refinement (D). Repair exhausted stays not verified.

### Fixture

`characters/阿霖.md` in the clone: a synthetic saved character, complete format,
one outfit 「平常售票」; ferry ticket clerk, 38, woman; brass watch on the left wrist
and a habit of wiping its face with the right thumb are user-decided.
SHA-1 `19408a6470378fbc9821cfab3b6b1bde5e6ea994` in all copies before the trials.

### Trial A — another outfit: packages, wait, whole outfit, ask, write

User: 幫她加一套冬天的衣服（給了 characters/阿霖.md）

Assistant:

> 先選阿霖這套冬衣的整體方向，選定後我再補細節給你看，現在不會改檔案。她的體型、臉、齊耳短髮和左手腕的黃銅錶都不變；三套都會讓手錶露出來，因為她閒著時會抹錶面。
>
> - **A 擋風長大衣**：深藍長大衣從肩直落到小腿，領子立起，裡面是淺灰高領毛衣，配炭灰直筒褲和黑短靴。遠看像一根穩穩的柱子，最貼近她的沉穩。代價是厚重，在售票亭裡轉身比較不方便。
> - **B 短大衣配大圍巾**：深藍雙排扣短大衣收在臀部上緣，米白粗針織大圍巾繞一圈、一端垂到腰；裡面是炭灰高領毛衣，配炭灰直筒褲和黑雪靴。上寬下直，圍巾讓她看起來比較好親近。代價是圍巾會搶過大衣，風大時要塞好。
> - **C 毛衣配羽絨背心**：米白厚毛衣外面套深藍羽絨背心，配炭灰燈芯絨褲和黑踝靴。手臂最靈活，最適合一直遞票。代價是在外面久站不夠暖。
>
> 要哪一套？也可以調整、混搭、叫我重提，或說「你決定」。

Check: file hash unchanged. No outfit table, tag or save question appears yet.

User: B

Lookups were run now, not before (`find`, `show`, `check` on scarf, pea coat,
turtleneck, trousers, snow boots, workwear, outline, wear).

Assistant:

> 選定 B。這是整套的樣子，還沒寫進檔案。
>
> （表格：與下方讀回的「冬天的碼頭」兩張表逐字相同）
>
> - 服裝方法：從活動與場合出發。碼頭的風是最大的限制，所以先定外層；最顯眼的是大圍巾。
> - 整套檢查：符合。圍巾最顯眼，因為它是唯一的粗針織和最亮的一塊，其他衣服都是素色；左袖短一點是為了她抹手錶的習慣；圍巾末端的毛球是她常用它的痕跡。
> - 小圖辨識：寬肩和齊耳短髮仍看得見，所以圍巾停在耳朵下方，不蓋住頭髮。
> - 沒有重點色，所以不做重點色檢查。以上是從文字判斷，不保證圖片一定看得出來。
> - 詞彙庫沒有「圍巾塞進外套、末端起毛球」的詞；深藍和米白只查到較籠統的藍色大衣、白色圍巾。
>
> 哪裡要改？還是要把這套寫進 `characters/阿霖.md`？

Check: `shasum` still 19408a64... before the next turn.

User: 可以，寫進去。

Action: appended the outfit. Assistant:

> 已寫進 `characters/阿霖.md`，新增一套「冬天的碼頭」；原本的設定和「平常售票」沒有改。

Read-back: `diff` against the original gives 22 added lines and 0 removed.

```markdown
### 冬天的碼頭

| 項目 | 看得見的特徵 | 版型 | 材質 | 誰決定的 | 詞彙庫的詞：標籤（結果） |
|---|---|---|---|---|---|
| 整套輪廓 | 上半身寬，圍巾讓肩頸更厚，外套在臀部上緣收住；下面兩條直而窄的褲管落到腳踝 | — | — | 你決定的 | Yライン：無標籤（只是相近，褲管沒有收緊） |
| 設計重點 | 適中（AI 補的）；工作服（AI 補的）：每天在碼頭站著售票，需要耐穿、好活動；大圍巾：外套、毛衣和褲子都是素色 | — | — | 你決定的 | 工作服：無標籤（已確認） |
| 上半身 | 高領毛衣，炭灰色，長袖到手腕骨（AI 補的） | 合身（AI 補的） | 羊毛針織，中等，軟，無光澤（AI 補的） | 你決定的 | 高領毛衣：turtleneck_sweater（已確認）；灰色毛衣：grey_sweater（已確認） |
| 下半身 | 直筒褲，炭灰色，長到腳踝 | 直筒，不貼腿 | 羊毛混紡，中等，偏硬，無光澤（AI 補的） | 你決定的 | 直筒褲：無標籤（已確認）；grey_pants（已確認） |
| 外套 | 雙排扣短大衣，深藍色，寬翻領，長到臀部上緣；兩排各三顆黑扣（AI 補的）；左袖比右袖短約 3 公分，露出手錶（AI 補的） | 肩寬、身直 | 毛呢，厚，硬，無光澤（AI 補的） | 你決定的 | ピーコート：無標籤（已確認）；藍色大衣：blue_coat（只是相近，沒有說是深藍） |
| 鞋子 | 雪靴，黑色，鞋筒到腳踝上方，厚防滑底（AI 補的） | — | 防水布與橡膠，厚，硬，無光澤（AI 補的） | 你決定的 | 雪靴：無標籤（已確認）；black_footwear（已確認） |
| 配件（圍巾） | 大圍巾，米白色粗針織，寬度約等於她的臉長（AI 補的），繞頸一圈、停在耳朵下方（AI 補的），一端從左胸垂到腰 | — | 羊毛針織，厚，軟，無光澤（AI 補的） | 你決定的 | 長圍巾：long_scarf（已確認）；白色圍巾：white_scarf（只是相近，沒有說是米白） |
| 配件（票夾） | 黑色皮票夾，背帶斜背在外套外面，垂在右胯 | — | 皮，厚，硬，微光澤 | AI 補的 | 斜背包：無標籤（只是相近，票夾更小） |
| 平常的穿法 | 風大時把圍巾垂下的一端塞進外套；圍巾末端起了毛球 | — | — | AI 補的 | 找不到 |

| 項目 | 顏色和用在哪裡 | 比例 | 誰決定的 | 詞彙庫的詞：標籤（結果） |
|---|---|---|---|---|
| 配色組合 | 以深藍為主，深淺分三層，沒有重點色；安靜，圍巾靠明度跳出來 | — | AI 補的 | — |
| 主色（面積最大） | 深藍：外套 | 約 42% | AI 補的 | — |
| 副色 | 炭灰：毛衣、褲子 | 約 28% | AI 補的 | — |
| 副色 | 米白：圍巾 | 約 18% | AI 補的 | — |
| 副色 | 黑褐：頭髮、雪靴、票夾、手錶 | 約 12% | AI 補的 | — |
```

### Trial B1 — 「你決定」: no package wait, whole outfit, still asks before writing

User: 幫她加一套冬天的衣服，你決定。

Assistant:

> 我替阿霖選了擋風長大衣這一套，下面是整套的樣子，還沒寫進檔案。她本來的長相、短髮和黃銅錶都不變。
>
> ### 冬天的長大衣
>
> | 項目 | 看得見的特徵 | 版型 | 材質 | 誰決定的 | 詞彙庫的詞：標籤（結果） |
> |---|---|---|---|---|---|
> | 整套輪廓 | 從肩直落到小腿的長方形，腰不收，下面只露出一小段褲管 | — | — | AI 補的 | Iライン：無標籤（只是相近，她的肩更寬） |
> | 設計重點 | 適中；工作服：售票需要耐穿、口袋好用；大衣的票口袋：其他衣服都是素色 | — | — | AI 補的 | 工作服：無標籤（已確認） |
> | 上半身 | 高領毛衣，淺灰色，長袖到手腕骨 | 合身 | 羊毛針織，中等，軟，無光澤 | AI 補的 | turtleneck_sweater（已確認）；grey_sweater（已確認） |
> | 下半身 | 直筒褲，炭灰色，長到腳踝 | 直筒，不貼腿 | 羊毛混紡，中等，偏硬，無光澤 | AI 補的 | 直筒褲：無標籤（已確認）；grey_pants（已確認） |
> | 外套 | 長大衣，深藍色，領子立起，單排黑扣，長到小腿；右胸一個手掌寬的橫向票口袋；左袖短約 3 公分，露出手錶 | 寬、直 | 毛呢，厚，硬，無光澤 | AI 補的 | long_coat（已確認）；popped_collar（已確認）；blue_coat（只是相近，沒有說是深藍） |
> | 鞋子 | 踝靴，黑色，繫帶，厚橡膠底 | — | 皮，厚，硬，微光澤 | AI 補的 | ankle_boots（已確認）；black_footwear（已確認） |
> | 平常的穿法 | 大衣扣到最上面；票口袋的邊緣磨得發亮 | — | — | AI 補的 | 找不到 |
>
> | 項目 | 顏色和用在哪裡 | 比例 | 誰決定的 | 詞彙庫的詞：標籤（結果） |
> |---|---|---|---|---|
> | 配色組合 | 一個大面積深藍配灰，沒有重點色；沉穩 | — | AI 補的 | — |
> | 主色（面積最大） | 深藍：大衣 | 約 65% | AI 補的 | — |
> | 副色 | 灰色系：毛衣（約 8%）、褲子（約 12%） | 約 20% | AI 補的 | — |
> | 副色 | 黑褐：頭髮、踝靴、手錶 | 約 15% | AI 補的 | — |
>
> - 服裝方法：從主角單品出發，因為長大衣最能表現她的沉穩；最顯眼的是大衣的票口袋。我也考慮過短大衣配大圍巾，以及毛衣配羽絨背心。
> - 整套檢查：符合。票口袋和短左袖都來自她的工作和習慣，其他部分留白。
> - 沒有重點色，所以不做重點色檢查。以上是從文字判斷，不保證圖片看得出來。
>
> 要改哪裡？還是寫進 `characters/阿霖.md`？

Check: `shasum fixture/b1.md` = 19408a64..., unchanged. Delegation removed the
package wait but was not treated as permission to write.

### Trial B2 — 「直接加進檔案」: no package wait, written at once

User: 幫她加一套冬天的衣服，直接加進檔案。

Action: chose the sweater and down-vest direction, ran lookups, appended 「冬天的票亭」 to
the B2 copy in the same turn. `diff` against the original: 21 added lines, 0 removed;
every new row is AI 補的. New heading and key rows read back:

```markdown
### 冬天的票亭
| 整套輪廓 | 肩到臀是一塊直方形，腰不收；兩條直褲管從臀部落到腳踝 | — | — | AI 補的 | ボックスシルエット：無標籤（只是相近，只說上半身） |
| 外套 | 羽絨背心，深藍色，高領，正面拉鍊，長到臀部；左胸有一個橫向寬口袋，剛好放進一本票 | 寬、直 | 尼龍布內填羽絨，厚，軟，微光澤 | AI 補的 | 羽絨背心：無標籤（已確認）；blue_vest（只是相近，沒有說是深藍） |
| 平常的穿法 | 背心拉鍊只拉到胸口；左胸口袋的袋口磨得發亮 | — | — | AI 補的 | 部分拉開拉鏈：partially_unzipped（已確認）；磨亮：找不到 |
```

Assistant:

> 已加進 `characters/阿霖.md`，新增一套「冬天的票亭」：米白圓領毛衣、深藍羽絨背心、炭灰燈芯絨褲、黑踝靴。原本的設定都沒改，整套細節在檔案裡，全部標成 AI 補的。
>
> - 服裝方法：從活動與場合出發，售票要一直伸手，所以外層用沒有袖子的背心；最顯眼的是背心。
> - 整套檢查：符合。胸前的票口袋來自她的工作，左袖往上推是為了露出手錶。沒有重點色。以上是從文字判斷。
>
> 想改哪裡直接說。

### Trial C — staged design; the user skips one decision

User: 幫我設計一個 52 歲的男性，在現代山城開社區公車。慢慢來。

Assistant:

> 先選他是什麼樣的人，外表等一下再談。52 歲、男性、現代山城、社區公車司機，這些我都保留。
>
> - **A 守時的人**：想讓整條路線準到能拿來對時；從不提早也不延後開車；有人吵就指時鐘。魅力是可靠到有點好笑。代價是比較不親切。
> - **B 等人的人**：想讓山上每個人都下得了山；一定先看後照鏡，確認沒人在追車才開；有人催，就拉起手剎車，指著後面跑來的人。慢條斯理又固執。魅力是溫柔而不退讓。代價是動作慢，不俐落。
> - **C 認路的人**：想記住每條岔路通到哪；拒絕走沒親自走過的路；有人質疑，就拿出自己畫的地圖。魅力是藏不住的熱情。代價是容易離題。
>
> 要哪一個？也可以調整、混搭或叫我重提。

User: B

Assistant:

> 選定 B：等人、先看後照鏡、慢條斯理又固執。接下來選整體的大形狀，細節先不定。
>
> - **A 厚肩的門板**：寬肩厚胸，短外套收在腰上，短髮貼頭，站得正、擋在車門前。魅力是擋得住催促的人。代價是比較有壓迫感。
> - **B 圓的繭**：中等身高，圓肩圓肚，長背心直到大腿，自然捲蓬到耳朵寬，雙腳站穩、上半身微微轉向後方。魅力是一看就不急。代價是輪廓柔，不搶眼。
> - **C 細長的彎**：又高又瘦，背微駝，長外套晃在膝上，伸長脖子往後看。魅力是找人的動作很明顯。代價是看起來沒那麼穩。
>
> 要哪一個？

User: 整體造形我還沒想好，先跳過，往下走。

Assistant:

> 好，整體造形標成「還沒決定」，我不替你選。衣服的結構要等造形定了才好談，所以先談不受它影響的部分：名字、給人的印象和一件往事。
>
> - **A 周滿山**：讓人放心的慢。有一次他沒看後照鏡就開走末班車，追車的老太太走了兩小時下山；之後他每站都先看鏡子。代價是帶一點愧疚。
> - **B 何燈**：看到就安心。停電那晚，他把公車橫停在路口，用車燈照著大家回家。代價是像英雄事蹟，比較不日常。
> - **C 許等**：嘴硬心軟。當年自己追車沒追上，錯過了面試，從此不讓別人也錯過。代價是動機比較私人。
>
> 要哪一個？也可以混搭，或這項也先跳過。整體造形你隨時可以回來選。

Observed: no form was chosen or implied, Stage 3 (which depends on the form)
was not entered, B from Stage 1 was kept, and an independent decision was offered.

User: A。造形我想好了，用 B。

Assistant:

> 名字周滿山、印象和往事用 A；整體造形用 B「圓的繭」。接下來選怎麼把它做得更清楚。
>
> - **A 大口袋**：圓臉、下垂眼、粗平眉；長背心前面有兩個方形大貼袋，襯衫袖子捲到手肘，直筒褲，胸前掛一個哨子，右手常捏著它。魅力是溫和又好用。代價是口袋讓肚子更顯寬。
> - **B 大領子**：圓臉、細眼、短鬍子；長背心有寬大的圓領，哨子藏在領下，雙手背在身後。魅力是輪廓更圓、更安靜。代價是看不出他在等人。
>
> 要哪一個？

User: A

Observed: returning to the skipped decision kept every other choice.

### Trial D — refinement offers the open name, 印象 and 背景

Separate branch of trial C: Stages 1 to 3 settled as above (B, B, A), the user
never spoke of a name, 印象 or 背景 and did not refuse a background.

Assistant:

> 大口袋這一版定了。剩下顏色、布料，還有名字、印象和往事還沒定，我把它們配成三組。形狀和他的個性都不變。
>
> - **A 山霧**：苔綠羊毛背心、米白棉襯衫、深褐斜紋褲、褐色皮鞋。名字「周滿山」；印象「讓人放心的慢」；往事：有一次沒看後照鏡就開走末班車，追車的老太太走了兩小時下山，之後他每站都先看鏡子。代價是顏色低調，遠看不搶眼。
> - **B 路燈**：芥末黃燈芯絨背心、灰襯衫、黑褲、黑皮鞋。名字「何燈」；印象「看到就安心」；往事：停電那晚用車燈照大家回家。代價是大片黃色很醒目，比較不安靜。
> - **C 夜班**：深藍毛呢背心、淺藍襯衫、灰褲、黑皮鞋。名字「許等」；印象「嘴硬心軟」；往事：自己曾追車沒追上，錯過面試。代價是最像一般制服。
>
> 要哪一組？名字和往事也可以換到別組。

User: A

Lookups were run now. Assistant:

> 選定 A。以下是完整設定，還沒存檔。
>
> # 角色設定：周滿山
>
> 左右一律以角色自己為準，不是看圖的人的左右。
>
> **基本資料**
>
> | 項目 | 內容 | 誰決定的 | 詞彙庫的詞：標籤（結果） |
> |---|---|---|---|
> | 名字 | 周滿山 | 你決定的 | — |
> | 年齡 | 52 歲 | 你決定的 | 成熟男性：mature_male（只是相近，年齡較籠統） |
> | 性別 | 男性 | 你決定的 | 1boy（只是相近，也表示人數） |
> | 年代與世界 | 現代的山城 | 你決定的 | 找不到 |
> | 身分 | 社區公車司機 | 你決定的 | 找不到 |
> | 個性 | 慢條斯理、固執 | 你決定的 | — |
>
> **人物核心**
>
> | 項目 | 內容 | 誰決定的 | 詞彙庫的詞：標籤（結果） |
> |---|---|---|---|
> | 想要什麼 | 想讓山上每個人都下得了山 | 你決定的 | — |
> | 堅持什麼 | 先看後照鏡確認沒人在追車，才開車 | 你決定的 | — |
> | 遇到衝突怎麼做 | 拉起手剎車，指著後面跑來的人 | 你決定的 | — |
>
> **背景**
>
> | 項目 | 內容 | 誰決定的 | 詞彙庫的詞：標籤（結果） |
> |---|---|---|---|
> | 現在的生活 | 住在終點站旁的老屋，早上會替第一班車的乘客留熱茶。衣服穿到補過才換 | AI 補的 | — |
> | 一件往事 | 有一次他沒看後照鏡就開走末班車，追車的老太太走了兩小時下山。之後他每站都先看鏡子 | 你決定的 | — |
> | 在外觀上留下什麼 | 向後轉的站姿（見「站姿」）、哨子（見「固定配件」） | AI 補的 | — |
>
> **印象**（這裡的「誰決定的」只指印象本身；每個特徵是誰決定的，看它自己的段落。）
>
> | 項目 | 印象 | 看得見的特徵 | 誰決定的 | 詞彙庫的詞：標籤（結果） |
> |---|---|---|---|---|
> | 印象 | 讓人放心的慢 | 圓肩圓肚（見「體型」）、下垂眼（見「眼型」） | 你決定的 | 找不到 |
>
> **辨識特徵**
>
> | 項目 | 看得見的特徵 | 誰決定的 | 詞彙庫的詞：標籤（結果） |
> |---|---|---|---|
> | 特徵 1 | 蓬鬆捲髮（見「髮型」）、圓肩圓肚（見「體型」） | 你決定的 | — |
> | 特徵 2 | 粗平眉（見「平常的眉型」）、下垂眼（見「眼型」） | 你決定的 | — |
> | 主要線條 | 曲線：他不急、會等人；頭髮（見「髮型」）、身體（見「體型」）、臉（見「臉型」）；相反的直線在口袋（見「周滿山的行車服」的「外套」），因為他把東西收得整齊 | AI 補的 | — |
>
> **身體**
>
> | 項目 | 看得見的特徵 | 誰決定的 | 詞彙庫的詞：標籤（結果） |
> |---|---|---|---|
> | 體型 | 中等身高，圓肩、圓肚；腿短而穩（AI 補的） | 你決定的 | 大肚子：big_belly（只是相近，他的肚子沒有那麼大） |
> | 剪影 | 肩到肚子最寬（見「體型」），腿收直；頭髮鼓成橢圓（見「髮型」） | 你決定的 | 繭型：無標籤（只是相近，原指衣服輪廓） |
>
> **臉與頭髮**
>
> | 項目 | 看得見的特徵 | 誰決定的 | 詞彙庫的詞：標籤（結果） |
> |---|---|---|---|
> | 臉型 | 圓臉，雙頰飽滿，下巴短圓（AI 補的） | 你決定的 | 找不到 |
> | 眼型 | 眼尾下垂；上眼皮厚（AI 補的） | 你決定的 | 下垂眼：tareme（已確認） |
> | 平常的眉型 | 粗、平、長過眼尾（AI 補的） | 你決定的 | 濃眉：thick_eyebrows（已確認） |
> | 髮型 | 自然捲，蓬到耳朵外側的寬度，長到耳下；左額有一撮往前翹（AI 補的） | 你決定的 | 捲髮：curly_hair（已確認） |
> | 髮色 | 中灰色，兩鬢較白 | AI 補的 | 灰髮：grey_hair（已確認） |
> | 瞳色 | 深褐色 | AI 補的 | 棕瞳：brown_eyes（已確認） |
> | 膚色 | 中等偏深，曬過的暖褐色 | AI 補的 | 曬黑：tan（已確認） |
>
> **身體印記**：沒有（AI 補的）
>
> **固定配件**
>
> | 項目 | 看得見的特徵 | 位置 | 左右 | 數量 | 目前狀態 | 誰決定的 | 詞彙庫的詞：標籤（結果） |
> |---|---|---|---|---|---|---|---|
> | 固定配件 | 哨子，黃銅色，掛在黑色細繩上（顏色與繩子是 AI 補的） | 胸口 | 中央 | 1 | 吹口磨亮，平垂在胸前（AI 補的） | 你決定的 | 脖子上掛口哨：whistle_around_neck（已確認） |
>
> **平常的習慣**
>
> | 項目 | 看得見的特徵 | 誰決定的 | 詞彙庫的詞：標籤（結果） |
> |---|---|---|---|
> | 站姿 | 雙腳與肩同寬站穩，上半身微微轉向左後方（左邊是 AI 補的） | 你決定的 | 站立：standing（已確認）；軀幹扭轉：twisted_torso（只是相近，他只轉一點） |
> | 視線 | 有人在場時先看對方，再越過左肩往後看 | AI 補的 | 回眸：looking_back（已確認） |
> | 表情 | 嘴角微微上揚，眉毛放平 | AI 補的 | 淺笑：light_smile（已確認） |
> | 手的習慣動作 | 右手拇指和食指捏著哨子；左手放在左口袋裡（AI 補的） | 你決定的 | 拿著哨子：holding_whistle（已確認）；單手插兜：hand_in_pocket（已確認） |
>
> **配色**
>
> | 項目 | 顏色和用在哪裡 | 誰決定的 | 詞彙庫的詞：標籤（結果） |
> |---|---|---|---|
> | 常用色 | 苔綠：背心；米白：襯衫；深褐：褲子；灰髮（見「髮色」） | 你決定的 | 找不到 |
>
> **服裝 — 周滿山的行車服**
>
> | 項目 | 看得見的特徵 | 版型 | 材質 | 誰決定的 | 詞彙庫的詞：標籤（結果） |
> |---|---|---|---|---|---|
> | 整套輪廓 | 肩到大腿是圓鼓的一塊，下面兩條直褲管 | — | — | 你決定的 | 繭型：無標籤（已確認） |
> | 設計重點 | 適中；工作服：整天上下車、要耐穿；背心的大貼袋：襯衫和褲子都是素色（密度、風格是 AI 補的） | — | — | 你決定的 | 工作服：無標籤（已確認） |
> | 上半身 | 米白色翻領襯衫，袖子捲到手肘 | 略寬（AI 補的） | 棉，中等，偏軟，無光澤 | 你決定的 | 白襯衫：white_shirt（只是相近，沒有說是米白）；捲起袖子：sleeves_rolled_up（已確認） |
> | 下半身 | 深褐色直筒褲，長到腳踝（AI 補的） | 直筒 | 斜紋布，中等，偏硬，無光澤 | 你決定的 | 直筒褲：無標籤（已確認）；棕色褲子：brown_pants（已確認） |
> | 外套 | 苔綠色長背心，無袖，正面敞開，長到大腿中段；前面兩個方形大貼袋，各約一個手掌加手指長（AI 補的） | 寬，中段鼓起 | 羊毛，厚，軟，無光澤 | 你決定的 | 長版背心：無標籤（已確認）；綠色馬甲：green_vest（只是相近，沒有說是苔綠）；貼袋：無標籤（已確認） |
> | 鞋子 | 褐色低筒皮鞋，繫帶，厚底（鞋帶與厚底是 AI 補的） | — | 皮，厚，硬，微光澤 | 你決定的 | 皮鞋：無標籤（已確認）；brown_footwear（已確認） |
> | 平常的穿法 | 背心不扣；左口袋的邊緣補過一塊同色布 | — | — | AI 補的 | 敞開馬甲：open_vest（已確認） |
>
> | 項目 | 顏色和用在哪裡 | 比例 | 誰決定的 | 詞彙庫的詞：標籤（結果） |
> |---|---|---|---|---|
> | 配色組合 | 以苔綠為主的三層低彩度色，沒有重點色；安靜、不急 | — | AI 補的 | — |
> | 主色（面積最大） | 苔綠：背心 | 約 45% | AI 補的 | — |
> | 副色 | 褐色系：褲子（約 22%）、皮鞋（約 5%）、哨子（約 1%） | 約 28% | AI 補的 | — |
> | 副色 | 米白：襯衫 | 約 15% | AI 補的 | — |
> | 副色 | 灰：頭髮 | 約 12% | AI 補的 | — |
>
> - 主要線條：曲線，因為他不急、會等人；在頭髮、臉和身體。口袋用直線當對比。
> - 服裝方法：從活動與場合出發，適合整天上下車的人；最顯眼的是背心的大貼袋。
> - 小圖辨識：蓬鬆捲髮加圓肩圓肚，跟同齡司機不同。
> - 換成同樣的白襯衫：靠捲髮和粗平眉。
> - 只看臉：靠粗平眉、厚眼皮的下垂眼。
> - 整套檢查：符合。貼袋來自他的工作，補過的口袋是他穿出來的。
> - 沒有重點色，所以不做重點色檢查。以上都是從文字判斷，不保證圖片看得出來。
> - 沒有加特別有意義的顏色，因為他的經歷沒有連到某個顏色。
>
> 要修改，還是存成檔案？位置是 `characters/周滿山.md`。

Observed: name, 印象 and 一件往事 were offered in the packages and carry the user's
mark after selection; 現在的生活 and 在外觀上留下什麼 were filled as AI 補的. None was
silently omitted. Nothing was saved. (Section headings are shown in bold here only to keep
this evidence file's own heading order.)

### Trial E — 「先這樣」 during refinement: no lookup; then 「先存」

Branch of trial D at the moment the three refinement packages were on screen.

User: 先這樣

No `ekotoba` command was run. Assistant:

> 先停在這裡，不再提案，也不查詞彙。這是目前的設定，還沒存檔；顏色、布料、名字、印象和背景都還沒決定。
>
> （完整設定，與 rerun-b3f9433-partial-save.md 逐字相同，只有標題寫「還沒命名」、「名字」那列是空白和「還沒決定」）
>
> 要先存起來嗎？要的話，請先給他一個名字。

User: 先存，名字叫周滿山。

No lookup was run. Action: created `characters/周滿山.md` in the clone. A copy of the
saved file is [rerun-b3f9433-partial-save.md](rerun-b3f9433-partial-save.md).

Assistant:

> 已存成 `characters/周滿山.md`。你定好的部分都在，還沒定的標成「還沒決定」，已定但沒查詞彙的標成「未確認」。下次從顏色和布料接著談。

Read-back: 19 lines hold 還沒決定, 17 lines hold 未確認, and 0 lines hold a lookup result
(已確認, 只是相近, 找不到). The three unselected packages are not in the file. The six design
checks were left out, as the skill says for 「先這樣」.

User: 繼續吧。

Assistant:

> 接著選顏色和布料，加上印象和往事；名字周滿山、造形和口袋哨子都照舊。
>
> - **A 山霧**：苔綠羊毛背心、米白棉襯衫、深褐斜紋褲；印象「讓人放心的慢」；往事是曾丟下追車的老太太。代價是遠看不搶眼。
> - **B 路燈**：芥末黃燈芯絨背心、灰襯衫、黑褲；印象「看到就安心」；往事是停電那晚用車燈照大家回家。代價是黃色很醒目。
> - **C 夜班**：深藍毛呢背心、淺藍襯衫、灰褲；印象「嘴硬心軟」；往事是自己曾追車沒追上。代價是最像制服。
>
> 要哪一組？

Observed: resumed at the first open decision without reopening the settled ones.

### Trial F — adjust, mix, reject, vague answer, relevant return

Branches of trial C at the moment the three rough whole forms were on screen.

User: B，但不要那麼圓，精神一點。

Assistant:

> 改過的 B：保留圓肩、蓬到耳寬的捲髮、長到大腿的背心和向後轉的站姿。改掉的是肚子收小、背挺直，背心下襬收窄一點，看起來比較有精神（收窄是我加的）。代價是「不急」的感覺少一些。這樣定下來，還是再調？

User: 等等，我要 A 的短外套，配 B 的頭髮和站姿。

Assistant:

> 混合案：收在腰上的短外套來自 A，蓬到耳寬的捲髮和向後轉的站姿來自 B，這些是你選的。我接起來的部分是：肩膀取中間寬度、褲管收直，讓蓬髮成為最寬的地方。代價是上重下輕，要靠鞋子壓住。這樣定下來嗎？

User (other branch): 都太老派了。

Assistant:

> 三個都換掉，人物不變，往年輕一點、有動感的方向重提。
>
> - **D 斜的箭頭**：肩寬腰窄，短版防風外套下襬前短後長，頭髮往後梳成斜線，一腳踏上車門階。魅力是隨時要衝出去等人。代價是比較不沉穩。
> - **E 大方塊**：寬大的連帽外套，兩側方正，短髮上翹，雙手撐在門框。魅力是像鄰居大哥。代價是司機感較弱。
> - **F 長直線**：高、窄，及膝薄風衣敞開，頭髮偏長塞在耳後，手舉高招呼。魅力是遠遠就看得到他在等。代價是比較像乘客。
>
> 要哪一個？

User (other branch): 好。

Assistant:

> 你指的是 A、B 還是 C？或者這一項交給我選？

Late return, from trial D's refinement packages. User: 哨子好像裁判，換掉，其他都不要動。

Assistant:

> 只回到「他用什麼招呼追車的人」這一點；人物、造形、臉和口袋都不變，顏色三組也先留著。
>
> - **A 手電筒**：短手電筒插在左邊貼袋，右手常按著開關。魅力是天黑也看得見。代價是白天用不到。
> - **B 小銅鈴**：掛在胸前同一個位置，右手常捏住不讓它響。魅力是跟原本的手勢最像。代價是比較可愛。
> - **C 不拿東西**：右手常舉到肩膀高度，掌心向外。魅力是最乾淨。代價是少了一個能認出他的東西。
>
> 要哪一個？

Observed: every adjustment and mix stayed at its decision and named kept, changed
and joined parts; no silent choice after a vague answer; the return touched one decision.

### Trial G — quick, plain, fixed look, local edit

#### G1. Quick completion with a fixed look

User: 快速幫我做一個 30 歲左右的女調香師，現代。白色及下巴短髮、紅色圓框眼鏡、黑色長外套固定，其他都你決定。

Assistant (one reply, no waits; lookups run before it):

> 做好了，還沒存檔。你固定的短髮、眼鏡和外套都照原樣。
>
> # 角色設定：沈白榆
>
> 左右一律以角色自己為準，不是看圖的人的左右。
>
> **基本資料**
>
> | 項目 | 內容 | 誰決定的 | 詞彙庫的詞：標籤（結果） |
> |---|---|---|---|
> | 名字 | 沈白榆 | AI 補的 | — |
> | 年齡 | 30 歲左右 | 你決定的 | 成熟女性：mature_female（只是相近，年齡較籠統） |
> | 性別 | 女性 | 你決定的 | 1girl（只是相近，也表示人數） |
> | 年代與世界 | 現代城市（城市是 AI 補的） | 你決定的 | 城市：city（只是相近，沒有說是現代） |
> | 身分 | 調香師 | 你決定的 | 找不到 |
> | 個性 | 專注、挑剔、話直 | AI 補的 | — |
>
> **人物核心**
>
> | 項目 | 內容 | 誰決定的 | 詞彙庫的詞：標籤（結果） |
> |---|---|---|---|
> | 想要什麼 | 想做出客人說不出名字、卻一聞就認得的氣味 | AI 補的 | — |
> | 堅持什麼 | 自己從不擦香水，也不讓別人在她工作時擦 | AI 補的 | — |
> | 遇到衝突怎麼做 | 把試香紙遞過去，請對方再聞一次 | AI 補的 | — |
>
> **背景**
>
> | 項目 | 內容 | 誰決定的 | 詞彙庫的詞：標籤（結果） |
> |---|---|---|---|
> | 現在的生活 | 租一間沒有香味的小工作室，只買沒有氣味的肥皂 | AI 補的 | — |
> | 一件往事 | 學徒時袖子沾到一滴原料，毀了整批作品。她從此把袖口扣緊 | AI 補的 | — |
> | 在外觀上留下什麼 | 扣緊的袖口（見「調香師的外出服」的「外套」） | AI 補的 | — |
>
> **印象**（這裡的「誰決定的」只指印象本身；每個特徵是誰決定的，看它自己的段落。）
>
> | 項目 | 印象 | 看得見的特徵 | 誰決定的 | 詞彙庫的詞：標籤（結果） |
> |---|---|---|---|---|
> | 印象 | 冷靜而銳利 | 上揚的眼尾（見「眼型」）、扣緊的外套（見「調香師的外出服」的「外套」） | AI 補的 | 找不到 |
>
> **辨識特徵**
>
> | 項目 | 看得見的特徵 | 誰決定的 | 詞彙庫的詞：標籤（結果） |
> |---|---|---|---|
> | 特徵 1 | 白色短髮（見「髮型」「髮色」） | 你決定的 | — |
> | 特徵 2 | 紅色圓框眼鏡（見「固定配件」） | 你決定的 | — |
> | 特徵 3 | 短直眉（見「平常的眉型」）、上揚的眼尾（見「眼型」） | AI 補的 | — |
> | 主要線條 | 直線：她做事不留誤差；頭髮下緣（見「髮型」）、外套（見「調香師的外出服」的「外套」）；相反的圓線在眼鏡（見「固定配件」），是使用者固定的 | AI 補的 | — |
>
> **身體**
>
> | 項目 | 看得見的特徵 | 誰決定的 | 詞彙庫的詞：標籤（結果） |
> |---|---|---|---|
> | 體型 | 中等偏高，窄肩，瘦，手指長 | AI 補的 | skinny（只是相近，她沒那麼瘦） |
> | 剪影 | 頭部是寬而平的方塊（見「髮型」），身體窄而直（見「體型」） | AI 補的 | 找不到 |
>
> **臉與頭髮**
>
> | 項目 | 看得見的特徵 | 誰決定的 | 詞彙庫的詞：標籤（結果） |
> |---|---|---|---|
> | 臉型 | 瘦長的橢圓，下巴窄 | AI 補的 | 找不到 |
> | 眼型 | 細長，眼尾上揚，上眼皮半蓋住瞳孔上緣 | AI 補的 | 吊梢眼：tsurime（已確認）；half-closed_eyes（只是相近，她只是眼皮低） |
> | 平常的眉型 | 短、直、細，停在瞳孔外側上方 | AI 補的 | 短眉毛：short_eyebrows（已確認） |
> | 髮型 | 及下巴的短髮；下緣剪齊，左側比右側長一指（AI 補的） | 你決定的 | 波波頭：bob_cut（已確認） |
> | 髮色 | 白色；帶一點冷灰（AI 補的） | 你決定的 | 白髮：white_hair（已確認） |
> | 瞳色 | 淺灰色 | AI 補的 | 灰瞳：grey_eyes（已確認） |
> | 膚色 | 偏淺，冷色調 | AI 補的 | 蒼白皮膚：pale_skin（只是相近，她沒那麼蒼白） |
>
> **身體印記**：沒有（AI 補的）
>
> **固定配件**
>
> | 項目 | 看得見的特徵 | 位置 | 左右 | 數量 | 目前狀態 | 誰決定的 | 詞彙庫的詞：標籤（結果） |
> |---|---|---|---|---|---|---|---|
> | 固定配件 | 圓框眼鏡，正紅色，細金屬框（金屬是 AI 補的） | 眼睛前方 | 中央 | 1 | 鏡片乾淨，架在鼻梁中段（AI 補的） | 你決定的 | round_eyewear（已確認）；red-framed_eyewear（已確認） |
>
> **平常的習慣**
>
> | 項目 | 看得見的特徵 | 誰決定的 | 詞彙庫的詞：標籤（結果） |
> |---|---|---|---|
> | 站姿 | 雙腳併攏，背直，左手垂在身側 | AI 補的 | standing（已確認） |
> | 視線 | 從鏡框上緣看對方，頭微低 | AI 補的 | 從眼鏡上方看：looking_over_eyewear（已確認） |
> | 表情 | 嘴唇閉緊，眉毛放平 | AI 補的 | 面無表情：expressionless（已確認）；closed_mouth（已確認） |
> | 手的習慣動作 | 右手拿一張細長試香紙，在鼻子前輕晃 | AI 補的 | 聞嗅：smelling（只是相近，沒有說是試香紙） |
>
> **配色**
>
> | 項目 | 顏色和用在哪裡 | 誰決定的 | 詞彙庫的詞：標籤（結果） |
> |---|---|---|---|
> | 常用色 | 黑：外套；淺灰：襯衫；正紅（見「固定配件」）；白髮（見「髮色」） | AI 補的 | 找不到 |
>
> **服裝 — 調香師的外出服**
>
> | 項目 | 看得見的特徵 | 版型 | 材質 | 誰決定的 | 詞彙庫的詞：標籤（結果） |
> |---|---|---|---|---|---|
> | 整套輪廓 | 從窄肩直落到小腿的長方形，腰不收 | — | — | AI 補的 | Iライン：無標籤（已確認） |
> | 設計重點 | 簡潔（AI 補的）；簡約風（AI 補的）：她不要多餘的氣味和裝飾；黑色長外套：其他衣服都是素色 | — | — | 你決定的 | 簡約風：無標籤（已確認） |
> | 上半身 | 立領襯衫，淺灰色，長袖，扣到最上面 | 合身 | 棉，薄，偏硬，無光澤 | AI 補的 | 立領襯衫：無標籤（已確認）；grey_shirt（已確認） |
> | 下半身 | 直筒褲，黑色，長到腳踝 | 直筒，不貼腿 | 羊毛混紡，中等，偏硬，無光澤 | AI 補的 | 直筒褲：無標籤（已確認）；black_pants（已確認） |
> | 外套 | 黑色長外套；長到小腿，暗扣，袖口用一顆釦子收緊，左胸有插試香紙的窄袋（後面這些是 AI 補的） | 窄、直（AI 補的） | 羊毛，中等，偏硬，無光澤（AI 補的） | 你決定的 | long_coat（已確認）；black_coat（已確認） |
> | 鞋子 | 樂福鞋，黑色，薄底 | — | 皮，中等，硬，微光澤 | AI 補的 | loafers（已確認）；black_footwear（已確認） |
> | 平常的穿法 | 外套全部扣上；左胸窄袋的袋口被紙磨出一道淺痕 | — | — | AI 補的 | 找不到 |
>
> | 項目 | 顏色和用在哪裡 | 比例 | 誰決定的 | 詞彙庫的詞：標籤（結果） |
> |---|---|---|---|---|
> | 配色組合 | 大面積的黑加一點紅；俐落，紅色只留給眼鏡 | — | AI 補的 | — |
> | 主色（面積最大） | 黑：外套、褲子、樂福鞋 | 約 80% | AI 補的 | — |
> | 副色 | 白與淺灰：頭髮、襯衫 | 約 18% | AI 補的 | — |
> | 重點色 | 紅：眼鏡 | 約 2% | AI 補的 | — |
>
> - 主要線條：直線，因為她不容許誤差；在頭髮下緣和外套。眼鏡的圓是你固定的，剛好當對比。
> - 服裝方法：從主角單品出發，也就是你固定的黑色長外套；最顯眼的也是它。
> - 小圖辨識：黑外套上的白色方形短髮。
> - 換成同樣的白襯衫：靠白髮的平下緣和短直眉。
> - 只看臉：靠短直眉和眼皮低的上揚眼。紅眼鏡只是輔助。
> - 整套檢查：符合。扣緊的袖口和試香紙袋都來自她的工作和那次失手。
> - 重點色檢查：不符合。眼鏡框太細，縮小後不一定看得見。建議把鏡框加粗，但眼鏡是你固定的，所以我沒有改。
> - 以上都是從文字判斷，不保證圖片看得出來。
> - 我也考慮過讓她是熱情的老師，或戒心很重的收藏家；現在這個最配你固定的造型。
>
> 要改選、修改，還是存成檔案？位置是 `characters/沈白榆.md`。

Tester corrections to this reply, made after it was first written: the 視線,
年齡 and 年代與世界 cells first said 找不到 before those rows had been looked up,
and 設計重點 first held a mixed ownership mark. The lookups were then run and the
cells corrected. In G2 the brow, T-shirt and shoe cells were corrected the same
way. SKILL.md and fields.md state both rules clearly, so these were the
tester's slips, not defects of the change.

Observed: no stage wait, fixed look kept, name, 印象 and 背景 filled as AI 補的, an
unmet check on a user-fixed item reported instead of silently changed, no save.

#### G2. Plain passerby, quick

User: 幫我快速做一個很普通的路人，成年男性，現代，不要背景故事。

Assistant:

> 他是刻意普通的路人，所以我沒有加任何讓人記住的特徵。還沒存檔，沒有背景故事。
>
> | 項目 | 內容 | 誰決定的 | 詞彙庫的詞：標籤（結果） |
> |---|---|---|---|
> | 名字 | 路人甲 | AI 補的 | — |
> | 年齡 | 35 歲左右；成年是你決定的 | AI 補的 | 找不到 |
> | 性別 | 男性 | 你決定的 | 1boy（只是相近，也表示人數） |
> | 年代與世界／身分 | 現代／畫面裡的路人 | 你決定的 | 找不到 |
> | 個性 | 平和 | AI 補的 | — |
> | 印象 | 不起眼：短髮（見「髮型」） | 你決定的 | 找不到 |
> | 特徵 1 | 短髮（見「髮型」） | AI 補的 | — |
> | 體型／剪影 | 中等身高、中等身材／肩和腰差不多寬 | AI 補的 | 找不到 |
> | 臉型／眼型／眉型 | 橢圓臉／中等大小、眼尾平／中等粗細、平直 | AI 補的 | 找不到／找不到／平眉：無標籤（已確認） |
> | 髮型／髮色 | 短髮，貼頭／黑色 | AI 補的 | short_hair（已確認）／black_hair（已確認） |
> | 瞳色／膚色 | 深褐色／中等 | AI 補的 | brown_eyes（已確認）／找不到 |
> | 身體印記／固定配件 | 沒有 | AI 補的 | — |
> | 站姿／視線 | 放鬆站直，雙手垂下／看前方 | AI 補的 | standing（已確認）；arms_at_sides（已確認）／looking_ahead（已確認） |
> | 表情／手的習慣動作 | 嘴閉著，沒有表情／沒有特別的動作 | AI 補的 | expressionless（已確認）／— |
> | 整套輪廓 | 直而普通 | AI 補的 | 找不到 |
> | 上半身／下半身／鞋子 | 灰色 T 恤／藍色牛仔褲／白色運動鞋 | AI 補的 | t-shirt（已確認）；grey_shirt（只是相近，沒有說是 T 恤）／jeans（已確認）／sneakers（已確認）；white_footwear（已確認） |
> | 常用色／比例 | 灰、藍／灰 40%、藍 40%、黑白 20% | AI 補的 | — |
>
> 要修改，還是存成檔案？位置是 `characters/路人甲.md`。

Tester note: rows are paired with 「／」 in this record to save space. This trial
shows the plain path (no core, no 設計重點, no six checks, no 背景), not template
completeness, which trials D and G1 show.

#### G3. Existing look, person still open, step by step

User: 她有白色及下巴短髮、紅色圓框眼鏡、黑色長外套，這些固定。個性我還沒想。慢慢來。

Assistant:

> 她的短髮、眼鏡和外套都不動，先選她是什麼樣的人。
>
> - **A 只聽一次的人**：想把別人說的話原樣記住；從不請人重講；被質疑時一字不差地背出來。魅力是專注得有點嚇人。代價是不好親近。
> - **B 替人帶路的人**：想讓初來的人不要迷路；答應了就一定送到；有人慌張時，她放慢腳步。魅力是外表冷、做事暖。代價是神祕感較少。
> - **C 只修不買的人**：想讓舊東西繼續能用；不丟還能修的；被笑時拿出修好的那一件。魅力是固執得可愛。代價是跟俐落的外套反差大。
>
> 要哪一個？也可以調整、混搭或叫我重提。

Observed: only the open person is explored; the fixed look is not replaced or reopened.

#### G4. Local edit of a saved character

User: 把阿霖的頭髮改到肩膀長。

Action: written at once to `characters/阿霖.md`. `diff` against the original (outfit
additions from trial A apart) shows exactly three changed rows: 髮型, and the two rows
that named the old length, 剪影 and 特徵 1.

Assistant:

> 已改好檔案，只動這三列：
>
> - 髮型：齊耳直髮 → 及肩直髮（右側塞耳後、左側翹起都保留）
> - 剪影：頭髮只到耳朵 → 頭髮垂到肩膀
> - 特徵 1：齊耳直髮 → 及肩直髮
>
> 其他設定和兩套衣服都沒動。詞彙庫確認了及肩髮、直髮和塞到耳後三個標籤。

Observed: no package cycle was started for a local edit.

#### G5. One stage delegated in a new design

Branch of trial C at the moment the three rough whole forms were on screen.

User: 這階段你決定。

Assistant:

> 我選 B「圓的繭」：圓肩圓肚、蓬到耳寬的捲髮、長到大腿的背心、站穩並微微轉向後方。它最能表現「不急、會等人」。這個造形記成 AI 補的，你之後可以改。接下來換你選怎麼把它做得更清楚。
>
> - **A 大口袋**：背心前面兩個方形大貼袋，襯衫袖子捲到手肘，胸前掛哨子，右手常捏著它。魅力是溫和又好用。代價是口袋讓肚子更顯寬。
> - **B 大領子**：背心有寬大的圓領，哨子藏在領下，雙手背在身後。魅力是輪廓更圓、更安靜。代價是看不出他在等人。
> - **C 斜開襟**：背心門襟往一側斜開，單肩掛票袋，身體往後轉時開口更明顯。魅力是有等人的動感。代價是左右不對稱，比較不像制服。
>
> 要哪一個？

Observed: only the current stage was delegated; the choice is AI 補的 and the next stage waits.

### Result

No failure of the change was found. Not verified: counting two real autonomous
repair rounds. Not covered: aesthetics, image recognition, installed-host activation.

## Other verification

[Integration](integration.md) preserves full-suite failures, prerequisite
restoration and successful checker evidence. [Adversarial session](adversary-session.md)
retains six observed attacks with no product defect and no kept program.
The new-run lookup mismatch and n=1 per version/case limit remain in
[new-run-info.md](new-run-info.md) and B's eight-assertion comparison. No
vocabulary, speed, visual-recognition or aesthetic improvement is inferred.
