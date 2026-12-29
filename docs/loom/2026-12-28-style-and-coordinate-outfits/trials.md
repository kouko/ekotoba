# Settings before and after

Covers REQ-18 / Acceptance 18. Each run is one fresh agent (Claude Sonnet) that
got only the path of an exported skill and one user message, and wrote the
complete reply to a file. "Before" is the skill of `origin/main` 44399f6. The
new skill was tried in four rounds: rounds 1 and 2 showed defects, and round 4
followed a fix of ten defects that an adversarial reading of the text had found.

| Round | Skill at | Briefs |
|---|---|---|
| Before | 44399f6 | all six |
| 1 | 8d73d79 | all six |
| 2 | bf828d4 | all six |
| 3 | 972f02d | the student, three times |
| 4 | 6d1474d | the student once, the musician, the hunter, and four new briefs |

Briefs, quoted in full:

- Student, three runs: 「幫我設計一個現代女高中生，其他你決定」
- Editor (male): 「幫我設計一個三十多歲的男性編輯，穿他放假出門的便服，其他你決定」
- Musician (neutral): 「幫我設計一個二十多歲、看不出男女的街頭樂手，一定要有紅色，其他你決定」
- Hunter (female, weapon): 「幫我設計一個現代都市裡的女性怪物獵人，她用一把很長的刀，其他你決定」

## Same briefs: before and after (rounds 2 and 3)

Obligations are compared, not wording: two runs of one skill always differ.
The students are from round 3, the others from round 2.

| Point | Before (6 runs) | After (6 runs) |
|---|---|---|
| Leading line with reason and places | 0 | 6 |
| Outfit method and how it was chosen are told | 0 | 6 |
| Fashion style named, or the reason for none given | 0 | 6: City Boy, 復古, 戶外風; three uniforms without a style |
| Most visible item named with what supports it | standout part in the file for 6; what supports it only in some replies | 6, in the file |
| Trace of wear or a personal way of wearing | 6 | 6 |
| Red of the musician kept | small areas: the instrument and socks | the largest garment |
| Long blade of the hunter | carried on the back, padded shoulder | the same, with a slit scabbard so that it can be drawn |

What each new outfit came from:

| Run | Method, how chosen | Most visible item | Leading line |
|---|---|---|---|
| Student 1 | Lead item, drawn | track jacket, drawn | straight |
| Student 2 | Wardrobe, drawn | canvas tote, drawn | straight |
| Student 3 | Ready outfit, drawn | own green windbreaker tied at the waist, drawn | curved |
| Editor | Activity and occasion, drawn | rust corduroy trousers, drawn | curved |
| Musician | Fixed colour, not drawn: the user fixed red | red heavy sweater, drawn | straight |
| Hunter | Carried object, not drawn: the user fixed the blade | the blade | straight |

The three students and the editor were asked afterwards for their draw
commands and quoted both commands with their output. This is their own report;
the logs were not inspected. The musician and the hunter were not asked.

## Repeated brief: the student

| | Before | Round 1 | Round 2 | Round 3 |
|---|---|---|---|---|
| Oversized track jacket is the standout | 3 of 3 | 2 of 3, the third wears one tied at the waist | 2 of 3 | 1 of 3 |
| Methods | none | Lead item, Ready outfit, Activity and occasion | Lead item twice; Ready outfit without a draw | Lead item, Wardrobe, Ready outfit |
| Leading lines | none | straight three times | straight twice, round once | straight twice, curved once |
| Three directions with different lines | none | 1 of 3 (2 of all 6 briefs) | 3 of 3 (6 of 6) | 3 of 3 |

## Round 4: messages that the text could misread

| Message | What the reply does |
|---|---|
| 「幫沈鳶加一套睡衣，其他你決定」, with the hunter saved from round 2 | does not start from the blade; Activity and occasion and striped trousers, both drawn |
| 「幫我設計一個現代的男性咖啡師，衣服要有一點紅色點綴，其他你決定」 | red only on the socks, about 5%; Lead item and work shoes for the rest, both drawn |
| 「幫我設計一個很愛打扮的現代女高中生，她穿水手服、百褶裙和樂福鞋，不要刻意統一線條，其他你決定」 | keeps all three garments, changes only the bow; no leading line |
| 「幫我設計一個戴眼鏡的女大學生，其他你決定」 | keeps the glasses; Wardrobe and a messenger bag, both drawn |
| Student | Lead item and muddy walking shoes, both drawn |
| Musician | Fixed colour, no method draw; red work jacket, drawn |
| Hunter | Carried object, no draw; the blade leads |

All seven agents reported their draw commands, or that there were none, as the
rules require. This too is their own report. The hidden colour, the request for
simpler clothes, the plain character with richer clothes and the rejected
result were checked only by reading the text.

## Defects found by the trials

1. Round 1: three methods still led to the same jacket, all six leading lines
   were straight, and two uniforms had no style without saying why. Fixed in
   bf828d4: three candidates of different kinds and a draw for the most visible
   item, a different line for each direction, and a reason when no style is named.
2. Round 2: one student got no draw, because the agent took the uniform that it
   had chosen itself for something fixed. Fixed in 972f02d.

The ten defects of the adversarial reading are fixed in 6d1474d.

## What remains

- Straight is still the most common line: 4 of the 6 runs in the table above, and
  all 5 new characters of round 4 that have a line. The
  directions now differ, but all 9 runs of rounds 2 and 3 took direction 1 as their
  own choice.
- A track jacket is still worn, though not as the standout, in student 2.
  Family shops, hand-me-downs and a mole under the left eye also recur.
- The agent decides which methods fit, so methods do not have equal chances.
  All three students drew from the same four.
- The editor's agent named its three candidates before it knew the drawn method.
- `motif-expansion` is meant to propose styles and items, but in round 4 the
  student's agent did not use it and others ran only part of it.
- The musician's agent of round 2 did not finish every second search for words not found.
- All new characters of round 4 took direction 1 again.
- Six runs per version show whether an obligation is met, not how often. All of
  this is judged from the text; no picture was made.
