# Chinese colour sources (opened 2026-12-30)

Licence and value origin are as each source states them; "not stated" means none was found on the pages opened.
The word list uses names only. No hex value was copied.

| Source | Size | Licence | Where values come from | Usable as reference colour? |
|---|---|---|---|---|
| zerosoul/chinese-colors, src/assets/colors.json (GitHub) | 162 names extracted | MIT (repository) | not stated in the README part read | No: origin not stated |
| reorx/cht-colors, data/cht-colors.json | same list family as zerosoul (counted as one) | none found (API licence null) | revival of an older hobby site; origin not stated | No |
| zhongguose.com | 526 | none found | site says: 中科院 色譜 (1957) standard | No: no licence |
| color-term.com/traditional-color-of-china | 526, same 色譜 data (counted with zhongguose) | "(c) 2021 YULEI" | says original data from 色譜, 中國科學院 1957 | No |
| meodai/color-name-lists, chinese-traditional.json | 384 | labelled CC0 | 《中國傳統色：故宮裡的色彩美學》 via ItMarki/files CSV; the CC0 label on a commercial book's values is doubtful | No (doubtful licence); names only |
| SelinLee/traditional-chinese-colors, data/colors.json | 122 (97 with classical citation) | CC BY 4.0 (data), MIT (code) | "compiled from widely published references"; no primary origin for hex | Names and citations yes (check citations); hex: origin vague |
| zh.wikipedia 中国传统色彩 | table | CC BY-SA 4.0 (site; not re-read) | not stated; page tagged as needing references | No |
| zh.wikipedia 颜色列表 | used only to attest basic words | CC BY-SA 4.0 (site) | X11 / web colour values, translated names | No (not Chinese-culture values) |
| nevertoday/zhongguo-traditional-colors | 742 | GPL-3.0 per GitHub API (its world-colors README says MIT) | AI image project | Not used |
| kidwords/chinese-traditional-colors | 384, same book | Apache-2.0 | book; hex "compiled by Doubao" per description | Not used |
| meodai mlmc_chinese (UW colour naming) | - | listed in descriptions.json | file URL returned 404 | Not checked |

Old texts on zh.wikisource (public domain), used to attest names: 揚州畫舫錄 卷一, 天工開物 諸色質料, 紅樓夢 第40回, 蠶桑萃編 卷六, 周禮 考工記, 營造法式 卷14.

Also seen, not mined: 1957 色譜 book itself (625 names per 曾啟雄; not opened); 南村輟耕錄 寫像訣 (long pigment/colour list; the Wikisource page is a scan transclusion with no text returned).

## Method
- Names converted to Traditional with OpenCC s2t; Simplified form kept in variants. X and X色 merged as one word; 朱/硃, 沉/沈, 薑/姜, 群/羣 merged. Other near-synonyms kept apart.
- common = on two or more list families, or a basic/modern word, or a hand-picked well-known name. rare = one curated list or old texts only. These are judgment labels, not frequency counts.
- Names found only in the 色譜 lists or only in the 郭浩 book list are not in chinese.jsonl; see chinese-omitted.tsv.
