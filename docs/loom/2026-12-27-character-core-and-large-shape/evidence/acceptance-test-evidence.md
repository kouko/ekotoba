# Core and large shape in character-design — acceptance test evidence

Tried on 2026-12-27, in a clean copy of the project at f3ce1f6.

The conversations took place at 2259225, 47f9e09 and 53bf319; at f3ce1f6 only the confirmation in the last section was run.

First run at 2259225 by testers A to D: rows 1 to 13 `works`, row 14 `partly` (concept.md:91-99 had no source or mark).
Fixed in 47f9e09. Testers E and F, who had touched neither the change nor the first run, tried the affected rows again.
The branch was then rebased onto e58c3be (#9, hairstyle words): 47f9e09 became 4051bf3 and 2259225 became 8bbc4dd, with
character-design byte-identical. Tester G tried a complete character at 53bf319 and judged for every row whether #9 could change it.
The complete package suite passed at all three commits (`uv run pytest`, through `package-tests`). Paths under
`/private/tmp/` in the reports below point to temporary files that are not kept.

## 1. 只給一句角色想法時，角色設定會寫出人物核心：想要什麼、堅持什麼、遇到衝突怎麼做。
- Evidence: the row's entry in the reports below, tester A, B; again E, G.

## 2. 快速做法會顯示一個完整的角色，並各用一句話列出另外兩個大形狀明顯不同的方向；使用者可以改選。
- Evidence: the row's entry in the reports below, tester A, C; again F, G.

## 3. 詳細做法會讓使用者從三個大形狀明顯不同的方向中選擇、混合，或請 AI 決定。
- Evidence: the row's entry in the reports below, tester B; again F.

## 4. 三個方向的差別包含身體、頭髮或衣服的整體形狀，不是只換顏色、小配件或表情。
- Evidence: the row's entry in the reports below, tester A, B; again G.

## 5. 角色設定的「剪影」寫出哪裡寬、哪裡窄和頭髮的形狀；每套服裝另外寫出「整套輪廓」。
- Evidence: the row's entry in the reports below, tester A, C; again G.

## 6. 第一個辨識特徵在縮小的全身圖裡也看得出來，不是只有小髮夾這類細節。
- Evidence: the row's entry in the reports below, tester A; again G.

## 7. 換上和別人相同的白襯衫後，角色設定裡仍有髮型和長相的特徵可以認出角色。
- Evidence: the row's entry in the reports below, tester A; again E, G.

## 8. 只看臉時，角色設定裡至少有一個臉部特徵可以認出角色，而且不是只靠表情。
- Evidence: the row's entry in the reports below, tester A; again G.

## 9. 使用者已經決定的外觀不會因為比較方向或辨識檢查而改變；無法通過時，會說明原因並提出建議。
- Evidence: the row's entry in the reports below, tester B; again E.

## 10. 使用者要的是路人或刻意樸素的角色時，不會提出三個方向，也不會為了辨識而增加特徵。
- Evidence: the row's entry in the reports below, tester B; again E.

## 11. 存好的檔案只有選定的方向，沒有其他方向的內容。
- Evidence: the row's entry in the reports below, tester C; again F, G.

## 12. 給產圖用的描述先寫整體形狀再寫細節，而且沒有人物核心的內容。
- Evidence: the row's entry in the reports below, tester C; again F, G.

## 13. 沒有人物核心和整套輪廓的舊角色設定檔仍可讀取和修改，沒有要求的部分不變。
- Evidence: the row's entry in the reports below, tester C; again F, G.

## 14. 新增的做法都附有書名和頁碼或網址；沒有來源的標明是自訂的建議。
- Evidence: the row's entry in the reports below, tester D; again E.

## UI flows
- 1, 2: A, F. 3: B, F. 4, 5: A, only as far as the directions. 6, 7: B, E. 8, 9: C, F. 10: C, F. 11: C. 12: C, F, text only.

## Re-run on 2026-12-27, at 47f9e09 and 53bf319
- 1: re-tested — see tester E, G
- 2: re-tested — see tester F, G
- 3: re-tested — see tester F
- 4: re-tested — see tester G
- 5: re-tested — see tester G
- 6: re-tested — see tester G
- 7: re-tested — see tester E, G
- 8: re-tested — see tester G
- 9: re-tested — see tester E
- 10: re-tested — see tester E
- 11: re-tested — see tester F, G
- 12: re-tested — see tester F, G
- 13: re-tested — see tester F, G
- 14: re-tested — see tester E

## Tester A, at 2259225

### Tester A evidence, commit 2259225, quick way

Clean clone: `A/copy`, checked out at 2259225, unchanged at the end. Setup: `claude plugin validate` passes for the marketplace and the plugin (one warning, no version); the plugin was not installed. The lookup command runs.
Full suite not run. The tests check the text of the files, not a conversation, so every row was tried by hand.

Files in `/private/tmp/claude-501/s/516558173366/scratchpad/acc10/A/`:
- `messages.md` user messages, fixed before the method files were read
- `conv/T1.md` 「女高中生，其他你決定」, complete, then 「改選第二個」, complete
- `conv/T2.md` tugboat captain, complete
- `conv/T3.md` 「普通的女高中生」, complete
- `conv/T4-T5-step2.md` one part given / whole shape given, to step 2
- `lk1.txt` to `lk4.txt` lookups, `check.txt` tag check

Limits: the tester played the AI and had read the Acceptance lines first, so the result may be better than that of an unaware agent. One run per message. All recognition judgements are from text; no picture was made.

A correction after writing: in T1 the face line named the eyes, but 特徵 2 had no pointer to 眼型, which concept.md requires. This was the tester's slip, not a gap in the skill; the pointer was added in both versions.

#### Row 1 (shared) — works
Tried: T1, T2, T3 complete; T4, T5 to step 2.
Seen: all five have the three core parts as concrete sentences with an action in the conflict. The five cores belong to different people. T3 was not taken as plain: SKILL.md says 「普通」 on life or role is not plain.
User: 只給一句想法時，五個角色都寫出了想要什麼、堅持什麼和遇到衝突怎麼做。

#### Row 2 (shared) — works
Tried: T1, T2, T3 complete, then the switch in T1 before saving. T5 has a settled shape, so no directions are made, as the spec says.
Seen: one complete character, two others in one sentence each, and 「要改選、修改，還是存成檔案？」. After the switch the core and 「女高中生」 are the same, the whole outline is new, and the unused directions are listed. The switch after saving belongs to Tester C.
User: 每次都顯示一個完整角色和另外兩個方向各一句話，改選後也得到完整的新版本，人物核心不變。

#### Row 4 (shared) — works
Pairwise comparison, figure small and black:

| Set | 1 / 2 | 1 / 3 | 2 / 3 |
|---|---|---|---|
| T1: wide hair and box jacket over narrow skirt / narrow line with knee-long braid / tiny bun and cape widening to the calf | width at the top against none; short against tall | widest at the chin against widest at the hem | no widening against a broad hem |
| T2: broad block with hair slanting past one shoulder / tall pole, shaved head, coat to the ankles / low triangle, covered head, cape to the knee | width, length, hair mass | straight sides against sloping sides; hair mass | narrow and long against wide and low |
| T3: small round head, long neck, hem twice the shoulders / low and broad, two hair masses, short legs / diagonal, hair and hem longer on one side | hair mass, height, length | symmetrical against slanting | broad against slanting |
| T4, all with long straight black hair: tent / thin line / ball-shaped top on thin legs | hem width | wide at the hem against wide at the chest | none wide against round top; height |

No pair differs only in colour, small things or expression.
User: 四組的三個方向都在寬窄、頭髮份量、長度或斜度上明顯不同，不是只換顏色或小配件。

#### Row 5 (shared) — works
Seen: in all four complete settings 剪影 names a wide place, a narrow place and the form of the hair, and each outfit has 整套輪廓 with width, length and slant. T1 before and after the switch have different texts in both rows. Another outfit belongs to Tester C.
User: 四份完整設定都寫出身體和頭髮哪裡寬、哪裡窄，服裝也另外寫了整套輪廓。

#### Row 6 — works
Seen: 特徵 1 is triangular hair wider than the shoulders (T1); one braid to the knee on a narrow figure (T1 switched); grey-white hair slanting past the right shoulder (T2); round cropped hair above a fully bare long neck (T3). None is a small object; the pen, the whistle and the watch stand lower or are not listed.
Weakest: T3. A bowl cut alone is not rare; it sets her apart only together with the long bare neck, and the row names both.
User: 四個版本的第一個辨識特徵都是大片頭髮或整體外形，縮小後也應該看得出來。

#### Row 7 — works
Seen: with the same white shirt there remain, in this order, the triangular hair and block brows; the knee-long braid, bare forehead and block brows; the slanting hair and unequal eyes; the round hair and wide-set eyes. All are written in 臉與頭髮, and none depends on clothes.
User: 換上相同的白襯衫後，四個版本都還有髮型和長相可以認出角色。

#### Row 8 — works
Seen, at rest: brows that are thick blocks ending above the middle of the eye, with a flat upper edge of the eye (T1, both versions); left eye half as open as the right, deep wrinkles on one side only (T2); eyes one and a half eye widths apart, brows far above them (T3). None is an expression, and each is unusual among people of the same age and role.
User: 只看臉時，每個角色都有一個不靠表情的特徵可以辨認，例如一大一小的眼睛或分得很開的眼睛。

#### Defects
No important defect found.

#### Unclear places (all minor)
1. `plugin/skills/character-design/SKILL.md:208` After a switch, the core and what the user decided stay, and work restarts from the details. It does not say whether what the AI added earlier, such as name, background and face, should stay where it still fits. I kept name, past event, brows and eyes and changed the rest. Another agent could return a person with another name and life.
2. `plugin/skills/character-design/SKILL.md:172` 剪影 and 整套輪廓 must be looked up. For 剪影 the dataset had only words for the hair, so in all four versions its result is 只是相近 and mostly repeats a word of 髮型.
3. `plugin/skills/character-design/references/concept.md:99` "Take the one that shows the core most clearly" gives no way to compare. In T2 and T4 more than one direction showed it about equally, and the choice was a guess.

## Tester B, at 2259225

### Tester B evidence — detailed way and limits

Tested commit: 2259225 (clean clone in /private/tmp/claude-501/s/516558173366/scratchpad/acc10/B/repo, no changes made there).
Setup: `claude plugin validate repo/plugin` passed with warnings; the bundled `ekotoba` command ran from the clone. The plugin was not installed into Claude Code; the skill text was read and followed by hand.
No package suite and no test file was run by this tester.

Limits of this evidence: one tester played both user and AI, after reading the acceptance lines. The user messages were fixed first, so they do not react to surprises. Whether the features set a character apart is a judgement from text. No picture was made and nothing was saved to `characters/`.

Files (all in /private/tmp/claude-501/s/516558173366/scratchpad/acc10/B/):
- user_messages.md: fixed user messages, written before any AI turn
- directions.md: cores and all 15 directions, written before the first lookup
- conversations.md: the seven conversations
- out/D1, D2, D3, N1, N2, P1, P2 `.settings.md`: the complete settings
- src_all.txt, render.py, verify.py: source rows, renderer, mechanical check (pointers, shares, sections)

#### Row 1 — core is written: works
Tried: D1, D2, D3, N1, N2, each from one sentence. All five settings have 人物核心 with 想要什麼, 堅持什麼 and 遇到衝突怎麼做, each a concrete sentence; the conflict row is a visible action. The detailed way asked them one at a time before the look. 「不知道」 led to three different answers; 「你決定」 was marked AI 補的 and the user's own answers 你決定的. D3 asked for no background: no 背景 section, core kept, no past event elsewhere.
User sentence: 五個只用一句話開頭的角色都寫出了想要什麼、堅持什麼和遇到衝突怎麼做；不要背景的那個也有。

#### Row 3 — detailed way, choose, mix, or 你決定: works
Tried: D1 chose the second; D2 took body and hair of the first with the clothes of the third; D3 said 「你決定」. Each was offered three directions in words after the core.
Seen: D1's stated shape is marked 你決定的 and the added length and colour AI 補的. D2 joins a square body and flat-top with a flared cape; the join is marked AI 補的 in 整套輪廓. D3's direction is AI 補的 with a reason from the core.
User sentence: 詳細做法三次都先給三個形狀不同的方向，選一個、混合兩個和交給 AI 決定都能做完。

#### Row 4 — directions differ in large shape: works
Tried: 15 directions in five sets, compared pairwise (directions.md, "Pairs").
Seen: every pair differs in at least one of width, narrowness, hair mass, length or slant. Closest pair: N2 1-3 (widest at the shoulders with a side braid, against widest at a round head with an ankle-length straight apron); still clear by hair mass and length. No pair rests on colour, small things or expression.
Observation: a narrow straight column is in all five sets, and a block or bell in three (D2, N1, N2). See defect 3.
User sentence: 五組方向兩兩比較，寬窄、頭髮的份量、長度或斜度都明顯不同，不是只換顏色或小配件。

#### Row 9 — user's look stays, reason and suggestion given: works
Tried N1: the user fixed the whole face as ordinary and forbade additions. All face values stay as given and are marked 你決定的. The face check is told as not met, with the reason (each part is the most common form) and a suggestion (change only the brows). Nothing was added to the face.
Tried N2: a small mole as most important. It stays 特徵 1, marked 你決定的. The small check is told as not met, with the reason and a suggestion (outline first, mole second); the outline stands in 特徵 2.
User sentence: 使用者指定的普通臉和小痣都原樣保留，沒通過的那一項有說明原因並提出改法。

#### Row 10 — plain characters stay plain: works
Tried P1 (「畫面裡的路人」) and P2 (「要很普通、不要顯眼」). Neither has 人物核心, directions or check lines. 特徵 1 is the ordinary short hair that is there anyway; there is no 特徵 2. One line says it was kept plain. P1's waiting for a bus was left out as belonging to one picture, and said so.
User sentence: 路人和「要很普通」的角色都沒有出現三個方向，也沒有為了好認而加特徵。

#### Defects and unclear places
None important.

1. minor — plugin/skills/character-design/references/concept.md:108 (with SKILL.md:91). The white-shirt check asks for "Hair and features of the face". It does not say whether hair alone meets it when the user's face is ordinary (N1). I took hair alone as enough and said that the face does not help. A strict reader would call it not met.
2. minor — references/fields.md:104 and concept.md:67. 髮型 always asks for "one irregular detail", and an impression whose features would fit anyone sends the AI back to step 1. Neither has an exception for a plain character, while SKILL.md:63 forbids features for recognition. I had to guess; P1 and P2 got a very small irregularity in the hair.
3. minor — references/concept.md:89 says "not from a fixed set of shapes", but nothing helps to notice a repeated set. My own five sets all contain a narrow column. This is one tester's habit in one session, so it may not occur in separate conversations.
4. minor — references/fields.md:97. Ears and nose get a row "only when they are distinctive". It is unclear where to write a user's decision that they are ordinary (N1). I added both rows so that the decision is not lost.

## Tester C, at 2259225

### Tester C evidence, commit 2259225 (22592254f145031f9e6b1ba72948eab680bcdf81)

Method: clean git clone in `C/repo`. The user messages were fixed first (`C/run/user-messages.md`). One tester played both sides, following SKILL.md and the files it names. Limit: one player and one run per situation; another AI may follow the text less closely.
Setup: `claude plugin validate plugin` passed with warnings. The lookup command ran from the clone. No repo tests were run: judging by their names, the tests of this skill check text and fields, not a conversation. No image tool was needed.
Everything is in `C/run/`: `conversations.md` holds the conversations, and the sheets shown or saved are separate files named there. `build.py` and `step.py` only write out text that I composed; they are not part of the product.

| Row | Verdict | Tried and seen |
|---|---|---|
| 2* | works (switching only) | Conversation 1. The first answer gave a complete character and two other directions, one sentence each. The user switched before saving and again after saving. The core, age, role, personality and earring stayed. Pairwise: A wide top, thin legs, shaved hair; B narrow top, wide hem at the calf, small bun; C narrow line, hair wider than the shoulders. |
| 5* | works (added outfits only) | 喜宴服 and 冬天蜂場 each have 整套輪廓 with wide places, narrow places, length and slant. Their directions also have a full 剪影. |
| 11 | works | Four saved states: saved-1 to saved-4. A search for direction names, check lines and key words of dropped directions found nothing in any of them. The B-to-C diff shows the old apron, boots and colours gone. After saving, the new direction was shown first; after 「先等等」 the file stayed as it was, and it was written after the yes. In conversation 2 the old directions were gone from the conversation: three new ones were offered, mixed, shown, then written after the yes. |
| 12 | works | Two copyable descriptions, one for an outfit with 整套輪廓 (conversation 1, U9) and one without (conversation 3, U4). After the framing words (front, full body, plain background) the overall shape comes first, then the details. Neither holds the core, the background story, percentages or 角色標示色. |
| 13 | works | `old-0-before.md` follows the 5ef0a74 template: no 人物核心, no 整套輪廓, old row 想要的東西或缺點. Haircut: 6 lines changed, all following from the haircut (印象, 特徵 1, 剪影, 髮型, 髮色, 固定配件). Winter outfit: 0 old lines changed or removed, only lines added. The old row stayed word for word, no core was added, and only the new outfit has 整套輪廓. |

For the user:
- 2：存檔前和存檔後都可以改選別的方向，她的核心和你已經決定的事都沒有變。
- 5：後來加的兩套衣服都寫了「整套輪廓」，說明哪裡寬、哪裡窄、多長。
- 11：存好的檔案只有選定的方向；存檔後改選時會先給你看，你同意才寫入。
- 12：可以複製的產圖描述先寫整體形狀再寫細節，也沒有人物核心的內容。
- 13：舊的角色檔可以讀取、改髮型和加衣服，沒有要求改的地方一字不變。

#### Defects and unclear places

No important finding.

1. minor, SKILL.md:241-243. After the body changed in conversation 2, I updated only the colours of 喜宴服. Its 整套輪廓 still says a narrow tube whose sleeve ends are the widest, although the shoulders are now broad. The rule "Other outfits change only where the new body or hair contradicts them" covers this, but does not name 整套輪廓 or 版型, so it is easy to miss. This is a lapse in my play. Close it by naming those two.
2. minor, SKILL.md:241. "For the outfit being discussed" does not say what to do in a new session when the file has several outfits and none is being discussed. Pictures have "Otherwise ask which" (line 258). I guessed the work outfit and said so.
3. minor, SKILL.md:106 and 208-209. In a new session, 你決定的 on 剪影, 髮型 or 整套輪廓 does not show whether it came from a direction now given up or from a separate decision of the user. I treated all of it as the old direction; a real user decision could be lost. Showing the result before writing lowers the risk.
4. minor, SKILL.md:236. The hair band could no longer be worn, so the whole row became 還沒決定. The user's own decision about the band and its colour lost its mark 你決定的, although only the place is open.
5. minor, SKILL.md:275. "Begin with the overall shape" does not say whether the framing words (front, full body) may stand before it. I put them first.

## Tester D, at 2259225

### Tester D: sources (row 14) and cold read

Tried on: commit 2259225, clean clone at /private/tmp/claude-501/s/516558173366/scratchpad/acc10/D/repo

#### Row 14: partly

For the user: 新增的做法幾乎都附了頁碼、網址或「自訂建議」標記，而且我逐一核對過，來源都真的這樣說；但有一小段「怎麼介紹和挑選三個方向」的做法沒有來源，也沒標明是自訂的。

Tried: read every changed line of `git diff 5ef0a74 2259225 -- plugin/skills/character-design`; viewed the scanned book pages; asked WebFetch for the verbatim Japanese passages of both added URLs (its extraction, not raw HTML; no refusal); ran `uv run --offline pytest -q tests/test_character_design.py`: 29 passed. That test asks only for one source per section, so it cannot find a single unmarked method. The complete suite was not run, as instructed.

| concept.md line | Claim | Source seen | Supported |
|---|---|---|---|
| 24 | 田中: look after personality and insistence; clothes and hair chosen by the character; not for everyone; avoids "unusual only outside" | Young Jump: 「性格やこだわりがわかってから外見を想像する」「そのキャラクターが選んで決めたもの」「誰にでも有効な方法ではない」「外見だけが特殊で内面が薄い…避けやすい」 | yes |
| 30 | Clothes, expression, movement, scars, objects show the story | p.42 (image p-044): 「衣服のディテール、表情、所作、傷やアイテム」 | yes |
| 84 | Basic shape before details | p.52 (p-054): 「まず基本となる形を押さえた上で、細部を加えて」 | yes |
| 84 | Clothes and large ornaments strengthen the outline; check it during work | p.54-55 (p-056, p-057): hat and large ribbon, jacket example, 「制作の途中でシルエットの確認を行いながら調整」 | yes |
| 84 | Alternative: other overall impression, still meets the request, not colour or hair only | p.106 (p-108): 「色違いや髪型だけの差分にせず、印象を大きく変えた」 and must not stray too far from the request | yes |
| 107 | Silhouette during design; three heads tall | p.55; Young Jump: 「3頭身にデフォルメしても誰かわかるようにする」 | yes |
| 108 | Same white shirt, some hard to tell apart, hair and face since then | p.138 (p-140): 「全員、同じ白シャツ」「見分けがつかない」「髪型と顔立ち」「衣装に頼らない設計」. The earlier "leave out the clothes" wording is corrected | yes |
| 111 | Present-day setting; hair, build, fringe, eyes instead of odd outlines; plain lids and lashes | Jump Rookie (橋本悠): 「現代が舞台…突飛なシルエットやパーツは利用できません」「髪型や体型のシルエット」「前髪や目の形」, long outer lash, straight upper lid. Brows are not mentioned, and the file marks brows as its own | yes |
| 24, 78, 84, 103, 109, 111, 113 | Remaining added methods | marked `[own suggestion]` | marked |
| costume.md 76 | Basic outline of the new outfit first | p.137 (p-139): 「はじめに基本となる着物のシルエットを描きます」 | yes |

The research note docs/loom/research/2026-12-27-namiki-book-source-check.md agrees with the pages for p.42, 52, 54-55, 106 and 138. It does not list p.137, which was checked only against the image.
fields.md declares itself a format without outside source (line 3); its changed rows define fields.

##### Defect

- important: concept.md:91-99. The table "Say for each direction" and the paragraph "take the one that shows the core most clearly. That a look is usual ... is no reason. Settle a mix into one look" have no source and no mark. The mark at line 84 covers only "the number three and the steps" (1-4). Before the change, the table cited p.106; that citation moved to line 84. Fix: add `[own suggestion]` to line 99 and to line 91.

#### Cold read

No direct contradiction that stops the work. Read by eye, not tried in conversations.

Minor:

1. SKILL.md:62-71. A plain character skips step 1, which now also holds "If they want no background, ... put no past event or life story in another section". At 5ef0a74 this applied to everyone. fields.md:49 still removes the section, but the ban on moving the past elsewhere is lost for plain characters. Fix: move the sentence out of step 1.
2. fields.md:56 and SKILL.md:233. Earlier files can hold the row 想要的東西或缺點. It now has no definition, and nothing says what to do when the user changes what the character wants in such a file: change that row, or create 人物核心. The reader must guess. Fix: one sentence in SKILL.md:233.
3. SKILL.md:50 with 76. In the detailed way, 「不知道」 to the three directions leads to "offer several different answers" again, and nothing ends the loop. Guess: treat it as 「你決定」 or offer three new ones.
4. SKILL.md:233-242. When another direction is made for an earlier file, it is not said outright that the remade outfit gets 整套輪廓. fields.md:182 ("made or added now") suggests yes.
5. SKILL.md:211. "as in step 2 there" is far from what "there" means ("Make the settings").
6. concept.md:107. The rule in the column "What must carry it" (特徵 1, or an area of colour that lasts) is the plugin's own, but the Source column names only the two sources of the check. Line 103 marks only the comparison and judging from text.
7. templates/artist-sheet.md:29 lists 體型、頭身比例、剪影 but not 整套輪廓. The spec keeps the sheet as it is; noted only.

Before the change, not counted: artist-sheet.md:43 cites p.80, 85 for recognising the character when small; the research note says p.85 is about the readability of a whole illustration.

Obligations of 5ef0a74 found again: look before lookup, left-out items told, save question with path, user's marks, minors, distinctness check (now three checks), pointers under 辨識特徵, no picture from 背景. Lost: only item 1.

## Tester E, at 47f9e09

### Tester E evidence: re-test of rows 1, 7, 9, 10, 14

Tested commit: 47f9e09c2ebc3135ff3d4085923050742ffe6c81, clean clone in /private/tmp/claude-501/s/516558173366/scratchpad/acc10/E/clone (no files changed there).
Setup: `claude plugin validate ./plugin` passed with warnings; the bundled `ekotoba` command ran from the clone. The plugin was not installed into Claude Code; the skill text was read and followed by hand. No test and no suite was run.

Order: user-messages.md was written first, then the lookups and the three conversations. The intent, the earlier evidence and the fix diff were opened only after all three were saved. packet.md and retest.md were read before; they hint at what is judged. The spec and the plan were not opened.

Limits: one tester played user and AI. The conversations were first written down after the lookups, so the files do not prove that the look came before them. Whether a feature sets a character apart is a judgement from text. No picture was made; nothing was saved to `characters/`.

Files, all in /private/tmp/claude-501/s/516558173366/scratchpad/acc10/E/:
- user-messages.md
- conversation-a-librarian.md
- conversation-b-fixed-ordinary-face.md
- conversation-c-passerby-clerk.md
- look2.txt, look3.txt, look4.txt: part of the lookups; the others were printed only

A script checked pointers, the sum of the shares (100 in all three) and which sections exist.

#### Row 1: works
Tried a and b. Both have 人物核心 with all three rows, each a concrete sentence; the conflict row is an action that can be seen. In a the user wanted no background: the 背景 section is gone, the core stays, and no past event stands elsewhere.
User sentence: 圖書館員和洗衣店店員都寫出了想要什麼、堅持什麼和遇到衝突怎麼做；說不要背景的那位也有。

#### Row 7: works
Tried a: shoulder-wide triangular grey curls and short square-cut brows carry the white-shirt check; neither is clothing.
Tried b: the user fixed an ordinary face, so hair alone carries it: a bundle on one side, wider than a shoulder, with a slanted end. The new sentence in concept.md:108 settles this case; no guess was needed.
User sentence: 換上一樣的白襯衫後，圖書館員靠三角形捲髮和短方眉、洗衣店店員靠單側的大髮束，仍然認得出來。

#### Row 9: works, for the part tried
Tried b. Every face value the user gave is unchanged and marked 你決定的, and 不能改 points to them. The two other directions keep the face. The face check is told as not met, with the reason and one optional suggestion (a gap in one brow); nothing was added to the face.
Not tried again here: a user who names a mole as the most important feature. Tester B saw that work at 2259225.
User sentence: 你指定的普通臉完全沒有被改；只看臉不好認這件事有直接說明原因，也提出一個可以不採用的建議。

#### Row 10: works, for the part tried
Tried c. Age and gender were asked in one message, because they cannot be inferred. The result has no 人物核心, no 背景, no directions and no check lines. 特徵 1 is the ordinary short black hair that is there anyway; there is no 特徵 2 and no irregular detail in the hair. One line says that it was kept plain. The new wording settled both the core and the hair detail without a guess.
Not tried again here: 「要很普通、不要顯眼」. Tester B saw that work at 2259225.
User sentence: 便利商店的路人店員保持普通，沒有提出三個方向，也沒有為了好認而加特徵。

#### Row 14: works
Read every added line of `git diff 5ef0a74..47f9e09 -- plugin/skills/character-design`.
- concept.md:91 and :99, the passages Tester D found unmarked, now carry `[own suggestion]`. The column "What must carry it" is marked at line 103.
- The other added method passages in concept.md have a page, a URL or the mark. costume.md:76 stands under 双木樹 p.137.
- fields.md and the template define a format; fields.md:3 says that this needs no source. SKILL.md holds procedure and says that the method files give the sources. I did not count their sentences as unmarked methods.
- The page and URL citations in SKILL.md, concept.md and fields.md are the same set at 2259225 and 47f9e09 (extracted and hashed). Pages and URLs were not opened again; Tester D checked them at 2259225.
User sentence: 新增的做法都有頁碼、網址或「自訂建議」標記，上次缺標記的那一段已經補上。

#### Defects and unclear places
None important.
1. minor, plugin/skills/character-design/references/fields.md:97. Ears and nose get a row only when distinctive, and no row is defined for the mouth. A user's decision that nose and mouth are ordinary has no stated place. I put both into 臉型. Tester B reported the same for ears and nose; it is still open.
2. minor, plugin/skills/character-design/SKILL.md:67-69. The sentence on 「普通」 lists life, role and clothes, but not one part of the look, such as the face. In b I took "the face is ordinary" as not plain, which concept.md:108 supports.

#### My own slips in the conversations, not defects of the skill
- b: pointers say 「固定配件」 where the rows are named 「固定配件（棉被夾）」 and 「固定配件（眼鏡）」; fields.md asks for the whole name.
- b: the white-shirt line also names the hair clip, which is neither hair nor face; the hair carries the check without it.
- c: the note for 瞳色 says 「她的標籤」 about a man.
- c: `swept_bangs` was taken from the output of `find` and not run through `check`.

## Tester F, at 47f9e09

### Tester F evidence, commit 47f9e09 (47f9e09c2ebc3135ff3d4085923050742ffe6c81)

Method: clean `git clone` in `F/repo`, checked out at 47f9e09. The user messages were fixed first (`F/user-messages.md`). Conversations a, b and c were written before the intent, spec, Tester C's evidence and the fix diff were opened. Exception: `a/branch-mix.md`, added after the intent was read to cover "mix" in row 3.
Limit: one agent played both sides, one run per situation. Another AI may follow the text less closely. The recognition and shape judgements are from text; no picture was made.
Setup: `claude plugin validate plugin` passed with warnings; the lookup command ran from the clone. Clone and work tree are clean. No repo test and no suite was run: the rows are about conversations, which I tried by hand.
`F/verify.py` made the file checks below. The two switches were applied by scripts holding text that I composed (`a/switch.py`, `c/make.py`).

| Row | Verdict | Tried and seen |
|---|---|---|
| 2 | works | `c/conversation.md`, `c/1-shown-first.md`, `c/2-shown-switched.md`. 「高中男生，其他你決定」 gave a complete character without a question, and two others in one sentence each. Pairwise: low block, equal width, flat hair / tall thin line, hair ball wider than the shoulders / tent widening to below the knee, flat hair. Switched before saving: name, core, 背景, face, eyes, brows, hair colour, tan line, gaze, expression and hand habit are unchanged; build, 剪影, hair, stance, clothes and shares changed. The two directions not used are listed again. |
| 3 | works | `a/conversation-1.md`: three directions in words after the core. After the first 「不知道」 the same choice was put as three black shapes; after the second the AI said that it decides, gave the reason, and marked the shape AI 補的. `a/conversation-2.md`: the user picked one. `a/branch-mix.md`: a mix, only as far as the settled shape. 「你決定」 for the direction itself was not said by the user; the second 「不知道」 takes the same path. Pairwise: wide top and round hair mass / narrow top, wide hem / thin column with a long slanting braid. |
| 11 | works | `a/characters/許秀滿.md` after the first save, the added outfit and the switch: no names, lines or shapes of other directions, no check lines. New conversation: the AI asked which of the two outfits, offered three new directions, showed the whole result, and the file stayed identical until the yes. The written file equals the one shown. Core and 背景 word for word the same. The user's decisions stayed: orange, black hair with white, red cord, looks fierce. |
| 11, both outfits | works | Work outfit rebuilt, with 整套輪廓. In 喝喜酒 only 整套輪廓, the 版型 of trousers and jacket (padded shoulders gone, line follows the sloping shoulder), and the shares inside the black group changed. |
| 12 | works | `a/conversation-2.md`, part a3. Only 「正面，全身」 stands before the overall shape (small head, narrow shoulders, funnel to the calf); then the details. No core, no 背景 story, no percentages. What was left out (scar hidden by the hand, repeated tug) is told. |
| 13 | works | `b/0-earlier.md` follows the 5ef0a74 template: no 人物核心, no 整套輪廓, 想要的東西或缺點 filled by the user. `b/diffs.txt`: the want changed 3 lines (that row, the shop plan on the notebook, the hand habit that touches it); the colour changed 4 lines (apron, 常用色, 配色組合, 主色). All else word for word; no new field; the row stayed under 背景. |

File checks: colour shares add up to 100 in every outfit of a and c; no 還沒決定, 可省略 or comment left; all 64 tags used are 確認.

For the user:
- 2：只說「高中男生，其他你決定」就得到完整的角色和另外兩個方向；存檔前改選，名字、個性、背景和臉都還是同一個人。
- 3：可以從三個形狀差很多的方向裡選或混合；連說兩次「不知道」，AI 會直說由它決定並講理由，不會一直追問。
- 11：存好的檔案只有選定的方向；之後換方向會先問是哪一套衣服、先給你看，你同意才寫入，另一套也改到合身。
- 12：可以複製的描述先寫整個人的形狀，再寫細節，沒有人物核心的內容。
- 13：舊的角色檔可以直接改「想要的東西」和顏色，只動到相關的幾行，其他一字不變，也沒有多出新欄位。

#### Earlier unclear places, now closed by the fix
Which outfit in a new conversation; other outfits checked for 整套輪廓 and 版型; the view may stand before the overall shape; a second 「不知道」. Each was followed without a guess.

#### Unclear places left (no important finding)
1. minor, SKILL.md:50. When the question already came with three directions, the first 「不知道」 asks for "several clearly different answers": three new directions, or the same three put more simply? I did the second. Close it with half a sentence.
2. minor, SKILL.md:230 and 238. For a file without a core, only the row 想要的東西或缺點 is named. That objects and habits which showed the old want change too follows only from "a changed 背景 changes the features it explains". I applied that; naming it would be safer.
3. minor, SKILL.md:209-213. The user's orange was a note in the row of a coat that the new shape removed. It survived because 常用色 holds it too. A colour or detail decided only for a removed garment has no stated place to go. I also had to reword 「外衣」 to 「外衣或圍裙」 in a 你決定的 row.

## Tester G, at 53bf319

### Tester G: re-test after the trunk sync

Tested commit: 53bf319, clean clone in `G/clone`. The trial used only the clone's skill files and its `ekotoba` command.
The package suite was not run (the orchestrator runs it). No image was generated: recognition is judged from text.

Limits of this run:
- One tester played both user and AI, so it shows that the text leads to the result, not that every AI will follow it.
- The earlier briefs (`packet.md`, `retest.md`) were read before the trial. They name some row topics. The 14 Acceptance lines were read only after the character was saved.
- In the second reply of `conversation.md` the full settings are not repeated: they are those of the saved file.
- One combined shell command was refused once by a guard (heredoc plus an expanded command). It was not retried; files were then written with the edit tool.

#### 1. What changed

- `plugin/skills/character-design`: tree `ea2495f69a51341ab4b21f3f82202e1c8de3a563` at both 47f9e09 and 53bf319; `git diff --quiet` is clean. Byte-identical.
- #9 (5ef0a74..e58c3be), visual-lexicon `SKILL.md`: one line. A source that is a book is cited by title and page instead of URL and access date.
- Command output: `show` prints a book as page and ISBN, and says 「不收錄書籍原文」 where a book has no quote. `find`, `check`, `search` and `design` have no code change.
- Data (`G/hair_check.py`): 9812 -> 10328 entries, all 516 added ones in the hair file; no id lost; 7413 -> 7555 tags, none lost. So no tag in an older character file became invalid.

#### 2. Trial (`G/conversation.md`, `G/characters/簡禾.md`)

User: 「一個在夜市擺攤的年輕女生，其他你決定」 -> 「我改要第一個，頭髮很大的那個」 -> 「好，存吧」.
- First character: hair tied upright on the crown, triangle of very wide trousers. Two other directions: hair wider than the shoulders over a narrow column; a slanting figure with one long side braid.
- Switch before saving: name, core, background, face, brows, scar, gaze, expression and hand habit stayed. Hair, 剪影, 整套輪廓, clothes, shares, stance width and the place of the red cord changed, because the new shape contradicted them.

Hair lookups, new or newly described entries used:

| Detail | Entry | Result |
|---|---|---|
| Upright fountain-like tuft | 沖天辮 ek-011448 (new, no tag) | Exact fit. `topknot` is a wound bun and `high_ponytail` sits further back; both descriptions made that clear |
| No fringe | 無瀏海 ek-011378 (new, no tag) | Fits |
| Tuft too short for the tie | `loose_hair_strand` | Fits; its new description names hair too short to reach the tie |
| Hair widening downwards | Aライン ek-011188 `triangle-shaped_hair` (new) | Fits; no Chinese name |
| Small dense curls | 羊毛卷 ek-011497 (new, no tag) | Fits |
| Very large hair | `big_hair` | Fits |

#### 3. Tags and answers

- All 34 tags of the conversation and the file: `check` gives 確認 for each, exit 0.
- `show` on all 516 added entries: exit 0, no error output. `check` on the 141 added tags: exit 0.
- Ten further hair ideas (frizzy, buzz cut, half updo, streaks, bob, wolf cut, see-through fringe, low bun, claw clip, wet hair): a fitting entry was among the five shown each time. Unrelated hits such as `bubble_tea` for `bob` are the in-word matching that `SKILL.md` warns about.

#### 4. Rows

| Row | State | Verdict | Evidence or reason |
|---|---|---|---|
| 1 | re-tested | works | 人物核心 holds all three rows, one concrete sentence each, from a one-sentence idea |
| 2 | re-tested | works | Complete character, two others in one sentence each, switch done before saving |
| 3 | carried over | - | Directions are made and chosen before any lookup (steps 1-2), and the skill text is identical |
| 4 | re-tested | works | Pairwise: low triangle / wide hair over a column / slant. Width, hair mass and slant differ |
| 5 | re-tested | works | 剪影 and 整套輪廓 state wide, narrow, hair shape and length, before and after the switch |
| 6 | re-tested | works | 特徵 1 is the upright tuft, then the hair wider than the shoulders |
| 7 | re-tested | works | Hair, plus short thick brows cut off square |
| 8 | re-tested | works | The square-cut brows are a form of the face at rest, not an expression |
| 9 | carried over | - | Protected by rules of character-design ("a word never replaces what the user decided"), identical; #9 changes no such rule |
| 10 | carried over | - | A plain character skips directions and checks by rule before lookup; more hair words add no feature |
| 11 | re-tested | works | `grep` for the other directions, check lines, template comments and 還沒決定 in the saved file finds nothing |
| 12 | re-tested | works | `G/picture-description.md`: view, overall shape, details; no core or background. New hair words could enter it, so it was tried |
| 13 | re-tested | works | `G/old/`: file from the 5ef0a74 template, hair changed to ツイストパーマ (new entry). `diff` shows two rows, 髮型 and 剪影 (which said the hair lies flat); nothing added |
| 14 | carried over | - | Method files and citations are byte-identical; #9 does not touch them |

Row 13 used the unedited earlier file of tester F (`F/b/0-earlier.md`) as its start.

#### 5. Defects

None of severity important.

- Minor, `plugin/skills/visual-lexicon/data/visual-basics-hair.jsonl` (ek-011188, ek-011479): some new entries have only a Japanese name, so a Chinese character file shows 「Aライン」 or 「ツイストパーマ」. This follows the no-own-translation rule; the content column explains the look.
- Minor, `plugin/skills/character-design/SKILL.md` ("Look words up", last-column form): it does not say which name to write when an entry has no name in the conversation's language. The stored Japanese name was used.
- For the orchestrator: the assembled `acceptance-test-report.md` still says "Tried on ... at 47f9e09".

## Tester G, confirmation at f3ce1f6

Tester G, confirmation at f3ce1f6

Tested commit: f3ce1f675893165e06ba05f9b99da21249c81fb4, fresh clean clone in `G2/clone`.
**No functional difference from 53bf319.** No conversation was played again; the trial at 53bf319 (`../G/evidence.md`) is carried over.

#### 1. Difference 53bf319..f3ce1f6 (one commit)

Three paths, all under `docs/loom/2026-12-27-character-core-and-large-shape/`:
- `plan.md`: two pin lines (intent @4f72b14, spec @a6d91a1). Both commits exist, and intent and spec at HEAD equal those at the pins.
- `acceptance-test-report.md`: tested commit, summary paragraph, re-test column, one added minor note.
- `evidence/acceptance-test-evidence.md`: tester G's results added.

Tree ids equal at both commits:

| Tree | Id |
|---|---|
| plugin | f112523ae89fe78de375bef90af3bc8d62d48d55 |
| tests | e3ead9bd4a8e4b29f14f136d0293f6e4b65e3ae2 |
| pipeline | 3625852455bc5ab7eed609b75451ded7d83bf658 |
| inputs | de21884b6c468ec271157959de8587da56530340 |
| docs/loom/intent | 19c3353f948b12a5dcf87f45fb8efcb63d7420c9 |

#### 2. Run in the clone at f3ce1f6

- Setup: `uv run` built the environment from the clone without error.
- `uv run pytest tests/test_character_design.py -q`: 29 passed.
- `ekotoba check` on the 28 distinct tags of `../G/characters/簡禾.md`: 28 確認, exit 0 (`tags.txt`, `check.txt`).
- `ekotoba find` for the upright tuft, big hair and small dense curls: same entries and order as at 53bf319, among them 沖天辮, `big_hair` and 羊毛卷 (`find.txt`).
- The package suite was not run here. The orchestrator reports that `package-tests` passed at f3ce1f6.

#### 3. Rows

No row was tried again: none depends on the three changed documents. Everything the user or the AI reads or runs is byte-identical.

| Row | At f3ce1f6 | State | Basis |
|---|---|---|---|
| 1, 2, 4, 5, 6, 7, 8, 11, 12, 13 | works | carried over | Tried by tester G at 53bf319; `plugin/` identical |
| 3 | works | carried over | Tried by B and F on the same character-design text; not tried by G |
| 9, 10, 14 | works | carried over | Tried by earlier testers, last by E, on the same character-design text; not tried by G |

#### 4. Findings

No new defect. The two minor notes from 53bf319 stand.
The report's "Tried on" line and the evidence header name 53bf319. That is where the conversations took place; at f3ce1f6 only the checks in section 2 were run.
