# ekotoba

Look up visual vocabulary in Chinese, Japanese or English, and find English wording/Danbooru tags for image generation. Design characters and outfits through conversation.

## Project Purpose

ekotoba is a visual vocabulary plugin for Claude Code, Codex, and Antigravity (agy). It provides:

- Query vocabulary tags (styles, composition, lighting, hair, etc.) with multilingual names
- Design characters through multi-stage conversation (persona, draft, version selection, refinement), or design a story-free text appearance base prioritizing coordinated head and full hairstyle, with optional basic expressions and a representative pose
- Design and revise character outfits with colour design support
- Develop a one-line picture idea into a complete written setting (story, composition, light, colour)
- Expand motifs with visual and non-visual settings
- Search and verify dataset content

**Dataset**: 15,062 vocabulary entries in 17 categories, 1,627 stock characters, 1,373 creators
- 1012 style records; 149 common styles verified; a further 43 styles have only their traits verified
- 2614 verified composition, lighting, photography, colour scheme, colour name, design, clothing and hair vocabulary entries
- 133 verified creators
- 1,627 character types; 71 of all 4765 items of stock characters are verified

Colour names (e.g. 朱紅) and colour combinations are each split into Chinese, Japanese, Korean, European and cross-cultural sets. The same colour name has one entry per culture, recording where the name comes from, its region, period, history, cultural meaning, appearance and a reference colour code; a combination lists the colours that make it up. Fields the sources do not describe are left empty. Both can be looked up now; words are still being added, so a lookup may find nothing yet.

## Installation

### Claude Code
```sh
claude plugin marketplace add kouko/ekotoba
claude plugin install ekotoba@ekotoba
```

### Codex
```sh
codex plugin marketplace add kouko/ekotoba
codex plugin add ekotoba@ekotoba
```

### Antigravity (agy)
```sh
agy plugin install https://github.com/kouko/ekotoba
```

If you already have a local copy, the first line can use a folder path instead, e.g. `claude plugin marketplace add ./ekotoba`.
Reopen your agent after installing.

Update to the latest version:

```sh
# Claude Code
claude plugin marketplace update ekotoba
claude plugin update ekotoba@ekotoba

# Codex
codex plugin marketplace update ekotoba
codex plugin add ekotoba@ekotoba

# agy
agy plugin install https://github.com/kouko/ekotoba
```

## Installed Skills

| Skill | Functionality |
|---|---|
| `visual-lexicon` | Query vocabulary tags (styles, composition, lighting, colour names and combinations, design, clothing, hair); search by name/id/conditions; check tag presence; list styles, types, creators with filters, and colour names by region and period |
| `character-design` | Design a character in four stages: persona & charm → rough draft → choose/develop version → refine & verify; saves to `characters/<name>.md`; uses visual-lexicon for tag lookups |
| [`appearance-design`](plugin/skills/appearance-design/SKILL.md) | Coordinate face, features and full hairstyle in text, without a story; consult a selective catalogue of sourced seeds with conditions and limits; optionally choose basic expressions and a representative pose and save an ordinary character file; no pictures or image prompts; stories and garments go to character-design or costume-design |
| `costume-design` | Design/revise outfits for characters or standalone ideas; add new outfits/silhouettes/detail layers; uses visual-lexicon vocabulary and tag lookups; called by character-design |
| `color-design` | Cross-cutting colour design and recolour comparisons; 6 specialist reference modules; 4 composable stacking strategies; 1–N colour flexibility; 4 checks; offline palette corpus (1,609 palettes + 372 Japanese/Chinese traditional colours); saves as `palettes/<name>.md`; called by costume-design, character-design and picture-design |
| `picture-design` | Develop a one-line picture idea into a written setting: story, feeling, objects, composition, light, colour; marks AI-filled vs user-decided parts; saves to `scenes/<title>.md`; uses visual-lexicon for tag lookups |
| `motif-expansion` | Standalone encapsulated expansion layer: visual elements (using visual-lexicon + optional user input/web search) and non-visual settings (personality, behavioural principles, habits); defines core terms; offers 3 default directions per category; called by appearance-design, costume-design and picture-design |
| `design-flow` | Thin orchestration shared by the design skills: brief with success criteria, stage gates with verdicts, decision records, change discipline; used by domain skills or directly for multi-asset projects; never designs the asset itself |

## Three Language Versions

English | [繁體中文](README.zh-TW.md) | [日本語](README.ja.md)

---

MIT License. Data source licences in `plugin/skills/visual-lexicon/NOTICES.md` and `plugin/skills/color-design/NOTICES.md`.
