# Calibration

Before the agent's grades mean anything, they have to agree with Ty's. This folder measures how far
apart they are, per dimension, over time.

## Round 1: Sage schematics, `RD` only (2026-12-03)

**Result:** 6/6 within one point, bias −0.67 (agent harsher, which is now policy), six lessons. See
[lessons.md](lessons.md).

Six snapshots of the **same circuit** from Sage's history. The circuit barely changes between them,
so the only thing being graded is how it is drawn.

| Example | Commit | What it is | ERC errors | Label share |
|---|---|---|---|---|
| [sage-01](examples/sage-01-84f1085/schematic.pdf) | `84f1085` | Original design as imported (human-drawn, one sheet) | 37 | 0.17 |
| [sage-02](examples/sage-02-fea8678/schematic.pdf) | `fea8678` | Agent's first redraw | 0 | 0.50 |
| [sage-03](examples/sage-03-a38b2d8/schematic.pdf) | `a38b2d8` | First generator: "draws blocks, not labels" | 0 | 0.28 |
| [sage-04](examples/sage-04-dd769d3/schematic.pdf) | `dd769d3` | Generator with titled blocks, combs, notes, title block (PR #3) | 0 | 0.27 |
| [sage-05](examples/sage-05-48ebc01/schematic.pdf) | `48ebc01` | Ty's hand format pass | 5 | 0.30 |
| [sage-06](examples/sage-06-05d37f9/schematic.pdf) | `05d37f9` | Today (overlaps 77 → 54) | 0 | 0.27 |

Each folder holds the exported PDF, `metrics.json` from `tools/sch_metrics.py`, and the ERC count.

**Function (`FN`) is not calibrated here.** Its truth comes from the bench, not from opinion, so it is
calibrated on Puck and Node, against bring-up results.

### How to grade (Ty)

1. Open each `schematic.pdf`. Read it at print size, then zoomed out to the whole sheet.
2. Fill in `grades/ty/<example>.yml`: a grade from 1 to 5, and optionally one line on what decided it.
   **Don't open `grades/agent/` first.** The agent's grades were committed before yours, so you can see
   they weren't adjusted to match.
3. Run `python3 -I tools/calibration.py` to see the comparison.

The questions that matter most in this round:
- **sage-01 (the human original).** The agent graded it 2 under the overlap cap, but its judgement
  without the cap was 3. Your grade decides whether that cap is too harsh.
- **sage-05 (your hand pass).** The agent graded it the same as the generator output on either side of
  it. If you grade it higher, the agent is missing what you changed by hand, and that becomes the first
  lesson.

## What gets measured

`tools/calibration.py` pairs each agent grade with Ty's and reports, per dimension:

- **Agreement:** the share of grades within one point of Ty's grade
- **Bias:** the mean of (agent − Ty). Positive means the agent grades itself too kindly.
- **Confidence vs. agreement:** whether the agent's stated confidence matches how often it actually agrees
  with Ty

Rules for using it are in [rubric/README.md](../rubric/README.md#confidence). With fewer than 10
graded items, a dimension's confidence is reported as *uncalibrated*.
