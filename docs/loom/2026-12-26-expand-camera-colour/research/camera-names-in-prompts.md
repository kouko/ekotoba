**Conclusions**
- Named gear still does something in photoreal natural-language models, but as a "look" cue, not a camera simulation. I found no evidence that exact numbers are followed.
- For the vocabulary (my judgement): make effect terms the core, add film stocks and a few format or era cameras (disposable, 2000s digicam, medium format) as "look" entries, and give focal lengths only alongside their effect. Leave out most body model names.

| Item | Verdict | Evidence | Source and date |
|---|---|---|---|
| (a) Camera body names | Little evidence | Official advice says use them; no controlled test isolates them | [BFL FLUX.2 guide](https://docs.bfl.ai/guides/prompting_guide_flux2) (undated) |
| (b) Focal length, aperture | Partly (broad look); numbers: little evidence | Two papers, one informal test, one paywalled test summary | [Generative Photography](https://arxiv.org/html/2412.02168v2) (CVPR 2025), [Bokeh Diffusion](https://arxiv.org/html/2503.08434v5) (2025) |
| (c) Film stock names | Partly | Official and host advice only; no controlled test found | BFL above; [Replicate on Seedream 5](https://replicate.com/blog/how-to-prompt-seedream-5) (2026-02-24) |
| (d) Effect terms | Works better, not reliably | Official advice and informal tests | [Takahashi](https://note.com/shingo1106/n/n2c6153375ada) (2025-08-06), [Himeragi](https://note.com/himeragi_dojin/n/nb03f1c53868f) (2026-11-25) |

**1. Official advice**
- FLUX.2: "For photorealism, specify camera models, lenses, and film stocks", e.g. "Shot on Fujifilm X-T5, 35mm f/1.4". This is a claim with no test shown.
- [OpenAI GPT Image 2.5/2.6](https://developers.openai.com/api/docs/guides/image-prompting.md): "Treat camera specifications as cues for appearance, not a guarantee of exact physical simulation." Its example uses "35mm film photograph ... 50mm lens ... shallow depth of field".
- Google: the [Gemini 2.5 Flash Image post](https://developers.googleblog.com/en/how-to-prompt-gemini-2-5-flash-image-generation-for-the-best-results/) (2025-08-28) suggests "`85mm portrait lens`". The [Nano Banana guide](https://cloud.google.com/blog/products/ai-machine-learning/ultimate-prompting-guide-for-nano-banana) (dated 2026-12-09) uses "medium-format 6x7 film camera, 105mm lens, warm 400-speed color negative film".
- [Imagen guide](https://docs.cloud.google.com/vertex-ai/generative-ai/docs/image/img-gen-prompt-guide) (undated): lists "35mm, 50mm, fisheye, wide angle, macro" and focal ranges by subject, as "general guidance".
- Seedream: Replicate (a host, not ByteDance) says naming a film stock, lens or lighting setup helps.
- Qwen: the [repository page](https://github.com/QwenLM/Qwen-Image) has only a "wide-angle lens" example. Alibaba's [lens-type guide](https://help.aliyun.com/en/model-studio/text-to-image-prompt) is for Wanx, not Qwen-Image.

**2. Tests**
- Generative Photography, the authors' correlation with a reference series (1.0 is ideal): for focal length, SD3 scored 0.24, FLUX 0.20, their method 0.97. For bokeh, 0.25, 0.20 and 0.86.
- Bokeh Diffusion: text-prompted FLUX scored -0.03 correlation on blur level, their method 0.92. I did not see the baseline prompt wording.
- Both papers compare their own method against older baselines (SD3, FLUX, SD1.5). Neither tells us about GPT Image, Nano Banana or Seedream.
- Takahashi (Midjourney, version not stated): 16mm and 85mm differed little, and f/1.4 and f/11 blurred alike. The words "ultra wide-angle" worked clearly better than the number. "No blur" wording also failed.
- Himeragi (FLUX 3 Image Klein, one seed): camera terms such as 24mm, 85mm and f/1.4 had little effect ("あまり効かない"), while time, weather and light words worked. Only the summary and a free sample were readable.

**3. Side effects**
- Style drift: in Takahashi's test, naming a disposable camera reduced blur but also changed the apparent era and image quality.
- Camera drawn in the picture: I found no confirmed report for brand or model names. Treat it as a plausible risk, not a finding.

**4. Danbooru-tag models**
- [Anima's model card](https://huggingface.co/circlestone-labs/Anima) says it "doesn't do realism well. This is intended." It gives no camera or lens advice.
- Search snippet only (the [page](https://civitai.com/articles/39745) refused access): on a WAI Illustrious model with three seeds, weighted `depth of field` with `blurry background` and `bokeh` worked, and `film_grain` did not.
- I found nothing testing body or lens model names on Illustrious, NoobAI or Pony. My inference is that effect tags are what matter there.

**Not verified**
- Midjourney official advice: its docs page refused access (403), and I did not retry.
- Stable Diffusion 3.5 official guide: the address returned 404, and search showed only its introduction.
- Seedream official guide: the BytePlus page came back without body text. FLUX.1: I found no dedicated prompting guide.
- The Gemini API image docs were only partly read and showed no lens advice in that part.
- No controlled, multi-seed test of camera body or film stock names on any current model. A small paired-seed test of our own would settle it.

I changed no project files. The only file I made is a copy of the OpenAI guide, `/private/tmp/claude-501/s/679686810313/scratchpad/oa/g.md`; the fetch tool also saved one paper PDF in its own results folder.
