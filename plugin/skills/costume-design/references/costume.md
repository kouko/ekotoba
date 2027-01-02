# Clothes

Turn who the character is — or what a standalone uniform or garment must do — into garments that can be seen, item by item and part by part. 服裝 in `fields.md` says which garment stands in which row and how it is written.

Only dimensions an image model can use get a field. Functional logic, wear and wearing reasons stay prose. Every item needs life plausibility, and exaggeration lives in the styling itself, not in pose or dynamics. `[own suggestion]`

## Start from identity

Clothes tell the viewer who someone is and what part they play (https://cinapse.co/how-costume-design-shapes-the-way-we-see-characters-in-film/).

Take the job, era, place and habits already known, and give each important one a visible garment or detail. Decide what this person's days need from the garment and what they have done to it. Example, for one person only: a piano tuner's waistcoat has one deep pocket, pulled long by the tuning lever. `[own suggestion]`

For a minor, choose ordinary clothes that suit the age and never sexualise them. `[own suggestion]`

A *plain character* gets a simple base garment and no more than the wear of its daily life. It has no outfit method, no density, no most visible item and no outfit check, so skip `outfit-styling.md` and the decision order below; a redesign takes away pattern or items and keeps the outline of body and garments. `[own suggestion]`

## The four axes

An outfit is decided on four axes: `layer`, `silhouette`, `category`, `material`. Colour is not an axis (see "Colour boundary"). Construction is not an axis either: the three construction kinds under "Construction guidance" are design knowledge, noted in prose only when non-default. `[own suggestion]`

### Layer: layer → part → item

Organize every item of a full outfit in a layer × part matrix. The layer definitions borrow the functional-clothing system — base/mid/shell from outdoor layering, over from costume worldbuilding — and are not a character-design industry standard. `[own suggestion]`

| Layer | Purpose | Examples |
|---|---|---|
| L0 base | Skin interface: moisture, friction, hygiene | Underlayer, socks, tights, glove liners |
| L1 mid | Structure and silhouette volume | Sweater, trousers, everyday hat, ordinary gloves, cloth leg wraps |
| L2 shell | Protective outer shell | Windproof jacket, warm hat, hiking boots, gauntlets, hard shin guards |
| L3 over | Identity switching and carrying | Apron, cape, straps, crossbody bag, scarf |

Parts: `head / neck / torso / arms / hands / waist / legs / feet / back`.

- Layer is the item's role in this outfit, assigned **by purpose**, not by position and not an intrinsic property: a shirt alone is L1, under a sweater with only the collar showing it works as L0; an apron is L3 identity, never L2.
- No item is mandatory and a whole layer may be empty. Several items may share one layer and part; a layer is not a one-item slot.
- A cross-part item (dress, long coat, tall boots) takes its primary part plus a `spans` note; never split or duplicate it to fill cells.
- Local overlap exceptions (hood over hat, trouser hem over boot shaft) are written with `underneath`, never by changing the layer value.
- Cloth binding items are L1, hard protective items L2; bracers are judged by material hardness.
- A fully invisible L0 item is not a design item; record it only when `toggle`, `underneath` or life logic needs it. A visible L0 edge (camisole strap, sock above the shoe) is a design decision and stays.

### Silhouette: mandatory, before garment selection

Settle the silhouette target before naming garments, in every method, not only the Silhouette method. It records what the clothes add around the settled body; it never redefines body shape or proportion. `[own suggestion]`

- `silhouette_shape`: `A / H / X / Y / O`, judged by shoulder, waist and hem widths.
- `balance`: `symmetric / asymmetric` (left–right; sides are the character's own).
- `volume_distribution`: `top / bottom / balanced / ends` (where the volume sits).
- Landmark prose: which of head, shoulders, waist, back and feet enter the silhouette and which deliberately do not; each landmark's position, relative ratio (for width, against the base body's shoulder width), front/back depth, edge texture or rigidity, and the length and exposure lines (hem, sleeve length, exposed skin).
- No global volume scale: exaggerated styling is local expansion against local fit, and one scale value erases that contrast. Magnitude lives in distribution plus landmark ratios.
- Where enum and prose conflict, prose wins; the enum is an anchor only. An X or Y states whether costume landmarks or the base body make it, so compilation does not absorb it into body shape.
- Shape language runs on two lines. appearance-design owns the **identity line** (curved/straight/pointed carried by face, hair and body, the cross-outfit recognition anchor); costume-design owns the **overall line** of base body plus this outfit, which may echo, contrast or override the identity line. An override states its reason and keeps at least one identity feature readable. The silhouette step checks both lines. Landmarks name concrete forms (pointed collar, rounded shoe toe), never an abstract shape label.

### Category: variants are entries

No category enum. The item name is a vocabulary entry, and shape variants — fit, length, sleeve type, collar type — are independent entries of their own (`cropped jacket`, `oversized coat`, `knee-length wide-sleeve robe`): selecting the entry selects the variant. Modifier composition is fallback only when no entry exists, and the row marks the missing entry to add. Entries cover variants that exist and that image models recognize; never expand the full Cartesian product of dimensions. Wearing-state variants (open jacket, rolled sleeves, hood down) stay prose; state switching belongs to `toggle: variant`. `[own suggestion]`

### Material: prose, plus the lead item's three zones

An ordinary item records one line: material name plus the surface response a model cannot guess (stiffness, matte or sheen, translucency, wear). Material words carry their own priors; do not restate what wool or leather already implies. `[own suggestion]`

The lead item — the one carrying the silhouette landmark — passes a three-zone check, recorded as prose, `none` where a zone is absent:

1. **Base/Field**: primary fabric, weave/weight, base pattern and pattern scale.
2. **Contrasting Callouts**: only parts whose material or pattern differs from Base/Field — exact part, material, pattern, scale.
3. **Trims, Fastenings & Motion**: bindings, piping, buttons, clasps, cords, ties, pleats, and how the cloth hangs or moves.

Where a landmark depends on material to hold its shape (voluminous skirt, stiff collar, cocoon outline), state the support method; soft material silently erases the ratio anchor. Exaggeration is also material contrast — matte bodysuit against glossy shell, hard armour against draped cape — and those contrasts live in Callouts and Trims, the parts free prose drops first.

## Decision order

For a full outfit, in this order. `outfit-styling.md` chooses the method and the most visible item inside it; this order owns construction and checking. `[own suggestion]`

1. **Life, occasion and density.** Where it is worn, what the character does there, what they can afford and carry; density as below.
2. **Silhouette target**, as above, including the overall line.
3. **Layer by layer, L0→L1→L2→L3.** Each layer answers its own purpose across the whole body: L0 skin interface, L1 structure and volume, L2 protection, L3 identity and carrying. An empty layer states `none` with its reason (a summer outfit without a shell is correct). Questioning layer by layer is what surfaces interface items — socks, liners, underlayer edges — that garment-first design forgets.
4. **Interface compatibility.** Interface items are decided with their neighbours, never by layer alone: socks × shoes, underlayer × neckline and hem, glove liner × cuff, hat liner × hairstyle and fixed ornaments. Where they clash, change the L0 item first (sandals mean `none` socks, barefoot for drainage — or change the shoe); never distort the main styling to keep a filled cell.
5. **Column scan.** At finalization, scan head, hands, legs and feet across L0–L3. Interface cells — legs/feet L0, hands L1/L2, head L1/L2 — hold an item or an explicit `none` with a one-sentence reason; blank is not a decision. Every other empty cell is normal and stays empty: the scan verifies decisions, it does not fill the matrix.
6. **Deletion test and outfit check**, below, including the shrunk-silhouette check.

## Density and anti-stuffing

*Density* is how much decoration the outfit has. Note it before designing (めめんち p.32). For a new outfit, follow what the user said: 「簡單一點」 or 「普通的衣服」 is 簡潔, 「華麗一點」 is 繁複. If they said nothing, take 適中. `[own suggestion]`

| Density | What the outfit has | Item ceiling |
|---|---|---|
| 簡潔 | Few garments, mostly blank, and one item or part that stands out, which may be only a cut or one detail. In a modern setting a base outfit can already be enough (双木樹 p.52) | must not exceed 7 items, L3 at most 1 |
| 適中 | At least one item or part that clearly stands out, and layering or a change of cut; the rest is quiet | must not exceed 10 items, L3 at most 2 |
| 繁複 | Several rich parts, one of which leads, and some quiet areas. Repeated or aligned elements hold it together; many kinds without order look messy (めめんち p.27) | must not exceed 14 items, L3 at most 3 |

The ceilings are a soft review trigger, this skill's own guardrail pending calibration, not an industry standard and not a target: exceeding one is allowed only after every item passes the reason gate again. Counting: a pair (shoes, socks, gloves) counts as one; non-removable components (hood, neck curtain, mask) merge into their main item; independently wearable items (whistle, sunglasses) count separately. `[own suggestion]`

**Reason gate.** Every item answers one of warmth, protection, silhouette, identity or carrying. An item that answers none is deleted, however well it fills a cell. The deletion test at finalization imagines each item removed; if the design does not worsen, the removal stands. `[own suggestion]`

## Construction guidance

Three construction kinds decide which structural parts exist (Burnham 1973; GarmentCode). This classification is this skill's own synthesis from dress history and computational garment modelling, not an industry standard and not a per-item field: category words already imply most of it (kimono is flat-cut, sari is draped), so note construction in prose only when non-default or deliberately hybrid. `[own suggestion]`

1. **Tailored 3D cut-and-sew**: curved panels, darts, sleeves, lapels, collars, cuffs, structured seams (Western suits, coats, tailored jackets).
2. **Flat-cut geometric / bindings**: straight or rectangular woven panels, wide bands, hems, linings, wrap/tie closures (kimono, haori, tunic, rectangular cloak).
3. **Draped / unstitched**: unsewn lengths wrapped, pleated or pinned across the body with woven zone borders (sari, shawl, mantle, wrap skirt).

Exaggerated styling often breaks construction plausibility on purpose; never let construction notes pull a landmark back to plausible size.

## Colour boundary

Colour is not a costume axis. `color-design` owns hue choice, called by skill name through its Context Lock: costume supplies hard constraints (fixed colours, materials and finishes, exterior vs hidden lining, focal rules) and receives the settled palette with its checks. Costume material records surface response; the three-zone check records contrast structure — which part contrasts — and color-design fills the actual colours. Pattern kind and scale belong to costume; pattern colours belong to color-design. `[own suggestion]`

## Carried props

Character-design decides a prop's significance and runs final integration; costume-design owns the carrying interface and silhouette landmark; the object itself belongs to a future prop-design skill. Until then each prop is one line only — no detailed interface fields for a consumer that does not exist yet. `[own suggestion]`

```yaml
carried_props:
  - name:
    significance: signature / everyday
    relation: worn / mounted / hand-held
```

Worn or mounted items may also enter the layer matrix (usually L3). A hand-held item stays interface-only, outside the matrix, but may enter the silhouette landmark list. How each object is held, where it stays when not in use, and what catches on sleeves, straps or hems stay in the carried-objects prose steps of `outfit-styling.md`.

## Production handoff annotations

Optional, shared by Live2D and 3D handoff, in industry terms. Leave them out of ordinary design work; mark exceptions only. `[own suggestion]`

- `separate_part`: true when part separation must keep the item or subpart an independent layer/mesh, never merged into body or neighbouring clothing.
- `physics`: `rigid / follow / spring` — hard attachment, body-following deformation, or independent secondary motion. Inferable from layer plus material; write only exceptions.
- `underneath`: `underdraw / complete`, naming the covered item or body area. `underdraw` needs margin fill only; `complete` needs the area underneath as a finished design. `toggle: on-off` always requires `complete`.
- `toggle`: `none / on-off / variant` — fixed, removable as a whole, or the same item changing state (jacket open/closed, hood up/down, sleeves rolled).

## From outfit to details

Use the needed techniques when `outfit-styling.md` sends you here. Books describe similar development (双木樹 p.52–56; めめんち p.32–34); this technique order is `[own suggestion]`, not a second conversation workflow. The books in this file and the stylist below are professional practice, not studies.

**A reason for each.** Every special cut and every detail that you add comes from something already in the settings: the work, a habit, the personality or the theme. If you find no reason there, leave it out; do not add a fact to the settings to excuse it. `[own suggestion]` Accessories and details can reflect role, personality and hobbies, and clothes can match the personality or contrast with it on purpose (鷹氏シミ p.27).

1. **The most visible item** needs a form of its own: if its row would fit any ordinary garment of that name, it does not stand out yet. What stands out may be one part of it. `[own suggestion]` Put something characteristic above the chest too, since characters are often drawn as busts (めめんち p.33). That can be small. In a new outfit, write 設計重點 as `fields.md` says.
2. **Cut or structure**: change how a garment is built, such as its collar, sleeves, hem, closing or the way its parts join. `[own suggestion]` The shape of sleeves and hem can come from the motif, without breaking the outline (双木樹 p.56). One changed detail shifts the impression of a plain garment (双木樹 p.145, 149, 159): a round collar tends to look cute, a sharp one cool (双木樹 p.138). A large item can change the outline (双木樹 p.54).
3. **Details, and other parts left blank**: add details while watching the blank space (めめんち p.34). Simple parts make a complex one stand out (めめんち p.27), so keep the other parts simpler than the most visible item. Much blank space looks refined, but can look lacking (めめんち p.31). If the upper body becomes dense, plain shoes look out of balance (めめんち p.34).
4. **Way of wearing and wear marks**: decide what is closed, open or rolled up, and what is new, faded, patched or worn down, and where. Give the outfit at least one such trace of this person. `[own suggestion]` The same suit shows another attitude when it is worn neatly, carelessly or over the shoulders (鷹氏シミ p.26). A favourite that returns again and again looks long owned (a stylist: https://mdpr.jp/interview/detail/4062920). Footwear also helps to show use and personality (双木樹 p.158–159).

**Strap and accessory conflict check.** Before finalizing L3 items, verify whether any crossbody strap, harness, belt, or scarf cuts across or hides a focal pattern, crest, fastening, or contrasting panel. If it does, reroute the strap, shift the motif, or simplify the covered zone. `[own suggestion]`

**The outfit check.** It is met if all of this is true from the text alone: `[own suggestion]`

- the silhouette target is recorded and the finished outline, shrunk, still reads as it; the overall line holds and at least one identity feature stays readable;
- one item is the most visible, you can name what makes it so, and the other parts are simpler;
- you can say why the outfit works together, or it has one deliberate mismatch with its reason in the character;
- every garment fits this person's life, occasion and means, and one trace of the person shows;
- the outfit has what its density asks for, stays within its ceiling or passed the reason gate item by item, and every item answers warmth, protection, silhouette, identity or carrying;
- the column scan is complete: every interface cell holds an item or a reasoned `none`, and no cell was stuffed to look complete;
- interface pairs agree: socks with shoes, underlayer with neckline and hem, glove liner with cuff, hat with hairstyle;
- no L3 strap or accessory unintentionally cuts across or hides a focal pattern or fastening;
- each carried object can be held, reached and put away in these clothes;
- nothing surplus is left: the deletion test removed everything whose absence does not worsen the design.

## Motifs in the clothes

When the character or standalone item has a motif, decide which part of the garment carries it (双木樹 p.56–57). The motif goes under 圖案主題; a garment that carries it is described only in its own row of the outfit. `[own suggestion]`

| Part of the outfit | What it takes from the motif | Why there |
|---|---|---|
| belt buckle | a short rod with sliding beads | the hands can count on it |

The row only shows the form, for an abacus motif. `[own suggestion]`

Two ways to place motif details:

| Way | What to do | Suits | Source |
|---|---|---|---|
| Concentrate | put several cues into one item | one bold item; less suited to a very simple design | 双木樹 p.142 |
| Repeat | put small cues at head, body and feet | unity over the whole figure | 双木樹 p.57, 141 |

If an accessory competes with the face for attention, simplify it (双木樹 p.58). Give the side of an accessory from the character's own view: the character's left is on the right of a front picture (https://litmemo.com/ja/blog/manga-character-sheet).

## Add another outfit

The order of work follows 双木樹 p.137; the methods in 5 are `[own suggestion]`:

1. Choose the kind of outfit, such as Japanese or Western style.
2. List what must stay from the character: the features that identify them, 双木樹 p.136–137.
3. List what the new kind of garment needs in order to be recognised.
4. Develop the basic outline of the new outfit within the current-stage packages, then write the settled outline under 整套輪廓.
5. Work it out as in `outfit-styling.md`, with a method, density and most visible item of its own, and bring the character's motifs into it. Clothes that the character already owns may return. For a plain character follow "Start from identity" instead.
6. Settle its colours anew through `color-design` (see "Colour boundary"). `[own suggestion]`

In the character file: `[own suggestion]`

- Leave build, face, hair, eye and skin colour, marks of the body and fixed accessories as they are.
- If the outfit needs another hairstyle or a fixed accessory taken off, ask the user first, unless they already said so. Write the difference, also a fixed accessory that a garment hides, under this outfit only.

## Questions for the user

Use these to build integrated current-stage packages. Ask a separate question only when a missing fact blocks that decision. `[own suggestion]`

- What does the character do all day, and what must the clothes allow?
- Which one item would the character never leave at home?
- Not for a plain character: the outfit directions of "Choose a method" in `outfit-styling.md`, including suitable density (`簡潔` / `適中` / `繁複`).
- Is the clothing neat, or worn and repaired?
- Which parts may change in another outfit, and which must stay?
