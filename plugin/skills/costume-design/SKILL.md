---
name: costume-design
description: Designs standalone outfits, reusable uniforms, single garments, or character-linked outfits through conversation on four axes (layer matrix, silhouette, category variant entries, material), with a mandatory silhouette step, layer-by-layer questioning, interface compatibility and column-scan checks. Saves standalone files to `costumes/<name>.md` or returns character-linked outfits to `character-design`.
---

# costume-design

Design clothing and single garments with visible structure, fabric, pattern scale, and wear. Use the user's conversation language. Keep every method encapsulated here; never cross-read sibling skill internal files (delegate by skill name only).

## Entry modes

1. **Character-linked outfit / new outfit / redesign**: invoked by `character-design` with its handoff guardrails. Produce the outfit specification and return it to `character-design` for final bidirectional integration check and writing into `characters/<name>.md`.
2. **Standalone full outfit or uniform**: design a complete outfit or reusable uniform without requiring a character file. Organize on the four axes (`references/costume.md`), apply a suitable method from `references/outfit-styling.md`, and offer to save to `costumes/<name>.md`.
3. **Standalone single garment**: design one specific garment (e.g. a haori, coat, sari, or jacket) directly. Skip the full-outfit matrix and focus on its category entry, material three-zone check (Base/Field, Contrasting Callouts with pattern scale, Trims/Fastenings/Motion), construction note only when non-default, and wear. Offer to save to `costumes/<name>.md`.

## Handoff inputs accepted from `character-design`

For a full character, appearance is settled by `appearance-design` before this
handoff. Retain its settled rows and decision marks; design garments and only
outfit-specific accessories. Accessories worn in every outfit stay fixed
appearance, wherever on the body. Return an appearance conflict to the caller
as a suggestion rather than silently revising it.

When invoked in character-linked mode, honor these four guardrails:
1. **Visual hierarchy and density budget**: which focal point leads and the outfit's density cap (`簡潔` / `適中` / `繁複`).
2. **World, realism, body, and palette alignment**: era/world, realism level, identity line (shape language carried by face/hair/body), build/proportions, and hair/eye/skin colours. Costume decides the outfit's overall line against that input.
3. **Neck, collar, and shoulder boundary constraints**: hair length/drape, fixed head/ear accessories, and body marks that must remain visible.
4. **Bidirectional integration check**: return the finished outfit so `character-design` can verify the shrunk silhouette, face dominance, and absence of unintended occlusion.

## Workflow & references

- `references/outfit-styling.md` — 10 outfit methods (`Wardrobe`, `Lead item`, `Silhouette`, `Activity and occasion`, `Ready outfit`, `Contrast with other characters`, `Options per part`, `Fixed colour`, `Reference outfit`, `Carried object`) plus shared steps.
- `references/costume.md` — the four axes: layer → part → item matrix (`L0` base, `L1` mid, `L2` shell, `L3` over; nine parts), mandatory silhouette (`silhouette_shape` A/H/X/Y/O, `balance`, `volume_distribution`, landmark prose, two shape lines), category variant entries, material prose with the lead item's three-zone check; the hybrid decision order (silhouette, layer-by-layer questioning, interface compatibility, column scan, deletion test), density ceilings and counting, colour boundary, `carried_props`, production handoff annotations, and the outfit check.
- `references/fields.md` — Field definitions for both full-outfit and single-garment files, aligned with `誰決定的` (`你決定的` / `AI 補的` / `還沒決定`) and `詞彙庫的詞：標籤（結果）`.
- `templates/costume-file.md` — Traditional Chinese save template supporting both standalone full outfits/uniforms and single garments, including silhouette rows, the layer matrix, and `分區材質標註`.

## Sibling skill delegation

- **`motif-expansion`**: call by skill name when open visual ideas or fashion styles need integrated candidates combining grounding, recognition and expressive emphasis. Record an outfit-level selective transformation once in silhouette landmark prose, in three parts: carrier dimension, anchor, and restraint where the restrained part has no natural anchor (body fit or garment-zone boundary); a volumetric pattern also enters the silhouette depth landmarks.
- **`color-design`**: call by skill name for palette exploration, colourway comparisons, and colour checks (pass structural zones, approximate area shares, matte/sheen/metallic finishes, and exterior vs hidden lining constraints; never cross-read sibling files).
- **`visual-lexicon`**: call by skill name to verify garment terms, fabrics, patterns, and Danbooru tags before finalizing rows.
- **Fallback**: if `motif-expansion`, `color-design`, or `visual-lexicon` is unavailable, continue with plain-word options, mark lookup results `未確認`, and state plainly that lexicon lookup did not run without fabricating tags.

## Save and no-overwrite rules

- Standalone full outfits, uniforms, and single garments are saved to `costumes/<name>.md` only after user confirmation (or earlier on 「先存」).
- Do not overwrite an existing `costumes/<name>.md` that belongs to another item; report the conflict and ask for another name.
- Character-linked outfits are returned to `character-design` rather than written directly to `costumes/` unless the user explicitly asks for a reusable shared file.
