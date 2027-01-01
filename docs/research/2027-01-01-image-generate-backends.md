# image-generate 後端 adapter 研究

來源：2027-01-01 兩層結構基礎研究第三節。

## 三、第二層：生成 adapter

四家雲端與 ComfyUI 共同形狀是提交非同步 job、拿 id、poll／webhook、下載；差異在模型目錄、一致性資產與計價單位。Adapter 應定義後端無關 GenerationRequest 加 capability 宣告（supports_seed／lora／reference／negative／estimate），執行前估價、執行後 sidecar 記錄實際 prompt、seed、模型版本、成本 [13][14][15][16]。

ComfyUI 程式呼叫須用 API format JSON，POST /prompt 回 prompt_id，/history 取 outputs [17]。Workflow JSON 只含圖，不含模型、自訂節點與 Python 相依，可攜包須附 manifest（節點 repo 與 commit、模型檔名來源 hash 授權）、UI 與 API 兩份 JSON、run.py 與 README，模型檔不隨包散布 [18]。Chang 的 RTX 4070 Ti Super 16GB 跑 FLUX.1 FP8 估算可行、FLUX.2 需 offload，屬估算非實測 [24]。參數注入以節點 title 尋址，不用數字 id。

計價形狀：Replicate／fal pay-as-you-go，Scenario／Layer 訂閱 Compute Units 且多不 rollover；數字不寫死進 skill，執行時查價或估價（dryRun／estimate）[13][14][15][16]。Agent 內建生圖最低摩擦但控制面最薄，無 seed／LoRA／權重，prompt 會被改寫須記錄 revised_prompt，適合探索不適合當一致性保證。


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
