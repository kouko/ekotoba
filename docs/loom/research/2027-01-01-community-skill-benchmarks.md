---
title: "Community open-source character-design skill benchmarks: implementation and theoretical foundations"
type: loom-research
status: concluded
created: 2027-01-01
updated: 2027-01-01
tags: [loom/research, appearance-design, benchmarks, open-source-skills, architecture]
---

# Community open-source character-design skill benchmarks: implementation and theoretical foundations

## Question and scope

What implementation mechanisms, contracts, and theoretical foundations underlie five open-source community character-design skill/agent repositories, and what is genuinely transferable (vs. out of scope) to `ekotoba`'s `appearance-design` skill?

**Epistemic guardrail**: All five repositories are public community projects, **not** Film/TV, Anime/Manga, or Game industry standards. Their primary value is borrowing **agent-skill interface contracts, lock/conflict guardrails, and QA mechanisms** — not treating them as authoritative design methodology.

## 1. Side-by-side overview

| Project | Repo / Version | Core Implementation Pattern | Explicit Theoretical Citations | Verification Level |
|---|---|---|---|---|
| **Nuyoah 人像角色設定師** | [nuyoah-ai-works/nuyoah-portrait-character-designer](https://github.com/nuyoah-ai-works/nuyoah-portrait-character-designer) (`v0.2.1`, MIT, commit `99b9a2c`) | Thin 31-line `SKILL.md` router + 7 `references/*.md` + stdlib Python deterministic structural checker (`check_design.py`) + 11 unit tests + 21 eval fixtures | **Proko** (side-view relative proportion observation, explicitly non-physiognomy); **MAC Cosmetics** (eyeliner/blush placement suggestions); OpenAI GPT docs. All governance thresholds honestly disclaimed as heuristics. | **Full**: all core repo files read in full + 11 unit tests executed locally (`OK`) |
| **Character Sheet Skills** | [Saeyeon-developer/character-design-sheet](https://github.com/Saeyeon-developer/character-design-sheet) | Two-skill split (`character-sheet` full turnaround vs. `character-sheet-simple` text-free face + neck-down body sheet for AI video) + role-tagged multi-ref inputs + 1-pass bounded visual QA | **None verified** in accessible README snippets; pure AI image/video prompt-engineering and reference-routing heuristics | **Partial**: substantial `README.md` verified via search snippets; inner `SKILL.md` & templates inaccessible |
| **Vibedgames character-design** | [kyh/vibedgames](https://github.com/kyh/vibedgames/tree/main/skills/character-design) (monorepo `v1.0.1`, MIT) | Full-stack browser-game studio (`vg` CLI, MCP server, `/.well-known/agent-skills/index.json` w/ SHA-256, `packages/evals/` blind visual benchmarks); decouples craft/QA skills from generation-execution skills | `skills/character-design` **unverified**; sibling `animation` skill cites **Richard Williams' *The Animator's Survival Kit***, **Mariel Cartwright (*Skullgirls* GDC)**, **saint11**, and shipped game benchmarks (*Celeste*, *Shovel Knight*, *Dead Cells*) | **Indirect / sibling**: monorepo README, docs & sibling `animation/SKILL.md` read in full; `skills/character-design` unindexed/inaccessible |
| **Kara** | [DashDashDesign/Kara](https://github.com/DashDashDesign/Kara) (`v1.6.1`, MIT, commit `2f1d86a`) | Zero-dependency Node.js app + stdio MCP server (6 tools incl. dry-run `kara_prompt` & 2-step `quote_id` + 10s spend confirmation) + 30 bilingual EN/FR menus + 74 models across 14 engines + 14 ComfyUI workflows | **Plutchik's emotion wheel** (8 emotions × 3 intensities + neutral = 25 expressions) only; zero art/anatomy/shape-language citations | **Full core**: `README.md`, `mcp.js`, `lib/prompt.js`, `data/options.json`, `presets.json`, `models.json` read directly |
| **Character IP Design** | [jacky-0218-lung/character-ip-design](https://github.com/jacky-0218-lung/character-ip-design) (`v0.1.2`, Apache-2.0, commit `47024b5`) | 3-phase, 13-step gated Skill (`S1–S13`) with scope ladder (`Full IP` vs. `Quick mascot`) + semantic `<g id="body|symbol|face">` 512×512 SVG master + offline behavioral eval/pytest harness | **Baby-schema / Kindchenschema** (*Glocker et al.*), **Kawaii two-layer model** (*Nittono*), **Super Symbol method**, **Shape language**, **Line of action**, **60-30-10 & 4-role palette**, Sanrio / San-X / POP MART / Kumamon case studies (inline names without DOIs/years) | **Full core**: `SKILL.md`, 5 core `references/*.md` (`super-symbol`, `appeal`, `verification-tests`, `worldbuilding`, `output-spec`), `evals/README.md` read directly |

## 2. Per-project deep dives

### 2.1 Nuyoah 人像角色設定師 (`nuyoah-portrait-character-designer`)
- **Implementation architecture**:
  - **Module split**: 31-line `SKILL.md` orchestrator pointing to `references/` (`decision-rules.md`, `structure-and-compatibility.md`, `makeup-adaptation.md`, `lexicon.md`, `check-contract.md`, `acceptance-and-gpt.md`, `sources.md`), `scripts/` (`check_design.py`, `export_gpt.py`), `evals/cases.json` (21 fixtures), `examples/real-cases.md`, and `tests/test_design.py` (11 unit tests).
  - **Mode boundary first**: Defaults strictly to **text-only** (`mode: "text"`) even when prompts contain exhaustive visual specs; image generation requires an explicit current-turn commission. Partial edits return a complete new Prompt; multi-character outputs return N independent blocks without "same as above."
  - **4-layer face decomposition & 3-region bone pass**: Separates **skeleton** (brow ridge/eye socket, zygomatic width/height/anterior projection, jaw/chin) → **soft tissue** → **makeup** → **lighting**. Explicitly affirms soft bone structures as valid and prohibits binding nationality, ethnicity, or skin tone to a single face type.
  - **Bidirectional lock contracts & deterministic validator (`check_design.py`)**:
    - Encodes **16 discrete canonical axes across 6 groups** (`face`, `jaw`, `eyes`, `nose`, `lips`, `brows`) and validates JSON duplicate keys, lock conflicts, `identity` mode (`axes == reference_axes`), `distinct` roster mode (every pair must differ in `>= 4/6` groups including `>= 2/3` core groups `{face, eyes, nose}`; skin tone, hair, moles, and missing axes never count as diversity), and `same_makeup` 4-field exact contract (`palette`, `finish`, `direction`, `placement`).
    - **Reference-image epistemic tagging**: Labels claims strictly as `可见` (visible), `推测` (inferred), or `不可确认` (unconfirmable) — forbids inferring unseen bone depth from strong side shadows or hair/eye occlusion, and prevents backfilling unknown depth during local makeup edits.
- **Theoretical foundations**: Explicitly cites **Proko** (*How to Draw the Head – Side View*, for relative proportions & profile observation only) and **MAC Cosmetics** (eyeliner/blush placement suggestions). All numeric rules (3-tier weights, `>= 4/6` diversity, anti-template `>= 3` default-beauty flag, prompt sentence budget) are explicitly disclaimed in `sources.md` as governance heuristics rather than empirical findings.
- **Strengths, blind spots & documented failures**:
  - Unusual epistemic honesty: separates program-verified text structure from actual image fidelity (`"词写了不等于图做到了"`), documenting real 2026-09-11 image failures in `examples/real-cases.md` (cropped Tang hair bun despite explicit request; hallucinated shoulder bag despite explicit prohibition; rejected face/smile).
  - **Blind spots**: `check_design.py` does **not** encode the 3D bone-depth axes mandated in prose; hair is compressed into a 4-line auxiliary section (`17 妆发辅助`) and excluded from structural diversity; single-view photoreal Chinese portrait focus.
- **Transferability to `appearance-design`**:
  - **Adopt**: 4-layer decomposition; orthogonal 3D axis separation; bidirectional lock contracts (`fixed-face/new-look` + `fixed-look/new-face` anti-same-face test); `visible / inferred / unconfirmable` reference-image hygiene; anti-template check; honest separation of text-structure QA from visual fidelity.
  - **Do not adopt**: Cosmetics-heavy weighting over hair silhouette/massing; photoreal photography prompt coupling; single-view-only scope; platform-specific ChatGPT 8,000-char exporter (`export_gpt.py`).

### 2.2 Character Sheet Skills (`Saeyeon-developer/character-design-sheet`)
- **Implementation architecture**:
  - **Two-skill split by downstream consumer**:
    1. `character-sheet`: Landscape raster turnaround for stylized game/anime/cartoon characters (`FRONT`, `SIDE`, `BACK`, 4–6 expressions, detail callouts, 4–8 color swatches; priority fallback preserves turnaround & identity over optional 3/4 views or labels when space is tight).
    2. `character-sheet-simple` (recommended default for AI video gen): **Text-free** landscape sheet with straight-on face close-up on the left, plus **neck-base-to-feet** front and rear body views on the right — eliminating competing low-res full-body faces.
  - **Explicit reference-role labeling**: `Image A: character identity reference. Preserve this design.` vs. `Image B: layout reference only. Use its panel organization, not its character.`
  - **Bounded QA loop**: Runs a visual QA check with at most **1 targeted correction** (e.g., tightening body crops to the neck base).
- **Theoretical foundations**: None verified in accessible `README.md` snippets; pure AI image/video reference-routing and canvas-economy heuristics.
- **Strengths & blind spots**: Solves multi-reference identity bleeding and AI video-gen face conflicts cleanly, with predictable 1-retry cost. However, assumes the character design already exists (zero upstream concept-stage aesthetic judgment) and notes realistic human cross-view reliability is weaker.
- **Transferability to `appearance-design`**:
  - **Adopt**: Role-tagged multi-reference contract (Identity Ref vs. Layout Ref), priority fallback when space is tight, and bounded 1-pass QA correction.
  - **Do not adopt**: Full-body turnaround/outfit callouts or neck-cropped video sheets as the primary concept-stage deliverable.

### 2.3 Vibedgames (`kyh/vibedgames/tree/main/skills/character-design`)
- **Implementation architecture**:
  - Full-stack browser-game studio monorepo (`vg` CLI, hosted MCP server, `/.well-known/agent-skills/index.json` with SHA-256 digests, `packages/evals/` for tool-use and blind visual benchmarks).
  - Target file `skills/character-design/SKILL.md` was inaccessible and unindexed; verified via root README/docs and sibling skill `plugins/game-craft/skills/animation/SKILL.md`, which cleanly **decouples domain craft & QA checklists from generative execution skills** (`pixel-art`, `animated-spritesheets`, `vg generate`).
- **Theoretical foundations**: `skills/character-design` citations **unverified**. Sibling `animation` skill has strong primary-source grounding (**Richard Williams' *The Animator's Survival Kit***, **Mariel Cartwright's *Skullgirls* GDC talk**, **saint11**, and shipped game benchmarks) translated into falsifiable checks (pure black silhouette test, constant head mass/volume, secondary motion lag).
- **Strengths & blind spots**: Strong craft-vs-execution separation and blind visual eval discipline, but heavily coupled to `vg` CLI/MCP credits and low-resolution 16–32px browser-game sprite constraints.
- **Transferability to `appearance-design`**:
  - **Adopt**: Decoupling craft/judgment skills from image-generation execution skills; falsifiable review checklists; blind visual benchmarking for skill iterations.
  - **Do not adopt**: Hosted credit CLI/MCP coupling and pixel-sprite hitbox constraints.

### 2.4 Kara (`DashDashDesign/Kara` v1.6.1)
- **Implementation architecture**:
  - Zero-dependency Node.js local app + stdio MCP server (`mcp.js`, 6 tools: `kara_menus`, `kara_status`, `kara_prompt` free dry-run, `kara_apply`, `kara_generate` with mandatory 2-step `quote_id` + 10s human confirmation for paid providers, `kara_result`), routing across **74 models / 14 engines** + 14 ComfyUI workflows.
  - **30 bilingual EN/FR parameter menus (`data/options.json`)** across 6 sections (`identity`, `body`, `face`, `hair`, `style`, `render`), including 28 hairstyles, heterochromia (`#AAA|#BBB`), 10 layouts (including `facepair` front + profile close-up), and neutral grey mannequin previews.
  - **Diffusion anti-averaging compilation (`lib/prompt.js`)**: Pulls `nose` and `browJoin` out into isolated *"Distinctive X, clearly visible: ..."* sentences so models don't average them away in comma lists; bookends custom art style `look` at both start and end; supports `refMode: 'sheet' vs. 'inspire'` and 2D schematic face-blueprint guides (`ControlNet` locally or numbered reference image with anti-copying instructions for API models).
- **Theoretical foundations**: Explicitly cites **Plutchik's emotion wheel** (8 primary emotions × 3 intensities + neutral = 25 expressions) — **no** other art, anatomy, shape-language, or character-design theories cited.
- **Strengths & blind spots**: Eliminates raw prompt friction and handles diffusion feature-averaging cleverly, with strong spend guardrails. Core blind spot: **parameter enumeration has zero aesthetic or harmony judgment** — combining 30 dropdowns easily yields cluttered or generic heads with no silhouette, proportion hierarchy, or focal-point control, and defaults bias toward realistic human demographics rather than stylized anime/game hair architecture.
- **Transferability to `appearance-design`**:
  - **Adopt**: Downstream prompt-assembly tricks (isolating distinctive traits into dedicated sentences; bookending non-photoreal art style); `facepair` front+profile schematic pairing; separated reference-image roles (`main`, `guide`, `look`); parameter taxonomy strictly as optional reference vocabulary.
  - **Do not adopt**: Mandatory 30-menu form enumeration UX; 74-model billing/provider maintenance; realistic demographic defaults; Plutchik 25-expression matrix at concept stage.

### 2.5 Character IP Design (`jacky-0218-lung/character-ip-design` v0.1.2)
- **Implementation architecture**:
  - 3-phase, 13-step gated Skill (`S1–S13`) with a scope ladder (`Full IP brief` vs. `Quick mascot brief`), standalone HTML intake form, offline behavioral evals + pytest, and an **SVG-first master contract** (`512×512` flat vector with semantic `<g id="body">`, `<g id="symbol">`, `<g id="face">`).
  - **Phase 2 ("Super Symbol Method")** is the strongest concept-selection engine of the five:
    1. **3 divergent concept directions** (different motif + body construction, never palette swaps)
    2. **Style Triptych** (same concept tested across 3 distinct visual registers before locking at 80%)
    3. **EXACTLY ONE amplification axis** (Facial OR Form OR Color)
    4. **Visual Subtraction** (explicit never-delete floor)
    5. **3 auditable Verification Tests**: Silhouette @ 512px & 64px, Extension with line of action, and Color/Grayscale swap + 1-asymmetry statue check + 4-role palette floor (`main`, `companion shade`, `feature dark`, `warm accent ≤10%`).
- **Theoretical foundations**: Most theory-dense of the five — cites **Baby-schema / Kindchenschema** (*Glocker et al.*), **Kawaii two-layer model** (*Nittono*), **Super Symbol method (超級符號法)**, **Shape language**, **Line of action** (≥8° tilt / asymmetric limbs), **60-30-10 & 4-role palette**, plus commercial IP cases (Sanrio minimal projection, San-X micro-narrative & killing ~198/200 concepts, POP MART 12+1 blind box, Kumamon). Citations are inline names without full bibliographic years/DOIs.
- **Strengths & blind spots**: Converts vague "make it memorable" advice into concrete pass/fail concept gates and explicit failure-mode self-checks (fake fan-out, twin symbols, addition creep, style tourism). Major blind spots for `appearance-design`: heavy **2–3 head-height cute mascot & commercial licensing scope creep**, **narrative-first ban on drawing before market/worldview steps** (conflicts with story-free exploration), and flat SVG primitives that cannot support high-craft Film/Anime/Game facial planes and layered hair silhouettes.
- **Transferability to `appearance-design`**:
  - **Adopt**: 3 structurally distinct concept directions + Style Triptych before locking; single-axis hero amplification + subtraction floor; large & thumbnail pure-black silhouette test + grayscale value-separation test + 1-asymmetry check; 4-role palette floor; originality guardrail (describe visual register, never cite living artists/IPs).
  - **Do not adopt**: Phase 1 market/worldview/backstory gates; Phase 3 blind-box/sticker/trademark machinery; cute baby-schema proportion lock; SVG-only master deliverable.

## 3. Synthesis: what to borrow vs. leave out for `appearance-design`

| Pattern to borrow | Source project(s) | Role in `appearance-design` |
|---|---|---|
| **3 divergent shapes + Style Triptych + Single-axis hero + Subtraction floor** | Character IP Design | Upstream Concept Design exploration & direction-selection gates (paired with our Film/Anime/Games head-concept research) |
| **4-layer face separation + Bidirectional lock contracts + `visible/inferred/unconfirmable` tagging** | Nuyoah | Preventing identity drift, hallucinated bone depth, and same-face convergence across `ID-vXX` / `LOOK-vXX` edits |
| **Deterministic structural conflict/diversity checker + honest text-vs-image boundary** | Nuyoah + Vibedgames | Keeping text specs internally consistent without falsely claiming downstream image stability |
| **Role-tagged multi-ref inputs + bounded 1-pass QA + anti-averaging prompt isolation** | Character Sheet Skills + Kara | Clean handoff contract when downstream `image-prompt` / generation tools consume an `appearance-design` spec |

## 4. Unverified / inaccessible files (honest audit log)

- **Nuyoah**: `.gitignore`, `LICENSE` raw text (MIT confirmed via metadata/README), external URLs cited inside `sources.md` (Proko, MAC, OpenAI Help), and omitted reference/output images from `examples/real-cases.md`.
- **Character Sheet Skills**: Direct GitHub browse blocked by policy; inner `skills/content/character-sheet/SKILL.md`, `character-sheet-simple/SKILL.md`, brief template, and image prompt guide were unread (audited from verified `README.md` search snippets).
- **Vibedgames**: `skills/character-design/SKILL.md` and `/.well-known/agent-skills/index.json` were inaccessible/unindexed; `AGENTS.md` and `packages/evals/visual/README.md` unread. Misattributed `SDF-01/GloriousAgentSkills` listings explicitly excluded.
- **Kara**: `public/app.js` (416 KB UI face-editor geometry), `lib/comfy.js`, `workflows/*.api.json` (14 files), and `server.js` unread.
- **Character IP Design**: `assets/intake-form.html`, 5 secondary `references/*.md` (headings scanned only), `evals/scenarios/*.json`, and `tests/*.py` unread line-by-line.


## Revalidation after design-flow reached main

See the [source-boundary revalidation](2027-01-01-design-flow-boundary-revalidation.md) for shared decision ownership, actual caller-reference checks, overlap with motif-expansion, and limits on adopting community-project rules. Recommendations in this record do not establish user acceptance or integration. Source-reading, attributed test reports and actual local execution remain distinct evidence states.
