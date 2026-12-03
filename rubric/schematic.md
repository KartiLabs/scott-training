# Schematic rubric: `FN` function and `RD` bench readability

The standard itself is the `karti-schematic` skill in scott. This file only says how to grade
against it. When the two disagree, fix the skill, then this file.

Function and readability are graded separately. Neither can stand in for the other. Sage had a
readable sheet that had lost five connections, and an unreadable one that was electrically perfect.

---

## `FN` Function

*Will it work as intended, first time, on the bench?*

### Metrics and caps

| Metric | Tool | Cap |
|---|---|---|
| ERC errors not explained in the gate doc | `run_erc` | any → **2** |
| Netlist differences from the design tables or reference not explained | netlist diff | any → **2** |
| Symbol pins not verified against the datasheet (pin number *and* electrical type) | review record | any IC → **3** |
| Datasheet requirements not met (decoupling, pull-ups, strap pins, abs-max) | review record | any → **2** |
| Capacitor rated below 1.5× the voltage across it | `lint_schematic` `rating_margin` | any → **2** |
| Capacitors whose working voltage is unknown (no `rails:` entry), so their margin is unchecked | `lint_schematic` `not_measured` | any → **4** |
| Safety gap (charging outside temperature limits, no reverse-polarity protection where the spec needs it, ...) | review record | any → **1** |

### Anchors

- **5:** Every IC checked pin by pin against its datasheet and reference design. Every rail budgeted.
  Every strap pin and default state accounted for. A fault you cannot reach (with a test point or a
  series jumper) is a deliberate decision.
- **4:** As 5, with one or two judgement calls a reviewer would question (a filter value, a margin).
- **3:** Works in the common case. A datasheet requirement was missed or a part's pinout was never
  checked against its datasheet.
- **2:** A defect that needs a rework wire or a board spin.
- **1:** A defect that damages parts or is unsafe. *Example: Sage as imported. The panel connector's
  footprint numbering was scrambled, so the panel would have received supplies on the wrong pins.*

---

## `RD` Bench readability

*Can someone who has never seen it troubleshoot from it with a meter?*

### Metrics and caps

From `karti-schematic` ("Readability is a number" and "Nothing overlaps anything").

| Metric | Limit | Cap if over |
|---|---|---|
| Overlaps, any class (`lint_schematic` `overlap`: symbol/symbol, symbol/text, text/text, wire/symbol, wire/text, wire/wire, border/content, border/border, pin/pin, content/frame; power symbols included) | 0 | 1–5 → **3**; >5 → **2** |
| Diagonal wires | 0 | any → **3** |
| Stacked labels closer than 3.81 mm | 0 | any → **3** |
| Label share: labels ÷ (labels + wire segments) | ≤ 0.20 | 0.20–0.40 → **4**; > 0.40 → **2** |
| Parts not inside a titled block | 0 | any → **3** |
| Frame coverage (`frame_coverage`) | 55–80 % | outside → **4**; no titled blocks → **3** |
| Blocks drawn before the block that feeds them (`signal_flow`) | 0 | any → **4**; > 2 → **3** |
| Labels carrying internal prefixes (`n_`, `Net-(`) | 0 | any → **3** |
| Cross-sheet nets missing from `SHEET CONNECTIONS` (`sheet_connections`) | 0 | any → **4** |
| Parts with designator, value, or rating (C, L, D, F) missing or hidden | 0 | any → **3** |
| Parts drawn in a block whose circuit they do not serve | 0 | any → **3** |
| Polarised parts (diodes, LEDs, electrolytics, TVS) not drawn left-to-right or top-to-bottom, or with anything touching the body | 0 | any → **3** |
| Two-pin parts drawn vertical in a horizontal run (or the reverse) | 0 | > 5 → **4** |

Label share is the "label on every pin" defect as one number (`tools/sch_metrics.py`). Measured on
the Sage calibration snapshots:

| Snapshot | Label share | Note |
|---|---|---|
| Original import (human-drawn) | 0.17 | the reference point for a wired drawing |
| Agent's first redraw | **0.50** | 511 labels on 511 wires: one stub per label, nothing drawn together |
| Generator with blocks, through today | 0.27–0.30 | |

The thresholds are **provisional**. They come from one design. Revisit them once Puck and Node have
been graded.

### The two acceptance questions

Ask both of every sheet, as if you have never seen the board:

1. **Which capacitor belongs to which IC?** If answering requires reading net names, `RD` ≤ 2.
2. **Point at the blocks and name what each one does.** If there are no visible blocks, `RD` ≤ 2.

### Anchors

- **5:** Reads from across the room as a set of titled blocks. Signal flows left to right, power top to
  bottom. Every discrete sits in its owner's block and is wired to it. Design intent and layout traps
  are printed beside the circuit. Nothing overlaps.
- **4:** As 5, with a crowded corner or a block whose order you would change.
- **3:** You can follow it, but you keep reaching for net names, or some text overlaps.
- **2:** You spend more time decoding the drawing than you save by having it. *Example: Sage's first
  agent redraw, where nearly every pin carried a net label and nothing was wired.*
- **1:** You would redraw it before using it.

---

## Grading procedure

1. Export every sheet to PDF and to PNG at 100 dpi or more. **Look at the PNGs.** Then read them at
   print size, then from across the room (60 dpi).
2. Run the metrics: `lint_schematic` (karti-hw) for everything it measures, `tools/sch_metrics.py` for
   label share. Write down the counts and the cap each produces.
3. Grade within the cap. Give one sentence of evidence per grade, naming a sheet and a part.
   When grading more than one version of a drawing, **rank them on organisation** and say which is
   better and why, even when they share a grade. A cap sets the ceiling. It should not hide that one
   sheet is better organised than another (calibration lesson L-006).
4. Read `overlap_by_class`, not only the total. Then check the classes graders miss most: power
   symbols against wires and boxes, wires entering a body away from its pins, polarised parts, and
   parts sitting in the wrong block (L-001 to L-003).
5. Give confidence (see [README](README.md#confidence)).
