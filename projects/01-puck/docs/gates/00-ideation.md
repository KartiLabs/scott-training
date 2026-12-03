# Gate 00 · Ideation

Status: **open**. Ty passes this gate.

- [ ] Problem, user and where it lives: `docs/requirements/brief.md` (draft; environment Open)
- [x] Measurement spec: ±0.5 °C plus humidity, every minute, BTHome-format advertising for phone, fleet software and Home Assistant
- [ ] Power: coin cell, replaceable (life target Open: proposed ≥ 1 year)
- [ ] Must / nice / not (drafted in the brief)
- [x] Prototype budget: one build of 3–5 boards, hand-assembled (amount private)
- [x] Bench tools: oscilloscope, multimeter, variable supply, reference temperature sensors; no power profiler (round 2 asks about the debug probe and hot air)
- [ ] Success criteria, including what "useful" means after a month of real use
- [ ] Interview record: `docs/requirements/interview.md` (round 1 done, round 2 open)

## Changes
- 2026-12-03: project started. Puck is redefined from "USB-C environment sensor" to a battery BLE
  temperature sensor, because Ty will use it. Round 1 of the interview is open.
- 2026-12-03: round 1 answered. Brief drafted. Round 2 asks about the app and history, battery-life
  target, condensation, outdoor cold, hot air vs iron, debug probe, button and LED.
