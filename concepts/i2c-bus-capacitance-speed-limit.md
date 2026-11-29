---
slug: i2c-bus-capacitance-speed-limit
name: "I2C bus capacitance as the speed limit"
subjects: [embedded-interfaces]
kind: trade_off
layer: black_box
state: unseen
confirmed: true
source_confidence: solid
is_a: []
part_of: ["[[I2C: the open-drain two-wire bus]]"]
requires: ["[[I2C: the open-drain two-wire bus]]"]
causes: []
neighbour: ["[[I3C: what it changes over I2C and why]]", "[[I2C stuck bus]]"]
same_principle: []
analogy:
  - target: "[[Filling a bucket through a narrow tap and emptying it with a trapdoor]]"
    breaks_where: "a bucket's fill time is linear in volume; an RC rise is exponential, which is why the spec defines rise time between 30 and 70 percent and the constant 0.8473 appears"
criteria_version: 1
criteria:
  - id: c1
    slot: problem
    text: "Explains why I2C's speed is set by the wire, not the silicon: a falling edge is a transistor pulling the line down hard, but a rising edge is only the pull-up resistor charging the total capacitance of traces, pins and connectors, so the rising edge is an RC ramp and the bus can only run as fast as that ramp reaches a valid high before the next clock."
    axes: {accuracy: 1}
    must_not: false
    source: sources/embedded-interfaces/nxp-um10204-i2c-spec.md
    source_confidence: solid
    audience_variant: "a newcomer may say 'the resistor has to charge up all the wire and pins through a small current, and the more stuff on the bus the slower that is'"
  - id: c2
    slot: mechanism
    text: "Gives the spec's numbers and the derivation: the rise time is measured from 30 to 70 percent of VDD, which for an RC charge is 0.8473 RC, and the limits are 1000 ns (Standard), 300 ns (Fast) and 120 ns (Fast-mode Plus) at a maximum bus capacitance of 400 pF (550 pF for Fast-mode Plus), so Rp(max) = tr / (0.8473 Cb) and at 400 pF a Fast-mode bus needs under about 885 ohm."
    axes: {mechanism: 1, accuracy: 1}
    must_not: false
    source: sources/embedded-interfaces/nxp-um10204-i2c-spec.md
    source_confidence: solid
  - id: c3
    slot: mechanism
    text: "Explains the other side of the window: a smaller pull-up charges faster but the device that pulls low must sink the whole pull-up current while holding VOL at 0.4 V, and the spec guarantees only 3 mA for Standard and Fast mode (20 mA for Fast-mode Plus), so Rp(min) = (VDD - VOL) / 3 mA, 1.7 kohm at 5.5 V; the worked example in UM10204 shows that at 5 V this Rp(min) already caps the bus near 200 pF for a 300 ns rise, leaving a narrow design window."
    axes: {mechanism: 1, accuracy: 0.5}
    must_not: false
    source: sources/embedded-interfaces/nxp-um10204-i2c-spec.md
    source_confidence: solid
  - id: c4
    slot: limits
    text: "Explains how the limit is pushed and what each remedy costs: a current-source or switched pull-up (3 mA constant current for 200 to 400 pF loads) straightens the ramp; a bus buffer or repeater splits the capacitance into segments; Fast-mode Plus raises the sink current to 20 mA so Rp can be ten times smaller; High-speed mode uses a push-pull master with a current-source pull-up during the high-speed phase; and I3C abandons open-drain for push-pull once the address phase is done, which is why it reaches 12.5 MHz."
    axes: {transfer: 1, mechanism: 0.5}
    must_not: false
    source: sources/embedded-interfaces/nxp-um10204-i2c-spec.md
    source_confidence: solid
  - id: c5
    slot: connection
    text: "Connects it to the graph: this limit is the price of the wired-AND that gives [[I2C: the open-drain two-wire bus]] its sharing, stretching and arbitration, it is the specific thing [[I3C: what it changes over I2C and why]] attacks with push-pull drive, and a pull-up that is too weak to recover a line in time is also one way an engineer misdiagnoses an [[I2C stuck bus]]."
    axes: {transfer: 1, structure: 0.5}
    must_not: false
    source: sources/embedded-interfaces/ti-slva704-i2c.md
    source_confidence: solid
  - id: m1
    text: "a smaller pull-up resistor is always better for I2C because it makes the edges faster"
    axes: {accuracy: 1}
    must_not: true
    source: sources/embedded-interfaces/nxp-um10204-i2c-spec.md
    source_confidence: solid
  - id: m2
    text: "the number of I2C devices on a bus is limited by the 7-bit address space"
    axes: {accuracy: 1}
    must_not: true
    source: sources/embedded-interfaces/nxp-um10204-i2c-spec.md
    source_confidence: solid
sample_prompts:
  - lens: scenario
    text: "A design review notes 2 m of ribbon cable to a remote I2C sensor board running at 400 kHz with 4.7 kohm pull-ups. Walk through the arithmetic that says whether this works, and name the two directions a fix could take."
  - lens: what_if
    text: "If a bus is moved from 5 V to 1.8 V with the same pull-up resistors, what changes about the rising edge, the sink current and the allowed capacitance, and why?"
  - lens: why_not
    text: "Why does the bus specify a maximum rise time and a maximum capacitance rather than simply requiring a stronger pull-up on every board?"
---

# I2C bus capacitance as the speed limit

**In one breath.** On I2C the wire, not the chip, sets the speed: the rising edge is a resistor slowly charging the bus, and the more capacitance you hang on it, the slower that ramp.

**Why it exists.** A falling edge is a transistor yanking the line down hard. A rising edge is only the pull-up resistor charging every trace, pin and connector on the bus. That makes it an RC ramp, and the bus can only run as fast as the ramp reaches a valid high before the next clock. Add a sensor, a longer cable or a connector and the ramp gets longer.

**How it works.** The spec measures rise time from 30 to 70 percent of the supply, which for an RC charge works out to about 0.85 RC. It caps rise time per speed grade and caps bus capacitance at 400 pF. Divide the allowed rise time by that constant times the capacitance and you get the largest pull-up you may use. At 400 pF a Fast-mode bus needs under about 885 ohm. There is a floor too. A smaller pull-up charges faster, but whoever pulls low must sink the whole pull-up current and still hold the line at 0.4 V. Standard and Fast mode guarantee only 3 mA of sink, so at 5.5 V the pull-up cannot go below about 1.7 kohm. Between ceiling and floor sits a narrow window; the spec's own example shows a 5 V Fast-mode bus already capped near 200 pF.

**Where it breaks.** "Smaller pull-up is always better" fails at the floor, and "more addresses means more devices" fails at the capacitance. The fixes each cost something. A current-source or switched pull-up straightens the ramp. A bus buffer splits the capacitance into segments. Fast-mode Plus raises sink current to 20 mA so the pull-up can be ten times smaller. High-speed mode uses a push-pull controller during the fast phase. [[I3C: what it changes over I2C and why]] drops open-drain for push-pull once addressing is done, which is how it reaches 12.5 MHz. And a pull-up too weak to recover the line in time is one way people misdiagnose an [[I2C stuck bus]].

**Nearest thing you already know.** Filling a bucket through a narrow tap and emptying it with a trapdoor. The edge: a bucket fills linearly, while an RC rise is exponential, which is why the spec measures between 30 and 70 percent and that odd constant appears. It is the price of the wired-AND that gives [[I2C: the open-drain two-wire bus]] its sharing.

## Notes

Spec numbers: rise time 1000 ns (Standard), 300 ns (Fast), 120 ns (Fast-mode Plus); 400 pF max (550 pF for Fast-mode Plus); 30 to 70 percent is 0.8473 RC, so Rp(max) = tr / (0.8473 Cb); Rp(min) = (VDD - VOL) / 3 mA. The 885 ohm figure in c2 is 300 ns / (0.8473 x 400 pF), computed from the spec's equation; the spec presents it as a graph. Current-source pull-ups are quoted at 3 mA constant for 200 to 400 pF loads.

## Sources

- [NXP UM10204: I2C-bus specification and user manual, section 7.1 and Table 10](sources/embedded-interfaces/nxp-um10204-i2c-spec.md)
- [TI SLVA704: Understanding the I2C Bus](sources/embedded-interfaces/ti-slva704-i2c.md)
