# Source research for the visual vocabulary dataset

Checked on 2026-12-23. Base for coverage numbers: the 9,851 general tags used at
least 1,000 times in `wangjue520` at `7054ae0949`. Re-check a licence before a
source is pinned.

## Sources considered

| Source | Licence seen | Use | Findings |
|---|---|---|---|
| `tagcomplete` | MIT | tag, count, English aliases | chosen as the single count source; not measured here |
| `wangjue520` | MIT, derived from `amenorira` while it was MIT; keep both notices | Chinese name, synonyms, description | columns `标签,提示词写法,分类,图数,中文名,中文同义词,英文别名,日文/其他别名,说明`; synonyms can be too broad (`三白眼` under `jitome`) |
| `amenorira` | MITNC-1.0 since 2026-12-20, MIT before | Chinese description, second Chinese name | the notice excludes Anthropic and allows independent users; the inspected copy is MIT-era commit `1dbec95e66`; columns `tag,category,aliases,zh,count,notes` |
| `boorutan/booru-japanese-tag` | MIT | Japanese name, manual list `danbooru-jp.csv` | 390 of 9,851 (4%); the machine-translated file is separate |
| `ukr8b3g-cmyk/Danbooru-Tag-JP-Assist` | MIT | Japanese names | `tags/translation_files/merged_translations_dedup.csv`; 9,805 (99.5%) |
| `PYU224/tagdb-updater` | MIT | Japanese names | `dist/danbooru-general-ja.csv`; 9,174 (93%); weekly updates; tags use spaces |
| `p1atdev/danbooru-ja-tag-pair-20241015` | CC0-1.0 | spare Japanese names | about 151,000 pairs, filtered by a language model |
| `palealloy2999-prog/ComfyUI-danbooru-selector` | MIT | fine categories, Japanese labels | `json/*.json`: hair colour, hair styles, lighting, image composition, sleeves, posture and more |
| `Jio7` | MIT | spare categories | 8 files, `tag,count` |
| Wikidata | CC0 (from memory, not checked) | style and texture names | self-picked sample of 40 terms: ja 36, zh 37, AAT id 20 |
| Wikipedia | CC BY-SA (from memory, not checked) | descriptions in the original language | same sample: ja article 34, zh article 25; an article can have the wrong sense (`1boy`, `water`) |
| `pharmapsychotic/clip-interrogator` | MIT | English medium and movement terms | `mediums.txt` 95, `movements.txt` 200; do not use `flavors.txt`, it mixes in people and works |
| Getty AAT | ODC-BY (from memory, not confirmed) | medium and technique categories | SPARQL requests returned nothing on 2026-12-23 |
| Danbooru wiki, via `JackBinary/danbooru-db` | no public reuse grant seen | local-only English description | 9,244 of 9,851 (94%), median 150 characters; bodies contain related-tag lists that must be stripped |

The Japanese percentages are upper bounds: the test accepted any kana or kanji,
so Chinese text was counted.

## Rejected
- pixiv encyclopedia: terms Article 21-2 limit reuse to non-commercial use on the web and pixiv-designated apps. Link only.
- Niconico encyclopedia: the terms page returned HTTP 403, so reuse is unconfirmed.
- `SuzumiyaAkizuki/danbooru-tag-pipeline`, `Serick4126/Danbooru_JPTag`, `kn86elt/Danbooru-Tag-Explorer`: no licence.
- `noirene0519/comfyui-aipaint-tags`: proprietary client; its generated descriptions are online only.
- No downloadable dataset with Japanese descriptions per tag was found.

## Known data faults
- `cowboy_shot`: `tagdb-updater` gives the Chinese `中景镜头`; `JP-Assist` adds the wrong `上半身`.
- `light_particles`: `tagdb-updater` gives `チンダル現象`.
- `half-closed_eyes`: `tagdb-updater` gives `はんめ`. It is not the same as `jitome`.
- Wikidata: Risograph in Chinese is `理想印刷`; the backlighting item has the Japanese label `リムライティング`.
- `eye_level`, `silver_hair`, `muted_color`, `pale_color`, `cel_shading` and `ink_(medium)` are absent from `wangjue520`.

## Selection facts
- Medium tags are in the meta category: `watercolor_(medium)` 22,913; `oil_painting_(medium)` 1,806.
- Useful texture tags fall below 1,000 uses: `impasto` 541, `canvas_texture` 478, `brush_stroke` 602, `thick_outlines` 657.
- Searching `不屑` in names, synonyms and descriptions gives `disdain` and `snort`, not `jitome`. `鄙夷` and `轻蔑` find `jitome`. Description search therefore needs the agent to try several wordings.
- Keyword estimate of adult tags at 1,000 or more uses: general 437 of 9,851, meta 2 of 211. This is an estimate, not an exclusion list.

## Category facts
Measured on 2026-12-23 with `wangjue520` at `7054ae0949` and `ComfyUI-danbooru-selector` at `0810a56ab4`.
- `wangjue520` has five categories; all 9,851 candidates are in `通用`. 1,209 of them start with a colour word.
- `ComfyUI-danbooru-selector` assigns 4,299 of the 9,851 (44%) through its `tag` field. About a quarter of the covered tags appear in more than one file.
- No common standard for categories was found. Danbooru tag groups, a Japanese prompt tool and a Danbooru taxonomy dataset keep accessories with or near clothing. Pages were read through a summarising fetcher.
- An outside review (Gemini through `agy`) sorted 182 uncovered tags with an earlier 86-subcategory draft: 93 clear, 49 ambiguous, 40 without a place. The sample is the harder part, so this is not an overall rate. The list in the spec was revised to address those gaps; it has not been re-tested on the sample.
- `inseki` looks harmless by name, but its description is sexual. Keyword rules on names alone miss such tags.

## Pinned sources, measured after fetching
Measured on 2026-12-23 over the 7,823 general and meta tags with at least 1,000 uses in the pinned `tagcomplete` file, the chosen count source.
- Japanese names: 7,483 (95.7%), and all of the 300 most-used. Chinese names: 7,650 (97.8%).
- `Danbooru-Tag-JP-Assist` is not used. Its notice at `dd1a686987` limits MIT to the code and the author's own work; the translations come from a CivitAI resource. agent-decided: coverage is sufficient without it.
- `tagdb-updater` takes Japanese names from Danbooru wiki `other_names` first and fills gaps from community files that include machine translation. Some names are wrong, so they stay unconfirmed outside the reviewed core.

## Technical notes
- Wikipedia returned HTTP 429 after about 100 titles at 20 per request with 0.5 s pauses. Fetch slowly and cache.
- The Danbooru site returned a Cloudflare challenge. It was not bypassed.
