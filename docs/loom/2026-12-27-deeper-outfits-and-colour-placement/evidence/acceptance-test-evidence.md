# Deeper outfits and colour placement — acceptance test evidence

Tried on 2026-12-28, in a clean copy of the project at 607e857.

Commits tried: testers A to E at ab355d6; F to I at efb60ff; J at f4cecef and, for the last three changed sentences, at a6c7dbd; K at 607e857, after the closing review.
First run: 13 rows `works`, rows 9 and 15 `partly`; fixed in efb60ff. Row 15 was `partly` again at f4cecef (one rule without a mark); fixed in a6c7dbd.
No picture was made. Every tester played both the user and the AI and judged the result from text.
Paths under `/private/tmp/` in the reports below point to temporary files that are not kept.

## 1. 使用者沒有指定服裝要多簡單或多繁複時，非路人角色的服裝至少有一個明確的設計重點，並有層次或剪裁上的變化。
- Evidence: the row's entry in the reports below, tester A, B; again F.

## 2. 使用者指定簡潔或繁複時，服裝照使用者的意思。
- Evidence: the row's entry in the reports below, tester C; again H, K (simple only).

## 3. 每套新做的服裝都寫出疏密和最突出的部位，而且最突出的部位以外有較簡單的地方；路人角色除外。
- Evidence: the row's entry in the reports below, tester A, B, C, D; again F.

## 4. 服裝的特殊剪裁和細節能對應到角色設定裡的工作、習慣、個性或主題。
- Evidence: the row's entry in the reports below, tester A, B; again F.

## 5. 發展後的服裝仍符合已經決定的大形狀。
- Evidence: the row's entry in the reports below, tester A, B, D; again F, H.

## 6. 有具體理由的特別顏色會寫出由來；沒有理由時不會出現編造的喜好。
- Evidence: the row's entry in the reports below, tester A, B; again F, G, J, K.

## 7. 角色想讓人看見的顏色放在醒目的位置，並成為重點色。
- Evidence: the row's entry in the reports below, tester A; again F, J, K.

## 8. 角色想藏起來的顏色放在不顯眼的位置，而且不當成重點色。
- Evidence: the row's entry in the reports below, tester B; again G, J.

## 9. 有重點色時，角色設定寫出的位置在縮小的正面全身圖裡看得到，也不會比臉更搶眼。
- Evidence: the row's entry in the reports below, tester A, B (partly); again F, G, J, K.

## 10. 使用者已經決定的服裝和顏色位置不會因檢查而改變；有問題時，會說明並提出建議。
- Evidence: the row's entry in the reports below, tester C; again H, K.

## 11. 使用者要的是路人或刻意樸素的角色時，服裝維持簡單，不加設計重點。
- Evidence: the row's entry in the reports below, tester B; again G, J.

## 12. 快速做法不增加提問；詳細做法會問服裝的疏密和有沒有特別的顏色，並接受「你決定」。
- Evidence: the row's entry in the reports below, tester A, C; again F (quick only).

## 13. 改選另一個方向時，特別的顏色和由來會保留，位置會依新的服裝重新決定。
- Evidence: the row's entry in the reports below, tester D; again H, J.

## 14. 沒有新欄位的舊角色設定檔仍可讀取和修改，沒有要求的部分不變。
- Evidence: the row's entry in the reports below, tester D; again H, J.

## 15. 新增的做法都附有書名和頁碼或網址；沒有來源的標明是自訂的建議。
- Evidence: the row's entry in the reports below, tester E (partly); again I, J (partly at f4cecef, works at a6c7dbd), K.

## Report of tester A

### Tester A evidence

Tried on ab355d6, own clone at `/private/tmp/claude-501/s/516558173366/scratchpad/acc11/A/copy`.
Setup: `claude plugin validate plugin` passed with warnings; the bundled `ekotoba` command ran without install steps; `tests/test_character_design.py` 29 passed (field structure and sources only; it covers none of the behaviour rows). The full suite was not run.

Method: messages fixed first (`messages.md`), skill and named files read, lookups run with `find`, `show`, `check`, both conversations saved, only then intent and spec read. One tester played the AI and judged it, so this is not an independent judgement of the design quality. No picture tool: all visual judgements are from text.

Files: `characters/洪佩瑄.md` (A1, saved), `A1-conversation.md` (with the front full-body description), `A2-conversation.md` (A2, complete, not saved because the user did not ask), `find-a1-1.txt`, `find-a1-2.txt`, `find-a2-1.txt`, `find-2.txt`.

#### Row 1 - works
Tried: A1, A2, no density given. Seen: both 適中. A1: trousers with two unbuckling ring straps on the left side, uneven sleeves. A2: jumpsuit with a detachable 3 x 4 pocketed canvas panel. Both would be noticed beside a plain apron or an ordinary coverall.

#### Row 3 - works
Seen: 設計重點 is 「適中；左褲側的掛圈帶」 and 「適中；胸前的零件布」. A1 top and shoes, A2 collarless coverall and boots are plainer.

#### Row 4 - works
A1: straps and rings from the rule that customers may measure a ring; short right sleeve from the throwing arm; collar from the windy pitch. A2: panel from laying parts out in order; open neck from pride in the hair.
Weak point: the A2 grid of 4 rows of 3 also stands under 背景, and the player had pictured the panel before writing that fact. costume.md:19 forbids adding a fact to excuse a detail, but nothing in the output lets a reader see it.

#### Row 5 - works
A1 shape is narrow at the top, widest at the calf, closed at the ankle; high-waisted ballooning trousers and fitted top keep it, and the rings are named in 整套輪廓. A2 is a straight column below a wide fan of hair; the panel stays inside the column.

#### Row 6 - works
A1: orange, because every ring she remade for fairness is cut from orange gas hose. A2: red, in the user's words, no added cause. No invented liking. Reservation: the A1 past event is AI-made and brings the colour with it (see defect 2).

#### Row 7 - works
A1: orange rings outside the left thigh, 重點色. A2: red hair fanned above and beside the head, 重點色. Spec case "Colour shown" reached.

#### Row 9 - partly
A1 meets it: rings on the outer thigh, about 5 %, far from the face, the left thumb hooks the front of the waistband and does not cover them.
A2 does not clearly meet it: saturated red hair, twice as wide as the head, about 15 %, directly around the face. It is visible when small, but probably draws the eye more than the face. The reply said it was unsure and suggested a smaller or darker fan. The player did not make the up to two revisions that SKILL.md step 10 asks for, although the size and shade were AI-made; that part is a slip of the player, not only of the rules.

#### Row 12 - works (quick way only)
A1 and A2: no question before the complete settings; only the invitation to change or save at the end. The detailed way belongs to tester C.

#### Spec UI flow cases reached
"Quick, nothing said about clothes": works. "Colour shown": works, with the row 9 reservation. No other case reached.

#### Defects and unclear places
1. important - `references/colour.md:65`, `:71`, `:77-79`. A shown special colour on hair has three rules that pull apart: 重點色 on a conspicuous part, "the role of its area" for hair, and an accent check that fails for nearness to the face, which hair always has. The text does not say whether large proud hair is 重點色 or 副色, nor how the check can be met. As 副色 it would escape the check. A2 landed here.
2. minor - `references/colour.md:14`. "Never make up an event to explain a colour" cannot be told apart from an event made for the core that happens to bring a colour, as in A1.
3. minor - `references/fields.md:205`. No clear role for a small quiet colour such as black boots. A2 lists 5 % black as a second 主色, which is wrong under 主色 "largest area"; the player guessed.
4. minor - `SKILL.md:196-198`. The outfit line reports only the reason for the standout part. Reasons for other special cuts, such as the uneven sleeves in A1, are not stated anywhere, so neither user nor later reader can check them.

#### Slips of the player, not of the skill
- A1: twelve rings are said to hang on the straps while one of them turns on the right finger. Step 10 should have caught it.
- A2: black boots as 主色; no revision after the doubtful accent check.

## Report of tester B

### Tester B evidence

Tested commit: ab355d605909df0facbc7c049f2b815b7ab2d7df (own clean clone, `git status` clean at the end).
Setup: the skill loads as plain files; the bundled `ekotoba` command ran in the clone without installation (Python only).

#### Method and limits
- User messages were written first (`00-user-messages.md`). Skill and method files read in the order SKILL.md names them; the tester played the AI.
- All four conversations were composed in full before the intent and spec were read. Saving them was refused by the shell guard (redirect to a variable path), and the spec was displayed in that same step. They were then written with the file tool from the composed text, with no intended design changes. So the saved time is later than the reading of the spec.
- The tester is both AI and judge. No picture tool exists: every visual verdict is a judgement of text.
- B3 needed one question (gender); the reply 「都可以，你決定」 was improvised by the tester. The same rule stands at c03e15b, so it is no added question.
- B4 covers only hair, clothes, colour and checks, as asked. No character was saved to a character file.
- Real lookups: `b1.find.txt`, `b2.find.txt`, `b3.find.txt`, `shows.txt`, `check.txt`. Tags used in the four files came back 確認 from `check`, there or in a second run (hand_in_pocket, exhausted and others).
- Colour shares: each of the four outfits totals 100 (computed).

#### Rows (own trials only)
| Row | Verdict | Tried and seen |
|---|---|---|
| 1 | works | B1, B2, B4 with no density given: all 適中. B1 long vest with a book-jacket flap; B2 quilted wrap on the right leg only; B4 apron folded at the chest like bouquet paper. Each has a changed cut and layering, and would be noticed beside an ordinary outfit of the job |
| 3 | works | 設計重點 present in B1, B2, B4 and names a real row; shirts, trousers and shoes are plain. Absent in B3, as intended |
| 4 | works | B1 flap: he wraps every lent book. B2 wrap: cold air from the front door on that leg; strip: walks round the bus in the dark; torch: past event. B4 folds and ribbon: wraps bouquets. Caveat, see defect 2 |
| 5 | works | Garment rows build the outline in 整套輪廓: B1 flat upright rectangle, B2 slanting slab on the right leg, B4 wide chest narrowing to the calf |
| 6 | works | B1 and B4: 顏色的由來 holds the user's own statement, no cause invented. B2 and B3: field absent, no liking anywhere |
| 8 | works | B1 pink only on the inside of the front panel, invisible while tied. B4 red hair fully under the scarf, and the scarf row says so. Neither has a share or stands as 重點色 |
| 9 | partly | B4 yellow waist ribbon: met. B1 tie bands: right place, but no size given, so visibility when small is not established. B2 fluorescent strip: visible, but the most vivid thing on the figure; "less eye-catching than the face" is doubtful although the check line in the conversation says it is met |
| 11 | works | B3: ordinary suit, shirt, briefcase. No core, 設計重點, 顏色的由來, 重點色 or check lines; one line says he was kept plain |

#### Spec UI flow cases reached
- Quick, nothing said about clothes: seen (B1, B2, B4), with one outfit line and one accent line.
- Colour hidden: seen (B1, B4). The pink is a whole lining, not the "small detail" of the spec's wording, but it is out of sight.
- No special colour: seen (B2). Plain character: seen (B3).
- Not reached: the others.

#### For the user (Traditional Chinese)
- 1：沒說服裝要多簡單時，三個角色都有一個看得出來的設計重點，也有特別的剪裁。
- 3：三套衣服都寫了疏密和最突出的部位，其他衣物都保持簡單；路人沒有這一欄。
- 4：特別的剪裁和細節都對得上角色的工作或習慣。
- 5：衣服都沒有離開先決定好的大形狀。
- 6：有理由的顏色照你說的寫下由來；公車司機和路人都沒有被編出喜歡的顏色。
- 8：亮粉紅色藏在背心內裡，紅髮完全包在頭巾裡，都沒有當成重點色。
- 9：花店店員的重點色沒問題；圖書館員的綁帶可能太小，司機的螢光邊可能比臉還搶眼。
- 11：等公車的上班族維持普通西裝，沒有加設計重點。

#### Defects and unclear places
Paths are under `plugin/skills/character-design/`.
1. important, `references/colour.md:78-79`: the accent check has no aid for judging "too small to show" or "more than the face". The AI passed its own small ties (B1) and fluorescent strip (B2). A fix: require the accent's size in its garment row, and a named reason why the face leads when the accent is the most vivid colour.
2. minor, `references/costume.md:19`: "do not add a fact to the settings to excuse it" cannot be seen in the result. 背景 is written before the clothes, and in B2 the tester already had the leg wrap in mind when writing that she sewed something against the wind.
3. minor, `references/colour.md:66`: for a hidden colour it does not say where the other accent may go. In B1 the ties sit on the very panel that hides the pink and lead the eye to the secret.
4. minor, `references/concept.md:108`: the white-shirt check asks for hair and face, but does not say what counts when a fixed scarf hides all hair (B4). The tester counted the scarf's shape.
5. minor, `SKILL.md:196-199`: no line tells the user where a hidden colour went; it stands only in a long garment row. The tester added such a sentence unasked.

Tester's own slips, not skill defects, left unrepaired:
- B2 marks 絎縫 已確認, but that entry is a picture medium, so 只是相近 was right.
- B4 calls the outline 「倒立的花束紙」, though wide top and narrow bottom is an upright bouquet.

## Report of tester C

### Tester C — evidence

Tried on: ab355d605909df0facbc7c049f2b815b7ab2d7df (clean clone, `copy/`).
Judged from text. No picture tool was used, so nothing here shows how a picture would look.

#### Method and its limits
- One agent wrote the user's messages, played the AI and judged the result. The verdicts are not blind.
- User messages were fixed in `messages.md` after SKILL.md and before the method files. C2's first character (a piano tuner) was replaced before any design, because costume.md:9 uses a piano tuner as its example.
- Save order: the first save of C1-C3 was blocked by the shell guard (redirect to a path held in a variable). C4 was saved. The next command in the same batch then opened the intent and spec. C1-C3 were saved after that, with the file tool. Their text was composed before the intent and spec were opened and was meant to be re-entered unchanged; it was not compared by machine with the blocked command. The packet's "save before reading the intent" was therefore not fully met for C1-C3. The guard blocked once.
- As the packet says, only clothes, colours and checks are complete; other sections are condensed. In C4 the final reply is condensed too.
- The related tests check fields, definitions and sources, not these rows, so all rows were tried by hand. No test was run.

#### Setup
`claude plugin marketplace add ./copy` and `claude plugin install ekotoba@ekotoba` succeeded with an isolated CLAUDE_CONFIG_DIR (`cfg/`). Both skills are present in the installed copy. The lookup command ran from the clone. The local-folder form of the README was used, not the GitHub form.

#### Lookups
`find` for about 110 ideas, a second `find` with other phrasings for most of those without a fit, `show` for 14 entries, `check` for about 100 tags. `orange_trim` and `quilted_clothes` were 找不到 and are not used. Some rows marked 找不到 (such as body build, hand habits and wear marks) had only one search or none, a slip of the player.

#### Row 2 — works
- C1 「衣服簡單一點」: 設計重點 「簡潔（密度是你決定的）；外套的斜長左前片」. T-shirt, trousers, jacket, shoes, bag; one standout cut; the rest plain.
- C2 「衣服華麗一點」: 設計重點 「繁複（密度是你決定的）；斜層布條長圍裙」. Rich parts: seven-layer strip apron, slanted collar point, slanted stitched cuffs, belt with whetstones. The apron leads, the slanted cut repeats, trousers, boots and bodice are quiet.
- Designer's view: both would be noticed beside an ordinary outfit of the same job. The two densities are clearly different.
- 給使用者：說「簡單一點」就只留一個重點，說「華麗一點」就有好幾處豐富的細節，兩套都照你的意思。

#### Row 10 — works
- C3: the thin red cord stays the only 重點色; the plain white round-neck T-shirt stays plain and visible under an open vest. The accent check is reported as not met, with the reason (too thin to see in a small full-body picture) and two suggestions (same red on the knee-panel seams, or a wider cord). Neither was applied.
- The plain T-shirt breaks no check, because the standout part is the trousers' double curved knee panel. The reply says it was left untouched.
- 給使用者：你決定的紅繩和素白上衣都沒有被改，AI 會說紅繩太細、遠看看不到，並建議怎麼補救。

#### Row 12 (shared) — works
- Quick, C1-C3: no question before the full settings; only the closing invitation and save question.
- Detailed, C4: special colour asked once, density asked once with all three choices explained, each in its own message. 「你決定」 gave orange with a reason from her work, and 適中, both marked AI 補的. 「不知道」 gave three different answers.
- 給使用者：快速做法沒有多問；慢慢討論時會各問一次特別的顏色和衣服疏密，兩題都可以回答「你決定」。

#### Row 3 (shared) — works
- C1 簡潔 / slanted front panel; C2 繁複 / strip apron; C3 適中 / knee panels; C4 適中 / slanted closing with ring collar. Each has a 設計重點 row and simpler parts named in the outfit check.
- C4 names two features of one jacket as the standout part; it is still one garment.
- 給使用者：四套衣服都寫了疏密和最突出的部位，其他地方也比較簡單。

#### Spec UI flow cases reached
- Density given (C1, C2): as described.
- Detailed (C4): as described.
- User's own place (C3): as described.
- No special colour (C1-C3): no 顏色的由來, no invented liking. C3's cord has a colour but no reason, so none was written.
- Colour shown (C4): reason written; orange is 重點色 on the diagonal front flap.

#### Defects and unclear places
No important defect found in this part.
1. minor — references/colour.md:14. It is unclear whether a functional work colour is a "concrete reason". Following the same sentence, C4's orange marker buoy became a special colour and C1's reflective yellow did not. Another run could decide the other way. Fix: say whether a colour that only comes with the job counts.
2. minor — SKILL.md:144 with fields.md:55. "Background (one field per question)" includes 在外觀上留下什麼, which holds pointers to features that do not exist yet at that point. C4 skipped the question and filled the row later. Fix: exempt that field.
3. minor — SKILL.md:51. The scope of 「其他你決定」 inside an answer about one part is not stated. C4 read it as the rest of the garments only, not all remaining parts.
4. minor — fields.md:122. For a thing the user puts on the body without saying when it is worn, it is unclear whether it is 固定配件 or 配件. C3 chose 固定配件, which makes the cord bind every later outfit.

#### Slips of the player, not of the skill
- C1: the left collar tip one finger higher has no reason in the settings, which costume.md:19 forbids. This bears on row 4, which is not in this part.
- C2: a stray phrase 「不對稱袖子不適用」 in a lookup cell.
- C4: the small check rests on hair ends at the nape, which the reply itself calls weaker from the front.

#### Files
`messages.md`, `C1.md`, `C2.md`, `C3.md`, `C4.md` in this folder.

## Report of tester D

### Tester D evidence, commit ab355d6

Folder: /private/tmp/claude-501/s/516558173366/scratchpad/acc11/D

Setup: `git clone` of the work tree, checked out at ab355d6; `copy/` stayed clean. The lookup command ran from the copy without installation. The plugin was not installed through `claude plugin install`.
Method: user messages were fixed in `messages.md` before play; SKILL.md and the files it names were read; one agent played the AI and judged the result. Intent and spec were read after all conversations were written. Judged from text only; no picture was made. Every tag used in new or changed rows was run through `check` and is in the dataset.
Tests: none run. The complete suite was left to the orchestrator.

#### Row 13: works
- Tried (D1): a clock repairer who insists on the mustard yellow of his late wife's leftover yarn; first direction chosen by the AI, then 「換成第二個」, then 「好，存吧」.
- Seen: 顏色的由來, the colour row of 常用色, 堅持什麼, name, past event, face crease and fixed accessory are identical in `d1_dir1.md` and `characters/康樹聲.md` (compared by row).
- Place: first direction, two knitted cuffs on the forearms (9%); second direction, a 12 cm knitted band around the lower edge of the short jacket (10%). 重點色 in both.
- User: 改選第二個方向後，芥末黃和它的理由都留著，位置從袖口改到外套下緣。

#### Row 14: works
- D2a 「把她的頭髮改短」 (`d2a.diff`): changed rows are 髮型, 剪影 (the neck now shows), 配色組合 and three shares of the outfit. The user's triangular outline stays. No new field.
- D2b 「她這套衣服太單調，改得有設計感一點」 (`d2b.diff`): changed rows are 連身, 圍裙, 配色組合, three shares; 平常的穿法 was added. 整套輪廓, which the user decided, is unchanged. No 設計重點 or 顏色的由來 was added; density and standout part stand only in the reply, as the text says.
- D2c 「幫她加一套冬天的衣服」 (`d2c.diff`): 0 lines removed or changed; one outfit added at the end, with 整套輪廓 and 設計重點. 擺攤 is word for word the same.
- D3 detective without 人物核心, from the template at 5ef0a74 (`d3_original.md`, `d3/蔣聞達.md`, `d3.diff`): 0 lines removed or changed. 身分, 個性, 背景 and 辨識特徵 show a full character, so he was not treated as plain and no question was asked; the winter outfit has 設計重點. No 人物核心 or 顏色的由來 was added.
- Limit: the D3 file was made by the tester, not saved by a real earlier session. The original 簡禾.md was only read.
- User: 舊的角色檔都能讀取和修改，沒有要求改的地方一字不動，也沒有被加上新欄位。

#### Row 5 (own trials only): works
- D1: the bell shape and the box-over-thin-legs shape both hold after the standout part, cuffs or band were added.
- D2b: the user's narrow straight outline to the ankle holds; the new apron is narrower than the dress and hangs straight.
- D2c and D3: each new outfit follows its own 整套輪廓; the hair of 簡禾 is still the widest part.
- User: 加上設計之後，每套衣服仍然維持原本決定的大形狀。

#### Row 3 (own trials only): works
- 設計重點 in four new outfits: 「適中；接螺絲的反摺下襬」, 「適中；像鐘殼門的前片」, 「適中；右手的可拆布袖」, 「適中；蓋住筆記本的斜前片」. Trousers and shoes are plain in all four.
- The redesign D2b names both only in the reply, because the earlier file lacks the field.
- As a designer: beside an ordinary outfit of the same job, the hung sign apron, the unequal sleeves and the slanted front would be noticed at full-body size. The clock-case front is the weakest: at small size the box shape and the yellow band are seen before the panel.
- Reasons: loose screws and the work at the bench (D1); her wish for a stall with her own sign and the right arm that pushes the plane (D2b); sugar dealt with on the spot (D2c); the rain that ruined his ledger (D3).
- User: 每套新衣服都寫了裝飾程度和最突出的部位，其他部分也比較簡單。

#### UI flow cases reached
- Another direction: as specified. Another outfit: as specified (shown first, written after agreement). Earlier file: as specified. Colour shown: as specified in D1.
- Quick way, nothing said about clothes: no question asked in D1.

#### Defects and unclear places
SKILL.md = plugin/skills/character-design/SKILL.md. No important defect found.
1. minor, SKILL.md:234 and 263: a redesign of a whole outfit is written to the file at once, while another outfit or direction is shown first. The user's earlier outfit is replaced before they see the new one. Fix: show a redesign first, or say on purpose that it is written at once.
2. minor, SKILL.md:201: the two other directions are listed without numbers, so 「換成第二個」 can mean direction two or the second one listed. The player had to number them. Fix: tell the AI to number the directions.
3. minor, SKILL.md:239: it is not clear whether a small change of hair length "directly contradicts" the shares of an outfit. The player recalculated three shares; another reader might leave them.

Tester's own slips, not defects of the skill: in D1 the hair and outline rows of the chosen direction were first marked AI 補的 and corrected before judging; the fixed D3 message says 「她」 for a man.

## Report of tester E

### Tester E: row 15 and cold read, commit ab355d6

Clean copy: /private/tmp/claude-501/s/516558173366/scratchpad/acc11/E/copy (git clone, HEAD ab355d6). Loaded and read there.

#### Row 15: partly

For the user: 新增的做法幾乎都有頁碼或標明是自訂建議，實際翻開書頁核對也相符；但「另一套服裝的配色可以和其他套不同」被算在書上的做法裡，而那一頁說的其實相反，另有幾句沒有標明來源。

Tried:
- Read `git diff c03e15b ab355d6 -- plugin/skills/character-design` in full. concept.md is unchanged.
- Opened the page image of every page cited by a new or changed sentence. Contact sheets g1.png to g6.png; the pages below marked * were opened at full size. Printed page numbers match the offsets in the packet.
- Compared the four new ISBNs with the OCR text of the imprint pages: all match (the imprint images were not opened).
- Ran only `pytest tests/test_character_design.py`: 29 passed. Its source check asks for one source per `##` section, so it cannot find a single unsourced sentence.

| Cited | Sentence in the skill | Page says it |
|---|---|---|
| めめんち 27* | repeated or aligned holds together, many kinds without order messy; simple parts make complex ones stand out | yes |
| めめんち 31 | much blank space refined, can look lacking | yes |
| めめんち 32 | density noted before designing | yes |
| めめんち 33* | standout part; something above the chest because of busts; large garment before inner | yes; the last only as the order of one worked example |
| めめんち 34 | details while watching blank space; plain shoes out of balance | yes |
| めめんち 47* | accent in one place leaves other areas empty; spread without much more area | yes |
| 松岡 52* | small area on hat, shoes, bag, accessory, weapon; scattered unfocused; grouping works | yes; the grouping caption is under the accent heading |
| 配色アイデア帳 57* | ribbons small but noticeable | yes |
| 鷹氏シミ 26*, 27 | neat, careless, over the shoulders; accessories reflect role, personality, hobbies; match or contrast | yes |
| 双木樹 52, 54, 55, 56 | base first, modern base can be enough; large items; easy to read but common; sleeve and hem from motif without breaking the outline | yes |
| 双木樹 36-39, 48, 58, 86 | accent spread in drawings; leading colour; simplify a competing accessory; contrast where the eye should go | yes |
| 双木樹 138, 140-141, 145, 149, 158-159 | collars; places; changed details; footwear | yes |
| 双木樹 137* | order of work for another outfit | order yes; colour NO, see defect 1 |

The research note docs/loom/research/2026-12-27-outfit-and-colour-sources.md agrees with the pages opened. Its two くるみつ points are not used in the skill and were not checked.

#### Defects

1. important, references/costume.md:63 and :70. Step 6 says that the outfit gets its own pattern and shares, which "may differ from the other outfits". At c03e15b step 6 ended with `[own suggestion]`. Now line 63 marks only "the stages in 5 and the colour place in 6", so this sentence is credited to 双木樹 p.137. That page says to adjust the colour balance so that it does not move far from the original outfit. Fix: mark all of step 6, and say that p.137 advises staying close.
2. minor, costume.md:33. "Decide what is closed, open or rolled up, and what is new, faded, patched or worn down": was under an own-suggestion mark, now has none. 鷹氏シミ p.26 does not speak of wear.
3. minor, costume.md:17 (what the user decided stays; stay inside the large shape), :30 ("add only those that fit the decided shape"), :31 (first sentence), colour.md:61 (first two sentences): no source or mark of their own; the nearby mark names something else.

#### Cold read: contradictions and unclear places

4. minor, SKILL.md:263-268 against costume.md:13 and SKILL.md:68. "A redesign" has no exception for a plain character: it says take 適中, make the outfit and accent checks, and name density and standout part in the reply. The other two places say that a plain character has none of these.
5. minor, costume.md:13. "unless the user asks for richer clothes" opens the staged section for a plain character, but SKILL.md:68 and fields.md:184 still forbid 設計重點 and the checks. Unclear which holds.
6. minor, SKILL.md:81 against colour.md:17. Step 3 is not skipped for a plain character and accepts any concrete reason; colour.md wants colour and reason from the user. Only the reference to that section resolves it.
7. minor, SKILL.md:81. "once 背景 is settled", but no step of the list settles 背景, impressions or the leading colour. Only the table in "Methods" shows where they belong.
8. minor, costume.md:30. Base garment first, then a layer, yet "the large garment before the inner one"; "It" in the next sentence is unclear.
9. minor, colour.md:71. A shown special colour on hair takes the role of its area, so it may never be 重點色. Acceptance 7 and REQ-7 say that it becomes 重點色. Sensible for a full head of hair, but it departs from the wording. Not tried by me; tester A2 has the case.
10. minor, SKILL.md:266. "more ornate" is a trigger, then "If the user names no density, keep the one in 設計重點". Whether 「改得有設計感一點」 or a relative wish names a density is not said; a 簡潔 outfit called too plain could stay 簡潔.
11. minor, colour.md:7 and fields.md:165. It is not said whether a hidden special colour is listed under 常用色.

#### Obligations lost since c03e15b

- The own-suggestion marks of defects 1 and 2.
- The question for the user no longer lets them put the first look on anything but the face (colour.md:102); follows from the new accent check.
- "Places to check" keeps its places except the full-body garment. Step numbers and section names that other files refer to are all updated.

UI flow cases: none reached, no character was made.

## Report of tester F

### Tester F evidence

Tried on commit efb60ff (efb60ff0ce2e1c6b4d13d89f4ca9db3296f0c46f), own clean clone at `/private/tmp/claude-501/s/516558173366/scratchpad/acc11/F/copy`, clean at the end.
Setup: `claude plugin validate plugin` passed with warnings; the bundled `ekotoba` command ran without installation. No test was run: the full suite is not this tester's, and no behaviour row was checked against the test file.

#### Method and limits
- Messages fixed first (`messages.md`), then the skill and its method files read, lookups run (`find`, `check`, `show`), both conversations saved, only then intent, spec, fix diff and the evidence of A and B read. The conversations were not edited afterwards.
- `retest.md` and `packet.md` were read before the trials. `packet.md` tells testers what to watch for ("judge whether any colour liking is invented", "special colour on hair, shown"), so the trials were not blind to those points.
- One tester played the AI and judged it. No picture tool: every visual verdict is a judgement of text.
- Neither character was saved to a character file: the fixed messages hold no yes.

#### Rows (own trials F1, F2 only)
| Row | Verdict | Tried and seen |
|---|---|---|
| 1 | works | No density given; both 適中. F1: jacket whose opening runs from left collarbone to right hip, over a shirt. F2: wide trousers with a slung canvas panel between the legs, and a top that closes on the shoulder. Both differ clearly from an ordinary uniform jacket or coverall |
| 3 | works | 設計重點 is 「適中；外套的磚紅色斜邊」 and 「適中；褲子兩腿之間的帆布兜」, each found in a garment row. F1 shirt, trousers and shoes are plain; F2 top front and boots are plain |
| 4 | works | F1 edge and hidden snaps: seat belt and self-mending; torch sleeve: past event and the rule to light people home. F2 panel: squats to work and shows owners the broken parts; shoulder buttons: leaning over the tank. Caveat: defect 1 |
| 5 | works | F1 broad square block over narrow legs: wide stiff jacket cut at the hip, tapered trousers. F2 narrow top, widest at the knee, closed at the ankle: fitted top, wide gathered trousers, panel closes the gap between the legs |
| 6 | works | F1: no 顏色的由來 and no liking stated. F2: the user's pride in the red hair, no cause invented; the reply says so |
| 7 | works | F2: red hair, a fan one and a half heads wide and one head high on top of the head, listed as 重點色 |
| 9 | works | F1: brick-red edge four fingers wide across the whole front, not covered by the hanging arms or by the right hand at the torch; dark hair against the pale collar is named as what keeps the face leading. F2: size stands in 髮型, nothing covers it, it does not cover the face, the garment beside it is pale grey. Caveat: defect 2 |
| 12 | works (quick way only) | No question before the complete settings in either trial; at the end only the invitation to choose, change or save |

Colour shares recomputed: F1 60+35+5, F2 52+30+18, both 100, and the parts add up to each role.

#### Compared with the earlier evidence at ab355d6
- A2 (same message as F2): the clash of rules for proud hair is gone. The text now settles that the hair is 重點色 and when it passes the accent check.
- B2 (same message as F1): the bright strip that might beat the face passed without a reason. Now the check asked for a size in the garment row and a named reason, and both were written.

#### Spec UI flow cases reached
"Quick, nothing said about clothes": seen, with one outfit line and one accent line. "Colour shown": seen in F2. "No special colour": seen in F1. No other case reached.

#### For the user (Traditional Chinese)
- 1：沒說服裝要多簡單時，司機和機車師傅都有一個明顯的設計重點，也有特別的剪裁。
- 3：兩套衣服都寫了疏密和最突出的部位，其他衣物保持簡單。
- 4：特別的剪裁和細節都對得上她們的工作、習慣或堅持。
- 5：衣服都符合先決定好的大形狀。
- 6：紅髮的由來照你說的寫，沒有多編原因；公車司機沒有被編出喜歡的顏色。
- 7：師傅的紅髮在頭頂散成一把扇形，並當成重點色。
- 9：兩個重點色都寫了大小，正面看得到，也寫了臉為什麼仍然先被看到；這是從文字判斷，還沒有圖片可以確認。
- 12：快速做法沒有多問任何問題。

#### Defects and unclear places
Paths are under `plugin/skills/character-design/`.
1. minor, `references/costume.md:19`: "do not add a fact to the settings to excuse it" still cannot be seen in the result. In both trials the tester already had the standout part in mind when writing 背景 (F1 mends worn cloth herself; F2 has no workbench and keeps old canvas). Same as A defect 2 and 4 and B defect 2.
2. minor, `references/colour.md:79`: accent-coloured hair passes whatever its size, unless it covers the face or an equally vivid garment is beside it. F2 has 18 % vivid red next to the face and passes by rule; whether the face really leads was not shown, and the reply cannot raise the doubt because the rule already settles it.

#### Slips of the tester as AI, left unrepaired
- `SKILL.md:96` asks for a second search for every 找不到. Several had only one or none, such as the toes turned out and the flattened back of the head in F1 and the rising brows in F2.
- `:|` and `harem_pants` were written as 已確認 or 只是相近 before `check` was run on them; the later run gave 確認 for both.
- F2 剪影 repeats the size of the hair instead of pointing to 髮型.
- Taste risk: the F2 panel hangs between the legs. It is noticeable and has a reason, but a designer may find the place awkward.

## Report of tester G

### Tester G evidence

Tested commit: efb60ff0ce2e1c6b4d13d89f4ca9db3296f0c46f (own clean clone in `copy/`, `git status` clean at the end).
Setup: the skill loads as plain files; the bundled `ekotoba` command ran in the clone without installation.

#### Method and limits
- User messages were written first (`user-messages.md`). Skill and method files were read, then all three conversations were composed and saved before the intent, the spec, the diff and `../B/evidence.md` were opened.
- The tester is both AI and judge. No picture tool was used: every visual verdict is a judgement of text.
- G3 is brief outside clothes, colours and checks, as the trial asks.
- Real lookups with `find`, twice for details without a word. All 60 distinct tags used in the conversations came back 確認 from `check`. `town` and `shopping` were checked only after the conversations were saved.
- Colour shares: G1 70+30, G2 50+40+10 (both versions), G3 68+26+1+5; each totals 100.
- No character was saved to a character file; no trial asked for it.

#### Rows (own trials only)
| Row | Verdict | Tried and seen |
|---|---|---|
| 6 | works | G1: 顏色的由來 holds the user's statement and that he hides it; no cause was added. G2: field absent. G3: field absent; the bright orange of the radio pocket is only an accent of the outfit, not called special, no liking stated |
| 8 | works | G1: bright pink is a 5 cm facing on the inside of the front panel, fully covered while buttoned, and he always wears it buttoned. No share, not 重點色 (absent), not under 常用色. One line tells the user where it is |
| 9 | works | G3, the only trial with 重點色: orange pocket on the left chest, about 10 x 13 cm, a quarter of the shoulder width and two thirds of the face length; arms hang at the sides, nothing covers it. The face leads by a named reason: light face between black hair and dark collar, pocket smaller than the face. Limit: the orange is the most vivid colour, so only a picture could settle it |
| 11 | works | G2, both messages: no core, 設計重點, 顏色的由來, 重點色 or check lines; one line says she was kept plain. After 「改得普通一點就好」 a floral shirt became a plain T-shirt and the bag a plain plastic bag; outline, trousers and sandals stayed; the whole outfit was shown and nothing was written |

#### Compared with the earlier evidence (`../B/evidence.md`)
- Row 9 was partly: accent size missing (B1) and a vivid strip passed without a reason (B2). The new accent check asked for both, and G3 states both. B1's librarian has no accent in this run, so the thin ties were not repeated.
- B's defect 5 (no line on where a hidden colour went) is closed: G1 has that line because SKILL.md now asks for it.

#### Spec UI flow cases reached
- Colour hidden (G1), no special colour (G3), plain character (G2): seen as described. Quick, nothing said about clothes (G1, G3): no question, 適中, one outfit line, and an accent line only where there is an accent.

#### For the user (Traditional Chinese)
- 6：圖書館員的亮粉紅色照你說的寫下由來；買菜的阿姨和吊車操作員都沒有被編出喜歡的顏色。
- 8：亮粉紅色藏在外套前襟內側，扣好就看不到，也沒有當成重點色。
- 9：吊車操作員胸前的亮橘色口袋寫了大小和位置，縮小後應該看得到，也說明了為什麼臉仍然比較顯眼；這是從文字判斷的。
- 11：買菜的阿姨一直維持普通；要求再普通一點後，衣服變得更簡單，也沒有加設計重點。

#### Defects and unclear places
Paths are under `plugin/skills/character-design/`. None is important.
1. minor, `SKILL.md:70`: "If 「普通」 describes the person's life, role or clothes ... the character is not plain." Read literally, 「她這套衣服改得普通一點就好」 about a passer-by would turn her into a character that is not plain. I kept her plain because 「路人」 had settled it. A short "unless already plain" would close it.
2. minor, `SKILL.md:267-272` with `references/costume.md:13`: a redesign of a plain outfit is sent to step 5, but costume.md says to skip that section, so nothing says how to make a plain outfit plainer. I guessed: remove pattern, keep outline.
3. minor, `SKILL.md:272-279`: "ask whether to write it to the file" does not fit a character that is not saved yet. I asked whether to save the whole character.
4. minor, `references/colour.md:66`: still does not say that another accent should stay away from the place that hides the colour (B's defect 3). I used no accent.
5. observation: G1's front panel folded like a book jacket is almost the idea of B1, reached without reading B1. The method gives reasoned but similar ideas for the same sentence.

## Report of tester H

### Tester H evidence, commit efb60ff

Tried on: efb60ff0ce2e1c6b4d13d89f4ca9db3296f0c46f (clean clone, `copy/`, still clean at the end).
Judged from text only; no picture was made.

#### Method and limits
- One agent wrote the user's messages, played the AI and judged the result. The verdicts are not blind.
- User messages were fixed in `user-messages.md` after SKILL.md, before the costume, colour and field files were read.
- The conversations were composed and saved before the intent was opened. The intent was opened by a separate call in the same batch as the last two saves, after them; the retest note asked for a later step. Spec, fix diff and earlier evidence were opened after that.
- The second H2 reply names the unchanged sections instead of repeating them. H3 is brief outside clothes, colours and checks, as the retest note allows. H3 leaves out the two other directions.
- No test was run. The related tests check fields, definitions and sources, not this behaviour. The complete suite was left to the orchestrator.

#### Setup
`claude plugin marketplace add ./copy` and `claude plugin install ekotoba@ekotoba` succeeded with an isolated CLAUDE_CONFIG_DIR (`cfg/`); both skills are in the installed copy. This is the local-folder form of the README, not the GitHub form. Lookups ran from the clone.

#### Lookups
`find` on about 90 ideas, a second `find` for many of those without a fit, `show` on 5 entries, `check` on all tags used in new or changed rows. Tags not confirmed (`a-line`, `scalloped`, `orange_coat`, `paint_on_clothes`) are not used as tags.

#### H1: redesign of an earlier file
- Input: 「她這套衣服太單調，改得有設計感一點」, then 「好，就這樣」.
- Before the yes: the outfit was shown whole with both check lines and a question whether to write it. `cmp` with the original: identical (same SHA-256, e9b8fc6d...).
- After the yes (`h1.diff`): changed rows are 連身, 配件（圍裙）, 配色組合 and three shares; added rows are 配件（布招） and 平常的穿法. Everything before the outfit heading is identical by machine comparison. 整套輪廓, decided by the user, is identical. No 設計重點 or 顏色的由來 was added; density and standout part stand only in the reply.
- Design: a dark vermilion cloth sign with 「禾」 on a plain long apron; the right sleeve is split to the shoulder. Reasons in the file: she wants a stall with her own sign, changes place every week, and pushes the plane with the right arm.
- The red moved from a wrist cord (2%) to the sign (9%); the cord itself stays.

#### H2: switch, then a simple rain outfit
- Input: a painter of cinema billboards who once followed her grandmother's orange umbrella home; 「換成第二個」; 「幫她加一套下雨天的衣服，簡單一點」.
- The two other directions were numbered 2 and 3 and the shown one 1, so 「換成第二個」 had one meaning.
- After the switch, name, core, 背景, face, 常用色 and 顏色的由來 stay. Place of orange: shoulder caps, then one long front panel of the smock, then (rain outfit) the boots. 重點色 in all three.
- Rain outfit: 設計重點 「簡潔（你決定的）；傘緣翻口的雨靴」. Plain coat without pattern, one standout part, no hood so that the pointed bun stays visible. Shown first with both tables and check lines; the first outfit is unchanged.
- The character was never saved, so no file was written.

#### H3: accent fixed on a thin ring
- Input: the accent must be the very thin emerald ring on the right little finger, no green elsewhere.
- The ring stays the only 重點色 and the only green. The AI changed only its own part, the resting place of the right hand, and the ring was still too small. The accent check is reported as not met, with the reason and two suggestions (wider ring, or a green cord for the loupe, which needs the user's consent). Neither was applied.
- The new wording of the check (width against a part of the body; in doubt, not met) gave a clear answer here.
- No 顏色的由來, since the user gave no reason.

#### Rows
| Row | Verdict | Why |
|---|---|---|
| 2 | works (簡潔 only; 繁複 was not tried here) | H2 rain outfit follows 「簡單一點」 and says so in 設計重點 |
| 5 (own trials) | works | H1 keeps the user's narrow straight line; H2 keeps the half-closed umbrella shape; the rain outfit follows its own 整套輪廓 and keeps the bun |
| 10 | works | H3 ring unchanged, remark and suggestions given; H1 outline decided by the user unchanged |
| 13 | works | H2 reason kept word for word, place decided anew |
| 14 | works | H1 nothing written before the yes; afterwards only the outfit's rows changed, no new field |

Plain sentences for the user:
- 2：你說雨天那套要簡單一點，它就只有靴子一個重點，其他都是素面；這次沒有試「華麗一點」。
- 5：加上設計之後，每套衣服都還是原本決定的大形狀。
- 10：你指定的細戒指沒有被改，AI 會說它太細、遠看看不到，並建議怎麼調整。
- 13：換成第二個方向後，橘色和它的理由都留著，位置從肩膀換到罩衫的前片。
- 14：舊檔案在你說「好」之前完全沒動，之後也只改了那套衣服，沒有多出新欄位。

#### Spec UI flow cases reached
Density given (simple), colour shown, no special colour (H3), user's own place, another direction, another outfit, earlier file: all as described. Another outfit was shown, not written, because the character was unsaved.

#### Defects and unclear places
No fatal or important defect found.
1. minor, SKILL.md:205 with 229: "Number them 2 and 3; the shown one is 1" is written for the first showing. After 「換成第二個」 it is unclear whether numbers stay (1 and 3 are left) or start again. The player kept them; another run could renumber, and a second 「換成第三個」 would then mean something else. Fix: say that each direction keeps its number.
2. minor, SKILL.md:279-280: "Write it only after the user agrees, or at once if they already asked to add a new one." A request such as 「幫她加一套」 is itself such a request, so read literally every new outfit is written at once and the first half never applies. It had no effect here (H2 was unsaved). Fix: name the wording that counts, such as 「直接加進檔案」.
3. minor, SKILL.md:278-280 with 233: for another outfit of a character that is not saved yet, "ask whether to write it to the file" has no file to refer to. The player asked to save the whole character. Fix: say so.

#### Slips of the player, not of the skill
- 「26 歲」 and 「翠綠色」 are marked 找不到 after one search only.
- H2's first version has no fixed accessory, mole or scar; this is allowed but plain.

#### Files
`user-messages.md`, `h1-conversation.md`, `h1-new-outfit.md`, `h1.diff`, `characters/簡禾.md`, `簡禾.orig.md`, `h2-conversation.md`, `h3-conversation.md` in this folder.

## Report of tester I

### Tester I: row 15 and cold read, commit efb60ff

Clean copy: /private/tmp/claude-501/s/516558173366/scratchpad/acc11/I/copy (git clone, HEAD efb60ff). Some files were read from the work tree `outfits`, also at efb60ff with a clean status.
Setup check: `uv run pytest -q tests/test_character_design.py` in the copy: 29 passed. The complete suite was not run.
Order note: the skill was read before the intent and spec. The packet, tester E's evidence and the diff were read before or beside the skill. No conversation was played, so nothing could be biased by that except the cold read, which is not fully blind.

#### Row 15: works

For the user: 新增的做法都附了書名頁碼或網址，沒有來源的也標明是自訂建議；我逐頁翻看引用的書頁，內容都相符。

Tried: read the diff c03e15b..efb60ff of the skill; opened the image of every page cited by a new or changed sentence. p.137, p.33 and 松岡 p.52 at full size, the rest three or four to a sheet (s1.png to s9.png) together with their OCR text.

| Cited | Sentence in the skill | Page says it |
|---|---|---|
| 双木樹 137 | order for another outfit; colour balance close to the original | yes. The page asks to keep the balance from moving far from the original. The skill now says so and marks its own departure `[own suggestion]` (costume.md:63, 70) |
| めめんち 33 | choose the standout part; something characteristic above the chest because of busts; large garment, then inner one | yes. The last is the order of one worked example (jacket sleeves, then inner dress), not a stated rule |
| めめんち 27, 31, 32, 34 | order and repetition, simple beside complex; blank space; density noted first; details, plain shoes | yes |
| めめんち 47 | accent in one place leaves other areas empty; spread without much more area | yes |
| 松岡 52 | small area on hat, shoes, bag, accessory, weapon; scattered is unfocused; grouping works | yes; the grouping caption stands under the heading on accent position |
| 配色アイデア帳 57 | ribbons small but noticeable | yes |
| 鷹氏シミ 26, 27 | neat, careless, over the shoulders; accessories; match or contrast | yes |
| 双木樹 52, 54, 55, 56 | base first; large items; easy to read but common; sleeve and hem, outline kept | yes |
| 双木樹 36-39, 48, 58, 86 | accent spread (in the drawings); leading colour; simplify a competing item; contrast | yes |
| 双木樹 138, 140-141, 145, 149, 158-159 | collars; places, unneeded ones removed; changed details; footwear | yes |

The ISBNs of the four new books match the OCR text of their imprint pages; those images were not opened.
Earlier defects of tester E: 1 fixed; 2 fixed (costume.md:33); 3 fixed (costume.md:17, 30, 31; colour.md:61).

#### Cold read, the three points asked for

- Accent check against the table of places: no contradiction. Both want a conspicuous place, and a hidden colour is outside the check. The check can be decided from the rows.
- 重點色 on hair against the shares: colour.md:71 and fields.md:206 agree. One gap, defect 2.
- Redesign against changing a saved file: agree on showing first, on 整套輪廓, on 設計重點 and on plain characters. Gaps: defects 1 and 3.

#### Defects and unclear places

1. important, SKILL.md:278-280. "Write it only after the user agrees, or at once if they already asked to add a new one." 「幫她加一套冬天的衣服」 is itself a request to add a new one, so the literal reading writes the file before the user agrees. The spec case "Another outfit" says: shown first, written after they agree. The fix changed "already asked for that" to these words; the older words were loose too. Not tried by me; tester H2 reaches it. Fix: "or at once if they already asked to write it to the file".
2. minor, colour.md:71 and fields.md:204, 206. Shown special hair is 重點色 "whatever its area", but 主色 is "the colour with the largest area", and near colours share one row and one role (colour.md:55). Not settled: hair that covers the largest area, or a large garment in the hair colour.
3. minor, SKILL.md:269-270. If a user finds an outfit too ornate without naming a density, "keep that of 設計重點" keeps 繁複, and a file without the field gets "at least 適中". Only "too plain" has a rule.
4. minor, SKILL.md:268-270. The large shape is kept, yet 整套輪廓 is to be updated. Probably only its wording; not said.
5. minor, SKILL.md:83. "once 背景 is settled", but no step settles it; only the table in "Methods" shows where. Same as E 7.
6. minor, SKILL.md:83 against colour.md:17. SKILL.md asks a plain character only for a concrete reason; colour.md wants colour and reason from the user. Same as E 6.
7. minor, fields.md:165. 常用色 does not name the exception for a hidden special colour, which stands only in colour.md:7.
8. minor, colour.md:78. For an accent in a few places it is not said whether each place, or only one, must be seen.
9. minor, colour.md:71. A shown special colour of the eyes has no role, and whether the clothes may then have another accent is not said. Acceptance 7 says that a shown colour becomes 重點色; small eyes cannot meet that, so the exception is sensible.
10. nit, costume.md:30. "A rough design takes the large garment first" states めめんち's worked example as a rule. "In めめんち's example" would be exact.

E 4, 5, 8, 9, 11 are fixed (11 except defect 7 above); E 10 is fixed for "too plain" only.
No old step number or removed section name is left in the other reference files or templates.
UI flow cases: none reached, no character was made.

## Report of tester J

### Tester J evidence, commit f4cecef (fix range efb60ff..f4cecef)

Clean clone at `copy/`; skill files load and the lookup commands run there. No full suite was run. The skill was read first, all conversations were saved, then the diff, intent, spec and earlier evidence were read. No picture tool: judged from text. Player and judge are the same agent; replies are brief outside the named parts. The second replies of J2 and J3 and the tables of J1 were written by following the text once, not re-sampled.

Files: `J1-conversation.md`, `J2-conversation.md`, `J3-J4-conversations.md`, `簡禾-1.md`, `簡禾-2.md`.

#### Tried and seen

- J1a 「幫她加一套冬天的衣服」: whole outfit shown with two tables and both check lines, then the question whether to write. `cmp` of 簡禾-1.md with the original: identical.
- J1b 「…直接加進檔案」: written at once. `diff` with the original: only lines 108-124 added (a blank line and the outfit 運動); nothing removed or changed; no 顏色的由來 added; 設計重點 only in the new outfit.
- J2: pride written as the user said, no cause invented. Orange hair is 重點色 (about 28 %). The check line names what keeps the face leading (dark brows and eyes on light skin), as the new sentence asks. After 「換成第三個」: name, core, event, face, hair colour and reason stay; clothes, hair outline and shares are new; directions not used are listed as 1 and 2.
- J3: no 設計重點, no accent, no checks. 「衣服再普通一點」 kept him plain; stripes, fading and backpack removed.
- J4: mint green only in the lining of the right trouser pocket, no share, not 重點色. Accent: brick-red file bundle at the left waist, a forearm wide. Different side, different object: away from the hiding place.
- All tags used were confirmed by `check`.

#### Flaws of the played answers (not of the text)

- J2, first version: the bag strap runs from the left shoulder, yet the dent it rubs into the hair is above the right ear. Carried into the second version. Step 10 asks for this to be caught; I missed it.
- J3: the backpack left, and with it the bump at the back in 整套輪廓, although the outline should be kept. My reply says 「輪廓不變」, which is not exact. See defect 3.
- J3, first version: the colour shares were corrected inside the reply; the correction is visible in the file.
- J1b: the red shoes were chosen to pass the accent check, not from a fact in the settings.

#### Verdicts

6 works; 7 works; 8 works; 9 works (text only); 11 works; 13 works; 14 works; 15 partly (defect 1; diff range only, page images not looked at again).

#### Defects (all minor), under plugin/skills/character-design/

1. SKILL.md:270-271. The new method rule "one step up if too plain, one down if too ornate; without 設計重點, judge it from the garments" has no source and no `[own suggestion]`. costume.md:21 points to it, but its mark covers only "the three densities and the default".
2. SKILL.md:270-271. No end of the scale: an outfit already 繁複 and called too plain, or already 簡潔 and called too ornate.
3. costume.md:13. "takes away pattern or items and keeps the outline": taking away an item such as a backpack changes the outline. Which wins is not said.
4. colour.md:78. "The row of what carries it gives its width and length": for an older file whose accent is a 固定配件 (the wrist cord of 簡禾) that row may not be edited, so the check cannot be met by it. In both outfits I had to add a larger red item. It is not said that this is meant.

No contradiction found between the changed sentences. Closed from the earlier list: writing before the yes, numbering after a switch, unsaved character, plain redesign, accent near the hiding place, hidden colour under 常用色, plain character's special colour, too ornate.

#### Confirmation at a6c7dbd (range f4cecef..a6c7dbd)

Fresh clone at `copy2/`; skill files read and the lookup commands ran there. Diff: three sentences (SKILL.md, colour.md, costume.md).

- J5 (`J5-conversation.md`), 簡禾's file, 「幫她加一套下雨天的衣服」: shown whole, question asked, nothing written (`cmp` of 簡禾-3.md with the original: identical). Only the wrist cord is red; no other red item was added. The reply remarks that the row gives no total width. The player knew what was expected, so this shows that the rule can be followed, not that every run will.
- Row 15 works for this range: all three sentences carry `[own suggestion]`; the density rule of defect 1 is now covered by the mark after it.
- Row 9 works, text only. For an earlier file's small cord, visibility when small stays uncertain and is told to the user.
- Row 14 works.
- Row 11: the diff touches it (plain redesign) and keeps the verdict; J3 with the backpack removed now fits the rule, except that the reply should say that 整套輪廓 changed. Not replayed.
- Rows 6, 7, 8, 13: the diff cannot change them.
- Contradictions: none. One unclear place, minor, colour.md:76 and 78: "if you are in doubt, it is not met, so revise" stands beside "judge by what its row says"; whether a doubtful cord counts as met or as told-not-met is not said. Defects 1 to 4 are closed.

## Report of tester K

### Tester K evidence, commit 607e857 (fix range 4f417bd..607e857)

Clean clone at K/copy, detached at 607e857. The skill was read from that copy, and lookups ran with its own `ekotoba` (find, check).
The full suite was not run (the orchestrator runs it). No picture tool: every visibility judgement is from text.
Conversations were saved before the intent, spec, diff and earlier evidence were read: conversation-K1.md to conversation-K4.md. User messages: messages.md.

#### Tried and seen
- K1: gold eyes stay under 瞳色. The colour is repeated as 重點色 on a waistcoat panel, one palm wide and one forearm long. Then "衣服改得簡單一點": 適中 to 簡潔, outline kept, gold moved to a palm-high apron waistband, no change to face, hair, eyes, skin or reason.
- K2: blue skin is itself 重點色 (about 18%), no second place on clothes. The sleeveless coat leaves both arms bare. White brows and orange eyes are named as what makes the face lead.
- K3: no purple anywhere on the clothes, no 重點色, and a remark that the eye colour is lost in a small picture, with a suggestion of an item that is not clothing.
- K4: a made-up unsaved outfit marked 繁複 went one step, to 適中, not to 簡潔. Outline and leading part kept. Clothes, colours and checks played; person brief.
- Shares add up to 100 in every outfit played.
- 双木樹 p.137 (image p-139.jpg) opened: genre first, list the original's characteristic elements, base outline first, motifs worked in, colour balance near the original. The added line in the research note says the same.

#### Flaws of the played answers (not of the text)
- Parts allowed to be brief were not all looked up (marked so in the files). In K4 `harem_pants` was marked unchecked; checked later: confirmed.
- K4's remaining accent (four tassels, about 4%) is the weakest for visibility when small.

#### Verdicts
2 works; 6 works; 7 works; 9 works (text only); 10 works; 15 works (for this range).

Other rows, can the diff change the verdict?
- 1, 3, 4, 5: no. Default density, standout part, reasons and outline rules are only reordered or untouched; K1 to K3 agree.
- 8: hidden branch text unchanged; only "derive from 個性 and 背景 without a core" was added. No.
- 11: only an added sentence that a plain character's special hair, eye or skin colour stays in its row. It supports the row. No.
- 12: step 3 now names 背景 and impressions before the colour, as the Methods table already did. No added question. No.
- 13: places are still decided anew; an eye colour now also gets a new garment place. No; not replayed.
- 14: no new field, and redesign still updates 設計重點 only if it exists. No; not replayed.

#### Defects (all minor), under plugin/skills/character-design/
See the final message; same list.
1. references/colour.md:71 "if the user forbids that ... keep to theirs": does not say whether "no purple on the clothes" also forbids an item such as a bag, nor whether the outfit then has another 重點色 or none. colour.md:65 still says to choose a pattern that has 重點色.
2. templates/character-file.md and references/fields.md row name 主色（面積最大）: the definition now excepts a special colour, so with much bare blue skin the name is untrue.
3. references/colour.md:71 against :56 and the 重點色 row of fields.md: for a plain character with unusual skin, the colour "only stays in its row", yet unusual skin counts in the shares and the 重點色 row has no exception for plain characters. Its role is open.
