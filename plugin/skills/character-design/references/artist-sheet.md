# Artist's sheet

Read this file only when the user asks for a design sheet, a three-view (三面図) specification, or notes for an illustrator or Live2D. Otherwise do not read it and do not bring a sheet up.

## Making the specification

The steps are an [own suggestion].

1. Take the content from the character file. If there is none yet, use the settings shown in the conversation and write not saved yet as the path.
2. If the request does not say which kind of sheet is needed, ask. A three-view specification is a 設定図.
3. Fill in a copy of `templates/artist-sheet.md` for one outfit and delete the parts that do not apply. Take each feature from the section that holds it in full, never from a short name that points there, and the colour shares from the outfit. What this outfit changes in hair, make-up or fixed accessories keeps its own row under Outfit, and the drawings follow it.
4. Mark an item that the character file leaves open as undecided. If the user decides it now, change the character file first, then the sheet.

## Two layouts

They are different documents; do not mix their layouts.

| Document | Layout | Content | Source |
|---|---|---|---|
| 設定図 (setting sheet) | 三面図 on the left, a larger key visual on the right | the fixed look from all needed sides | 双木樹 p.70, 79 |
| 提案資料 (proposal) | main standing figure on the left, text on the right | request, then proposal, then notes | 双木樹 p.114, 116 |

- The eye tends to go from large to small, thick to thin, group to single, front to back, and top to bottom; place the most important thing accordingly (双木樹 p.79).
- In a proposal, versions that differ only in colour do not count as separate options (双木樹 p.106).

## Three-view (三面図)

- Show front, side and back in flat colour (単色平塗). 双木樹 gives two views as the minimum for commercial work; this is that author's statement, not an industry standard (双木樹 p.70–71, 74). Draw all three in one stance with the body straight, not turned; the usual stance goes in the key visual. [own suggestion]
- The outline of the back view can be drafted by flipping the front outline (双木樹 p.73). Then check every one-sided item: a mole, a scar, a parting or an accessory must stay on the character's own side. [own suggestion]
- Left and right are the character's own. In the front view the character's left is on the right of the picture, in the back view on the left (https://litmemo.com/ja/blog/manga-character-sheet).
- Add detail drawings of complex ornaments, and a separate note for clothing that hair or ornaments hide (双木樹 p.73–74). Do the same for anything that a coat or an arm hides in all views. [own suggestion]

## Checks when a picture exists

Skip these when there is only text.

| Check | What to look for | Source |
|---|---|---|
| Silhouette | the shape is clear and no part is mistaken for another, such as wings for a tail | 双木樹 p.55 |
| Quick reading | the character is recognisable from the silhouette alone within three seconds; one author's figure, only a reference | https://80.lv/articles/character-design-development-from-concept-to-final-illustration |
| Can be drawn again | details too fine to repeat the same way are simplified | 双木樹 p.80 |
| Light and dark | a pure white layer in the `Color` blend mode shows whether the values differ enough | 双木樹 p.85 |
| Reduced size | still recognisable as this character when the picture is made small or seen from a distance | 双木樹 p.80, 85 |
| Flip and gaze | the face holds up when mirrored; each eye, seen alone, looks at the same point | [own suggestion] |

## Live2D notes

Only when the character will be rigged.

- Paint the neck under the head up to near the nose (双木樹 p.124).
- Use layer names that anyone can understand; the book's examples put left or right at the end, such as `袖_右` (双木樹 p.121, 133). If the rigger has their own naming, follow it. [own suggestion]
- Export one flattened picture for each variant (差分), and face crops of the expressions, as a reference (双木樹 p.112–113).
