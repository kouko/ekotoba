# Trial compile: 阿澪， scene = 夜間巡站，站外雪地 (two separate compilations)

## IR anchors (core / attributes)
1. streaked hair / silver-white, left side
2. eyebrow scar / old, right tail
3. deep brown eyes / —
4. lean build, straight back / medium height
5. pendant / brass barometer, on cord
6. signature colours / deep indigo, cream, copper (hex attributes)

## natural prompt
A remote mountain ridge at night, snowfield and a small weather station
only, falling snow in a headlamp beam. A 34-year-old woman with
shoulder-length straight black hair with a silver-white streak on the
left side, an old scar at the tail of the right eyebrow, deep brown
eyes, lean build and straight back, wearing a brass barometer pendant
on a cord over a cream (#EDE6D6) turtleneck sweater and a deep indigo
(#1F3A5F) windproof jacket, copper (#B87333) pendant, crampon pouch at
her hip.

Exclusion case: forbidden "city" restated positively as "remote
mountain ridge, snowfield and station only" — no negative field, no
`no X`. Anchor core coverage 6/6, each core mapped above. No mood words
from 個性.

## danbooru-tag prompt (Illustrious/NoobAI)
masterpiece, best quality, 1girl, solo, shoulder-length hair, black hair,
streaked hair, scar, brown eyes, lean build, pendant, turtleneck sweater,
cream sweater, indigo jacket, headlamp, crampon pouch, snow, night,
mountain
Negative: blurry, extra fingers, summer clothes

Unverified tags (outside prompt; no lexicon lookup ran in this trial, so
every tag not in the character file's tag column is unverified):
shoulder-length hair, streaked hair, scar, brown eyes, lean build,
pendant, turtleneck sweater, cream sweater, indigo jacket, headlamp,
crampon pouch, snow, night, mountain — all marked 詞庫未收；標籤未確認
until lookup confirms them.

Anchor core coverage 6/6 (cores present; attributes lost listed below).

## Mapping table (per field)
| Source field | natural | danbooru-tag |
|---|---|---|
| 名字 | 遺失 (not visual) | 遺失 |
| 年齡 34／性別 | 對映 | 改寫 1girl (age band lost) |
| 身分 | 改寫 (station context) | 遺失 |
| 辨識特徵1 core+attributes | 對映 | core 對映；left/silver-white 遺失 |
| 辨識特徵2 core+attributes | 對映 | core 對映；old/right 遺失 |
| 眼色 | 對映 | 對映 |
| 體型 | 對映 | core 對映；medium height/straight back 遺失 |
| 固定配件 | 對映 | core 對映；brass/barometer/cord 遺失 |
| 配色三色 | 對映 (name+hex) | 改寫 colour names；hex 遺失 |
| 服裝 Layer1/2/3 | 改寫 layered sentence | 改寫 per-item tags; stacking semantics lost, order kept |
| 個性 | 遺失 guides only | 遺失 guides only |
| 鞋款 | open | open |

## Coverage-fail case
Removing anchor 4 from the danbooru prompt (as the first trial draft
did) fails the gate: core coverage 5/6, compile stops and returns the
uncovered anchor instead of delivering. This case is why core/attribute
split exists.

Forbidden-drift check: pass — no anchor negated, era kept, no score_*,
no BREAK.
