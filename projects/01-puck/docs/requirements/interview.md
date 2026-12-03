# Puck · ideation interview

Answers are Ty's, recorded as given. Proposed defaults are marked **Open** until Ty confirms them.

## Round 0 · The ask · 2026-12-03

> The end project can be a battery powered temperature sensor with a BLE mcu because I know that one will
> be useful. I can't throw away tons of money, but let's see what we can do and see if the part is actually
> useful. [...] we should see if we can do simulations too to ensure our confidence level.

**Takeaways**
- Battery powered, BLE, temperature. Ty will be a real user, so "useful" can be judged after real use.
- Cost discipline: aim for **one board spin**. Every decision below that trades unit cost for respin risk
  goes toward less risk.
- Simulation is part of the deliverable. Each simulation states what it proves, what it does not, and how
  much it moves confidence. EVT measurements then check the simulations, which calibrates them too.

## Round 1 · What it measures and where · open

The answers decide the battery chemistry, the sensor and the radio part, so they come first.

1. **Where will it live?** Rooms indoors, fridge or freezer, outdoors, garage? Lowest and highest temperature?
   *Why it matters:* Li-ion cannot be charged below 0 °C, and a coin cell loses much of its capacity in the cold.
2. **How accurate?** ±1 °C (weather), ±0.5 °C (room comfort), ±0.1 °C (fridge logging, lab)?
   *Why:* this picks the sensor, and decides how much the board's own heat matters.
3. **Humidity too?** A combined temperature and humidity sensor costs about the same as temperature only,
   but needs a vent in the enclosure.
4. **How do you read it?** Phone app, Home Assistant (BTHome advertising), a gateway that logs history,
   or a small display on the device?
5. **How often?** One reading a minute, every 10 minutes, or on change?
6. **Battery:** coin cell (smallest, replaced once a year), AAA or AA (bigger, lasts years), or
   rechargeable over USB-C (bigger, adds a charger)? What battery life would you call good?
7. **Size and mounting:** stick-on, magnet, hanging, sitting on a shelf?
8. **Radio: certified module or bare chip?**
   - A **module** has its antenna and RF certification done. Unit cost is higher, but there is no RF layout
     to get wrong. This is the low-risk path for one spin.
   - A **bare chip** with a chip or PCB antenna is cheaper per unit and teaches the 50 Ω feed and matching
     network. It needs RF checks we may not be able to do on the bench.
9. **Bench tools:** do you have a power profiler (for example a Nordic PPK2 or a µCurrent), an
   oscilloscope, a reference thermometer? The power profiler is the instrument that verifies battery life.
10. **Budget:** how many boards per build, and how many builds? Keep the amount private. In this repo,
    "one spin, N boards" is enough.

**Open: proposed defaults if you would rather not decide yet**
- Indoor rooms, 0–40 °C; ±0.5 °C; temperature and humidity; BTHome advertising for Home Assistant plus
  a phone readout; one reading a minute.
- CR2032 coin cell, at least 1 year at one reading a minute.
- Certified BLE module, 2-layer board around 30 mm, FDM enclosure that sticks on.
