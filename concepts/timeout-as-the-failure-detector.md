---
slug: timeout-as-the-failure-detector
name: "Timeouts detect silent failure: liveness is proved only by positive evidence arriving on time"
subjects: [embedded-compute-platforms, internet-transport, embedded-interfaces]
kind: principle
layer: black_box
state: unseen
confirmed: true
source_confidence: solid
is_a: []
part_of: []
requires: ["[[Timers and PWM]]"]
causes: []
neighbour: ["[[The watchdog timer]]", "[[Retransmission and the retransmission timeout]]", "[[I2C stuck bus]]", "[[USB signalling and speed tiers]]", "[[TCP connection teardown]]"]
same_principle: []
analogy:
  - target: "[[A dead man's switch on a train: the driver must press it periodically or the brakes apply]]"
    breaks_where: "the train's interval is fixed by rule; a network's round-trip time varies by orders of magnitude, so the retransmission timer must be estimated from measurements and backed off, and a wrong interval is itself a fault (spurious retransmission, a reset during a legitimate long operation)"
criteria_version: 1
criteria:
  - id: c1
    slot: problem
    text: "States the problem: a hung program, a segment lost in the network, a target holding SDA low after its controller was reset, a device that stopped talking, all produce no event at all, and no mechanism inside the failed thing can report its own failure; the only observable is the absence of something expected, and absence can only be detected by a clock, so the test of liveness is positive evidence arriving before a deadline, a kick, an acknowledgement, a start-of-frame packet, and the deadline's expiry is the signal on which recovery is started."
    axes: {accuracy: 1, mechanism: 0.5}
    must_not: false
    source: sources/embedded-compute-platforms/ti-msp430x2xx-users-guide.md
    source_confidence: solid
    audience_variant: "a newcomer may say 'if you have not heard from it by the time you expected to, assume something is wrong and act'"
  - id: c2
    slot: mechanism
    text: "Explains the mechanism and why the detector must be independent of what it watches: a counter runs from a clock the watched thing cannot stop, is restarted by each piece of evidence and takes an action at expiry (reset the chip, retransmit the oldest unacknowledged segment, suspend the device after 3 ms of bus silence); the MSP430 watchdog 'powers up active in watchdog mode' so that startup code which never reaches its kick is caught, its control register is guarded by a password so that runaway code writing to it causes a reset rather than a reprieve, and TCP keeps the retransmission timer in the sender rather than relying on any report from the path, because the path is exactly what may have failed."
    axes: {mechanism: 1, accuracy: 0.5}
    must_not: false
    source: sources/embedded-compute-platforms/ti-msp430x2xx-users-guide.md
    source_confidence: solid
  - id: c3
    slot: limits
    text: "Explains the interval problem: too short and the detector fires on a slow but live partner (a spurious retransmission that is then wrongly read as congestion, a reset during a long legitimate flash erase); too long and the recovery is late; so the interval is either fixed from the worst legitimate case or estimated from measurements, as RFC 6298 does with RTO = SRTT + 4 x RTTVAR rounded up to at least one second, with samples taken only from segments that were not retransmitted so that an ambiguous acknowledgement cannot poison the estimate, and on each expiry the interval is doubled so that a dead peer is not hammered and a congested path is given room."
    axes: {transfer: 1, mechanism: 0.5}
    must_not: false
    source: sources/internet-transport/rfc6298.md
    source_confidence: solid
  - id: c4
    slot: limits
    text: "Says what expiry can and cannot repair and why the recovery must itself be safe: retransmission repairs loss only if the data was kept; a reset repairs a hung program only if the firmware records the reset cause and degrades instead of looping; an I2C bus clear repairs a stuck SDA because 'the controller should send nine clock pulses' so that a target shifting out a byte reaches a high bit and releases, but a stuck SCL needs a hardware reset or a power cycle, since nothing can be clocked; and a kick that proves too little (a timer interrupt still firing while the main loop is dead) or evidence that cannot be trusted (an old duplicate ACK) defeats the detector, which is why TIME-WAIT holds a closed connection for two maximum segment lifetimes before its numbers can be reused."
    axes: {transfer: 1, accuracy: 0.5}
    must_not: false
    source: sources/embedded-interfaces/nxp-um10204-i2c-spec.md
    source_confidence: solid
  - id: c5
    slot: connection
    text: "Connects the principle: it needs a free-running counter, [[Timers and PWM]], and appears as [[The watchdog timer]] in a microcontroller, as [[Retransmission and the retransmission timeout]] in TCP, as the bus-clear procedure behind [[I2C stuck bus]], as the suspend rule in [[USB signalling and speed tiers]] where start-of-frame packets every millisecond are the evidence that keeps a device awake, and as TIME-WAIT in [[TCP connection teardown]]; a retransmission timeout is also the strongest congestion signal, which links it to [[Loss as the congestion signal: fast retransmit and recovery]]."
    axes: {structure: 1, transfer: 1}
    must_not: false
    source: sources/embedded-interfaces/beyondlogic-usb-in-a-nutshell.md
    source_confidence: solid
  - id: m1
    text: "'a watchdog kicked from a timer interrupt proves the program is alive'"
    axes: {accuracy: 1}
    must_not: true
    source: sources/embedded-compute-platforms/ti-msp430x2xx-users-guide.md
    source_confidence: solid
  - id: m2
    text: "'the retransmission timeout should be set equal to the measured round-trip time'"
    axes: {accuracy: 1}
    must_not: true
    source: sources/internet-transport/rfc6298.md
    source_confidence: solid
sample_prompts:
  - lens: scenario
    text: "A product in the field resets every few hours; the log shows the reset came from the watchdog, but the main loop's trace shows it was still running at the time. Give two hypotheses about where the detector and the evidence disagree and the cheapest check for each."
  - lens: what_if
    text: "If a TCP sender moved from a wired office path to a satellite path with a round-trip time ten times longer, what would happen in the first seconds with a fixed one-second timer, and what does the adaptive estimator do instead?"
  - lens: why_not
    text: "Why not let the controller of an I2C bus simply issue a STOP when it finds SDA held low, rather than clocking SCL nine times first?"
---

# Timeouts detect silent failure: liveness is proved only by positive evidence arriving on time

**In one breath.** Things that die quietly never tell you they died, so you expect a sign of life by a deadline and treat silence as the alarm. Watchdogs, TCP retransmission and USB suspend are the same trick.

**Why it exists.** A hung program, a lost segment, an I2C target left holding the data line after its controller reset: none of them produces an event. The failed thing cannot report its own failure. The only thing you can observe is the absence of something expected, and absence can only be measured with a clock.

**How it works.** A counter runs from a clock the watched thing cannot stop. Each piece of evidence restarts it: a kick, an acknowledgement, a start-of-frame packet. If it expires, recovery starts. In a microcontroller that is [[The watchdog timer]], built from [[Timers and PWM]]: it powers up already running, so startup code that never reaches its kick is caught, and its register needs a password, so runaway code gets a reset rather than a reprieve. In TCP it is [[Retransmission and the retransmission timeout]]: the timer lives in the sender, not in any report from the path, because the path is what may have failed; at expiry it resends and doubles the interval. In USB, start-of-frame packets every millisecond keep a device awake, and three milliseconds of silence suspends it ([[USB signalling and speed tiers]]).

**Where it breaks.** The interval is the hard part. Too short fires on a slow but live partner: a spurious retransmission then misread as congestion, or a reset during a long flash erase. Too long means late recovery. So you either fix it from the worst legitimate case or estimate it from measurements, as TCP does from round-trip samples. Expiry also only helps if the recovery is safe. A reset must record its cause or it loops. An [[I2C stuck bus]] is cleared with nine clocks so the target finishes its byte, but a stuck clock line needs a power cycle. And the evidence must mean something: a kick from a timer interrupt proves only that the interrupt fires, and an old duplicate acknowledgement is why [[TCP connection teardown]] holds TIME-WAIT for two segment lifetimes.

**Nearest thing you already know.** It is a dead man's switch on a train: press it periodically or the brakes apply. The analogy stops at the interval: the train's is fixed by rule, but network round-trip times vary hugely, so the timer must be measured and backed off, and a wrong interval is a fault in itself.

## Notes

Proposed by the cross-subject graph review. The watchdog file already states the principle in its own words ('the only safe test of liveness is positive evidence arriving on time') and the fuel-gauging file compares its estimator with the retransmission timer's; this node names the shared detector so that the three subjects can be reviewed together. No new sources were fetched. A retransmission timeout is also the strongest congestion signal, which links it to [[Loss as the congestion signal: fast retransmit and recovery]].

## Sources

- [TI MSP430x2xx user's guide: watchdog timer+, system reset](sources/embedded-compute-platforms/ti-msp430x2xx-users-guide.md)
- [RFC 6298: computing TCP's retransmission timer](sources/internet-transport/rfc6298.md)
- [NXP UM10204: I2C-bus specification, bus clear](sources/embedded-interfaces/nxp-um10204-i2c-spec.md)
- [Beyond Logic: USB in a nutshell, suspend](sources/embedded-interfaces/beyondlogic-usb-in-a-nutshell.md)
- [RFC 9293: TCP, closing a connection and TIME-WAIT](sources/internet-transport/rfc9293.md)
