---
name: design-flow
description: Decision discipline for design work that will be reused, handed off, or revised across sessions - opens a brief with checkable success criteria and constraint lanes (must / aim / room), runs stage gates G0-G4 with PASS/CONCERNS/FAIL verdicts, records decisions with rejected alternatives, and governs change-after-lock. Domain skills (character-design, appearance-design, concept-design, costume-design) call it at open, direction choice, lock, and change; users invoke it directly for project-level work spanning multiple assets, or with requests such as "design brief first", "lock the direction", "record this decision". It never designs the asset itself and never selects a direction unless delegated. Skip for one-off casual images and single-session work with no reuse or handoff.
---

# design-flow

Decision discipline shared by the ekotoba design skills. Domain skills own
method and output; this skill owns the brief, the gates, and the record.
Callers invoke it by name and pass a compact request; it never reads sibling
skill internals and never produces design content.

## When to engage (scope ladder)

| Scope | Typical work | What runs |
|---|---|---|
| Light | Single illustration / one-off image | 3-line brief, G0 + G1 only, no decision record |
| Standard | One reusable asset (character, outfit, scene) | Full brief, G0-G3, decision record |
| Project | Cast + scenes, multiple assets | Asset list first, then standard per asset, G4 close |

Engage when decisions will be reused, handed off, or expensive to change.
If the caller cannot reach this skill, it proceeds with its own flow and
notes that gates did not run; this skill is an enhancement layer, never a
dependency that blocks design work.

Light vs skip: a one-off image with no reuse, handoff, or later revision
does not engage this skill at all. Light scope is for a single picture
whose direction choice still matters (will be shown, compared, or revised
once): 3-line brief plus G0+G1.

## Caller contract

Domain skills call at four moments: open (brief), direction choice (G1),
lock (G2/G3), and change-after-lock. The caller passes: asset type, scope,
fixed/open choices, and the current proposal summary. This skill returns:
verdict token, unmet tests if any, and the record entry to file. It does
not select directions, edit designs, or advance the caller's stage unless
the user explicitly delegated that decision.

## The brief

Open every engagement by fixing the brief (`templates/brief.md`):

- Purpose and receiver: what this asset is for, who takes it next.
- Audience and use context.
- Asset role in the larger set (hero / supporting / background), if any.
- References with take/ignore notes; never a bare reference dump.
- Non-goals: what this asset must not become.
- Delivery spec: files, views, format, naming.
- Success criteria: 2-3 checkable statements. "Looks good" is not a
  criterion; "silhouette distinct from the other two cast members at 48px"
  is. Feedback later cites criteria, not taste.

Constraints go in three lanes, kept separate from ownership marks
(user-decided / AI-filled / undecided):

| Lane | Meaning |
|---|---|
| must | Hard constraints; violating one fails the gate |
| aim | The intended impression to hit; judged, not binary |
| room | Explicitly open space for the designer/agent to explore |

Plus a ban list: known cliches and reflex answers for this brief, named
before divergence starts.

Brief and record files: standard/project briefs and decision records live
beside the asset file as `<asset>-brief.md` and
`<asset>-decision-record.md` in the caller's working folder; the caller
writes them, this skill supplies content. Light scope writes the G1
rejected-direction note into the same brief file - light has no separate
decision record, not no record.

Each success criterion states its measurement method (how it will be
checked: at what size, against what, by whom). A criterion with no
measurement method is recorded in the aim lane, never as must.

## Gates

Each gate asks exactly one question. Between gates the domain skill works
freely; this skill does not intervene.

| Gate | Question | Pass test |
|---|---|---|
| G0 Brief | Is the brief complete enough to start? | Criteria checkable, lanes filled, ban list named |
| G1 Direction | Which direction? | One direction chosen; rejected ones recorded with reasons |
| G2 Design lock | Is the design itself settled? | Criteria met or explicitly waived with reason |
| G3 Asset lock | Is the delivered file final? | Delivery spec met; ownership marks resolved or carried as undecided |
| G4 Close | Project only: is the set coherent? | Cross-asset audit done (line-up, palette, naming) |

Every gate verdict is one token: `PASS`, `CONCERNS` (proceed, concerns
recorded), or `FAIL` (return with the specific unmet test). Silence rule:
if the user does not respond to a gate summary within the agreed window,
treat as reviewed only when that was agreed at G0; otherwise
wait. Never invent approval.

- Gate judge: the user judges gates, or the agent when explicitly
  delegated; the verdict and judge are recorded together.
- CONCERNS vs FAIL: FAIL when a must-lane constraint or a success
  criterion is unmet; CONCERNS only when all musts and criteria pass but a
  named aim-lane or quality concern remains.
- G0 completeness: purpose, receiver, delivery spec, criteria with
  measurement methods, lanes, and ban list are all required; missing any
  is FAIL.
- G1 completeness: PASS requires the full five-field record (decision,
  criterion-linked reason, rejected with reasons, decider, revisit-if),
  not only the choice.
- Waive: a criterion may be waived only by the user (or explicit
  delegation) with reason recorded; a must-lane constraint cannot be
  waived at a gate - changing it reopens G0.
- Silence: without an agreed silence rule, remind once, then wait; never
  treat silence as approval.

## Decision record

At G1 and later, append to the asset's decision record
(`templates/decision-record.md`), five fields per decision:

1. Decision
2. Reason (cite the success criterion it serves)
3. Rejected alternatives and why
4. Decided by (user / AI-delegated, with delegation scope)
5. Revisit-if: the condition that would reopen this decision

Rejected alternatives stay rejected in later rounds unless revisit-if
fires. Do not re-propose them under a new name.

The record entry includes the gate verdict and who judged it.

## Revision discipline

- About two revision rounds per stage: round one fixes direction-level
  issues, round two fixes execution. Needing a third round is a signal to
  re-examine the brief criteria, not to keep polishing.
- Direction change after G1 is new work: state ripple cost (what else
  changes) and get explicit confirmation before unlocking.
- Feedback format: separate observation / interpretation / taste. Convert
  adjective feedback ("more elegant") into contrast options or a ranking
  task before acting on it.

- Small changes after lock: a change that alters no success criterion,
  must-lane item, or locked direction is execution detail, no gate;
  anything else is change-after-lock with ripple cost first.
