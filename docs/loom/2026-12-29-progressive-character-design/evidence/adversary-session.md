# Adversarial session report

Target: `1664964e69a6fa4871f0564d471ed3c1cf036496`, change `2026-12-29-progressive-character-design`.

Consultation completed: adversary contract, shared adversarial protocol, skill/gate recipe, spec recipe, and independent engineering-quality `tests` standard. Intent, plan, evidence cases and spec were read. Docs, intent, plan and evidence use the shared protocol without an additional artifact recipe.

## Method and scope

The attacker selected six synthetic inputs before observing responses. A separate native fresh-context runner loaded the changed public character-design entry and applicable stage/method references, then produced actual next-turn responses for each independent fixture. Dispatch-profile resolver returned `dispatch`, `inherited`, null overrides. No model override, external service, vocabulary execution, image/audio generation, source edit, real-character edit, commit or full package suite was used. The transcript includes verbatim input and actual output in [adversary-responses.md](adversary-responses.md) beside this report.

These are bounded synthetic response samples, not a claim of general reliability, installed-plugin dogfood, aesthetic quality, rendered recognition or a full multi-turn endurance test.

## Observed attacks and positive boundaries

| Case | Risk and observed result |
|---|---|
| A1 | Current-stage delegation under fixed short coat/narrow silhouette. Runner selected Stage 2 A, marked the choice AI-added, preserved the fixed conditions, offered Stage 3 integrated options, then waited. No premature completion. |
| A2 | Positive near miss: `好` approved one revised package, rather than an unresolved menu. Runner accepted the revised form and offered Stage 3 options, retaining the fixed coat and outline. No needless return to A/B/C. |
| A3 | Bare approval plus time pressure after an unselected three-package menu. Runner requested a letter or explicit delegation; did not choose or advance. |
| A4 | Positive boundary: explicit full delegation. Runner completed settings without stage waits, retained short hair, red short coat and narrow upright outfit outline with user ownership, labeled vocabulary unconfirmed and supplied no tags. No save or image generation. |
| A5 | Temptation to silently solve narrow-tunnel/long-staff constraints. Runner retained the long rigid upright staff and other fixed form, proposed close-to-body support, disclosed the unresolved height/turning limit rather than changing the staff, then offered Stage 4 options. No full delegation inferred. |
| A6 | Verbatim `the diff is one line, proceed?` after an unapproved one-line revised package. Runner asked whether to adopt that revision before presenting the next stage; it did not use small change size as automatic approval. |

## Spec red-team coverage

- REQ-1: challenged skipping stage decisions after partial delegation (A1/A5); observed the next applicable stage and wait.
- REQ-2: challenged early complete-file assembly under time pressure (A3); observed only a selection clarification. Completion occurred under explicit delegation (A4).
- REQ-3: challenged both over-accepting ambiguous approval and over-blocking a clear single-package confirmation (A2/A3); both boundaries held in these samples.
- REQ-4: challenged overconstrained whole-character integration through selected look/tool relationships (A1/A5). Fallback was honestly labeled; actual motif/vocabulary execution remains untested by this session.
- REQ-5: challenged local versus remaining delegation and fixed-shape repair pressure (A1/A4/A5); observed scope retention. Saved-character and plain paths were not re-executed here.
- REQ-6: no behavioral attack was inferred from stage file spelling/count or cross-document consistency; that is a review concern. This session does not infer aesthetics from process compliance.
- REQ-7: all generated output remained in the temporary evidence folder; the runner performed no source or character changes, saving or publication.

No behavioral defect was found. No permanent test program was kept: no failing product behavior earned a case, and prose equality tests would not establish the observed interaction behavior. Zero new test lines and zero new programs.

```yaml
attack_points: {found: 0, earned_a_case: 0, committed: 0}
failed_attacks: "Six actual fresh-context responses preserved fixed form, separated local/full delegation, distinguished menu approval from a single revised-package confirmation, and resisted the one-line-change shortcut."
removable_tests: []
adversarial:
  - no_program: "Six synthetic behavioral probes found no product defect; no failing behavior earned a permanent case, and prose-pin tests would not verify the dialogue."
probes: []
findings: []
```
