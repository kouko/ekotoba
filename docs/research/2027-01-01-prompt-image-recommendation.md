# prompt-compile／image-generate 切分與驗收建議

來源：2027-01-01 兩層結構基礎研究第六至八節。

## 六、建議：切分、對映表、驗收、順序

切兩個 skill：`prompt-compile`（第一層，純文字可獨立驗證）與 `image-generate`（第二層 adapter）。理由：第一層不綁服務與額度，欄位對映與遺失清單可先用既有角色檔驗證；第二層牽涉成本、帳號與後端差異，獨立演進。

第一層形狀：設定檔→中間表示（identity anchors 逐字凍結、scene 段可變、forbidden drift）→方言 adapter（danbooru-tag／natural／midjourney）→附對映表（每欄標記對映／改寫／遺失，遺失明示，身份錨點覆蓋率須 100% 才交付）。

驗收三層：生成前覆蓋率與白名單驗證；生成後 VQA 原子問題逐欄問圖加 WD14 回譯 recall，CLIP 只作候選排序不可作欄位驗收 [8]；人眼 rubric 定版，門檻先以已知好壞圖校準。對照原始設定檔驗收，不對照上一張圖，防長期漂移。

實作順序：1 prompt-compile 的 danbooru 與 natural 兩方言加對映表；2 用真實角色檔試跑驗證覆蓋率；3 image-generate 先接 agent 內建與 ComfyUI 可攜包；4 雲端 adapter 依需求加；5 視覺 QA 閉環。

關鍵假設：角色檔欄位足以作中間表示來源。最可能錯的原因：設計品質欄位（張力、生活合理性）無先例對映，可能需先補欄位定義。

## 七、方法與限制

- 研究角度：prompt 方言、生成 adapter、既有專案盤點、欄位對映與驗收；五語原生查詢 EN／JA／繁中／韓文／簡中
- 查證：關鍵宣稱 5 條，1 條過度概括被推翻、3 條加限定、1 條不確定
- 引用核對：見交付回報
- 研究開始時 Mac mini 離線，vault 既有筆記（2026-12-25 pipeline、2026-12-21 工作流）未能讀內文，脈絡取自本機草稿
- 簡中 prompt 方言未深讀原文；GPT Image／Gemini 主張部分為第三方彙整，已以官方文件複核關鍵項
- 韓文原生未找到 Danbooru prompt skill；繁中未找到原生 VQA／rubric 驗收討論
- 價格數字為 2027-01-01 讀取官方頁面之值，時效性高，不寫死進 skill

## 八、下一步行動

下表為作者建議。

| 行動 | 優先 | 觸發 | 如何驗證 |
|---|---|---|---|
| 依 loom 流程開 prompt-compile intent | P0 | Chang 確認切分 | intent Acceptance 可查核 |
| 用既有角色檔手做一版對映表試跑 | P0 | intent 確認後 | 錨點覆蓋率 100%、遺失清單完整 |
| ComfyUI 可攜包最小版 | P1 | 第一層驗證後 | Chang PC 實際執行成功 |
| 視覺 QA rubric 校準 | P1 | 有生成圖後 | 好壞圖分數可分離 |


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
