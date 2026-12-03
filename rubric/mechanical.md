# Mechanical rubric: `ME` mechanical and `ID` industrial design

Standards: `karti-mechanical`, `karti-industrial-design` and `karti-dfa-review` in scott, and
`templates/mechanical/tolerances.yml`. Each practice project uses a different manufacturing process,
so `ME` is graded against that project's process checklist below.

---

## `ME` Mechanical

*Does it fit, hold, assemble, and suit the process it will be made with?*

### Metrics and caps (every process)

| Metric | Cap |
|---|---|
| Interference with the board STEP (parts, connectors, tallest components plus clearance) | any → **2** |
| Connector cutouts not checked against the mating plug's overmold, not only the receptacle | any → **3** |
| No retention path for the board (bosses, ribs, snaps or rails) that resists the stated drop or cable pull | → **2** |
| Fastener count above what the DFA review justifies | → **4** |
| No drawing, or a drawing without the tolerance policy in its title block, at EVT | → **3** |

### Process checklists

Each unmet item caps `ME` at **3** unless the gate doc records it as deliberate.

**FDM print (Puck)**
- Wall thickness is a multiple of the nozzle line width; minimum 1.2 mm
- Overhangs ≤ 45° or designed to bridge; the print orientation is stated
- Snap fits sized for the material's strain limit (PLA ~2 %, PETG ~4 %)
- Clearances: 0.2–0.3 mm sliding, 0.1 mm press; holes undersized for heat-set inserts per insert spec

**Injection molding (Node)**
- Draft on every face in the pull direction: ≥ 1°, and ≥ 1° plus 1° per 0.025 mm of texture depth
- Nominal wall uniform within ±25 %; ribs 50–60 % of the wall, height ≤ 3× the wall
- Bosses tied to walls with gussets, not freestanding; no sink over a cosmetic face
- Parting line, gate location and ejector-pin locations shown; no undercuts without a stated action
  (slider or lifter) and its cost
- Exported as `*-MOULD.step` with draft applied (Sage's `MOULD-NO-DRAFT` export is the example to
  avoid)

**CNC machining (Pack)**
- Internal corner radii ≥ the tool radius, with depth ≤ 4× tool diameter
- Number of setups stated; features reachable in those setups
- Tolerances only where function needs them; everything else to the general tolerance
- Finish (anodise class, colour) and its effect on fits and thermal contact stated

**Sheet metal (Bridge)**
- Bend radius ≥ material thickness; K-factor and flat pattern from the actual material
- Hole-to-bend distance ≥ 2.5 × t + bend radius; hole diameter ≥ t
- Bend reliefs on every bend that ends at an edge
- PEM hardware specified by part number for the material and thickness; no tapped thin sheet
- Grounding: paint or finish masked where chassis ground must make contact

### Anchors

- **5:** A tooling engineer or a machinist would quote it with no questions.
- **3:** It can be made, after a round of DFM feedback.
- **1:** It cannot be made as drawn, or the board does not fit.

---

## `ID` Industrial design

*Does it look intended, and is it obvious how to use?*

- **5:** Every visible line has a reason. Proportions are consistent. Markings are aligned and on the
  right face. A first-time user finds the port, the button and the indicator without looking for
  them.
- **3:** Inoffensive and usable, but it looks like an enclosure rather than a product.
- **1:** It looks unfinished, or a user has to guess how to use it.

Evidence: renders from the house camera angles (`karti-journal`), one image per claim.
