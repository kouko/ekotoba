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
- `references/vocabulary-head.md`, `references/vocabulary-torso.md`, `references/vocabulary-whole-outfit.md`, `references/vocabulary-lower.md`, `references/vocabulary-accessories.md`, `references/vocabulary-details-material.md` — Category entries copied from the visual-lexicon mother lexicon and reorganized by garment-family group, each with lexicon id, names, danbooru_tag, primary part (with spans), usual layer and role (item / variant / whole outfit / accessory / detail / material-pattern). Read the group file for the part being decided, plus the accessories file for head, neck and hands rows and the whole-outfit file for complete outfits; the Part column, not the file, states the matrix part. Shape variants are entries of their own; wearing-state terms and colour variants with a base entry are not in the tables (state stays prose, colour belongs to `color-design`). One enumerated exception to the tagged-only copy: the overskirt family guide at the end of `references/vocabulary-lower.md` — its construction, operation, whole-gown and inner-structure terms are held even where the mother lexicon has no tag, those rows reading `unconfirmed` in the tag cell; check the guide's level and caution before selecting a family term, and never invent a tag for an unconfirmed row.
- `references/fields.md` — Field definitions for both full-outfit and single-garment files, aligned with `誰決定的` (`你決定的` / `AI 補的` / `還沒決定`) and `詞彙庫的詞：標籤（結果）`.
- `templates/costume-file.md` — Traditional Chinese save template supporting both standalone full outfits/uniforms and single garments, including silhouette rows, the layer matrix, and `分區材質標註`.

## Sibling skill delegation

- **`motif-expansion`**: call by skill name when open visual ideas or fashion styles need integrated candidates combining grounding, recognition and expressive emphasis. Record an outfit-level selective transformation once in silhouette landmark prose, in three parts: carrier dimension, anchor, and restraint where the restrained part has no natural anchor (body fit or garment-zone boundary); a volumetric pattern also enters the silhouette depth landmarks.
- **`color-design`**: call by skill name for palette exploration, colourway comparisons, and colour checks (pass structural zones, approximate area shares, matte/sheen/metallic finishes, and exterior vs hidden lining constraints; never cross-read sibling files).
- **`visual-lexicon`**: call by skill name for tag verification, cross-category lookup, and vocabulary outside this skill's own tables; never invent a tag from memory.
- **Fallback**: if `motif-expansion`, `color-design`, or `visual-lexicon` is unavailable, continue with plain-word options, mark lookup results `未確認`, and state plainly that lexicon lookup did not run without fabricating tags.

For garment vocabulary, consult this skill's own tables first (`references/vocabulary-head.md`, `references/vocabulary-torso.md`, `references/vocabulary-whole-outfit.md`, `references/vocabulary-lower.md`, `references/vocabulary-accessories.md`, `references/vocabulary-details-material.md`): category entries and shape variants with their part, usual layer and role. A variant entry is selected as the entry itself, never composed from modifiers when an entry exists; a wearing state is never the entry (state stays prose, `toggle` owns switching) — with one enumerated exception: the overskirt operation entries (swagged, looped-up, tucked-up overskirt) are entries, and selecting one requires naming the base skirt it operates on, and a colour variant is never the entry where its base entry stands (colour belongs to `color-design`). Usual layer is a default only: layer is assigned by purpose in the outfit, and the assignment wins over the table.

The vocabulary tables are a copy of visual-lexicon terms, reorganized by garment-family group, and the copy in this skill is authoritative for costume classification and selection. Mother-lexicon updates do not flow in automatically; re-copying compares by lexicon id, names and tags follow the mother lexicon, classification conflicts (part, usual layer, role) are won by the skill copy, and the difference is recorded when re-copied. Corrections to part, usual layer or role are made in the generator's classification tables (kept with the change record in docs/loom) and the tables regenerated, so a re-copy never silently overwrites them; a mother term with no classification yet is reported by the generator, never silently treated as an item. A term absent from both the tables and visual-lexicon stays unconfirmed. The overskirt-family exception rows are part of the copy: re-copying keeps them by lexicon id, their names follow the mother lexicon, and a tag the mother later gains replaces `unconfirmed` at re-copy. Usual layers are design convention recorded in the tables, not lexicon facts.

## Save and no-overwrite rules

- Standalone full outfits, uniforms, and single garments are saved to `costumes/<name>.md` only after user confirmation (or earlier on 「先存」).
- Do not overwrite an existing `costumes/<name>.md` that belongs to another item; report the conflict and ask for another name.
- Character-linked outfits are returned to `character-design` rather than written directly to `costumes/` unless the user explicitly asks for a reusable shared file.
