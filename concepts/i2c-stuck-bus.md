---
slug: i2c-stuck-bus
name: "I2C stuck bus"
subjects: [embedded-interfaces]
kind: failure_mode
layer: black_box
state: unseen
confirmed: true
source_confidence: solid
is_a: []
part_of: []
requires: ["[[I2C: the open-drain two-wire bus]]"]
causes: []
neighbour: ["[[I2C clock stretching and multi-controller arbitration]]", "[[I2C bus capacitance as the speed limit]]", "[[I3C: what it changes over I2C and why]]"]
same_principle: []
analogy: []
criteria_version: 1
criteria:
  - id: c1
    slot: problem
    text: "Explains why the failure is possible at all: because the bus is a wired-AND, any single device holding SDA or SCL low silences every other device, and a target that was in the middle of shifting out a byte when the controller reset (a brown-out, a watchdog, a debugger halt) still believes it is mid-transfer, keeps driving its current bit, and if that bit is a zero the data line stays low forever, so no controller can ever generate the START it needs."
    axes: {accuracy: 1}
    must_not: false
    source: sources/embedded-interfaces/nxp-um10204-i2c-spec.md
    source_confidence: solid
    audience_variant: "a newcomer may say 'one device thinks a transfer is still going and holds the wire down, and nobody else can get a word in'"
  - id: c2
    slot: mechanism
    text: "Explains the spec's bus-clear procedure and why it works: if SDA is stuck low, the controller clocks SCL nine times; the stuck target shifts out one bit per clock and within at most nine clocks reaches a bit that is a one or the acknowledge slot and releases SDA, after which the controller issues a STOP to return every state machine to idle; nine is the worst case of a byte plus its acknowledge."
    axes: {mechanism: 1, accuracy: 0.5}
    must_not: false
    source: sources/embedded-interfaces/nxp-um10204-i2c-spec.md
    source_confidence: solid
  - id: c3
    slot: limits
    text: "Explains when bus clear does not help and what remains: if SCL itself is stuck low (a target stretching forever, a latched-up device, a short) no clocking is possible, and the spec's preferred remedy is a hardware reset line to the devices or, failing that, a power cycle to reach the mandatory power-on reset; the practical design response is to budget a reset or a power switch per I2C segment and to drive the bus-clear sequence from GPIO because many controller peripherals cannot clock a bus they consider busy."
    axes: {transfer: 1, mechanism: 0.5}
    must_not: false
    source: sources/embedded-interfaces/nxp-um10204-i2c-spec.md
    source_confidence: solid
  - id: c4
    slot: limits
    text: "Explains the diagnosis: a bus that shows both lines high but refuses transfers is a different fault (a NACK from an absent or busy device, or a rise-time problem), whereas a line parked low with no clock activity is the signature of a stuck bus, so the first check is a scope or a GPIO read of the idle levels before any protocol-level debugging."
    axes: {transfer: 1, accuracy: 0.5}
    must_not: false
    source: sources/embedded-interfaces/ti-slva704-i2c.md
    source_confidence: thin
  - id: c5
    slot: connection
    text: "Connects it to the graph: it is the dark side of the wired-AND that gives [[I2C: the open-drain two-wire bus]] its sharing and [[I2C clock stretching and multi-controller arbitration]] its handshake, which is why [[I3C: what it changes over I2C and why]] forbids clock stretching and drives SCL push-pull from the controller only, so that a bus hang of this kind cannot occur."
    axes: {transfer: 1, structure: 0.5}
    must_not: false
    source: sources/embedded-interfaces/nxp-tip1109-mipi-i3c.md
    source_confidence: solid
  - id: m1
    text: "resetting the controller clears a stuck I2C bus"
    axes: {accuracy: 1}
    must_not: true
    source: sources/embedded-interfaces/nxp-um10204-i2c-spec.md
    source_confidence: solid
  - id: m2
    text: "clocking SCL nine times recovers any I2C bus hang, including a stuck clock line"
    axes: {accuracy: 1}
    must_not: true
    source: sources/embedded-interfaces/nxp-um10204-i2c-spec.md
    source_confidence: solid
sample_prompts:
  - lens: scenario
    text: "After a firmware update that added a watchdog, a product occasionally comes back from a reset with every I2C sensor unreachable until power is cycled; a scope on the data line shows it sitting at 0 V. Explain the chain of events and what the recovery code should do before it initialises the peripheral."
  - lens: what_if
    text: "If the stuck device were holding the clock line rather than the data line, what would the recovery procedure be able to do, and why does the spec's advice change?"
  - lens: why_not
    text: "Why is the number of recovery clock pulses nine rather than, say, one or sixteen?"
---

# I2C stuck bus

**In one breath.** Your board comes back from a reset and every I2C sensor is gone, because one target is still holding the data line low from a transfer the controller has already forgotten.

**Why it exists.** On a wired-AND bus, one device holding a line low silences everyone. The classic sequence: the controller resets mid-transfer from a brown-out, a watchdog or a debugger halt. The target was halfway through shifting out a byte and does not know anything happened. It keeps driving its current bit. If that bit is a zero, SDA stays low forever, and no controller can generate the START it needs to talk again. Resetting the controller alone does nothing.

**How it works.** The spec gives a bus-clear procedure. If SDA is stuck low, the controller clocks SCL nine times. The stuck target shifts out one bit per clock. Within nine clocks it reaches either a one or the acknowledge slot, and lets go of SDA. Then the controller sends a STOP, and every state machine on the bus returns to idle. Nine is the worst case: eight data bits plus the acknowledge. In practice you write this as a GPIO routine that runs before the I2C peripheral starts, because many controller peripherals refuse to clock a bus they think is busy.

**Where it breaks.** Bus clear only helps when the data line is stuck. If SCL itself is held low, by a target stretching forever, a latched-up chip or a short, there is no clock to give. The spec's preferred fix is then a hardware reset line to the devices, and failing that a power cycle to force their power-on reset. So budget a reset or a power switch per I2C segment. Diagnose before you debug the protocol: a line parked low with no clock activity is a stuck bus. Both lines high but transfers refused is something else, a NACK from an absent or busy device, or a rise-time problem like [[I2C bus capacitance as the speed limit]].

**Nearest thing you already know.** A deadlock where the lock holder lost its own memory of holding the lock. The edge: there is no lock table to inspect or timeout to wait out; you free it by feeding the holder clocks until it finishes its byte. It is the dark side of the wired-AND that gives [[I2C: the open-drain two-wire bus]] its sharing and [[I2C clock stretching and multi-controller arbitration]] its handshake, and why [[I3C: what it changes over I2C and why]] forbids stretching and drives the clock push-pull from the controller only.

## Notes

The diagnostic criterion (c4) is engineering practice drawn from the TI note's description of the idle-high bus rather than a stated procedure; it is marked thin. Bus clear is UM10204 section 3.1.16.

## Sources

- [NXP UM10204: I2C-bus specification and user manual, 3.1.16 Bus clear](sources/embedded-interfaces/nxp-um10204-i2c-spec.md)
- [TI SLVA704: Understanding the I2C Bus](sources/embedded-interfaces/ti-slva704-i2c.md)
- [NXP TIP-1109: MIPI I3C training](sources/embedded-interfaces/nxp-tip1109-mipi-i3c.md)
