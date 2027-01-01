# Acceptance test report: prompt-compile (revised after independent review)

Review round 1 verdict NEEDS_REVISION (fatal: coverage definition,
mapping aggregation, tag provenance). Fixes applied: anchor core/
attribute split with fragment mapping, per-field template, unverified
tags outside prompt, execution rules (no anchors / scene / dialect /
conflict / count), guides-only unified, trial rerun.

| # | Case | Result |
|---|---|---|
| 1 | Trial both dialects, core coverage | PASS 6/6 both, fragments listed |
| 1b | Coverage-fail case (anchor removed) | PASS gate stops, documented |
| 2 | natural exclusion positive restatement; danbooru no score_*/BREAK | PASS with real exclusion case |
| 3 | Per-field loss rows incl. name/age/role/hex/side | PASS |
| 4 | Unverified tags outside prompt; open field uncompiled | PASS (all non-file tags marked; no lookup ran) |
| 5 | No image generation | PASS structure test |

Not verified: full repo pytest (private, no clone; structure tests run
by direct call), host auto-trigger, visual-lexicon lookup in trial
(tags therefore all unverified), real saved user character file (trial
character authored in character-file shape).
