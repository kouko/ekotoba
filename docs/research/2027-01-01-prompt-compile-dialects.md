# prompt-compile 方言與欄位對映研究

來源：2027-01-01 兩層結構基礎研究第一、二節。

## 一、第一層：prompt 格式與方言

標籤式與自然語言式是兩種方言，不是同一 prompt 的翻譯。Illustrious／NoobAI 以 Danbooru 標籤訓練，標籤串優於句子，常用順序為品質→人數→固定外觀→構圖→服裝→姿勢表情→場景→光線→畫風，但官方模型卡未固定順序 [1][2]。品質標籤各家族不同：Illustrious 用 masterpiece 一系，Pony 用 score_9 一系，跨家族通常沒有預期效果，merge checkpoint 須依模型卡實測 [1][3][20]。標籤須真實存在於 Danbooru，投稿數低接近噪聲；空格不用底線，括號須跳脫 [1]。

權重語法隨介面而異：WebUI `(tag:1.2)`、NovelAI `{tag}` 與 `1.4::tag::`，1.1–1.4 常用、超過約 1.5 易崩 [1][4]。Negative prompt 短而針對問題，長串通用負面使畫面僵化 [2][4]。`BREAK` 是 WebUI 分段防串擾，ComfyUI 標準編碼器不認得 [1]。Illustrious v1.0／v1.1 與 Anima 可標籤加一句短句，固定外觀留標籤、情境寫一句 [2][3]。

自然語言式無 negative 欄位：FLUX.2 官方明言不支援 negative prompts，GPT Image 與 Gemini 官方 API 亦無此欄位，排除併入主 prompt 優先正面表述，語意式 exclusion 可用但不穩定；本地 FLUX.1 dev 以 true CFG 可啟用 negative，非預設路徑 [19][21]。Midjourney 以英文句加參數，排除用 `--no` [4]。段落骨架各家有官方順序（Scene→Subject→Details→Constraints 等），越前權重越高 [3]。

一致性手段分層：固定描述串逐字重用是所有模型的底層；LoRA 最強但綁底模家族、需 15–40 張訓練圖；IP-Adapter／reference 零訓練中等一致，會連姿勢背景一起抄；seed 只固定噪聲不保證同一人 [3][22]。Midjourney 參考參數有版本地雷（--cref 僅 V6、--oref 僅 V7）[5]。

## 二、欄位對映與資訊遺失

轉換是有損編譯。標籤擅長離散可見零件，遺失關係、層次、左右歸屬、精確色值與非視覺設定；自然語言擅長關係與構造，單一零件控制較弱 [6][4]。下表為作者綜合，依據 [6][7][8][9]。

| 設定欄位 | 標籤式 | 自然語言式 | 遺失／改寫 |
|---|---|---|---|
| 體型 | 離散標籤 | 相對比例句 | 精確數值只剩相對感 |
| 臉 | 眼色表情有標籤 | 解剖位置可寫 | 細微幾何、左右易鏡像 |
| 髮 | 對映最好 | 合併描述 | 漸層位置、精確色值遺失 |
| 服裝四層 | 逐件拆標籤 | 疊穿關係句 | 層次順序在標籤中遺失 |
| 配色 hex | 降格色名 | 色名為主 hex 為輔 | 精確色值系統性遺失，FLUX.2 例外 [19] |
| 性格習慣關係 | 不可直接對映 | 轉譯為姿態表情道具 | 非視覺欄位須改寫或刪除 [7] |
| 背景 | 場景標籤成熟 | 位置關係較好 | 世界觀只剩可見場景 |

Hex 在未做數字色處理的模型上準確率普遍低（NumColor 多數基線粗粒度低於 15%），但 Sana 粗粒度 25.1%、FLUX.2 官方支援綁定物件的 hex 寫法，不可一概而論 [19][23]。設定檔保留 hex 作驗收基準，prompt 內色名加 hex 雙寫 [9][23]。

既有對映實作三形：詞典對映（辭書外詞明示未找到）、LLM 提案加白名單驗證（被丟棄標籤輸出 dropped 清單）、角色 profile 雙模式（danbooru／natural）[10][11][12]。共通紀律：遺失必須可見，不能靜默消失。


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
