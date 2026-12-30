---
title: "Cross-cultural garment construction and 3D/game industry costume breakdown"
type: loom-research
status: concluded
created: 2026-12-30
updated: 2026-12-30
tags:
  - loom/research
---

# Cross-cultural garment construction and 3D/game industry costume breakdown

## Question and scope

Determine whether diverse cultural garment tailoring/construction practices and 3D VFX / game industry costume-breakdown workflows can be unified into a single, non-hardcoded structure for a prospective standalone costume/garment design skill (`costume-design`), without pre-defining rigid per-garment schemas (e.g., separate tables for haori, suit, sari, hanbok).

Scope covers design research only: no skill edits, no dataset changes, and no implementation authorization. Preserves the user's goal of handling both full outfits and individual garments with accurate multi-material / multi-pattern part assignment.

## Method and rationale

Two-track read-only web research paired with local inspection:

1. **Cross-cultural garment construction**: Dorothy K. Burnham's *Cut My Cote* classification (tailored / flat-cut / draped + gussets), Japanese *wasai* (kimono/haori parts and *uramasari*), traditional Chinese flat-cut construction (*lianshou*, *xianggun*, *pankou*), Korean *hanbok jeogori* parts (*git*, *dongjeong*, *gyeotmagi*, *kkeutdong*, *hoejang*), Indian unstitched *sari* anatomy and draping, and Western 3D tailoring components (lapel, yoke, princess seam, dart, lining).
2. **3D VFX / game industry pipelines**: Marvelous Designer / CLO 3D construction workflows, AAA game Costume Concept & Breakdown Sheets, and ETH Zürich's parametric GarmentCode / Design2GarmentCode (SIGGRAPH Asia 2023–2024).
3. **Local evidence**: Line counts of `plugin/skills/character-design/` (1,914 total lines across 16 files; `SKILL.md` 416 lines; `outfit-styling.md` 223 lines; `costume.md` 97 lines) and informal single-character visual comparison of 早川 律 (Plan X) haori renders.

## Findings

1. **Why a single-layer Western 4-part grammar is insufficient**
   - Unstitched draped garments (e.g., Indian sari, ancient Greek chiton) have no sleeves, structural seams, darts, or lining; forcing them into a cut-and-sew template breaks down.
   - East Asian flat-cut garments rely on distinct, culturally specific contrast-part systems: Japanese *wasai* contrasts `身頃`/`袖`/`掛衿`/`羽裏` (*katamigawari* split panels, *uramasari* hidden decorative lining); Chinese garments concentrate reinforcement and colour contrast on edges via *xianggun* (`鑲滾`) and frog closures (*pankou*); Korean *jeogori* pairs contrasting *hoejang* panels across collar (`깃`), cuffs (`끝동`), underarm gussets (`곁마기`), and ties (`고름`), topped with a replaceable white `동정`.

2. **Three global garment construction archetypes** (Burnham *Cut My Cote* + cultural practices)
   - **Tailored (3D cut-and-sew)**: Curved panels, darts, princess seams, set-in sleeves, linings. Contrast lands on 3D panels (`lapel`, `yoke`, `cuff`, `pocket flap`, `lining`).
   - **Flat-Cut (geometric / rectangular)**: Straight loom-width cuts, gussets/gores, one-piece sleeves, edge bindings. Contrast lands on straight panel splits, gussets, detachable collar covers, edge bindings, and interior linings.
   - **Draped / Unstitched**: Single continuous cloth engineered on the loom, shaped by pleats and wrapping. Contrast lands on woven zones (`Field`, `Borders`, `Pallu`, `Inner Tuck`); changing the draping style relocates the focal motif.

3. **How 3D VFX and game pipelines avoid pre-defining every garment type**
   - **4-layer outfit stacking**: `Layer 0` (base/skin/undergarments) → `Layer 1` (core garments) → `Layer 2` (outerwear/rigid structure) → `Layer 3` (dynamic accessories, bags, straps). Clarifies overlap order and prevents crossbody straps from slicing unintendedly across focal motifs.
   - **Per-panel material assignment (`Material Callouts`)**: Fabrics, colours, sheen, and wear are assigned per structural panel/zone rather than once per garment. Only contrasting or focal zones are called out; plain supporting pieces stay concise.
   - **Parametric component composition** (GarmentCode): Confirms that a small set of reusable construction primitives scales far better than enumerating hundreds of garment-specific templates.

4. **Proposed unified two-layer backbone**
   - **Outfit Layer (4-layer stacking + reveal/strap conflict check)**: Which garment/strap sits over which, and what inner layer or lining shows when open or moving.
   - **Garment Layer (3 cultural archetypes × 3 universal visual zones)**:
     1. *Base / Field*: largest-area cloth, colour, sheen, and repeating pattern (with scale).
     2. *Contrasting Material / Pattern Callouts*: only the zones that differ from the base, strictly anchored to legal structural parts of the chosen archetype (seams, gussets, cuffs, lapels, linings, or loom-woven borders/pallu).
     3. *Trims, Fastenings & Motion*: piping/topstitching, closures (`羽織紐`, `盤扣`, buttons, buckles), slits/pleats, and daily wear marks.

5. **Industry separation of Base Character / Head Portrait First vs. Costume Sheet**
   - Anime and game production pipelines commonly separate the **Base Character Sheet** (head, facial structure, hair, baseline body proportions, neutral pose) from **Costume / Skin Sheets** (outfits, alternate skins, material callouts) to lock facial identity and anatomical proportions across outfit changes and allow parallel production.
   - Starting with a **Head Portrait First** checkpoint locks appeal, expression, and face recognizability before investing in full-body outfits (and provides a face anchor for later full-body/alternate-outfit renders). To keep proportions consistent, baseline body proportions should still be settled in text before clothing design.
   - **Workflow separation vs. file separation**: Studios split files primarily for multi-department handoff (modeling/rigging vs. costume concept). For a solo creator + AI image workflow, splitting the *workflow* (settle person + face/hair + body + optional plain-clothes head-portrait checkpoint → design costume) while keeping *file storage flexible* (character-specific outfits embedded in `characters/<name>.md`; reusable uniforms/standalone garments saved as `costumes/<name>.md` and linked) avoids multi-file indirection and preserves backward compatibility.

## Evidence

- Dorothy K. Burnham, *Cut My Cote* (Royal Ontario Museum, 1973) — flat-cut vs draped vs tailored classification and zero-waste gussets/gores.
- Japanese *wasai*: `身頃`, `衽`, `掛衿`, `羽裏`, and `裏勝り` references (kimono.ac, sgm.co.jp, kd-rinya.com, okaju.com).
- Traditional Chinese tailoring: flat cutting, one-piece sleeves (`連袖`), `鑲滾` binding/inlaying, and `盤扣` frog buttons (jin2023.net, wikipedia.org).
- Korean *hanbok jeogori*: National Institute of Korean Language / korea.net / k-heritage.tv references covering `깃`, `동정`, `곁마기`, `끝동`, and `회장`.
- Indian *sari* anatomy and draping: Field, Borders, Pallu, Inner Tuck, and regional drapes (so-sew-easy.com, dreamsanddesigns.in).
- Western tailoring: lapel, yoke, princess seam, dart, and lining (doinaalexei.com, sewing.org, rexresearch1.com).
- 3D VFX / game pipelines:
  - GarmentCode & Design2GarmentCode (Korosteleva & Sorkine-Hornung, SIGGRAPH Asia 2023 / arXiv / ECCV / thecvf.com).
  - Marvelous Designer / CLO 3D construction workflows (clo-set.com, marvelousdesigner.com).
  - AAA game Costume Concept & Breakdown Sheets / callout sheets (krasskollektiv.com, cada-edu.com, lancers.jp).
- Anime/game character pipeline separation & Head Portrait First: Base Character Sheet vs. Costume/Skin Sheet (givemeimage.com, posemaniacs.com, booth.pm, room8studio.com, blauwfilms.com, islandclass.org).
- Local measurement: `wc -l /Users/kouko/GitHub/ekotoba/plugin/skills/character-design/SKILL.md references/*.md templates/*.md` → 1,914 total lines (`SKILL.md`: 416 lines).
- Informal single-character observation (not a controlled study): Plan X haori renders showed abstract diagonal colour blocks produced sportswear-like seams, whereas explicitly naming textile weave (`Carrier 1`) or *katamigawari* split panels + contrast lining (`Carrier 2`) eliminated floating diagonal blocks (though single-fabric all-over weave looked too busy and plain split panels lost geometric punch, confirming the need for per-part multi-material callouts).

## Decision impact

- Supports designing a standalone `costume-design` skill around the two-layer backbone (4-layer outfit stacking + 3 cultural archetypes × 3 universal visual zones) rather than bloating `character-design` (already 1,914 lines) or creating hundreds of per-garment schemas.
- Defers adding tailoring/trim/construction terms to `visual-lexicon` as a separate follow-up task.
- Leaves the skill-splitting architecture (`character-design` vs `costume-design` vs optional `head-design`) to be evaluated in [2026-12-30-character-costume-portrait-skill-split.md](2026-12-30-character-costume-portrait-skill-split.md).

## Limitations and open questions

- External findings were gathered from web search summaries rather than full primary tailoring manuals or physical pattern books.
- Hard-surface armour, sci-fi exosuits, and heavily stretched modern knitwear were not researched in depth here; verify whether they map cleanly to the 3 archetypes or need a 4th "molded/rigid" note when scoping `costume-design`.
- Handoff model between `character-design` and `costume-design` (embedded outfit section vs standalone `costumes/` file referenced by link) remains undecided.
