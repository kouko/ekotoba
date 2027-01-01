# 既有 skill／agent 專案盤點

來源：2027-01-01 兩層結構基礎研究第四、五節。

## 四、既有專案盤點

盤點 12 個主要專案，逐一查實際 SKILL.md、欄位對映、驗收與授權（代表專案原文見 [25][26]，其餘 repo 連結見研究回報）。下表為作者綜合。

| 專案 | 語言 | 強項 | 缺口 | 授權 |
|---|---|---|---|---|
| 1756141021/tag-skill | 簡中 | NAI／SD／Anima／Krea 語法分版 | 無角色 schema、無產圖 QA | MIT（法典權利另屬原作者） |
| 2332239652/novelai-assistant | 簡中 | 路由式入口、預算閘門、PNG 回讀 | 只做 NAI、無視覺 QA | MITNC-1.1 非標準 |
| Zhen-Bo/image-prompt-gen | 繁中文件 | SceneSpec 中間表示＋adapter | 無角色正本、只三模型 | MIT |
| Rumi-3653/story-bible | 繁中 | 三層卡正本、逐字鎖句、lint | 無語法分版、無產圖 | MIT |
| jacky-0218-lung/character-ip-design | 繁中 | intake、剪影色彩驗證、evals | 無 Danbooru 語法對映 | Apache-2.0 |
| revfactory character-design-system | 韓文 | 固定句、剪影三檢 | 方法論文件、無實作 | Apache-2.0 |
| Saeyeon character-design-sheet | 英文 | 視覺 QA 三態＋一次修正上限 | 只做 sheet、無 Danbooru | Apache-2.0 |
| kavao/manga-prompt-ir | 日文 | Pydantic IR、雙語欄、schema 驗證 | 綁漫畫、授權未標示 | 未標示 |
| mightandshy comfyui skill | 日文 | 三層分離最小形 | 教學範例、無驗收 | 未查到 |
| MieMieeeee/comfyui-agent-skill | 英文 | 註冊制 workflow、preflight、JSON 回執 | 不懂角色欄位 | Apache-2.0 |
| NousResearch comfyui | 英文 | 安裝到執行全鏈、參數注入 | 通用、無一致性 | MIT |
| 66pig character-consistency | 英文 | Brief 欄位擴寫、逐件服裝 | 不產圖、授權未查到 | 未查到 |

結論限於盤點範圍：未發現單一 skill 同時完整覆蓋結構化角色欄位、多模型方言編譯、實際產圖、視覺驗收回饋；接近反例存在（結構化欄位加多模型路由加視覺驗證者），但方言編譯一環仍缺。組裝路線：story-bible 式正本、Zhen-Bo／kavao 式中間表示與 adapter、Saeyeon 式視覺 QA、MieMieeeee 式註冊 workflow。ekotoba 獨有而生態全缺的是設計品質欄位（motif 張力、服裝生活合理性）如何對映與驗收。

一致性兩派並存（作者歸納自盤點專案）：參考圖派主張場景 prompt 不重述外觀，固定句派主張逐字重述；取捨取決於目標模型參考圖能力，須分模型明文選邊。

## 五、主張查核

下表涵蓋全部 5 條查核宣稱。

| 宣稱 | 查核結果 | 信心度 | 依據 |
|---|---|---|---|
| Flux／GPT／Gemini 無 negative 欄位 | 成立需限定：官方 API 無欄位，本地 FLUX.1 true CFG 例外 | High | [19][21] |
| Pony score tags 對 Illustrious 無效 | 成立需限定：無預期效果，merge 可能有反應 | High | [1][20] |
| hex 系統性失效、準確率低於 15% | 過度概括被推翻：Sana 25.1%、FLUX.2 支援 hex | High | [19][23] |
| seed 只固定噪聲不固定身分 | 成立需限定：不保證同一人，非必然不同人 | High | [22] |
| 無既有 skill 全鏈覆蓋 | 不確定：盤點範圍內未發現，接近反例存在 | Medium | 第四節盤點 |


## 來源清單

1. Tag prompting for Illustrious and NoobAI — CivArchive — https://civitaiarchive.com/articles/39923/tag-prompting-for-illustrious-and-noobai — en — accessed 2027-01-01
2. Illustriousプロンプトの書き方 — プロンプタ — https://www.prompta.jp/guides/illustrious-prompt-guide — ja — accessed 2027-01-01
3. 애니 화풍 AI 그림 가이드 Part 2 — philipjkim.cc — https://philipjkim.cc/posts/20261106-anime-ai-image-guide-02/ — ko — accessed 2027-01-01
4. AI 繪圖指令大全 — 啪啦本舖 — https://palahonpo.com/guide/ai-prompt/ — zh-TW — accessed 2027-01-01
5. Character Consistency in Midjourney — prompt-architects — https://www.prompt-architects.com/blog/92-midjourney-character-consistency-cref-oref — en — accessed 2027-01-01
6. Tags or Natural Language Prompts? — Rinka Illust — https://rinkaillust.com/prompt-library/guide/tags-vs-natural-language/?lang=en — en — accessed 2027-01-01
7. How to Turn Character Descriptions Into Consistent AI Reference Images — Our Code World — https://ourcodeworld.com/articles/read/4595/how-to-turn-character-descriptions-into-consistent-ai-reference-images-2026-guide — en — accessed 2027-01-01
8. TIFA — Univ. of Washington／Allen Institute — https://tifa-benchmark.github.io/ — en — accessed 2027-01-01
9. 이미지 생성 일관성 — MinLab — https://minstudio.app/ai/ai-11 — ko — accessed 2027-01-01
10. プロンプト日本語変換 — Rinka Illust — https://rinkaillust.com/ai-image-toolkit/japanese-to-prompt/ — ja — accessed 2027-01-01
11. NeuralBooru — ComfyUI Cloud — https://comfy.icu/node/NeuralBooru — en — accessed 2027-01-01
12. comfyui-character-consistency — SuCicada — https://github.com/SuCicada/comfyui-character-consistency — en — accessed 2027-01-01
13. Create a prediction／Pricing — Replicate — https://replicate.com/docs/topics/predictions/create-a-prediction — en — accessed 2027-01-01
14. Queue API — fal — https://fal.ai/docs/documentation/model-apis/inference/queue — en — accessed 2027-01-01
15. API Usage and Credits — Scenario — https://help.scenario.com/articles/7934059476-api-usage-and-credits-compute-units — en — accessed 2027-01-01
16. Workflows vs Forge／Pricing — Layer — https://layer.ai/docs/workflows-vs-forge — en — accessed 2027-01-01
17. ComfyUI Workflow API Format — ComfyUI docs — https://docs.comfy.org/development/api-development/workflow-api-format — en — accessed 2027-01-01
18. ComfyUI ワークフローJSONを保存・共有する手順 — AIとつくる仕事場 — https://blog.kxkxks.com/comfyui-workflow-json-save-share/ — ja — accessed 2027-01-01
19. FLUX.2 prompting guide — Black Forest Labs — https://docs.bfl.ai/guides/prompting_guide_flux2 — en — accessed 2027-01-01
20. IllustriousPonyTokens — ComfyUI Cloud — https://comfy.icu/node/IllustriousPonyTokens — en — accessed 2027-01-01
21. Images API reference — OpenAI — https://developers.openai.com/api/reference/python/resources/images/methods/generate — en — accessed 2027-01-01
22. Keep a character consistent across images — nsfwaireview — https://www.nsfwaireview.com/guides/keep-a-character-consistent-across-images/ — en — accessed 2027-01-01
23. NumColor — arXiv:2603.13547 — https://arxiv.org/html/2603.13547 — en — accessed 2027-01-01
24. RTX 4070 Ti Super 16 GB for local AI — VRAM Ready — https://vramready.com/gpus/rtx-4070-ti-super/ — en — accessed 2027-01-01
25. tag-skill — 1756141021 — https://github.com/1756141021/tag-skill — zh-CN — accessed 2027-01-01
26. story-bible — Rumi-3653 — https://github.com/Rumi-3653/story-bible — zh-TW — accessed 2027-01-01
