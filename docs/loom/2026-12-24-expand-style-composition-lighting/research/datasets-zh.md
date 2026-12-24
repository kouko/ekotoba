# Chinese-original visual style lists: what can be reused

Checked 2026-12-24. "Opened" = file or page fetched and read. "Snippet" = seen only in a search result. Downloads are in `/private/tmp/claude-501/s/516558173366/scratchpad/style-research/datasets-cjk/zh/`. Nothing downloaded was executed.

## Candidate table

| Source | Count (counted unless noted) | Chinese | Visible traits? | Licence | Verdict |
|---|---|---|---|---|---|
| NAER 樂詞網 視覺藝術名詞 | 9,863 terms; about 473 end like a style/technique word (crude suffix filter) | zh-TW, official | no, en-zh names only | site open-data declaration (attribution) | import (names) |
| NAER 新聞傳播學 / 設計學 | 15,178 / 2,924 terms | zh-TW | no | same | import selected terms |
| 画风图鉴 visual-style-compendium | 847 entries | zh-CN, LLM-drafted, human-checked (their statement) | yes (技法 paragraph + English prompt) | CC BY-NC-SA 4.0 | import only if non-commercial + share-alike is acceptable; else reference |
| handraw-style | 396 IDs (375 parsed with Chinese trait text) | zh-CN traits, English names | yes, short | MIT + mandatory credit | import (illustration only) |
| VividMuse Z-Image (already local) | 92 fields, 1,940 options; 12 media, 16 image styles, 144 photo themes | zh-CN native, with en | yes, phrase level | MIT | import (photo axes) |
| dsh-vidstyle | 12 styles | zh-CN | yes, very detailed | MIT | import (small) |
| threerocks hand-drawn-styles | 23 recipes (headings) | zh-CN | yes | MIT | reference / small import |
| 阿里云 万相 Prompt 指南 | image 13 styles + 16 other terms; video 6 styles + 33 other | zh-CN official | only via example prompts | © Aliyun, no reuse grant | reference only |
| style-source (malongan) | 392 styles | zh-CN, mixed sources | yes | none | reject |
| Muqian-Sun/stylehub | 80 styles (claim) | zh-CN | yes | none for text (CC BY 4.0 covers one image set only) | reference only |
| XiaoyeCodes code-animation-prompts | 341 (claim) | zh-CN | yes (motion graphics) | own "free sharing, no selling" terms | reference only |
| shuixian-prompts / DrawBox | 5,000+ (claim) | zh-CN, scraped | single prompts, not styles | custom; commercial needs permission; third-party content | reject |
| karuha-m gpt-image-2-prompts-zh | 762 (claim), 国风 51 | zh-CN | single prompts | none | reject |
| Eagle-CN ComfyUI-Addoor styles.csv | 778 rows with prompts | Chinese names on some; 0 Chinese prompts; translated from English styler lists | English only | none | reject |
| qianqianlaifeng/style-gallery | 254 (file's `count`) | zh titles, English civitai prompts | thin | none | reject |
| Government art catalogues (data.gov.tw) | many datasets | zh-TW | per-object records, not styles | OGDL v1 | reference only |

## Details

### 1. NAER 樂詞網 (strongest for native zh-TW names)
- Opened: https://terms.naer.edu.tw/download/1/ (search 藝術 / 傳播 / 設計), zips under https://terms.naer.edu.tw/media/terms_data/1/ , ODS extracted and counted.
- Fields: ID, 英文名稱, 中文名稱, 圖片 (empty in visual arts), 更新日期. No definitions.
- Licence (opened, https://terms.naer.edu.tw/mysite/about/2/): 「以無償、非專屬，得再授權之方式提供公眾使用，使用者得不限時間及地域，重製、改作、編輯、公開傳輸或為其他方式之利用…使用時，應註明出處。」 Items the agency marks as needing consent are excluded.
- Last update: rows dated up to 2026-07-16 seen; visual-arts zip entry dated 2026-09-03.
- Samples: `3608092 | blue-green landscape painting | 青綠山水`; `21323103 | New-Year picture | 年畫`; `9064628 | Taiwan New Wave | 臺灣新電影`.
- Also: 沒骨畫法, 嶺南畫派, 長安畫派, 多板套色木刻, 皮影戲, 膠彩畫, 黑色電影, 膠棉濕版法, 活版印刷, 照相凹版.
- Not found in visual arts by regex: 工筆, 月份牌, 武俠.
- data.gov.tw carries other NAER sets (新聞傳播 15403, 舞蹈, 紡織, 圖書資訊) under 政府資料開放授權條款-第1版 but has no visual-arts set; get that one from NAER directly.
- No separate 攝影 / 電影 / 印刷 / 美術 archive came back from the download search.

### 2. 画风图鉴
- Opened: https://github.com/q3210094667-wq/visual-style-compendium (LICENSE.md, README.md, all TSVs). Last push 2026-12-20; 2 stars.
- Count: 847 rows in 释文 and in 提示词与参数.tsv (_条目清单.tsv parsed 846). Groups include 中国 62, 设计与印刷 70, 摄影 51, 电影 41, 动画与漫画 58.
- Fields: 序号, 组, 中文名, 英文名, three date nodes, 起源, 技法, 故事, 历史, English prompt, base model, carrier, see-also. Chinese text mixes visible traits (技法) with history.
- Licence (https://github.com/q3210094667-wq/visual-style-compendium/blob/main/LICENSE.md): text and plates 「CC BY-NC-SA 4.0」, 「不得将本作品用于商业目的」; code MIT.
- Provenance (README line 141): 「释文初稿由生成式模型依条目资料撰写，逐条人工校订」. Facts need spot-checking; I did not verify them. Plates are AI generated.
- Samples: removed from this copy (CC BY-NC-SA text is not carried into the project).
- Supplies: 工笔重彩, 白描, 水墨写意, 青绿/金碧山水, 界画, 没骨, 海派, 岭南画派, 木版年画 (杨柳青, 桃花坞, 绵竹), 月份牌, 连环画, 宣传画, 农民画, 剪纸, 皮影, 水墨动画, 中国学派动画, 国潮插画, 港式武侠漫画, 港片霓虹, 台湾乡土绘画, 台湾漫画, 武侠片, 邵氏色彩, 台湾新电影, 王家卫式, 侯孝贤长镜头.

### 3. handraw-style
- Opened: https://github.com/yang0/handraw-style (STYLES.md, LICENSE). Last push 2026-12-17; about 9k stars.
- Fields: ID, English name, "参考" (artist/brand), Chinese 核心特征, preview image. Group FE 新国风与传统工艺 has 71 (claim in heading).
- Licence (LICENSE): "MIT License (with Attribution Requirement)"; must "retain and clearly display credit to the original author (yang0) and the original repository link". The data references many living artists; the images were not assessed.
- Samples:
  - FE-040 Digital Chinese Gongbi Fantasy: 「用数位板和数字笔刷模拟中国画皴、擦、点、染；重视白描、工笔人物、衣纹和结构；题材常取古典文学、志怪、神话与历史，具有严谨线描和数字水墨结合的特征。」
  - FE-001: 「温柔手绘、人与自然、植物动物、梦境色彩；人物轮廓优先于细节堆砌…」
  - FI-001 Apple Minimalist Tech Product Commercial Photography: 「科技品牌极简商业摄影」 (FI photo entries are very thin).

### 4. VividMuse Z-Image (local files)
- Files: `phrase_library/{core,camera_visual,advanced_extensions}_v1.json`, `web/js/data/library_catalog.json` (zh + en per option). Licence: MIT, "Copyright (c) 2026 VividMuse" (local LICENSE). Commit dated 2026-11-28.
- Text: declared `language: zh-CN`; reads as written in Chinese with English added (my judgement). Its own `model_image_tests` is "pending".
- Coverage: good on capture medium, light, palette, contrast, grain, highlight handling; Chinese themes (新中式, 民国旗袍, 宋韵, 唐风, 敦煌, 复古港风, 上海滩, 八十年代影楼). Weak or absent: painting and print styles, animation, comics, film/TV movements. Built around adult female portraits, so theme names end in 写真.
- Samples: `early CCD digital photography` = 「呈现早期CCD数码相机的直接闪光与轻微色彩偏移质感」; 彩色负片 = 「呈现彩色负片扫描后的柔和色彩与宽容度」; grain = 「画面带早期数码相机特有的细小彩色噪点」.

### 5. dsh-vidstyle
- Opened: https://github.com/qianchuan-ai/dsh-vidstyle (catalog.json, gongbi STYLE.md, LICENSE "MIT License, Copyright (c) 2026 qianchuan-ai"). Last push 2026-11-12; 0 stars.
- Entries: 敦煌飞天, 工笔花鸟, 宋代极简, 水墨动画, 赛博中国, 皮影戏, 浮世绘, 油画厚涂, 水彩晕染, 像素复古, 黑白电影, 拼贴手账.
- Fields: cn, en, category, one line, traits, native motions; long STYLE.md per style (material, colour with hex, type, motion).
- Samples: 「绢本细笔设色，三矾九染叠出半透明层次，丝毛一根根劈出」; 「矿物料绘于泥壁，飞天不生双翼、全凭飘带腾空」; traits 「折枝构图, 丝毛法, 三矾九染半透明, 静中之动, 勾线极细」.

### 6. threerocks/hand-drawn-styles
- Opened: https://github.com/threerocks/hand-drawn-styles (STYLES.md, catalog/style-guidance.json, LICENSE MIT, liulei). Last push 2026-12-08.
- Fields: full recipe per style, selection cues, limitations, differences.
- Samples (names/cues): 「细黑线火柴人、圆角网格面板，每格有标题与简短说明」; 「水墨写意」; 「皮影彩染(shadow-puppet)」.

### 7. 阿里云百炼 文生图 / 文生视频 Prompt 指南
- Opened (through a page summariser): https://help.aliyun.com/zh/model-studio/text-to-image-prompt and .../text-to-video-prompt. Update date field blank.
- Image guide styles: 3D卡通, 废土风, 点彩画, 超现实, 水彩, 粘土, 写实, 陶瓷, 3D, 水墨, 折纸, 工笔, 国风水墨. Video: 毛毡, 3D卡通, 像素, 木偶动画, 黏土, 黑白动画.
- Licence: only 「© 2009-现在 Aliyun.com 版权所有」.
- Samples: 「火星上的城市，废土风格。」; 「网球女运动员…3D卡通风格。」; 「移轴摄影，从高角度俯瞰城市一隅…」.

### 8. Rejected or reference only (opened)
- style-source https://github.com/malongan/style-source : 392 in data/styles.json, fields name, tags, features, prompt, source_author/url. No licence file. Samples: 「Y3K 酷酷女孩」, 「日系ゆるかわ治愈海报」, 「台北复古现代主义旅行海报」.
- stylehub https://github.com/Muqian-Sun/stylehub : derived from a third-party atlas whose image reuse is not stated. Good trait structure (造型与质感, 构图与光色, 动态与镜头, 避开偏差). Samples: 「东方几何史诗」, 「现代艺术水粉插画风」, 「手工织物布偶定格动画风」.
- XiaoyeCodes https://github.com/XiaoyeCodes/code-animation-prompts : LICENSE.md forbids selling the collection.
- shuixian https://github.com/BaYue-SYJ/shuixian-prompts : LICENSE says commercial use needs written permission and prompt copyright stays with original authors; categories include sexualised ones (媚眼诱惑, 大凶美女).
- karuha-m, Eagle-CN, qianqianlaifeng: see table.
- Elysia07291207/comfyui-studio (MIT): pipeline draft of about a dozen presets, mostly marked untested. Not worth importing.
- chengyansen-ai/cys-portrait-prompts (MIT): portrait outfit prompts with sexualised sections; reference at most.
- Seen as repository listings only: ShuaiHui/nsfw-prompt-templates-asian (not pursued).

### 9. Government and cultural open data (catalogue opened, records not)
- data.gov.tw full catalogue export searched (`govcat/export.csv`).
- 故宮 paintings 169551 (https://odapi.npm.gov.tw/data/open/api/v1/digitalCollection/paintings.json): fields 品名, 分類, 時代, 說明. 文化部典藏目錄 版畫類 8749, 攝影類 8750, 攝影印刷類 8772: per-object metadata. All OGDL v1. Useful as evidence for era looks, not as a style list; image rights are per item.
- 國家文化記憶庫 (snippet only): per-item licence tags; no style thesaurus found.

## Queries used
Web: 画风 提示词 大全 GitHub 中文 风格 数据集 JSON; ComfyUI 中文 风格 styles.csv 样式 中文版 国风 胶片 工笔; 國家教育研究院 樂詞網 學術名詞 開放資料 下載 藝術 攝影 電影 印刷; 政府資料開放平臺 學術名詞 美術名詞 CSV; 国家文化記憶庫 分類詞彙 版畫 年畫; 樂詞網 藝術名詞/視覺藝術名詞/美術名詞/印刷學名詞/攝影名詞; 通义万相 提示词指南 国风 工笔 胶片; Gitee OR ModelScope 绘画风格词典 年画 连环画 月份牌 港风; 小红书 胶片滤镜 CCD 提示词 列表; 混元/即梦/Seedream 官方 提示词指南.
GitHub repo search: 画风提示词, 风格提示词 中文, 提示词风格库, comfyui 中文 风格, styles.csv 中文, 摄影风格 提示词, 艺术风格 词典, 胶片风格, 国风 提示词, 即梦 提示词, 画风大全.
Hugging Face dataset API: style zh, 风格, 画风, chinese style prompt, guofeng, art style chinese, 提示词 (no useful hits). ModelScope API: 风格提示词 (0). Gitee API: 画风提示词 (empty).

## Gaps
- No openly licensed (commercial-safe) Chinese list that covers Hong Kong cinema eras, Taiwanese TV drama, Taiwanese print, lianhuanhua or nianhua with visible-trait descriptions. Only the NC compendium has them.
- Taiwanese TV looks, 台劇, 布袋戲 TV/film look: nothing found as a style list.
- Xiaohongshu photo looks: no licensed list found.
- 武俠 / 仙俠: only film/comic entries in the compendium and unlicensed or sexualised prompt piles elsewhere.
- Film-stock / analogue processing names in native zh-TW with traits: none; NAER gives names only.
- ModelScope and Gitee were probed with one API query each, so "nothing" there is weak evidence. 中国分类主题词表 was not checked (no open download known to me). 故宮 record contents were not opened.
- Accuracy of compendium facts and of LLM-era repo content was not verified.
