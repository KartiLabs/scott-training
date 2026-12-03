# 01 · Puck

A battery-powered BLE temperature sensor. It is the first practice design in the ladder, and Ty will use it.

| | |
|---|---|
| Phase | **00 Ideation** ([gate](docs/gates/00-ideation.md)) |
| Interview | [docs/requirements/interview.md](docs/requirements/interview.md) |
| Simulation plan | [docs/simulation/plan.md](docs/simulation/plan.md) |
| Scorecards | `records/` (one per gate: agent grade and confidence first, Ty's grade blind) |

**What it trains:** low-power design (sleep current, coin-cell droop), sensor placement and thermal
isolation, RF (module keep-outs, or a 50 Ω feed if the bare chip is chosen), simulation tied to bench
results, and a 3D-printed enclosure with a battery door.

**Constraint:** one board spin. Decisions that trade unit cost against respin risk go toward less risk.
