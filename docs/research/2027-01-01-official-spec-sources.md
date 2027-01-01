# prompt-compile / image-generate 規格來源包

整理日期：2027-01-01（Asia/Taipei）
用途：實作 prompt-compile 前的規格依據清單。只列本輪實際查到、能點開的來源；查不到官方原文的明標缺口，不以二手整理冒充官方規格。

## 有官方文件可直接照寫

| 後端／方言 | 官方來源 | 對 prompt-compile 的約束 |
|---|---|---|
| FLUX.2（natural） | [Black Forest Labs Prompting Guide](https://docs.bfl.ai/guides/prompting_guide_flux2) | 不支援 negative prompt，要描述想要的而非不要的；結構 Subject + Action + Style + Context，詞序即優先序；30–80 詞為常用長度；支援 hex 色碼（需加 color/hex 關鍵詞）與 JSON 結構化 prompt |
| GPT Image（natural） | [OpenAI Create image API Reference](https://developers.openai.com/api/reference/resources/images/methods/generate) | prompt 上限 32,000 字元；參數表無 negative 欄位；model 必須明示；尺寸有倍數與長寬比約束，adapter 需先驗證再送 |
| Gemini 影像（natural） | [Google Cloud：Generate images with Gemini](https://cloud.google.com/gemini-enterprise-agent-platform/models/capabilities/imagen-links) | 模型清單與 generateContent 介面以此頁為準；模型 ID 變動快，adapter 不可寫死單一 ID |
| ComfyUI（本地執行） | [ComfyUI Server Routes](https://docs.comfy.org/development/comfyui-server/comms_routes)；[Submit a workflow for execution](https://docs.comfy.org/api-reference/cloud/workflow/submit-a-workflow-for-execution) | 送的是 API format workflow JSON（node id 為 key），不是 UI format；POST /prompt 回 prompt_id，/history 取結果，/ws 收進度；本機 API 無登入驗證，不可直接暴露到網路 |
| Replicate（雲端 adapter 候選） | [Replicate HTTP API](https://replicate.com/docs/reference/http) | predictions 非同步模型，Prefer: wait 最多等 60 秒；input schema 隨模型而異，adapter 需讀模型 schema 不能假設欄位 |

## 沒有統一官方規格，只能靠模型卡＋驗收案例釘住

| 方言 | 現況 | 實作含義 |
|---|---|---|
| danbooru-tag（Illustrious／NoobAI／Pony） | 無統一官方 prompt 規格；品質標籤各家族不同（Pony 用 score_*，Illustrious／NoobAI 用 masterpiece/best quality 一系），混用無預期效果 | 方言表必須以「家族」為單位分版，每版附來源（模型卡）與驗收案例；不能做一張通用標籤表 |
| Midjourney | 官方文件存在（docs.midjourney.com），但本輪搜尋未取回官方原文；二手整理指出版本地雷（--cref 僅 V6/Niji 6、--oref 僅 V7、V8 起改 Edit model），且有二手來源稱 2026-12-09 起預設已是 V9、Niji 8 已發布 | 實作 midjourney 方言前必須先讀官方 Version／參數頁確認當前預設版本與參數相容表；研究筆記裡的版本敘述可能已落後一版 |

## 本輪未驗證（不要當已確認）

- fal.ai、Scenario、Layer 的官方 API／計價文件：先前回答提過，本輪未逐一取回原文驗證，列入 adapter 實作前的查證清單。
- Midjourney V9 預設與 Niji 8：僅二手來源，待官方文件確認。
- 各雲端後端價格：時效性高，實作估價功能時當下再查。

## 對切分的含義

1. natural 方言（FLUX／GPT Image／Gemini）三家都有官方規格，差異主要在參數面（negative 缺席、尺寸約束、模型 ID），prompt 本體可共用一版自然語言輸出，參數由 adapter 各自處理。
2. danbooru-tag 不是一種方言，是至少三種家族方言；prompt-compile 第一版若只做兩方言，建議 natural ＋ 一個標籤家族（依你實際用的 checkpoint 選），其餘家族以同一機制增版。
3. ComfyUI 的規格重點不在 prompt 而在 workflow JSON 的節點替換與無驗證的本機 API 邊界，屬 image-generate 層。
