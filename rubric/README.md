# Rubric

How every piece of work in this repo is graded, by the agent and by Ty, in the same terms.

## Dimensions

| Code | Dimension | The question | Rubric |
|---|---|---|---|
| `FN` | Function | Will it work as intended, first time, on the bench? | [schematic.md](schematic.md) |
| `RD` | Bench readability | Can someone who has never seen it troubleshoot from it with a meter? | [schematic.md](schematic.md) |
| `LY` | Layout | Are placement, stackup, pours, return paths and routing what an experienced layout engineer would do? | [layout.md](layout.md) |
| `PM` | PCB manufacturability | Will the fab and assembler build it at standard tier without questions? | [layout.md](layout.md) |
| `ME` | Mechanical | Does it fit, hold, assemble, and suit its manufacturing process? | [mechanical.md](mechanical.md) |
| `ID` | Industrial design | Does it look intended, and is it obvious how to use? | [mechanical.md](mechanical.md) |
| `HO` | Handoff | Could a stranger pick up the repo and build, test and change it? | [handoff.md](handoff.md) |

Not every dimension applies at every gate. A Concept schematic is graded on `FN`, `RD` and `HO`.

## The scale

One scale for every dimension, so grades can be compared across them.

| Grade | Means | Test |
|---|---|---|
| **5** | As good as the best human work you have seen | You would show it as an example |
| **4** | Ready to hand off | A reviewer has nits, nothing they must fix |
| **3** | Usable, with friction | A reviewer must ask questions or fix a few things before using it |
| **2** | Costs the reader more time than it saves | You would send it back |
| **1** | Wrong or unusable | Starting again is quicker than fixing it |

Each rubric file has anchors for every grade. Where possible an anchor is a real example from
`calibration/examples/`, because "4" means nothing until you have seen one.

## Metrics cap grades

Each dimension has **objective metrics**, which are counts a tool produces. A metric over its limit
**caps** the grade, whatever the work looks like otherwise. For example, any text-on-text overlap on a
sheet caps `RD` at 3. A sheet with one smear cannot be ready to hand off.

So a grade is two steps:
1. Run the tools and apply the caps. That gives the highest grade available.
2. Use judgement within that ceiling.

This stops a good-looking summary from hiding a measurable defect, which is the mistake an agent
makes most often when grading its own work.

## Confidence

Every grade the agent gives carries a **confidence**: its stated probability (0–100 %) that Ty's grade
will be **within one point** of its own.

That is a prediction that can be checked, which is the reason for defining it this way. Across many
grades, a well-calibrated agent that says 80 % is within one point of Ty about 80 % of the time.
`calibration/` measures this per dimension:

- **Agreement:** the share of grades within ±1 of Ty's grade. This is what the agent has earned.
- **Bias:** the mean of (agent − Ty). Positive means the agent grades itself too kindly.
- **Calibration error:** the gap between stated confidence and actual agreement, per confidence band.

**Earned confidence.** Until a dimension has at least 10 graded items, the agent reports its
confidence as *uncalibrated*. After that, the agent's confidence in that dimension may not exceed its
measured agreement there. An agent that grades its schematics generously gets lower confidence
numbers until its grades come into line with Ty's.

## Bias policy

**The agent grades harsher than Ty, on purpose.** In calibration round 1 the agent graded
0.67 points below Ty on average, and Ty preferred it that way (2026-12-03). So the target for each
dimension is:

- **Bias between −1.0 and 0:** healthy. The agent is a strict reviewer.
- **Bias above 0:** a failure, even if agreement is high. An agent that grades its own work too
  kindly is the one failure that ships bad drawings.
- **Bias below −1.0:** too harsh to be useful. Grades stop separating good work from bad work.

Agreement (within ±1) still has to hold. Harshness is not a licence to be wrong about which work is
better.

## Blind grading

The agent grades first and commits its scorecard. Ty grades without opening the agent's file. Only
then are the two compared. Once you have seen another set of grades, you are anchored to them and
no longer grading independently.
