# Datasets and lists of CHARACTER TYPES (surveyed 2026-12-29)

Working files (temporary, not kept): session scratchpad r3/ (wd/queries.rq, bin/*.py, wp/*.txt, vndb/traits.json, hf/*)

## Conclusions

- No single open dataset of visible whole-person types with visual descriptions was found. Every large source gives names plus role/personality definitions. The visual description has to be written by us.
- Use first: (1) VNDB traits, (2) English Wikipedia list of stock characters, (3) Wikidata, (4) Unicode CLDR emoji people, (5) theatre role types (zh Wikipedia Beijing opera, commedia, kabuki names).
- Estimate: about 400-550 distinct visible types without folklore beings, about 600-900 with them. This is a judgment, not a count (basis at the end).
- Weak spots: Korean, Chinese literary types (書生, 俠女), web-novel types (악역영애), kabuki, and anything on TV Tropes / Niconico / namuwiki / Moegirl (those sites refused automated access).

## Candidates opened

Licence column: names and short facts are generally not protected; the licence matters when copying descriptions or a large part of a database. Not legal advice.

| # | Source | Entries (how counted) | Languages | Visual desc? | Licence / reuse | Fitness |
|---|---|---|---|---|---|---|
| 1 | VNDB traits dump https://dl.vndb.org/dump/vndb-traits-latest.json.gz | 3,338 traits (len of JSON); Role 852 descendants (tree walk); Careers 409, 284 after dropping school/club/act/half; Nature 158; Clothes 562 roots-count (multi-parent) | en names + aliases; 170 traits have a kana/CJK/hangul alias | Mostly definitions of role, not looks | ODbL + DbCL (https://vndb.org/d17, read). Attribution + share-alike for derived database | High. Careers and Nature are types; Relationships(106), Country(76), Personality are not |
| 2 | en.wikipedia List of stock characters https://en.wikipedia.org/wiki/List_of_stock_characters | 576 table rows, 576 unique names (bin/rows.py) | en | Partial; description column is mostly role/behaviour | CC BY-SA 4.0 (site licence, not re-read) | High but mixed: ethnic stereotypes and plot roles must be removed |
| 3 | en.wikipedia Category:Stock characters | 131 direct pages, 23 subcategories (API categorymembers); recursive count not finished (rate limit) | en | Article dependent | CC BY-SA | Medium, overlaps #2 |
| 4 | Wikidata stock character Q636497 | 303 instances (SPARQL COUNT); 330 incl. subclasses. Labels en 263, ja 138, zh 119, ko 61 | en/ja/zh/ko | No; one-line description | CC0 | Medium: mixes tropes (Enemies to lovers), named characters, personality (-dere). Best multilingual name join |
| 5 | Wikidata related classes (same query shape) | folklore character Q25810847: 647; mythological humanoid Q6949149: 731; yokai Q503186: 522; literary archetype Q4070702: 911; character class Q1062990: 110; D&D class Q2259998: 65; voice type Q1063547: 115; theatrical character Q16830339: 36; carnival character Q97466613: 65 | 4 (coverage per query in r3/wd/c_*.csv) | No | CC0 | Folklore classes are mostly named individual beings, not types; literary archetype includes Norse gods |
| 6 | ja.wikipedia ストックキャラクター https://ja.wikipedia.org/wiki/ストックキャラクター | stub, 1,815 bytes, 13 bullets, few are types; category has 1 page | ja | No | CC BY-SA | Low |
| 7 | zh.wikipedia 定型角色 https://zh.wikipedia.org/wiki/定型角色 | 28 bulleted types under 常见的定型角色; category 39 pages, 15 subcats | zh | Partial (short) | CC BY-SA | Low-medium; has 絕世高手, 武林盟主 |
| 8 | zh.wikipedia 京剧 / 行當 https://zh.wikipedia.org/wiki/京剧 | 14 leaf role types in the 行當 paragraph (老生 小生 武生 青衣 花旦 花衫 武旦 刀马旦 老旦 彩旦 文净 武净 文丑 武丑) | zh | Not in that paragraph; costume/makeup elsewhere | CC BY-SA | High: visible by definition |
| 9 | en.wikipedia Commedia dell'arte | 4 groups and about 10-20 named masks in Characters section (not counted exactly) | en | Yes for costume/mask (linked article not opened) | CC BY-SA | High, small |
| 10 | japanknowledge 歌舞伎の役柄 https://japanknowledge.com/contents/kabuki/sousetsu/04yakusha.html | 8 role types (立役 若女方 若衆方 敵役 実悪 道外方 親仁方 花車方) | ja | No | All rights reserved, copying prohibited: take names elsewhere, do not quote | Historic set only; fuller kabuki list (赤姫, 色悪, 悪婆) not found |
| 11 | Unicode emoji-test + CLDR annotations https://unicode.org/Public/emoji/latest/emoji-test.txt , https://github.com/unicode-org/cldr/tree/main/common/annotations | 67 base forms in subgroups person, person-role, person-fantasy (bin/emo.py); about 45 are types | ja, zh-Hant, ko, en verified present | The name is visual; no prose | Unicode License (not re-read), permissive | High precision, small |
| 12 | en.wikipedia D&D character class; dnd5eapi https://www.dnd5eapi.co/api/2014/classes | 12 base classes (API count field) | en | No (API); article partial | SRD 5.1 is CC BY 4.0 (from background knowledge, not checked) | High, small. open5e humanoid monster filter returned 0: not found |
| 13 | en.wikipedia Fach https://en.wikipedia.org/wiki/Fach | about 29 Fach headings | en/de | No | CC BY-SA | Low: voice, not look |
| 14 | en.wikipedia Major Arcana | 22 cards (canonical; page opened) | many | Card art; PD Rider-Waite image sets on HF | CC BY-SA; 1909 art public domain in many places | Medium: about 12 are human figures |
| 15 | ja.wikipedia 日本の妖怪一覧 | about 1,200 (1,269 table rows incl. index rows, bin/cnt.py) | ja | No (name, reading, rare note) | CC BY-SA | Source pool; many are phenomena, not human-form |
| 16 | en.wikipedia List of legendary creatures by type | 778 unique linked names (bin/cnt.py) | en | No | CC BY-SA | Same; filter to Humanoids |
| 17 | dariusk/corpora https://github.com/dariusk/corpora | archetypes/character 42; humans/occupations 976; mythology/monsters 84 (json len) | en | No | Repo stated as CC0 (not re-read) | Low-medium: occupations mostly have no known look |
| 18 | HF agentlans/character-archetypes https://huggingface.co/datasets/agentlans/character-archetypes | 100 (json len) | en | No | CC BY 4.0 (README) | Low: narrative/personality |
| 19 | HF charsiu/tvtropes | 4.7 GB raw HTML scrape, no row count, no card | en | Raw pages | No licence stated | Do not use |
| 20 | HF MDGraff/tvtropes self-demonstrating pages | count not checked | en | No | CC BY-NC-SA 3.0 | Not useful |
| 21 | TV Tropes (licence via https://en.wikipedia.org/wiki/TV_Tropes) | site refused (403): not counted | en | - | CC BY-NC-SA since July 2012: non-commercial | Avoid copying |
| 22 | Bangumi https://bgm.tv/about/copyright | no character trait tree found | zh/ja | - | Wiki text CC BY-SA 3.0; developer data may not be passed to third parties without permission | No type list found |
| 23 | AniList GraphQL schema | Character has no tags/traits field (introspection) | - | - | - | Not a source |

## Tried but not opened (refused; not worked around)

- TV Tropes: HTTP 403.
- ニコニコ大百科 (page and terms): 403. Licence/reuse: not found.
- namuwiki 모에 속성: 403. (Known to be CC BY-NC-SA 2.0 KR from background knowledge; not verified.)
- 萌娘百科: page returned title only; API "Unauthorized API call". Licence per search snippets: CC BY-NC-SA (3.0 CN or 4.0, versions conflict): non-commercial.
- ピクシブ百科事典, donmai.us: banned by the project; not opened.
- AniDB: character tag tree exists (wiki, search result only); licence and count not found.
- Anime Characters Database: dumps and tag list returned 503. Search snippet says ODbL+DbCL and ToS forbids scrapers. Worth one manual look later.
- Ritsumeikan ARC wiki Yakugara: 403.
- Korean: ko.wikipedia has no stock-character article or category (search + category query). 탈춤 pages found in search but role lists not counted. encykorea seen in search only.
- Chinese literary types (書生, 俠女) and 악역영애-style web-novel types: no systematic list found.
- Danbooru tag groups via a published list: HF space gustproof/sd_prompts tag2cat.json opened (167 KB); its categories are coarse (Scene/Character/Action), no type groups.

## Use first (in order)

1. VNDB traits: anime/game roles, professions, religious roles, fantasy races and yokai-like natures, clothing/uniforms as a cross axis. Hierarchical, one file.
2. en Wikipedia stock list: film/TV/literature/theatre stock figures (femme fatale, butler, old master, youxia, gyaru).
3. Wikidata: ja/zh/ko labels for the above, plus anime types (メスガキ, ドジっ娘) and folklore classes.
4. CLDR emoji people: high-precision everyday professions and fantasy figures with official ja/zh-Hant/ko names.
5. Theatre: Beijing opera 14, commedia, kabuki, Korean talchum (to be collected): East Asian and European stage types with fixed costume.

Then D&D/RPG classes, tarot, and a filtered yokai/folklore pass.

Licence note: VNDB is share-alike (ODbL) and Wikipedia is CC BY-SA. If the vocabulary copies them wholesale, those terms may follow. Using them as a checklist of which types exist and writing our own entries is the safer route.

## Estimate of distinct visible types

Basis:
- en list: random sample of 80 of 576 names (python random, seed 1), judged by eye: about 45% have a recognisable look, so about 250.
- VNDB: Careers 284 + Nature 149 after a crude name filter; I assume (not sampled) about half to two thirds are visible human-form types: about 220-280.
- Emoji about 45, theatre about 40-60, RPG about 30, tarot about 12.
- Sum about 600-680; I assume about one third overlap (not measured): about 400-550.
- Folklore human-form beings, kept only where distinct in look: assume 200-350 more: about 600-900.
Error could easily be plus or minus 30%.

## Reproduce

- Wikidata: r3/wd/queries.rq, endpoint https://query.wikidata.org/sparql, User-Agent "research-bot/1.0 (generic client)".
- Wikipedia: r3/bin/wp.py (MediaWiki API); counts r3/bin/rows.py, cnt.py. Run with python3 -I.
- VNDB: r3/bin/vn.py, vn2.py, vn3.py. Emoji: r3/bin/emo.py.
