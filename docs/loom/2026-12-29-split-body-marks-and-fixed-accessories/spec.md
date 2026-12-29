# Split Body Marks and Fixed Accessories, and Reduce Scar Overuse — spec
intent: 2026-12-29-split-body-marks-and-fixed-accessories@a059758804ead419f7086e96c26355993d404478
confirmed-behavior: 2026-12-29 @fa3e831
pre-build-review: not-required — updates skill markdown templates, field definitions, and unit tests only; no security, privacy, irreversible data, public API contract, or cross-system architecture risk

## Requirements                                    [user-readable; shown for product]
REQ-1 — Separate sections for body marks and fixed accessories
  WHEN a new character file is produced, the character-design skill shall output two distinct top-level sections — 身體印記 and 固定配件 — instead of combining them in one table → Acceptance #1

REQ-2 — Explicit neutral defaults without pre-filled mole or scar rows
  WHEN a new character has no body marks or no fixed accessories, the character-design skill shall keep the corresponding section with a single neutral row (身體印記 or 固定配件) whose 看得見的特徵 cell is 沒有 and whose four detail cells (位置, 左右, 數量, 目前狀態) are —, without pre-populating blank 痣 or 傷疤 rows → Acceptance #2

REQ-3 — Appearance-first mark status and scoped origin rules
  WHEN recording a body mark in 身體印記, the character-design skill shall describe visible appearance (colour, edge, and surface difference from surrounding skin) without forcing a congenital/acquired guess when origin is unspecified, and IF the mark is an AI-added acquired mark THEN the skill shall trace it to 現在的生活, 一件往事, or 身分 while exempting user-specified and pre-existing marks from requiring backstory → Acceptance #3

REQ-4 — Early anti-scar design rule and face-only recognition scope
  WHEN designing a character's face and appearance, the character-design skill shall prohibit adding a scar solely to pass recognition checks, prioritize distinctive forms of existing facial features, and exclude glasses from independently satisfying the face-alone recognition check → Acceptance #4

REQ-5 — Placement of congenital horns versus worn horn accessories
  WHEN a character has congenital horns (角), the character-design skill shall place them as an on-demand row under 臉與頭髮, whereas worn horn accessories shall be placed under 固定配件 or outfit 配件 → Acceptance #5

REQ-6 — Backward compatibility for legacy character files
  WHEN reading or editing an existing character file that uses the legacy combined 痣、傷疤與固定配件 section, the character-design skill shall preserve that section without converting its format unless the user explicitly asks to convert it → Acceptance #6

## Design decision                                 [mixed; not shown]
- Retain both `身體印記` and `固定配件` as non-optional sections (`user-decided` — keeps the skill's specification explicitly visible and distinguishes confirmed-none from omitted).
- Keep congenital and acquired body marks in one `身體印記` table (`user-decided` — avoids structural fragmentation when most characters have few marks).
- Use a single neutral default row `身體印記` (default `沒有`) instead of pre-populated `痣` and `傷疤` rows (`agent-decided` — removes blank-filling bias while preserving explicit empty-state visibility).
- Make origin classification optional and restrict backstory-tracing to AI-added acquired marks only (`agent-decided` — avoids fabricating history for user-specified marks or no-background characters, consistent with `SKILL.md:63-65, 116-123, 255-259`).
- Place anti-scar guidance at Step 4 (`SKILL.md` and `face-and-hair.md`) as well as `concept.md`'s face-alone check, and exclude glasses from alone passing the face-alone check (`agent-decided` — prevents scars or removable accessories from acting as Step 4 shortcuts before Step 10 runs).
- Move congenital horns (`角`) to on-demand rows under `臉與頭髮` like `耳朵`/`鼻子` (`agent-decided` — horns are anatomical head features, not skin marks or worn accessories).
- Preserve legacy `痣、傷疤與固定配件` sections on read/edit without auto-migration (`agent-decided` — follows existing `SKILL.md:252-268` non-destructive edit policy).
- Align `fields.md` section order and column definitions 1-to-1 with `templates/character-file.md` and update `tests/test_character_design.py` (`agent-decided` — satisfies the existing schema-definition test invariant and `PRINCIPLES.md` accuracy non-negotiable).

## Alternatives considered                         [engineering; not shown]
- Making `身體印記` and `固定配件` optional (`可省略`) and deleting empty sections: rejected by the user to keep the skill's specification explicitly visible in every character file.
- Splitting into three separate sections (`痣`, `傷疤`, `固定配件`): rejected because a dedicated `傷疤` heading reinforces blank-filling bias and fragments sparse files.
- Splitting `身體印記` into `先天印記` and `後天印記` tables: rejected because most characters have few marks and borderline marks add categorization friction.
- Keeping one combined section with only a neutral row: rejected because body marks and worn/carried accessories have different `目前狀態` semantics and outfit-override rules.

## Current state evidence                          [engineering; not shown]
- Forward: `plugin/skills/character-design/SKILL.md` ("Make the settings" Steps 4, 9, 10) and `plugin/skills/character-design/templates/character-file.md` (`## 痣、傷疤與固定配件`).
- Reverse: `tests/test_character_design.py` (`test_template_has_the_fields`, `test_template_asks_for_the_details_of_a_mark_or_fixed_accessory`, `test_every_field_of_the_template_has_a_complete_definition`).
- Error: `templates/character-file.md` pre-populates blank `痣` and `傷疤` rows while `references/fields.md` (`## 痣、傷疤與固定配件`) mandates keeping them, nudging AI to invent scars; `references/concept.md` ("Is the character recognised?") only checks at Step 10 after Step 4 has already placed a scar.
- Data: 8-column Markdown table (`項目 | 看得見的特徵 | 位置 | 左右 | 數量 | 目前狀態 | 誰決定的 | 詞彙庫的詞：標籤（結果）`) in `templates/character-file.md`, validated against `references/fields.md`.
- Boundary: `plugin/skills/character-design/` (`SKILL.md`, `templates/character-file.md`, `references/fields.md`, `references/concept.md`, `references/face-and-hair.md`) and `tests/test_character_design.py`; does not touch `visual-lexicon`, `concept-design`, or existing user character files.

## UI flows                                        [user-readable; shown for product]
| Case | What the user does | What they see |
|---|---|---|
| Empty (no marks, no fixed accessories) | Asks for a new character with no body marks or fixed accessories | Character sheet shows both `身體印記` and `固定配件` sections, each with one neutral row displaying `沒有` and `—` in the four detail cells; no blank `痣` or `傷疤` rows appear |
| Success (with marks and/or fixed accessories) | Asks for a new character (or specifies marks/accessories) | `身體印記` lists each mark by its specific name with visible appearance (colour, edge, surface); AI-added acquired marks connect to life, past event, or role, while user-specified or origin-unspecified marks do not force extra backstory; `固定配件` lists each worn/carried item with its wear and how it sits |
| Horns (congenital vs. worn) | Designs a character with horns | Natural horns appear under `臉與頭髮`; worn horn ornaments appear under `固定配件` or outfit `配件` |
| Legacy character file | Asks to edit a previously saved character file that still uses the old combined section | Only the requested items change; the old section layout stays intact without forced conversion |
| Face-only recognition conflict (error/recovery) | Creates a character that lacks a clear facial feature at rest | The assistant strengthens an existing facial feature (such as face outline, eyes, brows, nose, or ears) rather than adding a scar or relying solely on glasses; if only changing a user-decided feature would fix it, the assistant keeps the user's choice, notes the gap, and suggests an option |
| In-progress | Creates or edits a character in conversation | Output appears directly in conversation with no separate background wait |
