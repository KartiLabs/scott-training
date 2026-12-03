# Layout rubric: `LY` layout and `PM` PCB manufacturability

Standards: `karti-pcb-dfm` in scott, plus the board-level decisions below. A `karti-pcb-layout` skill
will collect these as projects teach them. Puck is the first project to exercise this rubric.

---

## `LY` Layout

*Are the decisions the ones an experienced layout engineer would make, and are they written down?*

### Decisions that must be recorded before routing

Each one goes in `docs/architecture/stack-up.md` or `pcb-constraints.md`, with the reason. An
unrecorded decision caps `LY` at **3**, even if the decision itself was right.

- **Layer count and stackup**, with the fab's stackup referenced when impedance matters. *Why not one
  fewer layer?*
- **Board size and shape**, derived from the enclosure, connectors and keep-outs.
- **Placement plan**: connectors on edges where the enclosure needs them, then power, then the MCU,
  then the rest. Where the hot loops and sensitive nodes sit.
- **Ground strategy**: a solid reference plane, where pours go and where they don't, and the chassis
  ground (if any).
- **Controlled-impedance and length-matched nets**, each with target, tolerance and the reason.

### Metrics and caps

| Metric | Tool | Cap |
|---|---|---|
| DRC errors or unrouted nets not explained | `run_drc` | any → **2** |
| Signal crossing a gap or split in its reference plane | review / lint | any high-speed or clock net → **2** |
| Decoupling capacitor further than 2 mm (pad to pad) from its power pin, or connected through a via before the pin | lint | > 10 % of caps → **3** |
| Differential pair: impedance off target, or skew beyond budget | lint | any → **3** |
| Switching regulator hot loop larger than the datasheet's layout example | review | any → **3** |
| Copper islands not connected to anything, or thermal reliefs missing on plane-connected pads | DRC / lint | any → **4** |
| Fewer than two ground vias per pair layer change, or no stitching along the board edge on a board with RF or a fast edge | review | → **3** |

### Anchors

- **5:** You could hand it to a reviewer at a good contract manufacturer and they would only
  comment on taste. Every decision is written down with its reason.
- **4:** Sound, with a few placements or pours you would tidy.
- **3:** Works on the bench, but has a weakness you can point to (a long return path, a bad
  decoupling via, a pour that splits the reference).
- **2:** Likely to fail EMC or behave badly (oscillation, a noisy ADC, ground bounce).
- **1:** Wrong (shorts, missing connections, impedance far off).

---

## `PM` PCB manufacturability

*Will the fab and assembler build it at standard tier without sending questions back?*

### Metrics and caps

| Metric | Cap |
|---|---|
| Any rule outside the house `.kicad_dru` (standard tier) | → **2** unless the gate doc records the decision to pay for an advanced tier |
| Fiducials, tooling holes or panel rails missing where the assembler needs them | → **3** |
| Silkscreen over pads, or designators unreadable after assembly | → **3** |
| No test point on a rail or a key bus | → **3** |
| Parts on both sides without a stated reason | → **4** |
| Components closer than the assembler's minimum to the board edge or to tall parts | → **3** |
| BOM line without an MPN, or an MPN that is not active | → **2** |

### Anchors

- **5:** Order-ready. Gerbers, drill files, pick-and-place, BOM and assembly drawing all agree, and a
  fab engineer would have no questions.
- **3:** It would get built after an email or two.
- **1:** The fab would reject it.
