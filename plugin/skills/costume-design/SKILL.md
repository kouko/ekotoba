---
name: costume-design
description: Designs standalone outfits, reusable uniforms, single garments, or character-linked outfits through conversation using 4-layer stacking, 3 cross-cultural construction archetypes, and per-part material/pattern callouts. Saves standalone files to `costumes/<name>.md` or returns character-linked outfits to `character-design`.
---

# costume-design

Design clothing and single garments with visible structure, fabric, pattern scale, and wear. Use the user's conversation language. Keep every method encapsulated here; never cross-read sibling skill internal files (delegate by skill name only).

## Entry modes

1. **Character-linked outfit / new outfit / redesign**: invoked by `character-design` with its handoff guardrails. Produce the outfit specification and return it to `character-design` for final bidirectional integration check and writing into `characters/<name>.md`.
2. **Standalone full outfit or uniform**: design a complete outfit or reusable uniform without requiring a character file. Organize across the 4 stacking layers (`references/costume.md`), apply a suitable method from `references/outfit-styling.md`, and offer to save to `costumes/<name>.md`.
3. **Standalone single garment**: design one specific garment (e.g. a haori, coat, sari, or jacket) directly. Skip unneeded full-outfit layers and focus on its construction archetype, base cloth, contrasting per-part callouts (with pattern scale), trims/fastenings, and wear. Offer to save to `costumes/<name>.md`.

## Handoff inputs accepted from `character-design`

For a full character, appearance is settled by `appearance-design` before this
handoff. Retain its settled rows and decision marks; design garments and only
outfit-specific accessories. Accessories worn in every outfit stay fixed
appearance, wherever on the body. Return an appearance conflict to the caller
as a suggestion rather than silently revising it.

When invoked in character-linked mode, honor these four guardrails:
1. **Visual hierarchy and density budget**: which focal point leads and the outfit's density cap (`簡潔` / `適中` / `繁複`).
2. **World, realism, body, and palette alignment**: era/world, realism level, main line, build/proportions, and hair/eye/skin colours.
3. **Neck, collar, and shoulder boundary constraints**: hair length/drape, fixed head/ear accessories, and body marks that must remain visible.
4. **Bidirectional integration check**: return the finished outfit so `character-design` can verify the shrunk silhouette, face dominance, and absence of unintended occlusion.

## Workflow & references

- `references/outfit-styling.md` — 10 outfit methods (`Wardrobe`, `Lead item`, `Silhouette`, `Activity and occasion`, `Ready outfit`, `Contrast with other characters`, `Options per part`, `Fixed colour`, `Reference outfit`, `Carried object`) plus shared steps.
- `references/costume.md` — 4-layer outfit stacking (`Layer 0` base/skin, `Layer 1` core garments, `Layer 2` outerwear/rigid structure, `Layer 3` dynamic accessories/straps), 3 cross-cultural construction archetypes (`立體剪裁`, `平面剪裁`, `無裁縫懸垂`), 3 universal visual zones (`Base/Field`, `Contrasting Material/Pattern Callouts`, `Trims, Fastenings & Motion`), density rules, strap/accessory conflict check, and the outfit check.
- `references/fields.md` — Field definitions for both full-outfit and single-garment files, aligned with `誰決定的` (`你決定的` / `AI 補的` / `還沒決定`) and `詞彙庫的詞：標籤（結果）`.
- `templates/costume-file.md` — Traditional Chinese save template supporting both standalone full outfits/uniforms and single garments, including `製作原型` and `分區材質標註`.

## Sibling skill delegation

- **`motif-expansion`**: call by skill name when open visual ideas or fashion styles need integrated candidates combining grounding, recognition and expressive emphasis.
- **`color-design`**: call by skill name for palette exploration, colourway comparisons, and colour checks (pass structural zones, approximate area shares, matte/sheen/metallic finishes, and exterior vs hidden lining constraints; never cross-read sibling files).
- **`visual-lexicon`**: call by skill name to verify garment terms, fabrics, patterns, and Danbooru tags before finalizing rows.
- **Fallback**: if `motif-expansion`, `color-design`, or `visual-lexicon` is unavailable, continue with archetype-varied options in plain words, mark lookup results `未確認`, and state plainly that lexicon lookup did not run without fabricating tags.

## Save and no-overwrite rules

- Standalone full outfits, uniforms, and single garments are saved to `costumes/<name>.md` only after user confirmation (or earlier on 「先存」).
- Do not overwrite an existing `costumes/<name>.md` that belongs to another item; report the conflict and ask for another name.
- Character-linked outfits are returned to `character-design` rather than written directly to `costumes/` unless the user explicitly asks for a reusable shared file.
