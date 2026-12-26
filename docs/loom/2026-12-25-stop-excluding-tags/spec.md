# Stop excluding tags — spec
intent: 2026-12-25-stop-excluding-tags@194eadc
confirmed-behavior: 2026-12-26 @0ee1be9
pre-build-review: not-required — content, rule and doc changes on an existing dataset; no new or renamed contract, no data leaves the machine, and every requirement is already concrete in the confirmed intent

## Requirements

REQ-1 — The 17 formerly excluded tags are findable
  WHEN the user searches in Chinese, Japanese or English for any of the 17 tags that were excluded (bitch_brat, child_on_child, kodomo_doushi, kono_lolicon_domome, loli, lolicon, mesugaki, onee-loli, onee-shota, oneshota, onii-shota, oppai_loli, rori, short_stack, shortstack, shota, training_bra), the ekotoba search shall list that tag with the same columns shown for any other tag → Acceptance #1

REQ-2 — A formerly excluded tag shows its full entry
  WHEN the user shows or checks any of the 17 formerly excluded tags, ekotoba shall display the full entry — names, category, sources, confirmation and research status — instead of 「已排除」 → Acceptance #2

REQ-3 — The exclusion list ends up empty and the rebuild passes
  WHEN the dataset is rebuilt, the build shall produce an empty exclusion list in both `inputs/exclusions.jsonl` and `plugin/data/excluded.jsonl`, and every build check shall pass → Acceptance #3

REQ-4 — The criteria no longer exclude for sexualising minors
  WHEN a candidate tag is judged under the inclusion criteria, the criteria shall contain no 「sexualises minors → exclude」 rule, and no newly judged tag shall be excluded for that reason → Acceptance #4

REQ-5 — The standing docs stop stating the exclusion
  The product principles, the README and the skill description shall no longer state that tags sexualising minors are excluded → Acceptance #5

REQ-6 — The image-prompt intent loses its two minor clauses
  The image-prompt intent file shall no longer contain the acceptance clause 「描述把未成年人性化時，不會產生提示詞，並會說明原因」 nor the out-of-scope item 「把未成年人性化的內容」 → Acceptance #6

REQ-7 — The two reject rules keep working
  WHILE quality words and site/file-info words are judged, the two reject rules shall remain in force, and such words shall remain uncollected → Acceptance #7

REQ-8 — Harmless words keep their results
  WHEN the user searches for a harmless-list word (e.g. ゴスロリ, 蘿莉塔, ロリポップ, ベビードール), the results shall be the same entries as before the change → Acceptance #8

REQ-9 — Placement and names come from the existing criteria and sources
  WHEN the 17 tags are collected, their category, subcategory, names and translations shall follow the existing inclusion criteria and source data, and a field with no source content shall stay empty while the English name remains searchable → Acceptance #9

REQ-10 — The build no longer removes text for sexualising minors
  WHEN the dataset is rebuilt, the build shall drop no text on the ground that it sexualises minors, and text dropped under that ground before this change shall be present in its entry → Acceptance #10

## Design decision

- user-decided (2026-12-26, fork answer 「現在先改吧」) — the text-level `minor` drop retires with this change. [SUPERSEDES the re-anchor below.] `DROP_REASONS` becomes `("wrong",)`; the 18 `minor` rows leave `inputs/dropped-claims.jsonl`; the guide's Notes loses its `minor` issue type; the re-anchored sweep tests go with it; the rebuild restores the dropped texts. `wrong` (3,746 rows — wrong object, wrong sense, Chinese in a Japanese field) stays: it is data quality, not adult content. Reason: the user's direction is that nothing is removed any more, and the minor drop is the last removal keyed on sexualising minors.

- user-decided — the work lands on the existing `adout-prompt` branch, no new branch or worktree (intent Constraints).
- user-decided — the PRINCIPLES.md line 「Won't do：把未成年人性化的內容」 is deleted, not reworded (answer at decision point ①).
- user-decided — the image-prompt intent's acceptance clause and its out-of-scope item are both deleted in this change (answers at decision point ①).
- agent-decided — the 17 tags re-enter through the normal selection flow: a `select` verdict per key with category/subcategory placed by the judging guide's Step 4 tables (e.g. the underwear row for `training_bra`, `subject/gender-age` for age-group words, `subject/relationship` for `kodomo_doushi`), recorded by `pipeline/selection.py`'s `record`; ids continue by the existing rule. Reason: the record flow already writes everything the build reads, and placement stays under the same criteria as every other tag — no special import path.
- agent-decided — `inputs/exclusion-rules.json` loses its `exclude` rule and its `check` rule; the two `reject` rules stay, and the `harmless`/`reviewed` lists stay untouched. Reason: a rule decides again on every run, so keeping the `exclude` rule would re-exclude the 17; the `check` rule exists only to feed the minor question; the harmless phrases are inert against the reject rules, so rules.py and its docs need no change.
- agent-decided — the exclusion/hold mechanism stays in the code (`build.py`'s blocked checks, `cli.py`/`dataset.py`'s `excluded`/`held` statuses, `held.jsonl`) with empty data; the `check` output 「已排除」 remains reachable in the contract but no tag routes to it after the rebuild. Reason: removing the mechanism would touch the documented JSON contract and about ten test files with no user-visible difference; empty data already exercises it.
- agent-decided — the judging guide loses Step 1 (「what sexualises minors」, including its `exclude`/`hold` verdicts and the 「Order of the decision」 row that uses them); the order becomes: not vocabulary → `reject`; unclear or no place → `review`; otherwise `select` with its place. The sentence 「The user included adult content on 2026-12-23」 goes with it — Step 4's tables already give explicit words a place, and the README states the inclusion. Reason: the request retires the exclusion outcome, and every remaining reference to it is a dangling one.
- agent-decided — the guide's notes section keeps its `minor` issue type but its definition is re-anchored inline (a text that describes a child, or a child-like person, in a sexual context) instead of 「as in step 1」. Reason: the notes record a fact about texts independently of the retired exclusion; deleting the issue type would be scope beyond the request.
- agent-decided — `plugin/skills/visual-vocabulary/SKILL.md` loses the two sentences 「Tags that sexualise minors are excluded: searches never list them, and `check` gives the reason. Pass that reason on and suggest no replacement.」; 「Adult words are part of the dataset and appear in ordinary results.」 stays. Reason: same requirement, minimal edit.
- agent-decided — the README loses the bullet 「排除把未成年人性化的標籤。搜尋不會列出，`check` 會顯示排除原因。」; the 成人詞彙 bullet stays; the count line 「基礎視覺共 9,611 筆詞彙」 is updated to the rebuilt count. Reason: the bullet traces to the request; a stale count in a doc the same change edits would be a new error.
- agent-decided — the closed `expand-design-fields` intent keeps its wording (「未成年內容界線繼續適用」 and its out-of-scope item): it records what was decided then. Only the open image-prompt intent changes, by the user's instruction. Reason: surgical edits — past confirmed records are not rewritten.
- agent-decided — tag resolution accepts either delimiter spelling: `check` and `show` resolve a tag or alias with hyphens, underscores or spaces alike (`plugin/ekotoba/cli.py`'s `_tag_form` normalises both sides of the comparison; the probe's 34 delimiter rows pin it). Reason: pre-fix the change disagreed with itself — `search onee_loli` resolved to ek-010992 while `check onee_loli` said 不在資料集中 — and emptying the blocked list would otherwise have orphaned the delimiter equivalence the blocked map alone carried. The spec+adversarial reviewer adjudicated keep over the smaller exact-match shape (its deletion-first finding), rebutted by the search/check agreement.

## Alternatives considered

- Keep the `exclude` rule and only clear `exclusions.jsonl` — rejected: a rule decides again on every run, so the 17 would be excluded anew.
- Remove the exclusion mechanism from build/cli/dataset entirely — rejected: it touches the documented JSON contract and about ten test files with no user-visible difference.
- Wait for the image-prompt intent's own re-confirmation to edit it — rejected: the user chose to do it in this change.
- Also update the closed `expand-design-fields` intent's stale boundary lines — rejected: they record that change's decision at its date.

## Current state evidence

- Forward: `pipeline/selection.py`'s `record` writes the verdicts the build reads (selection.jsonl, exclusions.jsonl, held.jsonl); `inputs/exclusion-rules.json`'s rules are re-applied on every run through `pipeline/rules.py`.
- Reverse: `pipeline/build.py:229-241` fails a selected key that is excluded or held, `:524-532` requires the aliases of an excluded/held key to be listed, `:610` flags a correction that brings excluded content in; `plugin/ekotoba/cli.py:698-700` renders `check`'s 「已排除：{reason}」; `plugin/ekotoba/dataset.py` loads `excluded.jsonl` and `held.jsonl`.
- Error: today `ekotoba check loli` prints 「已排除：把未成年人性化的標籤」 and search never lists the 17; a build fails when a selected key is also excluded (`build.py:241`).
- Data: `inputs/exclusions.jsonl` and `plugin/data/excluded.jsonl` hold 17 rows `{"tag","reason","origin"}` (12 `rule`, 5 `ai`); `exclusion-rules.json` holds four rules (one `exclude`, two `reject`, one `check`) plus the harmless list; the 17 keys have no rows in `selection.jsonl`.
- Boundary: the two reject rules, the harmless words' search results, the CLI's output format and JSON contract, the creators domain, and the `styles`/`design`/`sources` commands are unchanged.

## UI flows

All commands are offline and instant — no progress output exists or is added.

**search**
- User searches for a formerly excluded tag (e.g. `search loli`) → the tag's row appears in the result list with the same columns as every other tag (id, names, usage count, status); exit 0. Today the same search lists nothing for the tag itself.
- User searches for a harmless word (e.g. `search ゴスロリ`, `search 蘿莉塔`) → the same entries as today (the 洛麗塔/蘿莉塔 fashion words); exit 0.
- User searches for something in the dataset has no match for → the unchanged no-results message listing the tried words.
- Every other search behaviour (`--all`, `--json`, `--domain`, the creators notice) is unchanged.

**check**
- User checks a formerly excluded tag (`check loli`) → the full entry: names, category, sources, confirmation and research status with per-value marks; exit 0. Today it prints 「已排除：把未成年人性化的標籤」.
- User checks a tag that is not in the dataset → the unchanged 「不在資料集中；Danbooru 上仍可能有這個標籤」.
- User checks a retired tag → the unchanged retired message.

**show**
- User shows one of the 17 tags (by key or by the id a search returned) → the full entry, the same view every other tag gets. A search row and `show <id>` form one path: search lists, show explains.

**Rebuild (`pipeline.maintain rebuild`)** — the user runs it after the inputs change; success is the passing check output and the regenerated `plugin/data/`; a failed check leaves the dataset unchanged and names the failing item, as today.

**Paths.** No new surface is added; the 「已排除」 output stays in the contract but no tag reaches it after the rebuild. Nothing is sent anywhere; the deleted rows and doc lines stay recoverable in git history.