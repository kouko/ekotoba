# Results: six large-form directions

Taken over from the Codex session on 2026-12-27 after it stopped at its usage limit. No image model
was used: `six-forms.py` draws each brief in `image-prompt.txt` as simple shapes and derives the black
silhouettes from the drawing. "0" is the earlier plain design (short bob, vest, knee skirt).

## Observed

- Outline overlap with 0 (1.00 = identical): A 0.60, B 0.53, C 0.68, D 0.66, E 0.69, F 0.61.
  Lowest pair A-B 0.38; highest pair among A-F is A-D 0.67.
- Overlap is a poor score by itself: E scores closest to 0 but its diagonal hem is plain to see.
- At 80 px high, A, B, D, E and F are still told apart from 0 by eye. C is the weakest: its ponytail
  disappears and it reads as a thin plain figure.
- In B and C the difference is mostly clothing. In A, D, E and F the hair outline differs too, so
  those have something left if everyone wears the same shirt.

## Limits

The writer of the drawing knew the intended differences, so clear differences are expected. Shapes are
stiffer and more exaggerated than a finished design. One character, front view, no faces, no human
recognition test. It does not show that an image model keeps these forms.

## Book check

双木樹 p.138 read again: the test is everyone in the same white shirt, with hairstyle and facial
features as the main cues, also distinguishable in silhouette. `references/concept.md:92` says
"leave out the clothes" and should be corrected.
