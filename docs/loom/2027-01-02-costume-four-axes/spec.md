# Spec: costume four axes

intent: 2027-01-02-costume-four-axes — implement the costume specification settled by Chang on 2027-01-02 (four axes, hybrid decision order, column scan), replacing the five-axis draft; archetype axis deleted.
pre-build-review: not-required — text skill rules, no security/irreversible/public-contract risk; old costume files stay readable.

## Requirements
REQ-1 — Layer matrix
  WHEN a full outfit is designed, items shall be organized layer → part → item: L0 base (skin interface), L1 mid (structure and silhouette volume), L2 shell (protective outer shell), L3 over (identity switching and carrying); parts head/neck/torso/arms/hands/waist/legs/feet/back. Layer is the item's role in this outfit, assigned by purpose, not an intrinsic property. No item is mandatory, a whole layer may be empty, several items may share layer and part, cross-part items take a primary part plus `spans`, and local overlap exceptions use `underneath`. A fully invisible L0 item is not a design item unless toggle/underdraw/life logic needs it → Acceptance #1
REQ-2 — Silhouette as a mandatory step before garment selection
  The silhouette step shall record `silhouette_shape` (A/H/X/Y/O), `balance` (symmetric/asymmetric), `volume_distribution` (top/bottom/balanced/ends) and landmark prose (position, relative ratio against the base body's shoulder width, front/back depth, edge texture, length and exposure lines). No global volume scale. Prose wins over enum on conflict; X/Y state whether costume landmarks or the base body make them → Acceptance #1, #2
REQ-3 — Category as variant entries
  Shape variants (fit, length, sleeve, collar) shall be independent vocabulary entries; selecting the entry selects the variant. Modifier composition is fallback only and marks a missing entry. Wearing-state variants (open, rolled sleeves, hood down) stay prose, switched by `toggle: variant`. No category enum → Acceptance #1
REQ-4 — Material prose plus lead-item three-zone check
  Ordinary items record material name plus surface response the model cannot guess. The lead item (silhouette landmark carrier) shall pass Base/Field, Contrasting Callouts and Trims/Fastenings/Motion checks, `none` where absent, recorded as prose. Where material must hold the silhouette, the support method is stated → Acceptance #1
REQ-5 — Hybrid decision order and anti-omission
  Order: life/occasion + density → silhouette target → L0→L3 layer-by-layer questioning (each layer scans the whole body; an empty layer states `none` with a reason) → interface compatibility check (socks×shoes, underlayer×neckline/hem, glove liner×cuff, hat liner×hairstyle; fix L0 first) → column scan (head/hands/legs/feet across L0–L3; interface cells legs/feet L0, hands L1/L2, head L1/L2 state item or `none` with a reason; other empty cells stay empty) → deletion test and outfit check → Acceptance #1, #2
REQ-6 — Anti-stuffing
  Every item answers warmth/protection/silhouette/identity/carrying or is deleted. Density ceilings are soft review triggers, worded as must-not-exceed: simple 7 items L3≤1, moderate 10 L3≤2, ornate 14 L3≤3. Counting: a pair counts as one; non-removable components merge into the main item; independently wearable items count separately → Acceptance #1
REQ-7 — Shape language, two lines
  appearance-design owns the identity line (face/hair/body, cross-outfit anchor; the former Leading Line is an input, not a command). costume-design owns the overall line (base body plus this outfit), which may echo, contrast or override the identity line; an override states its reason and keeps at least one identity feature. The silhouette step checks both lines → Acceptance #1, #3
REQ-8 — Colour boundary
  Colour is not a costume axis; color-design owns hue choice via its Context Lock. Costume material records surface response, the three-zone check records contrast structure, pattern kind and scale belong to costume, pattern colours to color-design → Acceptance #1
REQ-9 — carried_props minimum interface and handoff annotations
  Each carried prop records one line: name, significance (signature/everyday), relation (worn/mounted/hand-held). Worn/mounted items may also enter the layer matrix; hand-held items stay interface-only but may be silhouette landmarks. Optional production annotations use industry terms: `separate_part`, `physics` (rigid/follow/spring), `underneath` (underdraw/complete), `toggle` (none/on-off/variant) → Acceptance #1
REQ-10 — Compile mapping
  prompt-compile shall carry settled silhouette fields, layer-matrix items with interface `none` decisions, material prose and carried-prop landmarks into the outfit segment; unsettled fields stay open and are never invented → Acceptance #2

## Design decision
Four axes only (layer/silhouette/category/material). The archetype axis was deleted by Chang: it has no prompt-compile consumer, its three construction types cannot hold ACG exaggerated construction (knit stretch, moulded shell, petticoat), and construction plausibility dilutes exaggeration; construction knowledge stays as prose guidance, noted in the specification only when non-default. Layer definitions borrow the functional-clothing system (base/mid/shell from outdoor layering, over from costume worldbuilding) and must not be presented as a character-design industry standard. Density numbers are ekotoba's own guardrail pending dogfood calibration, not an industry standard.

## Alternatives considered
- Coverage four questions (headwear/gloves/legwear/footwear): rejected by test — `legwear` is answered by trousers and socks disappear (mountain socks 1/4).
- Scan reminder without required answers: rejected by test — blank and deliberate absence stay indistinguishable.
- Pure L0→L3 sequential decision without interface check: rejected after image comparison — richer layering (visible camisole) but socks inside sandals; hybrid keeps the questioning and adds compatibility.
- Volume scale enum and regional measurement table: rejected by the eight-brief exaggeration test (8/8 oversized, no discrimination; table invites invented differences).
- Category modifier composition as the main mechanism: rejected by Chang — variants become entries, composition is fallback.
- Copying costume variant vocabulary in this change: deferred — this change sets the rule and format; the vocabulary copy/reorganization is a follow-up, as with appearance in PR #70.

## Current state evidence
- Forward: costume.md has torso-centred Layer 0–3 examples, three construction archetypes as a per-garment classification and a template field, density without numbers, and an outfit check that permits blanks — forgotten and deliberately absent look identical; hats and gloves are unnamed.
- Reverse: outfit-styling inherits the large shape and leading line; silhouette is mandatory only inside the Silhouette method. appearance body.md Leading Line commands hair, clothes, shoes and carried items.
- Error: socks missed in 3/4 mountain-brief runs under both earlier checks; column scan reached 6/6 with interface statements complete in 33/33 runs.
- Data: existing costume and character files use the old rows; they must stay readable, new fields open when absent.
- Boundary: character core, face/hair/body axes, color-design internals and motif-expansion untouched; selective exaggeration remains a separate discussion.
