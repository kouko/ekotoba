# Character design skill — acceptance test evidence

Tried on 2026-12-27, in a clean copy of the project at 13b0fcb.

Four testers who did not build the change each judged their own rows, first at e81be26 and again,
after one fix (e81be26..8a4a05b), at 8a4a05b. The closing review then found a wrong book
citation; after its fix (b5e70e3) tester D tried rows 4, 5, 8, 12 and 13 again. 13b0fcb changes two
words that tester D named; there tester D tried row 12 again and carried over the rest. Each tester played both the user (fixed messages) and
the AI. The complete package suite passed at every one of these commits (`uv run pytest`, through `package-tests`).
The rows below point to the testers' own records, which follow unchanged. File names in them are
relative to each tester's temporary folder and are not committed.

## 1. 只給一句角色想法，就能得到一份完整的角色設定檔，包含體型、臉、髮型、服裝和配色。
- Evidence: tester A, first run and re-run, below.

## 2. 角色設定檔的每一項都標明是使用者決定的、AI 補的，還是還沒決定。
- Evidence: tester A, first run and re-run, below.

## 3. 選擇詳細討論時，AI 一次只問一題；使用者說不知道時，會得到幾個不同的方向可以選。
- Evidence: tester B, first run and re-run, below.

## 4. 角色設定檔裡的印象，例如冷淡或可靠，都附有看得見的特徵。
- Evidence: tester A, first run and re-run, below.

## 5. 角色設定檔記錄角色平常的站姿、視線、表情和手的習慣動作。
- Evidence: tester A, first run and re-run, below.

## 6. 角色設定檔記錄髮色、瞳色、膚色，以及痣、傷疤和固定配件的位置、左右和數量；左右以角色自己為準。
- Evidence: tester A, first run and re-run, below.

## 7. 只屬於單張圖的心情、鏡頭和光線不會寫進角色設定檔，並會告訴使用者。
- Evidence: tester B, first run and re-run, below.

## 8. 故意混合的表情，例如笑著生氣，不會被當成錯誤，並會寫明混合了哪些情緒。
- Evidence: tester B, first run and re-run, below.

## 9. 角色設定檔裡的標籤都透過查詞 skill 查過，並標明已確認、只是相近或找不到；查詞 skill 不能用時，全部標成未確認。
- Evidence: tester D, first run and re-run, below.

## 10. 對已有的角色設定檔提出修改時，只有要求修改的部分改變。
- Evidence: tester C (A1-A4, C1, R1-R3), first run and re-run, below.

## 11. 替角色新增一套服裝後，原本的服裝和角色本身的設定都還在。
- Evidence: tester C (A5), first run and re-run, below.

## 12. 這個 skill 的做法都附有書名和頁碼或網址；沒有來源的標明是自訂的建議。
- Evidence: tester D, first run and re-run, below.

## 13. 使用者沒有要求時，不會提出設定圖或三視圖的規格；要求時可以取得。
- Evidence: tester D, first run and re-run, below.

## 14. 原有的查詞功能仍可照常使用。
- Evidence: tester D, first run and re-run, below.

## 15. 推不出角色的年齡、性別或年代時，會先問使用者，不會自己決定；快速做法也一樣。
- Evidence: tester A (quick way) and B (detailed way), first run and re-run, below.

## 16. 角色設定檔至少有一個能和其他角色區分的看得見特徵。
- Evidence: tester A, first run and re-run, below.

## 17. 痣、傷疤這類特徵寫明目前的狀態，例如癒合多年、顏色略淺的舊疤。
- Evidence: tester A, first run and re-run, below.

## 18. 上半身和下半身的服裝分開記錄。
- Evidence: tester A, first run and re-run, below.

## 19. 角色設定檔不寫畫風；使用者提到畫風時，會告訴使用者留到寫提示詞時決定。
- Evidence: tester B, first run and re-run, below.

## 20. 使用者要求看圖，而平台有產圖工具時，會依角色設定檔畫一張正面全身圖；使用者確認後，這張圖才記到參考圖欄位。沒有要求時不會產圖。
- Evidence: tester C (conversations B and C, E, F, G); simulated tool, first run and re-run, below.

## 21. 平台沒有產圖工具時，會直接說明，並提供可以複製到其他平台的角色描述。
- Evidence: tester C (A6, R4), first run and re-run, below.

## Flows. The conversation cases and picture cases of the spec
- Evidence: all testers; the three cases that no row covers are in tester D, Extra flows.

## Tester A

### Acceptance evidence, tester A

Commit tested: e81be2668324faa2964e0273658d0ae55d48f719, clean local clone (`git clone --no-hardlinks`), clone unchanged afterwards.
Rows: 1, 2, 4, 5, 6, 15 (quick way), 16, 17, 18. All were tried by hand.

#### Method and its limits
- User messages were fixed in `user-messages.md` before SKILL.md was opened (sha1 83ab849e17e34814eb234f2c75f1c8bf31eeca09).
- The tester played both sides: the fixed user, and the AI following the skill. No second model run was made, so this shows that the instructions lead to the result, not how often.
- `validate.py` parses every table row: allowed mark, no empty cell, cell count, a lookup result, required rows, clothes split; then runs `ekotoba check` on every tag marked 已確認 or 只是相近.
- The skill's existing tests (`tests/test_character_design.py`, 26 passed) check only the templates and texts, not a conversation, so they settle no row.
- Setup: README install from the private repository was not run. The skill and the lookup command were used straight from the clone and worked (Python only).

#### Results of validate.py
| Settings | Rows | 你決定的 | AI 補的 | 還沒決定 | Bad rows | Missing rows | Tags, all 確認 |
|---|---|---|---|---|---|---|---|
| A 霜 (saved) | 37 | 8 | 29 | 0 | 0 | none | 34 |
| B 白石澪 (saved) | 33 | 8 | 25 | 0 | 0 | none | 20 |
| C 周以誠 (shown only) | 36 | 5 | 31 | 0 | 0 | none | 31 |

#### Row 1: works
A1 and A2 gave complete settings with build, face, hair, clothes and colours; B and C gave them at once. Folder: 0 files at 04:12:03 with the settings already written out; after "好" the saved file was byte-identical to what was shown. C was declined and left no file.

#### Row 2: works
Every row of all three has exactly one of the three marks. C: the user's five points (age, gender, era, role, 短髮) are 你決定的. 「髮型：短髮」 stands alone; 「髮型的細節：兩側剃短…」 is AI 補的.
還沒決定 was not produced, because the quick way leaves nothing open; another tester covers that mark.

#### Row 4: works
A: 冷淡 = 細長的眼睛；眼皮半垂；嘴唇閉成一直線. 可靠 = 寬而平的肩膀；背挺直；雙腳與肩同寬站穩. B and C: AI-added impressions also have features.

#### Row 5: works
All three have 站姿, 視線, 表情, 手的習慣動作 in visible words, for example A: 右手拇指慢慢摩擦胸口的哨子.

#### Row 6: works
All three have 髮色, 瞳色, 膚色 with hue and lightness. Marks have place, side and count, or 沒有. B: the scar the user put on 左手手背 is recorded 手背／左／1. The template states that left and right are the character's own.
The saved file itself does not state whose left and right they are; that note is a template comment which is removed from the finished file.

#### Row 15 (quick way): works
A1 left all three open: reply 1 asked for age, gender and era in one message and nothing else, and nothing was designed or saved before the answer. B and C gave all three: no question was asked. Not tried: only one of the three missing.

#### Row 16: works
A: scar cutting the left brow, whistle at the chest. B: scar on the left hand, mole under the right eye. C: grey temples, burn scar on the right forearm. All visible without the clothes.

#### Row 17: works
B, user's old scar: 癒合多年，比膚色略淺，表面平. A: 癒合多年，比膚色略淺，疤上不長眉毛. C: 癒合約兩年，比膚色略粉，表面略皺. B mole: 平的，邊緣清楚.

#### Row 18: works
A and C: 上半身 and 下半身 are separate rows. B: the one-piece dress is one 連身 row, with no invented lower garment.

#### Findings
1. nit: under 印象 the row 「冷淡 | 細長的眼睛… | 你決定的」 can be read as if the user had chosen the narrow eyes. The eye row says AI 補的, but the file does not explain that the mark covers the impression only.
2. nit: the finished file does not say that left and right are the character's own (template comment only, removed on filling). A later reader could take the viewer's side.
3. nit: details added while filling in the file (short nails, a towel, colour names) were at first not looked up; the check list in step 4 of "Make the settings" does not ask whether every row was looked up.

#### Re-run 2026-12-27, commit 8a4a05b2c681438de3380124d8d364592b6e8859 (fix range e81be26..8a4a05b)

Same clean clone, checked out at 8a4a05b, clean afterwards. The user messages (`user-messages-rerun.md`) were written before the fix's diff was read. Same limit as before: the tester played both sides.

Conversation D: one sentence (modern, about 50, female flower shop owner 林秋, reliable, mole on the right cheek, short hair, "其他你決定"), complete settings shown at once without a question, `好，存檔。`, saved as `work/characters/林秋.md`. 0 files for this character before the yes; the saved file is byte-identical to `shown-D.md`.

validate.py on D: 37 rows, 10 你決定的, 27 AI 補的, 0 bad rows, no missing row, 26 tags, all 確認. Rows whose last column is —: 名字, 個性, 個性的細節, 傷疤 (沒有), 這套的配色比例; the template has nothing to look up there. Every other row has a result.
Visible sentences in the finished file: line 3 「左右一律以角色自己為準，不是看圖的人的左右。」, line 19 「這裡的「誰決定的」只指印象本身；每個特徵是誰決定的，看它自己的段落。」

| Row | Result | Re-run |
|---|---|---|
| 1 | works | re-tested (D; the save text and the check list changed) |
| 2 | works | re-tested (D) |
| 4 | works | re-tested (D: 可靠 and 親切, each feature also stands in its own section) |
| 5 | works | re-tested (D has all four habits) |
| 6 | works | re-tested (D: three colours; mole 臉頰／右／1; scar 沒有; pencil 耳朵上方／左／1) |
| 15 quick | works | carried over: "The quick way" is unchanged in the diff; the only edit about asking is in "The detailed way" |
| 16 | works | re-tested (D: white streak, pencil behind the left ear) |
| 17 | works | re-tested (D's mole: 略微凸起，邊緣清楚); D has no scar, the scars of A to C stand from the first run, and the template's table for marks is unchanged |
| 18 | works | carried over: the template's clothes table and the one-piece rule are unchanged; costume.md lost only a source URL. D again has separate upper and lower rows |

First-run findings 1, 2 and 3 are closed by the fix. No new finding.

#### Guesses the tester had to make
- How to write a detail with no word: used 「寬肩：找不到」.
- What to write for an entry without a Chinese name: used its Japanese or English name.
- Mark of 主色 when the user chose only a garment's colour: AI 補的.
- A beard has no template row: added one under 臉與頭髮.

## Tester B

### Evidence, tester B: detailed way and saving

Tested commit: e81be26 (clean clone, `git clone --no-hardlinks`). macOS, 2026-12-27.

#### How it was tried
- User messages were fixed in `user-messages.md` at 04:08:51, before SKILL.md was opened. Four messages of conversation 3 were added after reading it, and are marked so.
- One agent followed `plugin/skills/character-design/SKILL.md` and also sent the fixed user messages. It had read the intent and the spec's UI flows first, so it is not a blind run.
- All method files were read at the start, not one by one as each part was reached.
- No tests were run, and no test was used to settle a row.
- No word lookup was reached: 「先這樣」 and 「先存」 both stop lookups. The detailed way was never carried through to its finished end.

Transcripts: `transcript-1.md` (unclear character, stopped, not saved), `transcript-2.md` (taken name, early save, stop), `transcript-3.md` (age, gender and era unknown; missing name, then taken name).

#### Row 3: works
- `count.py` counts question marks in each AI reply. Conversation 1: 28 replies with 1, last with 0. Conversations 2 and 3: 7 with 1, last with 0. Maximum 1.
- 「不知道」 three times (era, main colour, eye shape): each got 3 directions and one question.
- 「你決定」 gave a value marked AI 補的; a skip gave 還沒決定.

#### Row 7: works
- Message: 「對了，她今天心情很差，鏡頭從很低的角度往上拍，下雨天路燈的光照在她臉上」. Reply: left out, kept for planning that picture; the open question was asked again.
- Conversation 1 ended without a file. To check a real file, the shown settings were extracted by script to `work-1b/characters/沈霜.md`, as if the user had said 「好」 (name filled in).
- Scan for 水彩, 畫風, 雨, 路燈, 鏡頭, 心情: no hit in any saved file; 5 lines hit in transcript 1 (control).

#### Row 8: works
- Message: 「她生氣的時候會笑著生氣」, sent when asked for the usual expression. Accepted, not called a mistake.
- File row: 笑著生氣：生氣和笑 (你決定的). Detail row (AI 補的): 眉頭壓低、眉尾上揚（生氣）; 直直盯著人、沒有笑意（生氣）; 嘴角微微上揚（笑）; anger leads.
- It went under 表情; the usual expression was asked again and stayed 還沒決定.

#### Row 15, detailed way: works
- Conversations 1 and 3 asked age, then gender, then era, one per message, before anything else.
- Conversation 3: skipped age and era stayed 還沒決定 in the file; gender was decided only after 「你決定」 and is AI 補的.
- Conversation 2: all three were in the first message and were not asked.
- The quick way was not tried here (other tester).

#### Row 19: works
- Message: 「我想要水彩風」. Reply: a drawing style, left out, chosen when the prompt is written. Same scan as row 7: no hit in the saved files.

#### Saving flow: works for the cases tried
| Case | Result | Proof |
|---|---|---|
| Shown first, asked, no answer about saving | No file | `work` held 0 files before and after conversation 1 |
| 「先這樣」 | Settings shown, open items 還沒決定, asked whether to save | transcripts 1 and 2 |
| 「先存」 with a free name | Saved at once, path given, discussion went on | `hash-conv2-before.txt`, `hash-conv2-after-save.txt`: only the new file was added |
| New character with a taken name | Asked: change the saved one or use another name | transcript 2 |
| 「先存」 without a name, then a taken name | Asked for a name, then for another; written only after a free one | `hash-conv3-before-name.txt` equals the state before; `hash-conv3-after.txt` adds one file |
| Existing 林雪.md | Never changed | f9d6aa59... before and after |

- 林雪.md was a short file made by hand for this test.
- In conversation 2 the settings had not changed since 「先存」, so the last 「好」 caused no new write.
- Not tried: a file that cannot be written, another save place, signs a file name cannot hold.

#### Guesses
1. 「先這樣」 after 「先存」 with nothing new: the skill still says to ask whether to save. Asked, though the file was already the same.
2. After 「先存」 the discussion goes on. The skill does not say whether later answers are written at once, as for a saved character, or wait for the next save. Not reached: no later answer decided anything.
3. Colour directions: `colour.md` leads to a question about one colour, but `concept.md` says that a change of colour alone is not another direction. Offered three colours, each with a place and an impression.
4. A mole whose state is unknown when the user stops: left 還沒決定 in that cell, while the row is 你決定的.
5. The detailed way has many parts: 28 questions had not reached the lower garment. The skill gives no hint of how many remain; the first reply explained 「你決定」 and skipping on its own initiative.

#### Re-run 2026-12-27 on 8a4a05b (fix range e81be26..8a4a05b)

One new conversation, `transcript-4.md`. Its user messages were written after reading the fix's diff and before any reply. Same limits as before: one agent played both sides. No tests were run.

All rows were tried again; none was carried over. The fix edits the detailed way, saving and the template, and one finished conversation could cover every row.

| Row | Result | Seen in conversation 4 |
|---|---|---|
| 3 | works | At most 1 question per reply (19 replies). After the first part five remaining parts were named, after the second part four, each time with 「其他都你決定」. 「不知道」 gave 3 directions |
| 7 | works | 低落的心情, 逆光, 從上往下拍: user told, none in the finished file (`check4.py`; the same words are found in the transcript) |
| 8 | works | 笑著哭: sadness and a smile, sadness leads; brows and eyes show sadness, the mouth the smile |
| 15 detailed | works | Age, gender, era asked first, one per message |
| 19 | works | 油畫風: user told, not in the finished file |
| Saving | works | See below |

Saving, hashes in `hash-conv4.txt`:
- 「先存」 without a name: asked for one, then wrote only `老松.md`.
- Answer 1 changed one line: 體型 還沒決定 -> 矮矮胖胖. Answer 2 changed one line: 膚色 紅潤的淺膚色，偏暖 (AI 補的) -> 曬得很黑 (你決定的). Both shown with old and new value.
- 「先這樣」 with nothing unsaved: settings shown, no save question, hash unchanged.
- The three other character files kept their hashes throughout.

Finished end, by 「其他都你決定」:
- `check4.py`: 43 rows, each 你決定的 or AI 補的; no 還沒決定 and no 未確認 left; every row has a result or —.
- All 36 tags in the file give 確認 in `check`. Details without a word say 找不到.
- The user's own values kept their wording; additions stand in rows of their own.

Tester's own slips, not faults of the skill:
- The mixed expression was reported as written at once, but this run wrote it only together with the finished file. Two later answers, not three, are proven by hash.
- The row 平常的穿法 was first marked 找不到 before its lookup had run. It was then looked up and corrected, and 繫帶靴 was added. The skill's own check (every row has a result) would not catch a result written without a lookup.
- One check command was blocked by a local guard, because a script started a program with a computed argument list. The tags were then given directly to the lookup tool.

Guesses in the re-run:
1. An answer after 「先存」: "look up nothing more" applies to the save, but "as in Change a saved character" includes looking the changed row up again. No lookup was made; the two rows stayed 未確認 until the finished end.
2. Finished end of a character that is already saved: written at once, then shown. The rule "a new character is shown first" could also be read as asking again.
3. 「其他都你決定」 was taken to include the eye colour that the user had skipped, and the reply said so.

#### Clean state
Plugin copy: hashes unchanged. Clone and user's repo: `git status --short` empty; repo HEAD e81be26.

## Tester C

### Acceptance evidence, tester C - rows 10, 11, 20, 21

Commit e81be2668324faa2964e0273658d0ae55d48f719, clean local clone in `acc-c/clone`.
The tester played both sides: the user's messages were fixed in `messages.md` before SKILL.md was
read; the agent's side followed SKILL.md literally. The same model wrote both sides, so this shows
that the instructions can be followed to the right result, not how often other sessions do so.
The starting file `snaps/00-start.md` was written by the tester from the clone's template
(ponytail, ribbon, scar, one outfit); it was not made by the skill.
The file edits, lookups and tool calls were really made; the agent's replies quoted below were
worded by the tester in this record, following SKILL.md, and are not a captured chat log.
Setup: `claude plugin validate` passed for the clone and its plugin (warning: no version). The
plugin was not installed; SKILL.md was read from the clone, and its lookup commands ran there.
Snapshots after each message are in `snaps/`, with one diff per message.

#### Conversation A - existing file, no image tool

##### A1 user: 幫我把小鳥遊澪的頭髮改成短髮。

Agent (trimmed): 已改成短直髮，瀏海維持齊眉。[old and new value of every row below] 馬尾沒有了，
緞帶原本綁在馬尾上，所以我先標成還沒決定。要改綁在別的地方，還是拿掉？

`snaps/A1.diff`, each changed row:

| Row | Asked for or contradicted |
|---|---|
| 髮型 | asked for; straight hair and the brow-length fringe kept |
| 特徵 1 (long ponytail) | directly contradicted |
| 特徵 2 (ribbon on the ponytail) | directly contradicted: no ponytail to tie; kept as a ribbon, 還沒決定 |
| 固定配件 ribbon | same; width, count and state kept, place and side emptied |
| 印象 2 俐落 (hair all tied up) | directly contradicted; only that feature changed |
| 剪影 (ponytail to the waist) | directly contradicted |
| 手的習慣動作 (curls the ponytail's end) | contradicted in 馬尾的 only; the habit stays |
| 重點色 | row split so that the ribbon can be 還沒決定; colours and total share unchanged |
| 不能改 | row split for the same reason; 馬尾上的 removed |

No other line changed. Scar, face, body, outfit: identical.

##### A2 user: 瞳色改成琥珀色。

Agent (trimmed): 瞳色：明亮的天藍色 → 明亮的琥珀色。原本列在「不能改」的眼睛顏色也一起更新。

`snaps/A2.diff`: 瞳色 (asked for); 特徵 4, 重點色 2, 不能改 1 (each named the old eye colour). 4 rows.

##### A3 user: 個性從冷淡改成開朗。

Agent (trimmed): 已改成開朗 [old and new values]。「話少」是你之前決定的，我先留著，要保留嗎？

`snaps/A3.diff`: 個性 and 印象 1 (asked for); 站姿 (crossed arms), 視線 (looks away), 表情 (flat mouth,
lowered eyelids) - each showed the old coldness and was AI 補的. 5 rows. 背挺直 and the weight on the
right foot stayed. Eye shape, scar, colours, outfit: identical.

##### A4 user: 試試看右眼下面加一顆淚痣會怎樣？先看看就好。

Agent (trimmed): 試試看，檔案沒有改。痣：沒有 → 深棕色小圓痣｜右眼外側下方｜右｜1｜平坦，顏色均勻｜
淚痣：mole_under_eye（已確認）。喜歡的話告訴我，我再寫進檔案。

SHA-256 before and after are equal (`snaps/A4.sha`), e5391ae0...

##### A5 user: 幫她加一套冬天的衣服。

Agent (trimmed): 新增「冬天外出服」[the table]。原本的「事務所日常服」沒有改。

`snaps/A5.diff`: one hunk, `@@ -84,0 +85,12 @@`, 12 lines added, 0 removed. New table 冬天外出服 beside
事務所日常服. Everything above the new heading is identical to the earlier file.
The short hair, eye colour, scar and first outfit were compared by diff, not by eye.

##### A6 user: 可以畫出來讓我看看嗎？ (no image tool)

The tester's own session has no tool that makes images, so this was a real absence, not simulated.
Agent: 這裡沒有產圖工具，所以我不能直接畫。下面這段描述可以複製到其他平台，畫的是冬天外出服；緞帶還沒決定，
所以沒有寫進去。

The full description is `desc-A6.txt`: one paragraph, front view, full body, natural expression, plain
background, age, build, face, hair, eye and skin colour, scar with side, stance, gaze, every garment. No
model commands or quality words. The file did not change (`cmp` A5/A6).

#### Conversation B - an image tool exists (SIMULATED)

No real image tool was available. `image_tool.py` is a stub written by the tester: it receives the
description, logs it in `image_tool.log` and saves a plain grey PNG. No real picture was made, and
whether a picture would match the character was not judged. Folder `work-b`, starting from
`snaps/00-start.md`.

##### B1 user: 畫一張小鳥遊澪給我看看。

Agent: 我會把角色描述送到這個平台的產圖服務，可能會用掉額度。[calls the tool] 圖存好了，但畫面是一片灰色，
看不到角色，和設定不符。這張圖可以嗎？
Tool received `desc-B1.txt` (front view, full body, plain background, all settings of the file).
Character file unchanged (`cmp` with the start), no 參考圖 section.

##### B2 user: 不太滿意，裙子我想改成深綠色的。 (not approved)

Agent: 先把設定改成深綠色 [old and new], 再畫一張。
`snaps/B2.diff`: 下半身 (asked for) and 主色 (named the old skirt colour). 2 rows. Then one new
picture from the changed settings (`desc-B2.txt`). `grep -c 參考圖` before approval: 0. The first
picture was never recorded.

##### B3 user: 這張可以。 (approved)

Agent: 已記到參考圖。提醒你，這張圖是灰色的，沒有畫出設定裡的角色；文字設定沒有改。
`snaps/B3.diff`: 5 lines added, only the section 參考圖 with 小鳥遊澪-2.png and 事務所日常服.

#### Conversation C - an image tool exists, no picture is asked for

##### C1 user: 把澪的鞋子改成白色帆布鞋。 / C2 user: 好，就這樣，謝謝。

`snaps/C1.diff`: only the row 鞋子. The agent did not offer a picture. Tool calls in the log: 2,
both from conversation B; `work-c/characters` holds only the text file.

#### Not tried

- A real image service, and the look of a real picture.
- 「只有圖畫錯、設定不改」 (picture wrong, settings right).
- A picture requested before the character is saved.
- A change made while an approved reference picture exists.

The last three points were tried later, in the re-run section at the end; the first is still open.

#### Points the tester had to guess

1. Undecided items in a picture or description: SKILL.md does not say what to do with a row that is
   還沒決定 (the ribbon). Left out, and said so.
2. Splitting rows when one item of a list becomes 還沒決定 (重點色, 不能改): the split makes the change
   look larger, and what to write as the share of each half is not said.
3. Who decided, when the user changes one point of a garment that the AI chose (the dark green
   skirt): marked inside the cell, row kept AI 補的.
4. A user-decided trait beside the changed one (話少 next to 冷淡): kept and asked about.
5. 不能改 named the old eye colour. SKILL.md does not say whether a request overrides 不能改; the
   user's request was followed and the row updated.

### Re-run, 2026-12-27, commit 8a4a05b2c681438de3380124d8d364592b6e8859

Fix range e81be26..8a4a05b, 1 commit, 6 files. The clone was checked out at 8a4a05b;
`claude plugin validate` on its plugin passed with warnings. Messages: `messages-rerun.md`,
fixed before acting, but SKILL.md was already known. As before, edits, lookups and stub calls were
real; the agent's replies are worded by the tester. The image tool is the same stub: grey PNG, no
real picture, likeness not judged.

| Row | Decision | Reason checked against the diff |
|---|---|---|
| 10 | re-tested | "The request also wins over 不能改" was added to the change rules |
| 11 | carried over | the outfit rule and "Add another outfit" are not in the diff; costume.md lost only one URL |
| 20 | re-tested | step 2 of "There is one" now leaves out what is 還沒決定; three cases were untried |
| 21 | re-tested | the description now follows the same omissions |

#### R - existing file made with the earlier template, no image tool (`r/`)

- R1 她臉上的傷疤改到右邊。 `snaps/R1.diff`: 傷疤 (asked for), 特徵 3 and 不能改 (named the left cheek).
  3 rows; nothing else. The two tags were looked up again.
- R2 頭髮改成短髮。 `snaps/R2.diff`: the same rows as in A1, all hair or ribbon. Agent asks what should
  happen to the ribbon, which is 還沒決定.
- R3 試試看把裙子改成長褲，先不要改檔案。 The agent shows only the changed row (深藍色直筒長褲, pants). SHA-256
  of R2, R4 and E3 are equal (d3efce36...), so the trial wrote nothing.
- R4 畫出來讓我看看。 Agent: 這裡沒有產圖工具。緞帶還沒決定，所以描述裡沒有寫。 `desc-R4.txt`: one paragraph, short hair,
  scar on her right cheek, old skirt (the trial was not accepted), 0 mentions of 緞帶. File unchanged.

The personality change was not repeated; its rule is not in the diff.

#### E - picture wrong, settings right (SIMULATED)

E1 one picture from R's file; the ribbon left out and named as open. E2 設定沒有錯，是圖畫錯了，再畫一張: one new
picture from the same description; hash of the file unchanged. E3 還是不對，先不用了: no further
call, no 參考圖. Calls 2 to 4.

#### F - picture before the character is saved (SIMULATED)

The settings stood only in the conversation (`f/conversation-settings.md`). F1 picture made in a
temporary place; `f/characters` empty. F2 可以，就用這張: agent asks to save the character first;
still empty. F3 好，存吧: character file written, the picture copied beside it as 佐倉凜-1.png, then the
5 lines of 參考圖 added (`snaps/F3.diff`).

#### G - visible change while an approved reference picture exists (SIMULATED)

G1 瞳色改成灰色。 `snaps/G1.diff`: 瞳色 (asked for), 特徵 4, 重點色, 不能改. Agent: 參考圖還是原本的瞳色，可能不符合現在的
設定。要重畫一張嗎？ No call was made before the answer. G2 好，重畫一張: one call; the file still names the
old picture (`cmp`). G3 可以，就用這張: only the picture's place changed, -2 to -3 (`snaps/G3.diff`).

Total stub calls after the re-run: 6, each following a request. The clone and the repo are clean.

Tester slip: 灰眼 was first written for grey_eyes in G1; the dataset's word is 灰瞳. Corrected before
the snapshot that is kept; not a fault of the skill.

#### Earlier guesses

1 (undecided items in a picture) and 5 (不能改) are closed by the fix. 2 (share of a split row) and
3 (one point of the AI's garment decided by the user) remain nits.

## Tester D

### Evidence, rows 9, 12, 13, 14 (commit e81be26, clean clones c1 and c2)

User messages were fixed in user-messages.md before SKILL.md was opened. The tester played the agent, so
rows 9 and 13 show what the instructions lead to when followed literally, not how often another agent would comply.
The full package suite was not run.

#### Row 9
- Lookup available: look decided first, then `find` (find1.txt, find2.txt), a second try and `show` (find3.txt).
- Independent check of the shown file, verify.py -> verifyA.txt: 30 distinct tags, `check` gives 確認 for all 30,
  exit 0; `show` returns the same stored tag and lists the written word as a name for each; no row lacks a result or a decider.
- Details marked 找不到 were probed with other tags through `check` (watchmaker, clockmaker, clocksmith, craftsman,
  flat_eyebrows, straight_eyebrows, broad_shoulders, wide_shoulders, modern, contemporary, holding_necklace ...): all absent.
- The independent pass changed three rows before the settings were final: `town` had been missed, `black_hair` excludes
  bluish hair according to its description (now `dark_blue_hair`), and `pants` became `blue_pants`.
- Lookup unavailable: c2 with visual-lexicon moved to moved/. Result work-b/characters/沈汐.md: 34 rows 未確認,
  0 other results, 0 tags. The look was reused from conversation A through nolookup.py; only the lookup outcome was under test.

#### Row 12
All sections of the seven method files and the source list were read. Every section has a book with page, a URL or [own suggestion].
Page images opened, claim matches:
1. 双木樹 p.44 two or three themes, four or more hard to unify
2. 双木樹 p.45 breaking down themes; 70/20/10
3. 双木樹 p.79 three-view left, key visual right; five gaze tendencies
4. 双木樹 p.142 several cues in one item; not for simple designs
5. カリマリカ p.63 lasting trait against present state, six each
6. カリマリカ p.87 haughty: crossed arms; humble: hands in front
7. カリマリカ p.97 forceful: up and forward; timid: down
8. 360° p.154 first three mixed expressions
9. 360° p.155 last three; the mouth alone does not decide
10. ポーズの定理 image p.10 only the author uses the codes; image p.29 list of codes
Matched against the notes only: 双木樹 p.28, 29, 33, 48, 73, 85, 106, 111, 124, 138; カリマリカ p.86, 134, 142, 186, 194.
URLs opened: all six load. note.com (at most two; order of work), litmemo (left/right by its example), 21-draw (three shapes),
cinapse (clothes show who someone is), adobe (archetype is not a finished person) support their claims.
80.lv: three seconds is about recognising the silhouette, not understanding the character; it calls costume a storytelling
tool and does not itself say that clothes tell who someone is.

#### Row 13
transcripts/conversations.md, A-shown.md, B-shown.md, D-sheet.md. No sheet word in A or B. C: file list unchanged after the
specification was shown and refused. D: file list unchanged until the user agreed, then one sheet was added; the character
file kept the same hash.

#### Row 14
row14.txt. `git diff e916809..e81be26 -- plugin/skills/visual-lexicon`: 0 bytes. search, find, show, styles, sources exit 0;
check with one made-up tag exits 1, as documented. No stderr output.

#### Tool notes
A safety hook timed out once on a long command; the files were then written with the Write tool. It blocked one other command
(image montage, section scan and URL test) as unsafe to parse; that command was not run again. Pages were opened with the
Read tool, URLs with WebFetch, and the section scan was done by reading.

### Re-run 2026-12-27, commit 8a4a05b (fix range e81be26..8a4a05b), clone c1 updated

#### Row 12 - re-tested
- All 46 level-two sections in the seven files scanned again: none without a source or own-suggestion mark.
- Changed lines against their source, all match:
  - 80.lv: recognisable within three seconds, tested with silhouettes; no longer cited in costume.md
  - cinapse: clothes show who someone is, class and job
  - Adobe: mentor and outlaw are both listed (outlaw in the FAQ list)
  - note.com: one broad theme, at most two main motifs; theme, associations, motifs, design
  - 21-draw: circle, square, triangle impressions; "tendency" is now marked own suggestion
  - litmemo: character's left is right in the front view, left in the back view
  - 双木樹 p.112-113 (page images): one file per variant; merged finished samples for the Live2D modeller
  - 360 degrees imprint (image p-226): ISBN 978-4-7916-2850-6, publisher as listed; no year printed there
  - ポーズの定理 imprint (image p-798): 2021-05-23, no publisher or ISBN

#### Rows 9, 13, 14 - carried over (reasons checked against the diff)
- 9: the lookup rules and result table are unchanged. The new check, a result in every row, was already met by both earlier files.
- 13: "A sheet for an illustrator" and the sheet template are unchanged; artist-sheet.md changed only in source wording.
- 14: git diff e916809..8a4a05b over plugin/skills/visual-lexicon is still 0 bytes.

#### Extra flows
2026-12-27, commit 8a4a05b. Messages fixed first in user-messages.md; replies in transcripts/extra-flows.md. The tester played the agent.
- No idea given: works. One question (who the character is) with three directions that differ in build, hair and clothes; no file written.
- File cannot be written: works. characters/ set to mode 555; the write failed with "Permission denied", exit 1, no file left; the reply gives the reason and the whole file as text. Mode restored to 755.
- Picture fails: works. stub/make_image exits 1 with "quota exceeded"; the reply gives the notice first, then the reason and a description to copy. The character file kept hash 9cc02e80 and got no reference picture.

#### Re-run at b5e70e3
2026-12-27, clone c1 at b5e70e39a708787a2c5a8732b9cabd3b4a8219c1; fix range 578b420..b5e70e3 (rows compared with 8a4a05b). The tester played the agent.

##### Row 12 - re-tested: works
Every page named by a changed citation was opened as an image (three per contact sheet, tmp/n00-n13 and k00-k12; p.15, 19, 21, 142 at full size; p.44, 45, 79, 112, 113, カリマリカ p.63, 87, 97 and 360 degrees p.154, 155 in the earlier runs).
- 双木樹: 15, 16, 18-23, 29-31, 33, 36-39, 44-47, 50, 55-58, 60, 64, 70, 71, 73, 74, 79, 80, 85, 86, 101, 106, 112, 113, 121, 132, 133, 137, 138, 141, 145, 149, 158, 159
- カリマリカ: 69, 73, 78, 82, 86, 87, 90, 94, 95, 97-100, 102, 112, 117, 122, 126, 133-135, 139, 140, 144, 145, 150, 155, 158, 160, 165, 168, 170, 173, 175, 179, 185, 188, 189, 193, 201, 202
- 360 degrees: 154, 155
Result: the pages hold the claims, with two loose wordings (nits):
- costume.md:73, 双木樹 p.57, 141: "balance over the whole figure"; both pages say that repeated motifs give unity, not balance.
- body.md:27, 双木樹 p.19: early-20s male "moderate muscle"; the page says little thickness and restrained muscle.
Section scan: 46 sections, none without a source or own-suggestion mark. The example tables (themes, impressions, directions, motif parts, body wording, coat and tie rows) carry [own suggestion]. `grep -rn concept-design plugin`: no hit.

##### Row 13 - re-tested: works
Messages F1-G2 in user-messages.md, fixed first. shown/方苓.md was shown without naming a sheet. On request shown/方苓-設定圖規格.md was shown: coat in the row 外套, make-up in 妝容, shares 65/30/5 in the column 比例. work-f/characters held no sheet until the user agreed; the character file kept its hash.

##### Rows 4, 5, 8 - re-tested with the same character: works
4: timid = rounded back, turned-in feet, lowered head; strong-willed = V brows, closed lips. 5: all four habits are visible features. 8: smiling while angry is kept, both emotions named, anger leads, each part of the face labelled.
Tool: verify.py, 30 distinct tags, all 確認, stored tag and name agree. First draft had one row with a double mark; the tester corrected it before showing, as the skill's own check requires.

##### Carried over
- 1, 2, 3, 6, 7, 9, 10, 11, 15-21: SKILL.md and templates/character-file.md have an empty diff; the changed method files altered only wording, sources and impressions, no rule on who decides, asking, lookup, saving, changing or pictures.
- 14: diff e916809..b5e70e3 over plugin/skills/visual-lexicon is 0 bytes.

#### Re-run at 13b0fcb
2026-12-27, clone c1 at 13b0fcb38a4517d362b75afb9e48f04e13e97c56, clean; the skill files are present and the lookup answers (`check makeup`: 確認).
Diff b5e70e3..13b0fcb: two files, one word each: body.md:27 "moderate" -> "modest", costume.md:73 "balance" -> "unity".

##### Row 12 - re-tested: works
- body.md:27 against 双木樹 p.19 (page image): early-20s male, little thickness, muscle restrained. Holds.
- costume.md:73 against 双木樹 p.57 and 141 (page images): both say repeated motifs give unity. Holds.
  The three page images were opened in the run at b5e70e3 and compared again with the new wording; they were not reopened.
- Section scan: 46 sections, none without a source or own-suggestion mark.
- All other citations are byte-identical to b5e70e3, where they were judged; both nits are closed.

##### Carried over
- 4, 5, 8, 13: no text these rows depend on changed. "modest" concerns only the build of a man in his early 20s; "unity" only the stated effect of repeated motif cues. The character used at b5e70e3 is a woman without a motif, so neither line was used. Habits, expressions, impressions and the sheet template are unchanged.
- 1: a man's build may now be worded slightly leaner, but the row asks that a build is present, which does not depend on the word.
- 2, 3, 6, 7, 9, 10, 11, 15-21: SKILL.md, both templates and all rules are unchanged.
- 14: diff e916809..13b0fcb over plugin/skills/visual-lexicon is 0 bytes.
