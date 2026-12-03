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

## Round 1 · What it measures and where · 2026-12-03

**Where will it live? Coldest and hottest?**
> It will live in basement or indoor with plans to have some extended ones outside eventually

**How accurate?**
> 0.5C

**Humidity too?**
> humidity yes.

**How do you read it?**
> HomeAssistant is fine, but preferably on a phone app/fleet software

**How often?**
> Every minute

**Battery?**
> Coin cell

**Size and mounting?**
> stick on, zip tied

**Module or bare chip?**
> Certified module is fine, variant of our own would be fun in the future.

**Bench tools?**
> oscilliscope reference temperature sensors, multi meter, variable power supply

**Boards per build?**
> I would order 3-5 boards, preferably things are hand solderable to a degree. I'm pretty decent with the wand.

**Takeaways**
- **Environment:** basement and indoor rooms. **Open:** proposed 0–40 °C operating, up to 90 % RH, since
  basements run damp. Outdoor units come later, and they change the battery: a CR2032 loses much of its
  capacity below 0 °C. Keep the outdoor variant in mind (zip-tie mount, sealed vent), but don't design for
  it now.
- **Measurement:** temperature ±0.5 °C, plus humidity, read every minute. A combined T/RH sensor with
  ±0.2 °C typical accuracy leaves about 0.3 °C for self-heating and placement. S3 checks that split.
- **Reading:** a phone app and fleet software first, Home Assistant as well. Advertising with BTHome-format
  data serves both without a connection. A phone may miss a once-a-minute advertisement, so the device
  advertises the same reading every few seconds and measures once a minute. S1 prices that in.
- **Power:** a coin cell (CR2032 class). The radio's current pulses against the cell's internal resistance
  are the main electrical risk (S2). **Open:** the battery-life target. Proposed: ≥ 1 year, stretch 2 years.
- **Mounting:** adhesive on a flat back, plus zip-tie slots. The sensor vent must not face the surface it
  is stuck to.
- **Radio:** a certified module now. A bare-chip variant of our own is a later rung, where the 50 Ω feed
  is the skill being trained.
- **Bench:** oscilloscope, multimeter, variable supply, reference temperature sensors. There's no power
  profiler, so the board must make current measurable:
  - a series jumper in the battery line, so a meter or a shunt resistor can go in
  - test points for the scope
  - The variable supply with a series resistor stands in for a worn, cold coin cell. That makes S2 a bench
    test as well as a simulation.
- **Build:** one build of 3–5 boards, hand-assembled. This rules out parts with hidden pads where possible.
  **Open:** see round 2, question 5.

## Round 2 · Reading, life and assembly · open

1. **Phone app and fleet software.** Is that an app we write, or an existing one? How many sensors would one
   person or site run? Does a phone need history (the device keeps, say, a week of readings and syncs when
   the phone connects), or only the live reading?
2. **Battery life.** Is ≥ 1 year on one coin cell good, with 2 years as a stretch?
3. **The basement.** Can it condense there, such as near a sump, a laundry or an uninsulated wall? If so,
   the vent needs a membrane, and the board may need a conformal coat around the sensor.
4. **Outdoors later.** How cold does it get where you would put them? This decides whether the outdoor
   variant can keep the coin cell, or moves to a lithium AA or a larger cell.
5. **"The wand".** Is that hot air or an iron? Most small T/RH sensors are 1.5 mm DFN packages with pads
   underneath. Those need hot air or a stencil and hot plate. If you only have an iron, we pick a
   castellated module, use 0603 passives, and either choose a leaded sensor or have the fab place the sensor
   alone.
6. **Programming.** Which debug probe do you have (J-Link, ST-Link, a Pico as debug probe, none)? This
   decides the SWD connector.
7. **On the device.** Should it have a button (pairing and identify) and an LED? Each costs a little
   battery and a hole in the enclosure.
