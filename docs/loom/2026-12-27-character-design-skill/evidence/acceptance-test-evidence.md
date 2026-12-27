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

## 22. 角色設定檔可以有一段簡短的背景，寫現在的生活、一件往事和它們在外觀上留下什麼，每格一兩句；快速做法由 AI 補上並標明，使用者先說外觀時由外觀回推，使用者不要時可以整段留空；背景故事不會出現在給產圖用的描述裡。
- Evidence: testers A2, B2, C2 and F, in the re-run below.

## Re-run on 2026-12-27, first at 94e3fc2, then at 474b326

The change now gives a character a short background and no longer holds ready-made looks. Three new testers (A2, B2, C2)
tried all 22 rows and both flows at 94e3fc2. After the fix 474b326 two others (F, G) tried the affected rows again.
The complete package suite passed at both commits (`uv run pytest`, through `package-tests`).

- 1: tried at 94e3fc2, carried over — the fix 94e3fc2..474b326 does not change what this row tests
- 2: re-tested at 474b326 by tester F
- 3: tried at 94e3fc2, carried over — the fix 94e3fc2..474b326 does not change what this row tests
- 4: re-tested at 474b326 by tester F
- 5: tried at 94e3fc2, carried over — the fix 94e3fc2..474b326 does not change what this row tests
- 6: tried at 94e3fc2, carried over — the fix 94e3fc2..474b326 does not change what this row tests
- 7: tried at 94e3fc2, carried over — the fix 94e3fc2..474b326 does not change what this row tests
- 8: tried at 94e3fc2, carried over — the fix 94e3fc2..474b326 does not change what this row tests
- 9: tried at 94e3fc2, carried over — the fix 94e3fc2..474b326 does not change what this row tests
- 10: re-tested at 474b326 by tester F
- 11: re-tested at 474b326 by tester F
- 12: re-tested at 474b326 by tester G
- 13: tried at 94e3fc2, carried over — the fix 94e3fc2..474b326 does not change what this row tests
- 14: tried at 94e3fc2, carried over — the fix 94e3fc2..474b326 does not change what this row tests
- 15: tried at 94e3fc2, carried over — the fix 94e3fc2..474b326 does not change what this row tests
- 16: re-tested at 474b326 by tester F
- 17: re-tested at 474b326 by tester F
- 18: tried at 94e3fc2, carried over — the fix 94e3fc2..474b326 does not change what this row tests
- 19: tried at 94e3fc2, carried over — the fix 94e3fc2..474b326 does not change what this row tests
- 20: tried at 94e3fc2, carried over — the fix 94e3fc2..474b326 does not change what this row tests
- 21: re-tested at 474b326 by tester F
- 22: re-tested at 474b326 by tester F
- Flow A: tried at 94e3fc2; another outfit shown before it is written: re-tested at 474b326 by tester F
- Flow B: tried at 94e3fc2, carried over — the picture steps did not change

## Tester A2, at 94e3fc2

### Evidence, tester A: rows 1, 2, 4, 5, 6, 9, 15, 16, 17, 18 and part of 22

Tested commit: 94e3fc2f2495d9e029b3aada56c224bffb175d41, clean clone in `a/repo`. The README was not
followed for an install; the skill was read, and its lookup command ran, from the clone.

#### Method and limits

One tester played both the user and the AI, following SKILL.md, all method files except
`artist-sheet.md`, and the template. So this shows that a careful reader gets the result, not that
every AI will. All six characters were made in one context by a tester who had been told to look for
repeated wording; that weakens the evidence that separate sessions would not repeat themselves.
The settings are in `a/work/build.py`, which fills the skill's own template; output is in
`a/work/characters/`. The characters were not shown and approved by a real user.

`a/work/check.py` checks every row for a mark and a result, that features under 背景, 印象 and
辨識特徵 stand word for word in their own section, background length, left-over template text,
wording shared between characters, and all tags with `ekotoba check`. Output: `a/check-output.txt`.
`python3 -m pytest -q tests/test_character_design.py`: 27 passed. The complete suite was not run.

#### Conversations

| Character | User said | AI's next message |
|---|---|---|
| 許月枝 | 「幫我設計一個在夜市賣藥燉排骨的三十多歲老闆娘，看起來很可靠」 | no question: era inferred as present-day, marked AI 補的 |
| 蔡進海 | 「幫我設計一個四十歲的現代男漁夫，臉上有一道疤，很可靠」 | no question |
| 江以安 | 「幫我設計一個二十五歲的現代女拳擊手，身上有一道疤，很冷淡」 | no question |
| 水野汐 | 「我要一個現代的十六歲女生：白色短髮，左眼藍右眼褐，總是穿黃色雨靴」 | no question |
| 久我千代 | 「不要背景。幫我設計一個明治時代二十八歲的冷淡女偵探」 | no question |
| 羅秀錦 | 「幫我設計一個冷淡的鎖匠」 | 「他或她大約幾歲？性別是？生活在哪個年代？」 in one message; answer 「五十幾歲，女的，年代你決定」 |
| not built | 「幫我設計一個三十歲的現代偵探」 | asks only the gender |

#### Row 1
All six files hold build, face, hair, clothes and colours (34 to 40 rows each). The checker found no
empty cell and no left-over template text.

#### Row 2
Every row has exactly one of the three marks, except the "沒有" rows, which have — as the template
says. 白色短髮 stays 你決定的 while length and shade are AI 補的 in rows of their own. First attempt: the
tester repeated the scar under 辨識特徵 and 背景 without the note "AI 補的", so AI-made details looked
user-decided. Corrected by copying the note too (finding 1).

#### Row 4
Impressions 可靠 (2), 冷淡 (3), 慢半拍 (1), each with two visible features that also stand in their own section.
- 可靠, 許月枝: stands turned so stove and customers are both in view; looks at hands before the face.
- 可靠, 蔡進海: looks at the ground by the other's feet first; stands sideways and leaves the way free.
- 冷淡, 江以安: watches the shoulders, not the face; crooked nose, lips parted to breathe.
- 冷淡, 久我千代: looks at one point on the ground, lifts her eyes once; lower lip drawn in.
- 冷淡, 羅秀錦: eyes closed, left ear to the speaker; one cheek slightly puffed.
No feature is shared between two characters. None copies the examples in the method files.

#### Row 5
All six have stance, gaze, expression and hand habit, all drawable. Each hand does one thing.

#### Row 6
All six have hair, eye and skin colour. Moles, scars and fixed accessories have place, side, count and
state, or 沒有. Every file opens with 「左右一律以角色自己為準，不是看圖的人的左右。」

#### Row 9
- All words were looked up with `find` (seven batches, `a/find1.txt` to `find7.txt`), after the look was
  decided. Second tries were made for many of the words without a match, not for all, so some 找不到 may be too early.
- `ekotoba check` on the 74 different tags used: 74 確認, exit 0.
- 已確認, 只是相近 and 找不到 all occur. Whether a word fits is the tester's judgement.
- Lookup skill unavailable: in a second clone (`a/nolookup`) the `visual-lexicon` folder was moved away; the
  command failed with exit 127. 許月枝 was finished all the same: 29 rows 未確認, no other result and
  no tag left (`a/work/no-lookup/許月枝.md`). That file was made from the finished one by a script.

#### Row 15
See the table: one message for exactly the missing items, nothing else; era decided only after being told to.
The case where only one item is missing was walked through as a reply only.

#### Row 16
Every character has three or two distinguishing features visible without the clothes, for example
許月枝's flushed cheeks and nose bridge with a paler forehead, 久我千代's ink stains on two fingers of
the right hand, 羅秀錦's hair white on the left half only. Marked AI 補的 unless the user gave them.

#### Row 17
- 蔡進海: left corner of the mouth to the jaw, healed fifteen years, paler than the tanned skin, smooth, no
  beard grows on it, pulls the corner of the mouth when he speaks.
- 江以安: back of the right hand, healed two years, still pinkish, slightly raised, whitens in a fist.
- 羅秀錦: mole under the chin, right, since childhood, slightly raised, clear edge.
The two scars share no wording.

#### Row 18
Five characters have separate rows 上半身 and 下半身. 羅秀錦 wears a one-piece work suit: one row 連身, no lower garment.

#### Row 22, this tester's part
- Five characters have 背景 in the quick way, every added cell AI 補的, at most two sentences in 現在的生活 and 一件往事.
- Look first (水野汐): hair, eyes and boots stay as given and 你決定的. The background (a house below the
  river dyke, a flood at nine) explains the boots, the testing step and the counting finger. It does not
  explain the white hair or the two eye colours.
- 「不要背景」 (久我千代): no 背景 section in the file.
- Not tried here: editing or removing a background, picture descriptions, a background in the detailed way.

#### Findings (all nit)

1. SKILL.md:84-88. A scar's row may be 你決定的 with AI-made points noted in its cells, and a repeated feature
   keeps "the same words and mark". It does not say that the note must be repeated. Without it, 辨識特徵
   and 背景 credit the user with AI-made details. This happened to the tester once.
2. SKILL.md:87-88 with template character-file.md:30-40. If 在外觀上留下什麼 joins a user's scar and AI-made
   habits, the rule asks for two rows. The section then has four rows without the optional want or flaw, and five
   with it; REQ-22 says at most four fields.
3. SKILL.md:59-60 with concept.md:55. With 「不要背景」 the method for impressions still asks about the
   character's past. The first draft of 久我千代 got a former job under 身分 this way; the text does not say
   whether that is allowed. The tester removed it.
4. character-file.md:54 says "usually 5 to 8" distinguishing features, concept.md:94 says one or two strong ones
   are easier to remember. The template line is older than this change.

The clone and the user's worktree were clean at the end; the worktree is still at 94e3fc2.

## Tester B2, at 94e3fc2

### Evidence, tester B, 2026-12-27, commit 94e3fc2f2495d9e029b3aada56c224bffb175d41

Clean clone: `repo/` (git status empty before and after). User folder: `work/`. Snapshots and diffs: `snap/`.
Method and limits: one tester played both the user and the AI that follows SKILL.md, so this shows what a careful reader gets, not how reliably other AIs do it. Conversation turns are the tester's own replies; file states, checksums and diffs are real. Existing tests check file structure and text only, so every row was tried by hand. The setup check is that the skill folder loads complete and that the visual-lexicon command runs; no plugin installation was tried. All tags used in the final file returned 確認 from `ekotoba check`.

#### Conversation 1, detailed way (rows 3, 7, 19, 22 and flow A)

U: 我想設計一個在舊書街修書的女生，想慢慢討論。畫面是她站在雨中的路燈下，有點難過，鏡頭從上往下拍，最好是水彩風。
AI: 雨、路燈、難過的心情和俯拍留到構思那張圖時處理；水彩風留到寫提示詞時決定，都不寫進角色設定。她大概幾歲？
U: 26 歲左右 / AI: 她生活在什麼年代、什麼地方？ / U: 現代的台灣 / AI: 她是什麼個性？
U: 不知道
AI (three directions; age, gender, era and job stay the same in all):
 1. 因為常年只跟紙相處，她不習慣有人靠近: 高瘦、縮著肩、寬大的衣服 -> 疏離
 2. 因為弄壞過別人的東西，她動作很慢、話很少: 窄肩、前臂結實、先停手再碰東西 -> 謹慎
 3. 因為從小在市場長大，她對客人直來直往: 矮而壯、腳步開、袖子高捲 -> 俐落
 你選哪一個？
U: 第二個 (marked 你決定的, as the direction stated it)
AI: 她現在的生活是什麼樣子？ (field 1) / U: 住店樓上，一隻老貓，錢都買紙
AI: 有哪一件往事影響她？ (field 2) / U: 不知道 / AI: 裁刀割壞客人的相簿；師父突然離開；把修好的書還錯人。哪一個？ / U: 第一個
AI: 這些在她外觀上留下什麼？ (field 3) / U: 你決定 (marked AI 補的)
AI: 她有想要的東西或缺點嗎？可以跳過 (field 4) / U: 跳過 (還沒決定)
AI: 她給人什麼印象？ / U: 冷淡但可靠
AI: 角色是誰談完了。還剩顏色、身體、臉和頭髮、習慣、服裝；說「其他都你決定」就由我補完。大家應該用哪個顏色記住她？
U: 先存 -> the name is missing, so: 她叫什麼名字？ / U: 杜若寧
Observed: `characters/杜若寧.md` written only now (snap/v1-early-save.md), open items 還沒決定, decided items not looked up 未確認, path given.
U: 墨綠 -> written at once (e0 diff).
U: 先這樣 -> everything is already saved: settings so far are shown and no save question is asked.
U (later): 繼續，其他都你決定 -> snap/v2-complete.md: no 還沒決定 and no 未確認 left; no rain, lamp, sadness, high camera or watercolour in the file (grep empty).
Every AI message held one question. The four background fields took four separate questions.

#### Conversation 2, edits of the saved file (rows 7, 8, 10, 11, 19, 22)

Order and requests: e1 頭髮改短; e2 骨刀改掛在脖子上 (answer to the question asked in e1); e3 「試試看紅頭髮，先不要改檔案」; e4 疤改到右手手背，這道疤一定要有; e4b removal of a tester's own slip (an AI detail under a 你決定的 mark); e5 往事改成書店失火，只抱出骨刀，之後到哪裡都先確認出口; e6 印象從冷淡改成開朗; e7 她有時候會笑著生氣; e8 加一套冬天的衣服; e9 再加一套夏天的，直接寫進檔案; e10 不要背景了; e12 瞳色改成琥珀色.

- e1: the hairpin became impossible with short hair. What is still true stayed, it was marked 還沒決定 in all places, and the reply asked where it should go.
- e3: only the rows 髮色 and 特徵 3 were shown, old 深褐色 -> new 紅色, red_hair (已確認). `shasum -c`: OK, file unchanged.
- e4, changed look: 背景 now says right hand in the past event and in what it leaves; the row was split because the marks differ.
- e5, changed background: gaze, hand habit, the feature under 可靠, 特徵 4 changed. The user-decided scar, hair, bone knife and personality stayed. Reply asked: 右手手背的疤和新的往事沒有關係，要保留它、另給它一個由來，還是拿掉？
- e6: impression, gaze and expression changed, and so did what 背景 says of the gaze.
- e7: accepted; emotions, the leading one and each part of the face are named; usual expression unchanged.
- One-picture request on the saved file, 「這張要逆光，她今天很難過，油畫風」: answered that light and mood are for planning that picture and the style for the prompt; nothing written.
- e8: the outfit was shown first, checksum unchanged; the user changed the coat to dark blue, checksum still unchanged; after 「好，加進去」 it was appended. 0 lines removed or altered. Scar and bone knife stay visible (sleeves end at the wrist, knife outside the coat).
- e9: the user said to write it straight away, so it was written at once; 0 lines removed or altered.
- e10: only the 背景 section disappeared. Everything about the look is identical.

#### Conversation 3 and other cases (flow A)

- Shown before saving, quick way: 「幫我設計一個 30 歲左右的現代女偵探」 -> settings shown with 「要存成檔案嗎？characters/<name>.md」; user stopped. Folder listing holds no new file. The complete text for this case is the other testers' part; only the save step was judged here.
- 先這樣 before anything is saved: settings so far, rest 還沒決定, and the question whether to save. No file.
- Name in use: 「設計一個叫杜若寧的高中生偵探」 -> asked before any design: 要改原本的杜若寧，還是新角色換一個名字？ File untouched.
- No idea: 「我想要一個角色，但完全沒想法」 -> one question, 她是誰, with three directions (夜班的公車調度員 / 替人試毒的宮廷廚師 / 失去翅膀的郵差), then go on.
- File cannot be written: folder made read-only; real result `permission denied`. SKILL.md then gives the whole file as text plus the reason.

#### Points where the text is unclear

1. SKILL.md:177-179. After a changed 背景, a user-decided feature that the new story no longer explains is kept and asked about, but it is not said whether 在外觀上留下什麼 still lists it meanwhile. The tester removed it there.
2. SKILL.md:176-177. A changed impression changes features under 印象 and 平常的習慣 only. 眼型 also said 眼皮半垂, which had shown 冷淡; whether it should change is left to the reader. The tester left it.
3. SKILL.md:84-85. For a garment or scar the text shows how to mark an AI point inside a user-decided thing, not a user-decided point inside an AI thing (dark blue coat in e8). The tester wrote 深藍色（你決定的）.

#### Diffs

##### e0-main-colour

```diff
79c79
< | 主色 | | | 還沒決定 | — |
---
> | 主色 | 墨綠，衣服 | | 你決定的 | 綠色圍裙：green_apron（只是相近，只說到綠色的圍裙） |
```

##### e1-short-hair

```diff
38,39c38,39
< | 特徵 2 | 髮髻上橫插一支發黃的牛骨摺紙刀 | AI 補的 | 髮簪：hair_stick（只是相近，沒有說到骨刀的樣子） |
< | 特徵 3 | 深褐色的頭髮，在後腦中段盤成一個髮髻 | AI 補的 | 單髮髻：single_hair_bun（已確認）；棕髮：brown_hair（只是相近，沒有說到深淺） |
---
> | 特徵 2 | 一支發黃的牛骨摺紙刀 | 還沒決定 | — |
> | 特徵 3 | 深褐色的頭髮，右耳前有一束長到鎖骨，沒有剪短 | AI 補的 | 棕髮：brown_hair（只是相近，沒有說到深淺）；短髮配長髮綹：short_hair_with_long_locks（已確認） |
47c47
< | 剪影 | 上身略往前傾，後腦有一個圓髮髻，骨刀的兩端從左右伸出 | AI 補的 | 前傾：leaning_forward（只是相近，只包括上身）；單髮髻：single_hair_bun（只是相近，只包括髮髻） |
---
> | 剪影 | 上身略往前傾，頭髮的下緣平平地停在下巴，只有右邊一束垂到鎖骨 | AI 補的 | 前傾：leaning_forward（只是相近，只包括上身）；短髮配長髮綹：short_hair_with_long_locks（只是相近，只包括頭髮） |
55c55,56
< | 髮型 | 在後腦中段盤成一個髮髻，額前沒有瀏海，右耳前垂下一小束沒盤進去的頭髮 | AI 補的 | 單髮髻：single_hair_bun（已確認） |
---
> | 髮型 | 短髮 | 你決定的 | 短髮：short_hair（已確認） |
> | 髮型的細節 | 直髮，下緣平齊到下巴，額前沒有瀏海，右耳前有一束長到鎖骨，沒有剪短 | AI 補的 | 波波頭：bob_cut（只是相近，沒有說到那一束長髮）；短髮配長髮綹：short_hair_with_long_locks（已確認） |
66c67
< | 固定配件 | 牛骨摺紙刀，約 15 公分，橫插在髮髻上 | 後腦中段的髮髻 | 左右兩端都露出 | 1 | 用了多年，發黃，邊緣磨圓 | AI 補的 | 髮簪：hair_stick（只是相近，沒有說到骨刀的樣子） |
---
> | 固定配件 | 牛骨摺紙刀，約 15 公分 | | | 1 | 用了多年，發黃，邊緣磨圓 | 還沒決定 | — |
83c84
< | 重點色 | 骨頭的黃，髮髻上的骨刀 | 約 5% | AI 補的 | 找不到 |
---
> | 重點色 | 骨頭的黃，骨刀 | 約 5% | 還沒決定 | — |
96c97,98
< | 這套的配色比例 | 墨綠，圍裙和長褲，約 65%；米白，襯衫，約 25%；黑，鞋子，約 5%；骨頭的黃，骨刀，約 5% | — | — | — | — | AI 補的 | — |
---
> | 這套的配色比例 | 墨綠，圍裙和長褲，約 65%；米白，襯衫，約 25%；黑，鞋子，約 5% | — | — | — | — | AI 補的 | — |
> | 這套的重點色 | 骨頭的黃，骨刀，約 5% | — | — | — | — | 還沒決定 | — |
```

##### e2-knife-neck

```diff
38c38
< | 特徵 2 | 一支發黃的牛骨摺紙刀 | 還沒決定 | — |
---
> | 特徵 2 | 一支發黃的牛骨摺紙刀，用黑色棉繩掛在脖子上 | 你決定的 | 吊墜：pendant（只是相近，沒有說到骨刀的樣子） |
67c67
< | 固定配件 | 牛骨摺紙刀，約 15 公分 | | | 1 | 用了多年，發黃，邊緣磨圓 | 還沒決定 | — |
---
> | 固定配件 | 牛骨摺紙刀，約 15 公分，用黑色棉繩（AI 補的）掛在脖子上，露在所有衣服外面（AI 補的） | 胸口中央（AI 補的） | 中央（AI 補的） | 1 | 用了多年，發黃，邊緣磨圓（AI 補的） | 你決定的 | 吊墜：pendant（只是相近，沒有說到骨刀的樣子） |
84c84
< | 重點色 | 骨頭的黃，骨刀 | 約 5% | 還沒決定 | — |
---
> | 重點色 | 骨頭的黃，掛在脖子上的骨刀 | 約 5% | AI 補的 | 找不到 |
98c98
< | 這套的重點色 | 骨頭的黃，骨刀，約 5% | — | — | — | — | 還沒決定 | — |
---
> | 這套的重點色 | 骨頭的黃，骨刀，約 5%；骨刀垂在圍裙外面 | — | — | — | — | AI 補的 | — |
```

##### e4-scar-side

```diff
21,22c21,23
< | 一件往事 | 當學徒時趕工，裁刀滑開，割壞了客人唯一的家族相簿，也割傷自己的左手；從此動手前一定先停一下 | 你決定的 | — |
< | 在外觀上留下什麼 | 左手虎口的舊刀疤；動手前右手懸在東西上方，停住不碰 | AI 補的 | — |
---
> | 一件往事 | 當學徒時趕工，裁刀滑開，割壞了客人唯一的家族相簿，也割傷自己的右手；從此動手前一定先停一下 | 你決定的 | — |
> | 在外觀上留下什麼 1 | 右手手背的舊刀疤 | 你決定的 | — |
> | 在外觀上留下什麼 2 | 動手前右手懸在東西上方，停住不碰 | AI 補的 | — |
37c38
< | 特徵 1 | 左手虎口的舊刀疤 | AI 補的 | 手上的傷疤：scar_on_hand（已確認） |
---
> | 特徵 1 | 右手手背的舊刀疤 | 你決定的 | 手上的傷疤：scar_on_hand（已確認） |
66c67
< | 傷疤 | 舊刀疤，約 2 公分的直線 | 虎口的手背側 | 左 | 1 | 癒合約七年，比膚色淺，略微凹陷 | AI 補的 | 手上的傷疤：scar_on_hand（已確認） |
---
> | 傷疤 | 舊刀疤，約 2 公分的直線（AI 補的） | 手背（AI 補的：中央） | 右 | 1（AI 補的） | 癒合約七年，比膚色淺，略微凹陷（AI 補的） | 你決定的 | 手上的傷疤：scar_on_hand（已確認） |
```

##### e4b-tidy

```diff
39c39
< | 特徵 2 | 一支發黃的牛骨摺紙刀，用黑色棉繩掛在脖子上 | 你決定的 | 吊墜：pendant（只是相近，沒有說到骨刀的樣子） |
---
> | 特徵 2 | 一支發黃的牛骨摺紙刀，掛在脖子上 | 你決定的 | 吊墜：pendant（只是相近，沒有說到骨刀的樣子） |
```

##### e5-background-event

```diff
21,23c21,23
< | 一件往事 | 當學徒時趕工，裁刀滑開，割壞了客人唯一的家族相簿，也割傷自己的右手；從此動手前一定先停一下 | 你決定的 | — |
< | 在外觀上留下什麼 1 | 右手手背的舊刀疤 | 你決定的 | — |
< | 在外觀上留下什麼 2 | 動手前右手懸在東西上方，停住不碰 | AI 補的 | — |
---
> | 一件往事 | 小時候家裡的書店失火，她只抱出一支骨刀；從此到哪裡都先確認出口 | 你決定的 | — |
> | 在外觀上留下什麼 1 | 一支發黃的牛骨摺紙刀，掛在脖子上 | 你決定的 | — |
> | 在外觀上留下什麼 2 | 先看一眼最近的門，再看對方手上的東西；閒著時右手按住胸前的骨刀 | AI 補的 | — |
31,32c31,32
< | 印象 1 | 冷淡 | 眼皮半垂；嘴唇閉成一直線；先看對方手上的東西，很少抬眼看臉 | 你決定的 | 面無表情：expressionless（只是相近，只包括臉） |
< | 印象 2 | 可靠 | 動手前右手懸在東西上方，停住不碰；前臂結實 | 你決定的 | 找不到 |
---
> | 印象 1 | 冷淡 | 眼皮半垂；嘴唇閉成一直線；先看一眼最近的門，再看對方手上的東西，很少抬眼看臉 | 你決定的 | 面無表情：expressionless（只是相近，只包括臉） |
> | 印象 2 | 可靠 | 先看一眼最近的門；前臂結實 | 你決定的 | 找不到 |
41c41
< | 特徵 4 | 動手前右手懸在東西上方，停住不碰 | AI 補的 | 抬手：hand_up（只是相近，沒有說到懸著不碰） |
---
> | 特徵 4 | 閒著時右手按住胸前的骨刀 | AI 補的 | 手放胸前：hand_on_own_chest（只是相近，沒有說到骨刀） |
75c75
< | 視線 | 先看對方手上的東西，很少抬眼看臉 | AI 補的 | 看著手：looking_at_hand（只是相近，沒有說到手上的東西） |
---
> | 視線 | 先看一眼最近的門，再看對方手上的東西，很少抬眼看臉 | AI 補的 | 看著手：looking_at_hand（只是相近，沒有說到門和手上的東西） |
77c77
< | 手的習慣動作 | 動手前右手懸在東西上方，停住不碰 | AI 補的 | 抬手：hand_up（只是相近，沒有說到懸著不碰） |
---
> | 手的習慣動作 | 閒著時右手按住胸前的骨刀 | AI 補的 | 手放胸前：hand_on_own_chest（只是相近，沒有說到骨刀） |
```

##### e6-impression-cheerful

```diff
23c23
< | 在外觀上留下什麼 2 | 先看一眼最近的門，再看對方手上的東西；閒著時右手按住胸前的骨刀 | AI 補的 | — |
---
> | 在外觀上留下什麼 2 | 先看一眼最近的門，再笑著看對方的臉；閒著時右手按住胸前的骨刀 | AI 補的 | — |
31c31
< | 印象 1 | 冷淡 | 眼皮半垂；嘴唇閉成一直線；先看一眼最近的門，再看對方手上的東西，很少抬眼看臉 | 你決定的 | 面無表情：expressionless（只是相近，只包括臉） |
---
> | 印象 1 | 開朗 | 眉毛放鬆，嘴角上揚，露出一點上排牙齒；先看一眼最近的門，再笑著看對方的臉 | 你決定的 | 找不到 |
75,76c75,76
< | 視線 | 先看一眼最近的門，再看對方手上的東西，很少抬眼看臉 | AI 補的 | 看著手：looking_at_hand（只是相近，沒有說到門和手上的東西） |
< | 表情 | 眉毛不動，眼皮半垂，嘴唇閉成一直線 | AI 補的 | 面無表情：expressionless（已確認）；閉嘴：closed_mouth（已確認） |
---
> | 視線 | 先看一眼最近的門，再笑著看對方的臉 | AI 補的 | 對視：eye_contact（只是相近，沒有說到門） |
> | 表情 | 眉毛放鬆，嘴角上揚，露出一點上排牙齒 | AI 補的 | 微笑：smile（已確認）；只露上排牙：upper_teeth_only（已確認） |
```

##### e7-mixed-expression

```diff
78a79,84
> ## 表情
>
> | 項目 | 情緒 | 眉毛 | 眼睛 | 嘴巴 | 誰決定的 | 詞彙庫的詞：標籤（結果） |
> |---|---|---|---|---|---|---|
> | 混合表情：笑著生氣 | 生氣和開心，以生氣為主 | 眉頭壓低、眉尾抬高（生氣） | 眼睛瞇成笑眼（開心） | 嘴角上揚，嘴唇閉著（開心） | 你決定的 | 生氣：angry（只是相近，只包括一種情緒）；微笑：smile（只是相近，只包括一種情緒）；V形眉：v-shaped_eyebrows（已確認） |
>
```

##### e8-winter

```diff
105a106,115
>
> ### 冬天的外出服
>
> | 項目 | 看得見的特徵 | 軟硬 | 厚薄 | 貼身或寬鬆 | 光澤 | 誰決定的 | 詞彙庫的詞：標籤（結果） |
> |---|---|---|---|---|---|---|---|
> | 上半身 | 米白色高領毛衣，領子只到下巴下方 | 軟 | 厚 | 寬鬆 | 霧面 | AI 補的 | 高領毛衣：turtleneck_sweater（只是相近，沒有說到米白） |
> | 下半身 | 深灰色直筒厚長褲，長度到腳踝 | 偏硬 | 厚 | 略寬鬆 | 霧面 | AI 補的 | 灰色褲子：grey_pants（只是相近，沒有說到深淺） |
> | 外套 | 深藍色（你決定的）牛角扣大衣，長度到膝蓋，袖口停在手腕，右手手背的疤露在外面；骨刀垂在大衣外面 | 硬 | 厚 | 寬鬆 | 霧面 | AI 補的 | 牛角扣大衣：duffel_coat（只是相近，沒有說到顏色）；藍色大衣：blue_coat（只是相近，沒有說到深淺） |
> | 鞋子 | 深棕色繫帶踝靴，鞋底厚 | 硬 | 厚 | 貼腳 | 微亮 | AI 補的 | 踝靴：ankle_boots（已確認）；棕色鞋子：brown_footwear（只是相近，沒有說到深淺） |
> | 這套的配色比例 | 深藍，大衣，約 60%；深灰，長褲，約 20%；米白，毛衣，約 10%；深棕，靴子，約 5%；骨頭的黃，骨刀，約 5% | — | — | — | — | AI 補的 | — |
```

##### e9-summer

```diff
115a116,124
>
> ### 夏天的便服
>
> | 項目 | 看得見的特徵 | 軟硬 | 厚薄 | 貼身或寬鬆 | 光澤 | 誰決定的 | 詞彙庫的詞：標籤（結果） |
> |---|---|---|---|---|---|---|---|
> | 上半身 | 米白色短袖襯衫，最上面一顆扣子打開 | 軟 | 薄 | 寬鬆 | 霧面 | AI 補的 | 白襯衫：white_shirt（只是相近，沒有說到米白）；短袖：short_sleeves（已確認） |
> | 下半身 | 墨綠色直筒長褲，褲腳捲到小腿 | 軟 | 薄 | 寬鬆 | 霧面 | AI 補的 | 綠色褲子：green_pants（只是相近，沒有說到深淺） |
> | 鞋子 | 棕色平底涼鞋 | 軟 | 薄 | 貼腳 | 霧面 | AI 補的 | 涼鞋：sandals（只是相近，沒有說到顏色） |
> | 這套的配色比例 | 墨綠，長褲，約 55%；米白，襯衫，約 35%；骨頭的黃，骨刀，約 5%；棕，涼鞋，約 5% | — | — | — | — | AI 補的 | — |
```

##### e10-remove-background

```diff
16,24d15
< ## 背景
< 
< | 項目 | 內容 | 誰決定的 | 詞彙庫的詞：標籤（結果） |
< |---|---|---|---|
< | 現在的生活 | 一個人住在修書店樓上，和一隻老貓一起，錢都省下來買紙 | 你決定的 | — |
< | 一件往事 | 小時候家裡的書店失火，她只抱出一支骨刀；從此到哪裡都先確認出口 | 你決定的 | — |
< | 在外觀上留下什麼 1 | 一支發黃的牛骨摺紙刀，掛在脖子上 | 你決定的 | — |
< | 在外觀上留下什麼 2 | 先看一眼最近的門，再笑著看對方的臉；閒著時右手按住胸前的骨刀 | AI 補的 | — |
< 
```

##### e12-eyes

```diff
50c50
< | 瞳色 | 暗灰綠色 | AI 補的 | 灰瞳：grey_eyes（只是相近，只包括灰色）；綠瞳：green_eyes（只是相近，只包括綠色） |
---
> | 瞳色 | 琥珀色 | 你決定的 | 黃瞳：yellow_eyes（只是相近，沒有說到橘色調） |
```

## Tester C2, at 94e3fc2

### Evidence, tester C: rows 12, 13, 14, 20, 21, flow B, part of 22

Tried 2026-12-27 in a clean clone, `acc5/c/repo`, at 94e3fc2f2495d9e029b3aada56c224bffb175d41. Clone and source repository were clean afterwards.
The tester played user and agent, so conversation rows show what the instructions lead to when followed, not how often another agent complies.
The package suite was not run. No test covers the parts below beyond a source mark per section; those tests were not run separately.
User messages: `user-messages.md`, written before the conversation. Files: `out/`, `work/characters/`, `flow.py`, `stub/image_tool.py` (simulated), `stub/image_tool.log`.
Setup: the skill files are present and `visual-lexicon/bin/ekotoba` answers in the clone.

#### 12. Sources - partly

Citation comparison, `cite.py` (all lines with a book page or URL, 13b0fcb against 94e3fc2): changes only in concept.md, colour.md and costume.md. No page number changed. All `##` sections of the seven method files have a source or own-suggestion mark.

Re-checked book citations. Page images opened; the printed number is the file number minus 2.
| Where | Page | On the page | Result |
|---|---|---|---|
| concept.md role plus something unrelated (example removed) | 双木樹 47 | job or attribute slot + free slot = concept | supported |
| concept.md theme split (example table replaced) | 双木樹 45 | motifs split into related elements, with impression and colours; 70/20/10 | supported |
| concept.md impression in visible terms (example table replaced) | 双木樹 101 | put an abstract request into words such as "gorgeous = high saturation" | supported |
| colour.md hue table | 双木樹 48 | all eight rows; the clause "the reason comes from the person" is not there | table supported; clause unmarked |
| costume.md base plus detail | 双木樹 145, 149, 159 | tops, bottoms and shoes with a changed detail and the impression | supported; "write ... in the garment's row" unmarked |
| costume.md motif in the outfit (example rows replaced) | 双木樹 56, 57 | hat, hem, socks and brooch carry the tea motif | supported |
The note.com citation shares a changed line, but its claim is word for word the one tested earlier: not reopened. All other citations are unchanged: carried over.

The five new URLs, each opened with WebFetch:
| URL | On the page | Result |
|---|---|---|
| clipstudio.net/oekaki/archives/152182 | Shogakukan manga course; 環境＝友人関係・家族・人気・資産; 「外見・内面・環境の3つは連動している」 | supported |
| oic.ac.jp/syllabus/2025/pdf/D0350C2B.pdf | PDF text read with pdftotext: ゲームキャラクターデザインⅠ; lessons 9-11 are rough drawings (ラフ画作成), study topic キャラクターの外見・性格・周囲の環境 | supported |
| koubo.jp/article/25648 | novelist 大沢在昌: 「42歳／新宿署勤務刑事／離婚歴あり」 is 単なる設定; examples: tie always stained, toothpick for an hour after meals | supported (advice on novels, which the text does not say) |
| daily.co.jp/gossip/2026/01/08/0019890192.shtml | 龍馬伝: birth anecdote (mane-like hair on the back) became a wooden tag on a hemp cord round the neck | supported |
| realsound.jp/book/2023/01/post-1234744_2.html | 室田雄平: 「まず僕が絵を描くところから始まりました。僕の絵を見てキャラクターの設定を考える方が性格を決めて、そこからストーリーを考えていったんです。」; also 「順序は関係ない」 | "either side can come first" and "draws first" supported; "[the artist] finds personality and story" is NOT: another person did that |
The realsound page was asked a second question, about who decides the personality, within the 15-minute cache.

#### 13. Sheet only on request - works

- Not asked: `out/江阿坤-shown.md` and the picture turns hold no sheet word (count 0). SKILL.md names a sheet only in its request section; the template not at all.
- M3 asked for a three-view specification: `out/江阿坤-設定圖規格.md`, a 設定図 with front, right side and back, from the character file.
- M4 refused saving: no sheet in `work/characters`. No background story in the sheet (grep of six story phrases: none).

#### 14. Lookup - works

- `git diff` over plugin/skills/visual-lexicon: 0 bytes from e916809 and from 13b0fcb to 94e3fc2.
- search, find and show returned results, exit 0; styles, design and sources printed their lists (exit code not recorded). check of three real tags and one made-up tag: 確認 x3, 找不到 x1, exit 1 as documented.
- The character needed two rounds of `find` (31 and 9 ideas); 21 tags checked, all 確認.

#### 20. Picture on request - partly (simulated tool; no real picture)

- Before a request, no tool log existed: no picture was made.
- M5: notice about image service and quota, then one request (`out/request-江阿坤-1.txt`): front, full body, natural expression, plain background.
- Before approval nothing was entered. M6 approved: unsaved, so the agent asks to save; after M7 the file was written, then 參考圖 with place and outfit.
- The stub writes a 1x1 image, so likeness could not be judged.

#### 21. No image tool - works

This session has no image tool, so the absence was real. Reply to M2: 「這裡沒有產圖工具」, then `out/desc-copy.txt`.
One paragraph; build, face, hair, colours, pencil, habits, all garments, view, expression, backdrop; no commands or quality words.

#### Flow B. Picture cases - partly (simulated tool)

| Case | Observed |
|---|---|
| Not right, 「頭髮再短一點」 | file changed first, then one new picture; the groove in the hair became 還沒決定, was left out of the request, and must be asked about |
| Only the picture wrong | one new picture; file bytes unchanged |
| Tool fails | stub exit 1, "quota exceeded"; no picture, file unchanged; reason and copyable description given |
| No tool | row 21 |
| Look changed after approval | eye colour changed; a reference exists, so the reply says it may no longer match and offers a new one |

#### 22, only the picture part - works

The character has all four background fields filled. Twelve story words (such as 船塢二樓, 記帳, 進水, 救回, 辯解) were searched for in the four picture requests and the copyable description: none.
The visible results are there: thick, shiny middle knuckle and the tapping habit. Removing the background (M12) left every other line identical.

#### Unclear text

- SKILL.md:225-226: "the whole look, and view, expression, backdrop and omissions as above, the story under 背景 among them". "Them" means the omissions, but a quick reader can take the story as something to include. Line 211 is clear and applies "as above", so it was followed correctly.

#### Tool notes

- A safety hook (dcg) blocked one lookup command because the program name was in a variable. Its message advises a literal command name; the lookups were then run with the literal path. Nothing was deleted.
- My first image reading used the file number as page number; the correct pages were then opened.

## Tester F, at 474b326

### Evidence, re-test after 94e3fc2..474b326: rows 2, 4, 10, 11, 16, 17, 21, 22 and flow A (outfit shown first)

Tested commit: 474b3266d1ff0e0449cc3fa46d4049b689d02cbf, clean clone `acc6/a/repo`; still clean at the end.

#### Method and limits

- One tester played both the user and the AI, following SKILL.md, the method files and the template. The
  tester wrote the settings and decided the edits by hand; `work/flow.py` only applies them and records the
  diffs. So this shows that the text leads a careful reader to the result, not that every AI session obeys.
- "Shown, then agreed" is a walk-through of the dialogue. No separate user or model session was involved.
- `work/check.py` checks: a valid mark in every row, no empty cell in a decided row, features under 印象,
  辨識特徵 and 在外觀上留下什麼 present word for word (notes included) in their own section, sentence count,
  template left-overs, and all tags through `ekotoba check`.
- No complete suite was run. `python3 -m pytest -q tests/test_character_design.py`: 27 passed. These tests
  check file structure and do not cover the behaviour below.
- Setup: README install commands with an empty CLAUDE_CONFIG_DIR and the clone as marketplace: both succeeded;
  the installed character-design folder is identical to the clone's. The installed copy was not run in a session.

#### Conversations

| Turn | User | AI |
|---|---|---|
| A1 | 「幫我設計一個三十五歲的現代女陶藝家，很冷淡，左眉上有一道疤，說話時從不看對方的臉」 | nothing to ask; full settings `work/shown/沈若陶.md`, asks 「要存成檔案嗎？」 characters/沈若陶.md |
| A2 | 「好」 | saved |
| A3 | 「圍裙改成深藍色」 | diff e1 |
| A4 | 「鞋子先不要決定」 | diff e2 |
| A5 | 「畫出來看看」 (this session has no image tool) | `work/shown/reply-no-image-tool.txt` |
| A6 | 「往事改成：她摔破了師父唯一的茶碗，趴在地上找碎片找了三天」 | diff e3; says the scar stays, asks whether it needs another origin |
| A7 | 「個性從冷淡改成開朗」 | diff e4; says that never looking at the other's face stays because the user decided it, asks whether to change it |
| A8 | 「幫她加一套冬天的衣服」 | `work/shown/winter.md` shown, asks whether to add it; nothing written |
| A9 | 「好」 | diff e5 |
| A10 | 「把背景刪掉」 | diff e6 |
| B1 | 「一個現代的十七歲女高中生：銀白色長髮，右眼角下有兩顆痣，左手總是戴一隻黑手套」 | `work/shown/林霜.md` |
| C1 | 「不要背景。設計一個昭和三十年代的四十歲男廚師，很固執，右手背有燙傷疤」 | `work/shown/石塚勝.md` |

Checker result: problems none for the three shown files and all six states after edits; 45 and 32 tags checked, exit 0.

#### Row 2 - works
All 111 rows of the three files, and every state after an edit, have exactly one of the three marks (還沒決定: the
shoes after A4). User-given scar, AI-made points noted: 「左眉上一道疤，斜長約 2 公分（AI 補的），疤上不長眉毛（AI 補的）」
stands identically, notes included, in 痣、傷疤, 辨識特徵 and 背景. AI-chosen apron with a user colour (A3):
「及膝的帆布圍裙，深藍色（你決定的），右下角有一塊方形補丁」, row mark AI 補的; the note is copied to 這套的配色比例.

#### Row 4 - works
冷淡, 安靜, 固執 and later 開朗 each have two or three visible features that also stand in their own section.

#### Row 10 - works
- e1: two lines change, both about the apron colour. e2: one line.
- e3: the event, the stance it explained (under 背景 and 平常的習慣) and the scar's line under 在外觀上留下什麼. The scar
  stays word for word under 痣、傷疤 and 辨識特徵.
- e4: 個性, 印象, 辨識特徵 (特徵 3), 眼型 and 表情 change. 視線 (你決定的) is untouched. At 94e3fc2 the text named only 印象 and
  平常的習慣, so 眼型 and 辨識特徵 were in doubt; now "in every section that has them" settles it.

#### Row 11 and flow A - works
SKILL.md:188 says to show the outfit whole and ask first. The file hash was the same before and after the outfit was
shown (the walk-through writes nothing between them). After 「好」 the old file is a byte-for-byte prefix of the new one: 12 lines added,
none changed. The scarf row says that it lies below the low bun; the gloves leave thumb and forefinger free for the habit.
Not tried: 「直接加進檔案」, a rejected outfit.

#### Row 16 - works
Without clothes: scar through the brow and grey lock (沈若陶); two moles, white hair, one glove (林霜); right forearm
thicker than the left (石塚勝, AI 補的).

#### Row 17 - works
- 沈若陶: healed about ten years, slightly paler, smooth, moves with the brow.
- 石塚勝: healed for many years, light brown, shiny and tight, fine lines when he grips a handle.
- 林霜: moles since childhood, dark brown, flat, clear edge.

#### Row 21 - works
Absence of an image tool was real. The reply says so, says that the shoes are undecided and left out, and gives one
paragraph. Story words (窯, 師父, 溫度, 縫, 茶碗, 陶片, 閣樓, 稱讚, 燒壞): none. Visible results are there: scar, sideways stance, thumb habit.
No model commands or quality words.

#### Row 22 - works
- Quick (A1): four different fields, five rows, because the scar (你決定的) and the habits (AI 補的) are two rows of
  one field; SKILL.md:89-90 now says so. At most two sentences per field.
- Look first (B1): hair, moles and glove as given, 你決定的. The ice factory and the frostbite explain the glove and the cuff
  habit. They do not explain the moles or the hair, which the method allows ("most unusual features").
- 不要背景 (C1): no section; no past event or life story elsewhere. The scar states only its age and look.
- Removing (A10): only the 背景 section disappears; every other line is identical.
- Story absent from the description: row 21.

#### Findings (all nit)

1. SKILL.md:83-90. The rule for a user-decided point inside a row names a mole, scar, accessory or garment. A colour row
   under 配色 is not named. For 「重點色：黑，左手的手套，約 10%」 the colour is the user's, the role and share are the AI's; the tester
   marked it 你決定的 without a note, another reader may split it. Fix: name colour rows in one of the two rules.
2. SKILL.md:178-181. For a changed 背景 the text says that 在外觀上留下什麼 drops what is no longer explained. For a changed
   impression it does not say that 印象 drops a kept user-decided feature that no longer shows it
   (「說話時從不看對方的臉」 beside 開朗). The tester dropped it from 印象 and kept it under 視線. Fix: say the same for 印象.

No contradiction was found between the changed passages of SKILL.md, the template and the method files.

#### Full diffs
`work/snap/e1-apron-colour.diff` to `work/snap/e6-remove-background.diff`.

## Tester G, at 474b326

### Evidence: Acceptance 12 (REQ-12), re-test after the fix

Tried 2026-12-27 in a clean clone, `acc6/c/repo`, at 474b3266d1ff0e0449cc3fa46d4049b689d02cbf. Fix range 94e3fc2..474b326.
The package suite was not run. Setup: the skill files are present, `visual-lexicon/bin/ekotoba --help` prints its usage.

Verdict: works, with nits.

#### Changed lines that carry a citation, or stand beside one

`cite.py` compared all book pages and URLs in the seven files, before and after: the lists are identical (16, 3, 9, 18, 12, 29, 12).
Book page images opened in `namiki/`; the file number is the printed number plus 2 (printed number seen on each, except p.138, which prints none; its position follows the same offset).

| Where | Source | Seen | Result |
|---|---|---|---|
| colour.md:18 and table | 双木樹 p.48 | all eight rows match; blue has both 冷静 and 悲しみ; yellow 希望 and 注意 | table supported; "the reason comes from the person" now marked own suggestion |
| costume.md:44 | 双木樹 p.145, 149, 159 | tops, bottoms, shoes, each base plus a detail with its impression | supported; "Write ... in the garment's row" now marked |
| costume.md:48-49 (neighbour) | 双木樹 p.138 | 可愛いキャラには丸襟, クールなキャラにはシャープな襟 | supported |
| concept.md:92 (between two changed lines) | 双木樹 p.138 | same white shirt test; hairstyle, face, silhouette, colours | supported |
| concept.md:63 | clipstudio, oic.ac.jp | claims unchanged; only the first sentence, ours, gained a mark | carried over from acc5 |
| concept.md:70 | realsound | see below | supported |

face-and-hair.md:3 has no citation; its added mark is right. concept.md:90 and 94 are marked own suggestion.

#### realsound page, opened once with WebFetch

Speaker: 室田雄平, character designer.
- Who drew first: 「僕が関わった作品は、まず僕が絵を描くところから始まりました。」
- Who decided the personality: 「僕の絵を見てキャラクターの設定を考える方が性格を決めて、」 - the person who thinks out the settings, not he.
- Story after: 「そこからストーリーを考えていったんです。」
- Condition: 「最終的にいい作品ができるのであれば順序は関係ないんですよ。」
All four points in concept.md:70 agree. The previous defect is closed.

#### Every method paragraph and table

All seven files read in full. Each method paragraph and table has a page, a URL or an own-suggestion mark, on itself or at the head of its section or list, except the lines under "Nits".
Tests run: the source-per-section test and the only-files-that-exist test in tests/test_character_design.py. The first checks one mark per section only, so the paragraphs were read by hand.

#### Removals and shortened sentences

| Removed or shortened | Still stands in |
|---|---|
| body.md "An impression needs its feature: name the part, and why this person has it" | concept.md:53-57 (features, and step 1 for the why); SKILL.md:66-68 (check) |
| expression-and-pose.md:3 "the reason comes from the person" | same file, line 18: "Derive them from this person"; also concept.md:53 |
| costume.md:99 own name; add beside, do not overwrite | SKILL.md:188-190, under "Change a saved character" (heading at 170): shown first, own name and table, written after agreement, earlier outfits stay |
| concept.md:90 "derived like the features of an impression" | concept.md:51-59 "From impression to visible feature" |

#### Nits (all older than the fix unless stated)

- expression-and-pose.md:74, 86: "ask one at a time" and which questions belong to one picture have no mark; the same advice is marked in colour.md:68 and costume.md:105.
- expression-and-pose.md:52: the last sentence ("Say what changes; the neutral face keeps the usual eyes") follows book pages without a mark. These pages were not reopened.
- concept.md:86 (choose, mix or leave it to you) and body.md:60-61 (when to record a ratio, how to ask) have no mark of their own; body.md:51 marks "the whole table" only.
- colour.md:18 (this line was changed): "tendencies, not rules" stands between the p.48 citation and the mark, so its owner is unclear. Page 48 does not say it. body.md:7 marks the same statement as ours.
These are instructions on asking and recording, or caveats, not design methods, so the row is not lowered.

## 23. 每套服裝都記錄配色組合和各顏色的大約比例，相近色算同一組；使用者指定的比例優先，用來辨識角色的顏色在每套服裝都看得到。
- Evidence: tester A at 9acd349, in the run below.

## 24. 同一個特徵的完整內容只寫在一個地方，其他地方只寫看得懂的短名稱和位置，內容不互相矛盾。
- Evidence: tester A at 9acd349, in the run below.

## 25. 可以記錄角色標示色，它不會寫進給產圖用的描述，AI 也不會自己補上。
- Evidence: tester B and C at 9acd349, in the run below.

## 26. 角色設定檔的每個欄位在 skill 裡都有詳細定義，寫明這一欄的用途、放什麼、不放什麼和怎麼寫。
- Evidence: tester A and D at 9acd349, in the run below.

## Re-run on 2026-12-27 at 9acd349

The requirements changed (Acceptance 23 to 26): shares per outfit, one place per feature, the character colour, and a
definition with a purpose for every field. Earlier evidence proves only the earlier format, so all rows were tried again.
Four testers tried them at d61f4c3 and found no important defect; their unclear places were fixed in 2340e85 and 9acd349.
Four other testers then tried all rows again at 9acd349, and only that run counts. The complete package suite passed at
9acd349 (`uv run pytest`, through `package-tests`).

- 1: tried at 9acd349 by tester A
- 2: tried at 9acd349 by tester A
- 3: tried at 9acd349 by tester B
- 4: tried at 9acd349 by tester A
- 5: tried at 9acd349 by tester A
- 6: tried at 9acd349 by tester A
- 7: tried at 9acd349 by tester B
- 8: tried at 9acd349 by tester B
- 9: tried at 9acd349 by tester B
- 10: tried at 9acd349 by tester C
- 11: tried at 9acd349 by tester C
- 12: tried at 9acd349 by tester D
- 13: tried at 9acd349 by tester D
- 14: tried at 9acd349 by tester D
- 15: tried at 9acd349 by tester B
- 16: tried at 9acd349 by tester A
- 17: tried at 9acd349 by tester A
- 18: tried at 9acd349 by tester A
- 19: tried at 9acd349 by tester B
- 20: tried at 9acd349 by tester C
- 21: tried at 9acd349 by tester C
- 22: tried at 9acd349 by tester A
- 23: tried at 9acd349 by tester A
- 24: tried at 9acd349 by tester A
- 25: tried at 9acd349 by tester B and C
- 26: tried at 9acd349 by tester A and D
- Flow A: tester B; Flow B: tester C, with a simulated image tool

## Tester A, at 9acd349

### Evidence, Tester A

Tried on: 9acd3497a65210a6c6ac1837f95b72e1c0ec466f, own clone at `/private/tmp/claude-501/s/516558173366/scratchpad/acc9/a/copy`. Clone stayed clean; the repository was not written to.

#### Setup

- `claude plugin validate` on the plugin and on the marketplace: passed with one warning (no version). The plugin was not installed into a running Claude Code; the skill text was read from the clone and followed by hand.
- `ekotoba` ran from the clone without installation.
- `uv run --offline pytest -q tests/test_character_design.py`: 27 passed. This is only the skill's own test file; the complete suite was not run here.

#### What was tried

Four invented characters, all by the quick way. One person played the user and the AI.

| Trial | File in `/private/tmp/claude-501/s/516558173366/scratchpad/acc9/a/work/characters/` | Covers |
|---|---|---|
| T1 | 溫以岡.md | colour combination; waistcoat; two fixed accessories whose colours count in the shares; eye colour left open by the user; second outfit; copyable description |
| T2 | 朗希爾・維克.md | shape and accessories, no colour; notched ear; two things always carried; lasting wrinkles |
| T3 | 鴨居凪.md | own shares 40:40:20; 「個性很冷淡」; one-piece; 不要背景 |
| T4 | 林向洋.md | look first; freckles; tan line; barefoot |

Messages: `/private/tmp/claude-501/s/516558173366/scratchpad/acc9/a/work/user-messages.md`. Conversations: `/private/tmp/claude-501/s/516558173366/scratchpad/acc9/a/work/conversations.md`. Lookup output: `find-*.txt` in the same folder. Check script: `/private/tmp/claude-501/s/516558173366/scratchpad/acc9/a/work/verify.py`.

Last run of the check script: 173 rows, each with one of the three marks; no pointer without a target; shares 100 in each of the five outfits; 90 tags, all 確認; none of 代表色, 標示色, 可省略, 畫風, comments left.

Limits of the trial: the files were written to disk once, not first shown and then saved, and both T1 outfits were written together. So the question before saving and "earlier outfit untouched" were not observed as separate steps. The user messages were written before the lookups (`/private/tmp/claude-501/s/516558173366/scratchpad/acc9/a/user-messages.md`; the file in `work/` is a later copy). One large shell command that should have written the character files was denied once, because the safety hook timed out; the files were then written with the Write tool.

#### Per row

| Row | Verdict | Seen | For the user |
|---|---|---|---|
| 1 | works | One message gave a full file in all four trials: build, face, hair, clothes, colours. Saving after a yes was not observed as a separate step | 只說一句想法，就能得到包含體型、臉、髮型、服裝和配色的完整設定。 |
| 2 | works | 173 of 173 rows carry exactly one mark; T1 瞳色 is 還沒決定; details added to the user's rows carry a note | 每一項都標明是你決定的、AI 補的，還是還沒決定。 |
| 4 | works | One impression per file, each with two or three pointers to visible features | 印象旁邊都寫了看得見的特徵。 |
| 5 | works | All four habits in all four files, possible at the same time | 平常的站姿、視線、表情和手的動作都有記錄。 |
| 6 | works | Hair, eye and skin colour in all files (T1 eye colour open at the user's wish); marks and accessories with place, side, count; 沒有 where there is none | 髮色、瞳色、膚色，以及痣、傷疤和配件的位置、左右、數量都有寫。 |
| 16 | works | Each file has two or three features that hold without the clothes, or on accessories worn in every outfit | 每個角色都有能和別人區分的特徵。 |
| 17 | works | State written for the notch, burn lines, mole, freckles, tan line and four accessories | 傷疤、痣和曬痕都寫了現在的樣子。 |
| 18 | works | Upper and lower rows apart in T1, T2, T4; T1 waistcoat in its own upper row; T3 one-piece without invented lower garment | 上半身和下半身分開記錄，連身衣物自成一項。 |
| 22 | works | Filled in and marked in T1, T2; derived from the look in T4, look unchanged; section absent in T3; T1 description has no story | 背景由 AI 補上並標明，不要時整段留空，也不會出現在畫圖用的描述裡。 |
| 23 | works | Pattern and shares in five outfits, each 100; near colours grouped; T3 keeps 40:40:20 with 「頭髮不計入」; T1 green and salmon visible in both outfits | 每套服裝都有配色組合和比例，你給的比例照用，認人的顏色每套都看得到。 |
| 24 | works | No pointer without a target, no feature in full twice. 常用色 and the colour tables name colours again in short, as defined | 同一個特徵只完整寫一次，其他地方只寫短名稱和位置。 |
| 26 | works | The skill's test finds a full definition, purpose included, for every field; every row of the four files was compared, results below | 每個欄位都有定義，寫明用途、放什麼、不放什麼和怎麼寫。 |

角色標示色: absent and unmentioned in all four trials. 代表色: only at `SKILL.md:101`, as a word that a user may say; in no file, field or definition.

#### Row 26: rows compared with their definitions

First version of my own text broke or stretched a definition here; corrected in the files:

| File, row | Problem | Correction |
|---|---|---|
| 溫以岡, 一件往事 | The event caused no visible feature | Event replaced; it now explains the glasses cord |
| 溫以岡, 印象 | Pointer said "looking down", the stance only leans | Pointer renamed |
| 朗希爾, 重點色 | Black iron keys do not draw the eye | Moved to the dark group of the main colour |
| 朗希爾, 平常的穿法 | Gave the side of an accessory again | Pointers |
| 鴨居凪, 剪影 | Did not say what is uneven | Reworded |
| 鴨居凪, 常用色 | Marked 你決定的, but the user gave the colours of one outfit | AI 補的 with a note |

Still stretched in the finished files:

- 朗希爾, 固定配件（鑰匙）, 數量: two numbers in one cell (one ring, four keys).
- 林向洋, 副色 深褐：頭髮, and 朗希爾, 副色 灰白：頭髮: 5 to 6% of hair neither supports the main colour nor draws the eye.
- 林向洋, 特徵 3: two features in one row.
- 林向洋, 在外觀上留下什麼: marked 你決定的 because the features are the user's, though the link to the story is the AI's.

All other rows fit.

Did the purposes change a choice? Yes, three times: 一件往事 ("gives one unusual feature a cause") made me replace the event in T1; 重點色 ("leads the eye to what should be noticed first") made me move the keys in T2; 特徵 1 ("what every picture and new outfit must keep in sight") made me put the T1 colours on glasses and cord, not only on clothes.

#### Defects and unclear places

All minor; none important. Paths are under `plugin/skills/character-design/`.

1. `references/fields.md:190-191`: no role fits a small neutral area, such as 5% of hair, that neither supports the main colour nor draws the eye. It must count (`references/colour.md:47`), so the AI has to guess.
2. `references/fields.md:174`, `:18`: always barefoot has no home of its own. It lasts across outfits, but 鞋子 belongs to one outfit and 固定配件 holds only things worn or carried. I used 鞋子 plus 不能改.
3. `SKILL.md:87-91` with `references/fields.md:33`: a trait from the user and traits from the AI under 個性. One rule gives one row with a note, the other says to make two rows. I used one row.
4. `SKILL.md:89` : when the user says "always two things, you choose which", it is not said whose mark the row has. I used AI 補的 with a note.
5. `references/fields.md:48`: 「個性很冷淡」 also stands under 印象, but the mark of that second row is not said. I used 你決定的.
6. `references/fields.md:90`, `:127`: lids at rest belong to 眼型, and lids also to 表情. It is not said which holds a lasting squint. I used 表情.
7. `references/fields.md:153`: colours that the user gave for one outfit; it is not said whether they decide 常用色 too.
8. `references/fields.md:170`, `:173`: an open shirt over a tank top can be a layer of the top or outerwear; the text decides by whether it is taken off, which the user rarely says.
9. `templates/character-file.md:7`: "Delete unused rows and sections marked 可省略" can be read as allowing only marked rows to go; 可以改 has no such mark. I deleted it when only 不能改 was used.

## Tester B, at 9acd349

### Evidence, Tester B, commit 9acd349
Clean clone: b/repo (git clone, checked out 9acd349). Setup check: the skill's files are readable and `bin/ekotoba` runs (find, show, check) in the clone.
Method: user messages fixed first (user-messages.md); looks decided before lookup (work/decisions-before-lookup.md); files made by work/gen.py; conversations in work/conversations.md.
Limits: one agent played both user and AI. Lookups were really run, but batched for all characters after the looks were fixed, not turn by turn; the "written at once" steps of C are shown in the conversation, only the early and the final file exist.
Mechanical check: no dangling pointer, shares total 100, every row has one of the three marks, no field 代表色 in any file or the template (only SKILL.md:101 has the word, for the question).

#### Row 3 - works
Tried C (detailed, 19 user turns) and E. Seen: every AI message holds one question; 不知道 twice, each time three directions that differ in more than colour or hair; 你決定 marked AI 補的; skipped rows 還沒決定 in C-early-save.md, later filled and named after 其他都你決定.
User sentence: 慢慢討論時一次只問一題，說「不知道」會得到三個明顯不同的方向。
#### Row 7 - works
Tried A: rain, sadness of the moment, low angle. None is in 巫秀簪.md; the reply says they are for planning the picture.
User sentence: 雨、當下的傷心和低角度沒有寫進設定，AI 有說留到規劃那張圖時處理。
#### Row 8 - works
Tried B, quick, four habits at once with a mixed usual expression, plus a second mix. Usual: 開心＋生氣，以開心為主, mouth happy and brows angry, stays under 平常的習慣; 笑著流眼淚 stands under 混合表情 with the emotion in each part. Neither was corrected. Crossed arms and the turning key fit together (left hand outside).
User sentence: 「嘴巴笑、眉毛生氣」被當成刻意的表情，並寫明混合了哪些情緒、由哪個部位表現。
#### Row 9 - works
Tried: `find` with several phrasings, a second round for what was missing, `check` once per character on 25+23+27+22 tags, later 2 more. All 確認 except hiking_boots 找不到, which was dropped and boots used as 只是相近. Files show 已確認, 只是相近 (with the part) and 找不到. In a second clone with visual-lexicon moved out, the command does not exist; D has every lookup row 未確認, no tag, and the reason. Early save: decided rows 未確認.
User sentence: 標籤都查過並標明結果；查詞功能拿掉時，角色照樣完成，全部標成未確認。
#### Row 15 - works
Tried A (all three missing: one message asks only these), G (asks gender, era and age), C (only era asked). 年代你決定 was marked AI 補的.
User sentence: 推不出年齡、性別或年代時會先問，快速做法也一樣。
#### Row 19 - works
Tried A with 水彩風: not in the file; the reply says it is chosen when the prompt is written.
User sentence: 水彩風沒有寫進設定，AI 說寫提示詞時再選。
#### Row 25 - works (my share; edits and pictures are Tester C's)
B: dialogue-box colour asked: two proposals with reasons, row absent until 你決定, then AI 補的, differs from the body colours without being called an error. D: 成員色 with two colours, chosen group 你決定的. E: 代表色用藍色 gave one question; the answer 身上的 went to 辨識特徵 and 常用色, the branch 名字和介面用的 to 角色標示色. F: 代表色是紅髮 gave no question. A and C: never mentioned, no row and no word about it. Copyable description of B: a search found no 銅鏽綠, 標示色, percentage or story.
User sentence: 角色標示色只在你提到遊戲、團體或要求時出現，可以是兩個顏色，也不會寫進產圖描述。
#### Flow A - works
Quick clear (B), quick missing (A), agree to save (A), save early and go on (C), not saved (E, F), detailed (C, E), background quick (A, B), look first (F), 不要背景 (D), no idea (G), stop early (E), 長外套 made more exact with the user's mark kept (A), taken name (F, 巫秀簪.md not touched), own shares (D, 65:35 你決定的), character colour (B, D), unclear colour (E), one-picture content and style (A), no lookup (D), unwritable folder (D: really refused, Permission denied, whole text given), no sheet offered anywhere. Not tried here: existing file, only trying, new outfit (Tester C), sheet requested (Tester D).
User sentence: 從一句話、慢慢談、先存到中途停止，各種對話都得到預期的結果。

#### Unclear places, all minor; no defect found
1. SKILL.md, detailed table 「其他都你決定」 "go on as in the quick way" (show, ask to save) against Show and save step 2 "write each later answer at once": after an early save it is not said whether the completed rest is written at once or shown and asked first. I showed and asked.
2. fields.md:57 印象 needs pointers "never empty", but in the detailed way the impression is settled before face, body and habits. On an early save I had to use the one feature that already existed. The same order makes 在外觀上留下什麼 decide a feature before its part is discussed.
3. SKILL.md "A row of pointers has the mark of the features it names": unclear when the pointed row has the user's mark but the pointed detail is an AI note (F: 髮型 你決定的, the tucked side AI 補的). I marked it AI 補的.
4. fields.md:125 and 128: crossed arms are "arms at rest" (站姿) and also what the hands do. I first put them under 手的習慣動作 and moved them after rereading.
5. My first draft also gave pointer rows to the user's features the mark AI 補的 (F 特徵 2, 3; B 在外觀上留下什麼); corrected on the check. The rule is there, but easy to miss.

## Tester C, at 9acd349

### Tester C evidence, commit 9acd349

Setup: `git clone` into `c/copy`, checked out at 9acd349, clean. `visual-lexicon/bin/ekotoba` runs there without installation.
Method: user messages fixed first (`c/work/user-messages.md`). The tester played both the user and the AI, so this shows that the text can be followed to the right result, not how often another AI does so.
One character, 岑禾. Conversation: `c/work/conversation.md`. File after each step: `c/work/versions/*.md`; diff per step: `c/work/versions/*--*.diff`; all output: `c/work/steps.log`. Final file: `c/work/user/characters/岑禾.md`.
`work/edit.py` applies each step as exact replacements that must match once. The first pass was replayed once after I corrected my own outfit text (scarf "left ashore" did not match "hidden").

#### Row 10: works
Tried, on the saved file, with the lines that changed:
- hair shorter: only 髮型; 短髮 stays 你決定的, exact length AI 補的.
- impression 疏離 to 可靠: 印象, 視線, 表情. 個性 keeps 疏離 and the AI asks about it. The user's side stance stays, only its pointer goes.
- eye colour: only 瞳色.
- scar from right to left hand (pointed to from two places): 傷疤 and 一件往事, which would contradict it. Pointers unchanged, their short name still fits.
- hair colour (identifying): 髮色, 特徵 1, 常用色, 重點色 of the outfit. Nothing else.
- impression 俐落 to 慵懶: 印象 and 手的習慣動作.
- brows thicker, after a picture was approved: only 平常的眉型, with the notice that the picture may no longer match.
Every other line is identical in the diffs. All 35 tags of the final file give 確認 in `check`.
User sentence: 要求修改時，只有你說的項目和直接矛盾的地方會變，其他文字一字不差。

#### Row 11: works
- 休假市場服: pattern "one colour with a point" (工作服 has three roles), hair and scarf visible, shares 100.
- 船底檢查潛水裝: hides hair and scarf at the user's request, reason written under 配色組合.
- Both were shown first and written after 「好，加進去」. After each, the old file text is an exact prefix of the new one (asserted in `edit.py`).
User sentence: 新增兩套服裝後，原本的服裝和角色設定都原樣保留。

#### Row 20: partly
No real image tool was used. SIMULATED: a blank grey PNG stood for the tool's result. The order was followed: quota notice, one front view, "cannot see it, please compare", nothing entered before approval, then 參考圖 with path and outfit. Not tried: a real picture, comparing it with the settings, a tool that fails.
User sentence: 產圖的步驟走得通，但這次沒有真的產圖工具，所以沒有看到真正的圖。

#### Row 21: works
Tried with no tool for 休假市場服: the AI says 「這裡沒有產圖工具」 and gives one paragraph, `c/work/picture-description-market.md`.
User sentence: 沒有產圖工具時會直接說明，並給一段可以複製的角色描述。

#### Row 25 (edits and pictures only): works
Changing 角色標示色 from grey-purple to mint changed one line. Neither description holds it (searched for both colours and 標示).
User sentence: 角色標示色可以單獨修改，也不會出現在給產圖用的描述裡。

#### Flow B (saved character, outfits, pictures): works, except the real picture (row 20)
Both descriptions: front view overrides the side stance and the user is told; each colour is tied to its garment; no percentage, no story (searched for %, 弟弟, 租屋, 纜繩, 基隆). No field 代表色 in the final file.
User sentence: 修改、加服裝和要求看圖的流程都走得通，只差真正產圖沒有試到。

#### Defects and unclear places
1. minor, `plugin/skills/character-design/references/fields.md:177` with `SKILL.md:71`: the four habits must be possible in each outfit, but no field holds a habit that one outfit makes impossible. The dive suit covers the scarf knot that the hand hooks. I wrote the substitute under 這套的髮型、妝容與固定配件, which stretches its definition; changing 手的習慣動作 would have changed the character's own settings.
2. minor, `references/fields.md:48`: when a word the user calls 個性 is also put under 印象, the mark of the 印象 row is not settled. I used 你決定的.

## Tester D, at 9acd349

### Tester D evidence

Tried on commit 9acd349, in a fresh clone (`d/repo`). The clone was clean at the end and the repository HEAD was still 9acd349. The skill loads from its files; the lookup command runs with system Python.
I played both the user and the AI, so the conversations show what the text leads to, not an independent user's reaction.

#### Row 12: works

- Tried: compared every method file with dc91e26 and with d61f4c3. `concept.md` is unchanged; the other six changed. Every changed section has a page, a URL or `[own suggestion]`.
- Ran only the source, definition, manifest and instruction tests in `tests/test_character_design.py`: 10 passed.
- Opened the web sources of the changed claims in `colour.md`:
  - Schloss & Palmer PDF, p.1063-1064 (text in `pdf/p.txt`, lines 46-67): Munsell's rule gives stronger colours less space; Granger, and Morriss and colleagues, found results in line with it. Supports "strong, saturated colours usually balance better in small areas". The new text dropped the words about Munsell and experiments, which were also correct.
  - insideoutstyleblog 43301: gives 80/20 for two colours. baila 64218: gives white and black 7:3 and, for 5:5, a clear contrast. Neither says "a contrast that still has a lead", so the new `[own suggestion]` mark on that effect is right.
- Not checked: the book pages, because I do not have the books. The changes do not alter a claim that cites a book. Web sources of unchanged claims were not reopened.
- For the user: 每個改過的做法都附有出處，或標明是自訂的建議；改過說法的網頁來源也支持內容，書本頁碼這次無法翻書核對。

#### Row 13: works

- Tried: two characters, each designed, saved, then a sheet requested (`conversations.md`, `characters/`). No sheet was mentioned before the request; "A sheet for an illustrator" in SKILL.md forbids it.
- 羅芷青 (identifying colour 芥末黃): the sheet has the row for the identifying colour.
- 方啟川 (no identifying colour): that row was deleted, no colour was forced; the ears have a place, and the new row for this outfit holds the ring and tan line hidden by gloves.
- For the user: 沒要求時不會提到設定圖；要求後，有辨識顏色和沒有辨識顏色的角色都拿到了完整規格。

#### Row 14: works

- `git diff dc91e26 9acd349 -- plugin/skills/visual-lexicon` is empty.
- Tried search, find, show, check, styles, styles --group, design, sources, --json, --domain visual-creators, an unknown word (exit 1 with a clear message), and a copy of the folder on its own. All answered as documented.
- Ran the five command test files (search, styles, design, creators, entry): 167 passed. These belong to the automated test suite, which runs before the change is accepted and blocks it on failure.
- For the user: 查詞功能的檔案完全沒有改動，實際試過的查詢也都正常。

#### Row 26, independent cold read: works, with small unclear places

- Every field and column of the template has a purpose, what it holds, what it does not hold and how to write it (read in full; the definition test passed).
- The template could be filled for two characters. The purposes changed two choices: 剪影 ("seen from behind") made me name the ears in the outline; 左右 and 數量 made me state both wrists for the tan line.
- My own first drafts broke rules that the text does state: two rows named 常用色 (fields.md:8), and — instead of a result for a decided outfit row (SKILL.md:149). I corrected both. The two 個性 rows still share a name; I left them, because nothing points to them.
- For the user: 每個欄位都有用途、放什麼、不放什麼和寫法，照著能填完角色檔；只有少數細節需要自己判斷。

##### Had to guess, or contradicts (all minor)

1. fields.md:37 and SKILL.md:67 want one or two sentences in every 背景 cell; fields.md:43 wants pointers in 在外觀上留下什麼.
2. fields.md:110 against :170: a garment that is always worn, such as 「總是穿芥末黃的襯衫」, fits both 固定配件 ("worn in every outfit") and 上半身. I chose 上半身 plus 常用色.
3. fields.md:190-191: a small colour that neither supports the main one nor draws the eye, such as brown shoes, has no clear role. I used 副色.
4. SKILL.md:149 lists the rows without a lookup, but not a mark row that says 沒有. fields.md:20 allows — if there is nothing to look up. I wrote —.
5. fields.md:8: unclear whether the naming rule also covers two rows of 個性 or 副色. I left those names alike.

##### Rules lost since dc91e26

None found. I compared each removed obligation of SKILL.md, the template comments and the method files, with extra care for 2a745bc, 2340e85 and 9acd349. Each still stands in SKILL.md, the template or fields.md, or was replaced on purpose:
- added details no longer get their own row; a note in the same row marks them;
- 角色標示色 no longer has a lookup;
- 常用色 may now point to the hair colour;
- `find` lost "one gesture" and "one kind of collar" as examples, not the rule.

No field 代表色 exists. The word stands once in this skill, at SKILL.md:101, as a word to ask about.

#### Not a product defect

The command guard blocked one command for a redirect to a variable path, and timed out on one very long command. I used literal paths and the file-writing tool after that.
