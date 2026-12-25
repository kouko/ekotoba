# Japanese-language vocabularies for architecture, interior, product and fashion

Checked 2026-12-25. Downloads: next-round/ja/; scripts and extracted text: next-round/ja-scripts/.
"Counted" = parsed or queried here. "Claimed" = source's figure. "NV" = not verified.
Coverage is out of 28 test words, matched on the term list: E = exact, V = spelling variant, N = none.

## Conclusion

| Field | Importable Japanese source? |
|---|---|
| Architecture | Yes: Japan Tourism Agency (観光庁) glossaries (heritage and traditional building terms, with en; a zh-TW column in a PDF) |
| Interior | No dedicated glossary found. Only general sources (JMdict, share-alike; Japanese WordNet; NDL headings) |
| Industrial / product | No dedicated open glossary found |
| Fashion / textiles | No dedicated open glossary found. JMdict (share-alike) is the practical route |

This corrects the earlier "nothing importable" result for architecture only. Searches were limited, so "not found" is not proof of absence.

## Sources

| Name / URL | Contents | Count | Languages | Licence, URL, quote | Format | Use | Coverage |
|---|---|---|---|---|---|---|---|
| 観光庁 English glossary database https://www.mlit.go.jp/kankocho/content/001998733.xlsm (page https://www.mlit.go.jp/kankocho/jirei_shien/tagengo_eng.html) | Terms used in multilingual site commentary: temples, buildings, crafts, people, nature, food; reading, category, example sentences | Counted: 11,234 rows, 8,672 unique ja. Categories include 建造物等 941, 神社・寺院 1,641 + 511, 工芸 393 + 263 | ja, kana, en | See note A | XLSM (parsed as XML; macros not run) | import terms (filter by category) | E15 V1 N12 |
| 観光庁 Chinese glossary https://www.mlit.go.jp/kankocho/content/001881991.pdf (page .../tagengo_chi.html) | Same programme with zh-Hans and zh-TW terms | Counted by crude layout parse: about 4,600 rows, about 3,900 unique ja (NV, may include stray text) | ja, en, zh-Hans, zh-TW | Note A | PDF only | import terms after a proper table extraction; ja-to-zh-TW pairing NOT verified | E9 V4 N15 |
| JMdict_e https://www.edrdg.org/ (ftp.edrdg.org/pub/Nihongo/JMdict_e.gz) | General ja-en dictionary with field tags | Counted: 219,565 entries; tags architecture 144, clothing 81 | ja, en (no zh) | SHARE-ALIKE. https://www.edrdg.org/edrdg/licence.html : "Attribution-ShareAlike Licence (V4.0)"; "If you alter, transform, or build upon this work, you may distribute the resulting work only under the same, similar or a compatible licence." | XML | import only if share-alike is acceptable; else checklist | E21 V4 N3 (懸魚, 北欧家具, ヘアライン仕上げ) |
| Japanese WordNet 1.1 https://bond-lab.github.io/wnja/ | General synsets linked to Princeton WordNet | Counted 87,995 ja lemmas with a sense | ja, en (via synsets) | https://bond-lab.github.io/wnja/license.txt : "Permission to use, copy, modify and distribute this software and database and its documentation for any purpose and without fee or royalty is hereby granted" (keep the notice) | SQLite | import (names) | E10 V3, 1 false partial, N14 |
| Web NDL Authorities https://id.ndl.go.jp/auth/ndla/sparql | Library subject headings | 13 of the test-word forms' concepts found; total not counted | ja | https://id.ndl.go.jp/information/use/ : 「どなたでも申請なしで…典拠データをご利用いただけます。」「Web NDL Authoritiesから取得したデータであることを明示してください。」 | SPARQL | names only | E10 V3 N15 |

Note A (licence of the two glossaries):
- Agency default, https://www.mlit.go.jp/kankocho/sitepolicy.html : 「公共データ利用規約（第1.0版）」（PDL1.0）が適用されています。 Attribution required; state that the data was edited.
- Commentary database, https://www.mlit.go.jp/tagengo-db/sitepolicy.html (follows 政府標準利用規約 2.0): 「複製、公衆送信、翻訳・変形等の翻案等、自由に利用できます。」「商用利用も可能です。」
- Conflict: the programme pages say 「文章の改変および他言語への翻訳を希望する場合は…通知書を作成・提出してください。」 (the Chinese page names 改変 only). The wording is about 解説文, not the glossaries. Inference: taking term pairs is fine; do not copy the example sentences.
- No licence statement was seen inside the PDFs (keyword grep only).

Coverage detail
- English glossary misses: 組物 市松模様 間接照明 腰壁 巾木 回り縁 北欧家具 陽極酸化処理 ヘアライン仕上げ Aライン ツイード 千鳥格子 (唐草 as 唐草文様).
- JMdict plus the English glossary leaves only 北欧家具 and ヘアライン仕上げ uncovered (both compounds).
- Sense check needed: JMdict 組物 glosses as "set", not the bracket complex.

## Not importable or not usable

| Source | Finding |
|---|---|
| 身装 databases (MCD), https://htq.minpaku.ac.jp/databases/mcd/shinsou.html | 「このデータベースの著作権は、国立民族学博物館およびＭＣＤプロジェクトに帰属します。」 No thesaurus download or reuse licence seen |
| 奈文研 文化財関係用語シソーラス | About 190,000 terms (claimed, search summary); internal to 全国遺跡報告総覧; no download or licence found |
| JIS terminology standards | Copy prohibited notice on a JSA preview (search summary, NV) |
| 日本標準商品分類 https://www.soumu.go.jp/toukei_toukatsu/index/seido/syouhin/index.htm | HTML only, 1990 revision; product categories, not style or finish terms. Checklist at most |
| Prompt tag CSVs on GitHub | Danbooru-derived machine/hand translations; anime tags, not these fields; licences not checked |
| Commercial interior/fashion glossary sites | No licence seen |

## Unverified leads and blocked access (not retried)

- 特許庁 日本意匠分類: jpo.go.jp returned 403. Best untested lead for industrial/product names. Search results show definition cards (PDF); Locarno mapping not found. A person can open it in a browser.
- 奈文研 対訳集 (日中, 日韓, 日英露 Excel in 文化財データリポジトリ; search summary only): sitereports.nabunken.go.jp returned 429 on the PDF. Licence NV. Possible second heritage source.
- Wikidata per-word check: query.wikidata.org returned 429; coverage of the 28 words not measured (earlier class counts are in arch-datasets.md).
- 文化庁 国指定文化財等データベース / 文化遺産オンライン, ジャパンサーチ, KCI, 文化学園, 国立国語研究所: reuse terms not read or no vocabulary found.
- ROIS-CODH: search showed no pattern-name vocabulary.
