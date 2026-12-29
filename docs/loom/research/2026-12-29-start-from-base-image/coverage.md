# R4: base character images in the ekotoba dataset
Commit 61484a0 (branch feat/gender-age-words), 13,701 entries. Repo untouched.

## Result
- Base 237, modifier 12. List: base-images.jsonl
- Without any judgement flag: 200 base.
- visual_traits: 16/237 (6.8%), each in zh, ja and en. historical_background: 15/237 (6.3%). Danbooru tag: 221/237 (93.2%).
- Whole dataset, for comparison: 3,983/13,701 entries have visual_traits.

| subcategory | base | traits | background | tag |
|---|---|---|---|---|
| subject/species | 132 | 0 | 0 | 132 |
| subject/occupation | 74 | 2 | 2 | 74 |
| design/fashion-style | 16 | 11 | 10 | 1 |
| clothing/outfits | 6 | 3 | 3 | 5 |
| subject/gender-age | 5 | 0 | 0 | 5 |
| clothing/traditional | 1 | 0 | 0 | 1 |
| objects (doll, snowman, gingerbread man) | 3 | 0 | 0 | 3 |

78 of the 132 species entries have an English name ending in girl/boy/female/male (animal-feature variants): cheap to cross, but each mostly carries one body feature.

The 221 without traits: 215 have a short Chinese gloss in descriptions-amenorira.jsonl (median 14 characters; only 12 are 25 or more). Most glosses identify the word and do not describe a look (e.g. knight: 中世紀歐洲的騎士). The entry's own `descriptions` field is null. The CLI also shows Danbooru wiki text that is local only and not part of the dataset.

## Adjacent pool, not counted (outfit or style words that do not name a person)
| subcategory | not base | with traits |
|---|---|---|
| design/fashion-style | 157 | 112 |
| clothing/outfits | 230 | 35 |
| clothing/uniforms | 87 | 5 |
| clothing/school-uniform | 96 | 2 |
| clothing/traditional | 147 | 27 |
| clothing/armour | 80 | 4 |
These include plain garments and colour variants; they are not 797 usable looks. If "look words" (boho chic, lolita) count as a base, the fashion-style 112 with traits is the main extra stock.

## 30 most used base entries without visual_traits
| # | id | zh / ja / en | usage | subcategory |
|---|---|---|---|---|
| 1 | ek-000246 | 女僕 / メイド / maid | 147530 | subject/occupation |
| 2 | ek-000315 | 馬娘 / ウマ娘 / horse girl | 115207 | subject/species |
| 3 | ek-000350 | 兔女郎 / バニーガール / playboy bunny | 103599 | clothing/outfits |
| 4 | ek-000401 | 貓娘 / キャットガール / cat girl | 89638 | subject/species |
| 5 | ek-000433 | 惡魔少女 / 悪魔っ娘 / demon girl | 80755 | subject/species |
| 6 | ek-000448 | 魔法少女 / 魔法少女 / magical girl | 76795 | subject/occupation |
| 7 | ek-000455 | 狐娘 / 狐娘 / fox girl | 75939 | subject/species |
| 8 | ek-000467 | 獸人 / ケモノ / furry | 74186 | subject/species |
| 9 | ek-000487 | 精靈 / エルフ / elf | 70426 | subject/species |
| 10 | ek-000515 | 機器人 / ロボット / robot | 65536 | subject/species |
| 11 | ek-000554 | 魔物娘 / モンスター娘 / monster girl | 60648 | subject/species |
| 12 | ek-000587 | - / - / otoko no ko | 56539 | subject/gender-age |
| 13 | ek-000768 | 龍娘 / ドラゴン娘 / dragon girl | 39332 | subject/species |
| 14 | ek-000830 | 獸娘 / メスケモ / furry female | 35371 | subject/species |
| 15 | ek-000885 | 福瑞男性 / ケモショタ / furry male | 32641 | subject/species |
| 16 | ek-000910 | 兔娘 / ウサギ娘 / rabbit girl | 31301 | subject/species |
| 17 | ek-000950 | 狼娘 / 狼娘 / wolf girl | 29981 | subject/species |
| 18 | ek-000972 | 幽靈 / おばけ / ghost | 28773 | subject/species |
| 19 | ek-000981 | 犬娘 / 犬娘 / dog girl | 28432 | subject/species |
| 20 | ek-000999 | 鬼 / おに / oni | 27477 | subject/species |
| 21 | ek-001124 | 修女 / シスター / nun | 24092 | subject/occupation |
| 22 | ek-011722 | 機械魔法少女 / 変身ヒロイン / mechanical magical girl | 22104 | subject/occupation |
| 23 | ek-001206 | 仿生人 / アンドロイド / android | 21781 | subject/species |
| 24 | ek-001214 | 人偶 / ドール / doll | 21563 | objects/games-toys |
| 25 | ek-001243 | 天使 / 天使 / angel | 20744 | subject/species |
| 26 | ek-001250 | 巫女 / 巫女 / miko | 20602 | subject/occupation |
| 27 | ek-001290 | 美少年 / - / bishounen | 19463 | subject/gender-age |
| 28 | ek-011726 | 人魚族 / 人魚 / merfolk | 18519 | subject/species |
| 29 | ek-001337 | 啦啦隊員 / チアリーダー / cheerleader | 18437 | subject/occupation |
| 30 | ek-001357 | 魔女 / 魔女っ子 / witch | 17925 | subject/occupation |

## Coverage test (40 words, two phrasings each)
- Found with traits: 0.
- Found without traits (17): 執事(butler), 女僕, スケ番, ヤンキー(delinquent), コギャル, 忍者, 陰陽師, 巫女, 修女, 神父(synonym of 牧師/priest), 女巫, 吸血鬼, 海盜(tag is the costume), 牛仔, 偵探, knight, court jester ("court jester" finds 0; 宮廷小丑 finds ek-005771 jester).
- Near word only, no person entry (3): 番長 (only 女番長, a synonym on sukeban), 御姐 (御姊 ek-010345 onee kei, 御姐辣妹 ek-013932), お嬢様 (お嬢様系ファッション ek-014712, a pose).
- Absent (20): 書生, 俠女, 老生, 花旦, 大和撫子, 委員長, 文学少女, 眼鏡っ娘, 仙人, 老師傅, 軍師, 刺客, 黑道, 科學怪人/狂科學家, 流浪漢, 貴婦, 寡婦, femme fatale, plague doctor, chimney sweep.
Hits that were only in a description or background text were counted as absent.

## Judgement calls
Rules applied:
- occupation: all 79 except virtual youtuber, voice actor, audience, army, prostitution.
- species: all 144 except mecha, personification, karakasa obake, non-humanoid robot, kyuubi, creature/vehicle and personification, mascot, angel and devil, robot animal, one-eyed mecha, walker.
- fashion, outfits, traditional: only words that name a person; a style or garment name alone is not one.
- gender-age: words with a look are base; age/gender words are modifier; futanari family, male focus, age difference, other focus are excluded as body features or framing.
- nature/fantasy: none counted (creatures, not person-shaped by name). subject/relationship and subject/count: excluded.
- Other subcategories were searched only by a person-word regex (scan.py), so a person word without such a marker could be missed.
Modifier: ek-000596 兒童, ek-000682 中性, ek-000803 成熟男性, ek-000861 成熟女性, ek-001704 老人, ek-001916 老年男性, ek-002442 性別不明, ek-002602 寶寶, ek-004321 老婦人, ek-010987 蘿莉, ek-010988 正太, ek-010994 雌小鬼
Note: loli, shota and mesugaki are sexualised child terms; they should not be offered as a design base.

Flagged entries:
- ek-003043 地雷系: style used of persons
- ek-003813 傳統修女: duplicate of nun
- ek-005861 朋克: style and person
- ek-009716 暴走族: gang and its style
- ek-010345 御姊: zh/ja name a style-person
- ek-010638 臺客: zh is a person word; en is a style
- ek-014682 ちょいワル: person type, ja only
- ek-014683 City Boy: person type and coordinate
- ek-001214 人偶: object-person
- ek-002608 雪人: human-shaped object
- ek-012645 薑餅人: food being
- ek-000467 獸人: broad category
- ek-000515 機器人: broad category
- ek-000554 魔物娘: broad category
- ek-000587 otoko no ko: gender presentation; has a look
- ek-000830 獸娘: broad category
- ek-000885 福瑞男性: broad category
- ek-001290 美少年: beauty type
- ek-001428 妖精: broad category
- ek-001820 狐妖: creature/person both
- ek-001823 警察: ja name is a date/mascot phrase
- ek-002138 貓又: creature/person both
- ek-002140 假小子: bearing/hair/clothes
- ek-002316 外星人: broad category
- ek-002418 非傳統女僕: variant of maid
- ek-002442 性別不明: gender word, no look
- ek-002536 偽郎: clothes/hair
- ek-002869 教師: weak look
- ek-003150 奴隸: weak look
- ek-004855 工薪族: weak look
- ek-005285 亡靈: broad category
- ek-005408 物品頭: human-shaped
- ek-005790 御宅族: stereotype look
- ek-010987 蘿莉: sexualised child term: not for use as a base
- ek-010988 正太: sexualised child term: not for use as a base
- ek-010994 雌小鬼: sexualised child term: not for use as a base
- ek-011813 女性化男孩: bearing
- ek-012262 床單幽靈: costume-like being
- ek-013171 喪女: slang, weak look
- ek-013815 狛犬男孩: being or feature
- ek-013885 旗手: carried flag only

## Repeat
Scripts in the session scratchpad r4work/ (temporary, not kept)
    cd the session scratchpad r4work/ (temporary, not kept)
    python3 dump.py <subcategory> ...   # names of every entry, * = has visual_traits
    python3 scan.py                     # person-word regex over the other subcategories
    python3 classify.py                 # writes the list, prints counts (ids chosen by hand are in the file)
    python3 src.py ; python3 d.py       # description coverage
    python3 cov.py                      # 40-word `ekotoba find --limit 6 --json`, description hits hidden
    python3 g.py                        # name/synonym substring check for near and absent words
