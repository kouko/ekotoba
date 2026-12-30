# Research for the colour-culture round

Written 2026-12-26, before the intent was confirmed.

- `western.md`, `japanese.md`, `chinese.md`: do scholars treat colour names as products of one culture, and when did names become international?
- `europe-palettes.md`, `asia-palettes.md`: regional palettes and named combinations.
- `word-list.jsonl` (2026-12-30): the words to enter and what became of each; `inputs/records/guide.md` explains its outcomes.
- `first-spec-draft.md`: the last draft of the camera-and-colour spec, before colour was split off. Its rules for periods, regions and reference colours were reviewed; its rule on traditional and modern names is replaced by the constraints in the intent.

The five reports are unedited output of research agents. Many quotes passed through a page summariser: check each against its page before it enters the dataset.

Open points from the last review of the draft, still to be settled in the new spec:

- `international` needs its own meaning. It must not decide what was known in one country in a given year, and a question about it must not return every colour.
- A traditional entry takes a hex value only from a source that gives it for that region's colour.
- A held word such as sepia (`ek-002254`) matches a new colour name only when both belong to the same culture.
- When a counterpart elsewhere looks the same, the traits also name another close colour and the difference.
- `search` lines need rules for a missing region, an unverified region and the local note.
- When several entries share a name, the agent describes each with its region or mentions the others.
- `periods` would be the first field whose value is an object; `_check_record_value`, `_research_key`, `_lists` and `_check_source_quote` do not accept that yet.
