# Puck · Ideation brief

Source: [`interview.md`](interview.md) (rounds 0–1, 2026-12-03). Gate: **00 · Ideation**. **Draft**:
items marked **Open** wait on round 2.

## Problem
Ty wants to know the temperature and humidity in the basement and around the house, on his phone,
without wiring anything. Later the same sensors should cover outdoor spots and run as a fleet.

## Who it's for
Ty first. He is the user, and he decides after a month of real use whether it is useful. After that,
anyone running several sensors who wants to read them from a phone or fleet software and Home Assistant.

## What it is
A coin-cell BLE sensor, small enough to stick on a wall or zip-tie to a pipe. It measures temperature
(±0.5 °C) and humidity once a minute and advertises the reading, so a phone app, fleet software and
Home Assistant can all read it without pairing.

## Must / nice / not
| Must (v1) | Nice (v1 if cheap) | Not (v1) |
|---|---|---|
| Temperature ±0.5 °C, humidity, a reading every minute | History kept on the device and synced to a phone (**Open**, round 2) | Outdoor rating (later variant) |
| Readable by a phone app and Home Assistant without pairing (BTHome-format advertising) | Button for pairing and identify, status LED (**Open**) | Own RF design (later rung: bare chip) |
| Runs on one coin cell for ≥ 1 year (**Open**: target to confirm; stretch 2 years) | Firmware update over BLE | Display |
| Stick-on back and zip-tie slots, with the vent clear of the mounting surface | | USB, rechargeable battery |
| Certified BLE module | | |
| 3–5 boards that can be assembled by hand, built once | | |
| Current measurable with a multimeter and scope (series jumper, test points), SWD for programming | | |

## Environment (proposed, **Open** until confirmed)
- Operating 0–40 °C, up to 90 % RH (basement). Whether it condenses is Open, and decides the vent membrane
  and conformal coat.
- Indoor only for v1. Outdoor units reuse the electronics with a different battery and enclosure.

## Battery life, first estimate (before S1)
A CR2032 gives about 180 mAh usable under pulse loads, so one year allows an average of about 20 µA.

| State | Assumption | Average |
|---|---|---|
| Sleep | module and sensor | ~3 µA |
| Advertising | one event every 3 s | ~7 µA |
| Measurement | once a minute | < 1 µA |
| **Total** | | **≈ 10 µA, about 2 years** |

This is the agent's arithmetic, not a measurement, with **confidence 55 %**. S1 replaces it with
datasheet numbers derated for cold and age. S2 checks that the cell can deliver the radio's pulses at
end of life.

## How it is verified without a power profiler
| Requirement | Check |
|---|---|
| Sleep current | Multimeter in µA range across the battery jumper (burden voltage noted) |
| Radio pulses and droop | Scope across a 10 Ω shunt in the jumper; variable supply + series resistor emulating a worn cell |
| Accuracy | 24 h beside Ty's reference sensors, including one cold-to-warm step |
| Range | Phone RSSI from the basement to where the phone or gateway sits |

## Success criteria
- All 3–5 boards from the single build work, with no rework wire.
- After a month in the basement, the readings agree with the reference within ±0.5 °C. The extrapolated
  battery life meets the target.
- Ty still checks it on his phone after a month. This is what "useful" means.
- Every simulation is within its stated tolerance of the bench measurement, or the miss is a recorded lesson.

## Price
Not a product at this stage, so there is no retail target. The only budget is one build of 3–5 boards.
Amounts stay private.
