---
slug: feedback-control-stability
name: "Feedback control stability: phase margin and compensation"
subjects: [power-electronics-and-protection]
kind: principle
layer: black_box
state: unseen
confirmed: true
source_confidence: solid
is_a: []
part_of: []
requires: ["[[The linear regulator and the LDO: dropout, dissipation and PSRR]]", "[[The buck converter: inductor, switch, duty cycle and conduction modes]]"]
causes: []
neighbour: ["[[Common-mode and differential-mode noise and the input filter]]", "[[The flyback and isolated supplies: why isolate and how a transformer does it]]", "[[The boost and the buck-boost: charging the inductor first]]"]
same_principle: ["[[Receiver dynamic range: IP3, blocking and AGC]]", "[[Congestion control: slow start and AIMD]]"]
analogy:
  - target: "[[Steering a boat with a slow rudder: too strong a correction overshoots and the boat zigzags]]"
    breaks_where: "a helmsman learns and changes gain; a regulator's loop gain is fixed by its parts, and the delay is not a fixed time but a phase that depends on frequency, so the margin only has to hold at the one frequency where the gain crosses unity"
criteria_version: 1
criteria:
  - id: c1
    slot: problem
    text: "States why every regulator is a stability problem: it is a loop that amplifies 'the error detected between a fixed and stable reference level and the monitored state variable', and any loop whose gain is still one or more at the frequency where its total phase lag reaches 360 degrees (including the inverting sense) feeds its own output back in phase and oscillates; the design goal is therefore 'to avoid having the closed-loop phase any closer to 360 degrees than the desired phase margin anywhere the gain is greater than 1 (0 dB)' (TI SLVA662), and an LDO ringing with the wrong output capacitor or a buck howling at a few kilohertz are both this one failure."
    axes: {accuracy: 1, mechanism: 0.5}
    must_not: false
    source: sources/power-electronics-and-protection/ti-slva662-compensators.md
    source_confidence: solid
    audience_variant: "a newcomer may say 'the regulator keeps correcting itself; if the correction arrives late and strong enough it starts chasing its own tail'"
  - id: c2
    slot: mechanism
    text: "Explains the margins and what shapes them: on the loop's Bode plot the crossover is where gain passes 0 dB, phase margin is how far the phase is from the oscillation condition there, gain margin how far the gain is below 0 dB where the phase gets there; 45 to 60 degrees of phase margin 'are considered safe values that yield well-damped transient load response' with the gain falling at -20 dB per decade through crossover; too little margin rings longer, too much slows the response; the power stage contributes an LC double pole (a 180 degree phase drop just after resonance in voltage-mode continuous conduction) and the capacitor's ESR zero, and the compensator (Type II, up to 90 degrees of boost, Type III up to 180) adds poles and zeros to put the phase back, while current-mode control makes the stage look single-pole so Type II suffices."
    axes: {mechanism: 1, accuracy: 0.5}
    must_not: false
    source: sources/power-electronics-and-protection/ti-slva662-compensators.md
    source_confidence: solid
  - id: c3
    slot: limits
    text: "Lists what silently eats the margin and why: swapping the output capacitor moves the ESR zero and the LC pole, which is why 'with internally compensated converters, the recommended inductor and capacitor values must be used' (TI SLVA477) and why an LDO has an ESR window; an added input filter changes the control-to-output transfer function because the converter presents a negative input impedance, so the filter's output impedance must be kept low with a damping capacitor (TI AN-2162); leaving continuous conduction changes the plant; the right-half-plane zero of a boost or flyback in continuous conduction forces a low crossover; and an optocoupler in an isolated loop adds its own pole."
    axes: {transfer: 1, accuracy: 0.5}
    must_not: false
    source: sources/power-electronics-and-protection/ti-snva489-conducted-emi.md
    source_confidence: solid
  - id: c4
    slot: limits
    text: "Describes how the loop is checked and tuned at a black-box level: the compensator is designed for a chosen crossover and boost (SLVA662's example places a 25 dB attenuation and a 50 degree boost at 10 kHz, zero and pole around the geometric mean), the loop is then measured by injecting a small signal into the feedback divider and reading gain and phase, or judged from the ringing after a load step, and the margin must hold over the whole range of load, input voltage, temperature and capacitor tolerance, not at one bench point."
    axes: {mechanism: 0.5, transfer: 1}
    must_not: false
    source: sources/power-electronics-and-protection/ti-slva662-compensators.md
    source_confidence: solid
  - id: c5
    slot: connection
    text: "Connects the principle: [[The linear regulator and the LDO: dropout, dissipation and PSRR]] is the simplest loop and [[The buck converter: inductor, switch, duty cycle and conduction modes]] the standard plant; [[Common-mode and differential-mode noise and the input filter]] and [[The flyback and isolated supplies: why isolate and how a transformer does it]] are where filters and optocouplers add poles; and the same rule that a delayed, high-gain correction oscillates governs the automatic gain control loop in [[Receiver dynamic range: IP3, blocking and AGC]] and the window hunting of [[Congestion control: slow start and AIMD]]."
    axes: {structure: 1, transfer: 1}
    must_not: false
    source: sources/power-electronics-and-protection/wikipedia-converters-and-stability-bundle.md
    source_confidence: solid
  - id: m1
    text: "'more loop gain always gives better regulation, so turn it up'"
    axes: {accuracy: 1}
    must_not: true
    source: sources/power-electronics-and-protection/wikipedia-converters-and-stability-bundle.md
    source_confidence: solid
  - id: m2
    text: "'a regulator that is stable on the evaluation board is stable with any output capacitor of the same value'"
    axes: {accuracy: 1}
    must_not: true
    source: sources/power-electronics-and-protection/ti-slva477-slva372-buck-boost-power-stage.md
    source_confidence: solid
sample_prompts:
  - lens: scenario
    text: "After a cost-down swap of a buck's output electrolytic for ceramics of equal capacitance, the 3.3 V rail shows a 20 kHz oscillation of 200 mV, but only at some loads. Explain what changed in the loop and two ways to fix it."
  - lens: what_if
    text: "If a converter's crossover frequency were pushed up by a factor of three to speed up its transient response, what else moves and what eventually stops you?"
  - lens: why_not
    text: "Why not make a power supply's error amplifier a pure high-gain integrator, which would give zero steady-state error?"
---

# Feedback control stability: phase margin and compensation

**In one breath.** Every regulator is a feedback loop, and any loop with enough gain and enough delay will oscillate. Phase margin is how far you are from that edge, and compensation is the network you add to stay away from it.

**Why it exists.** A regulator compares its output with a reference and amplifies the error. If, at some frequency, the correction arrives a full cycle late and the loop still has gain of one or more, the loop feeds its own output back in phase and sings. So the goal is simple to state: wherever the gain is above one, keep the phase a safe distance from that in-phase point.

**How it works.** Plot the loop's gain and phase against frequency. Crossover is where gain falls through one. Phase margin is how far the phase is from oscillation there; 45 to 60 degrees gives a well-damped load step, with gain falling at -20 dB per decade through crossover. The power stage of [[The buck converter: inductor, switch, duty cycle and conduction modes]] brings an LC double pole, which drops the phase hard after resonance, and the capacitor's ESR adds a zero. The compensator adds its own poles and zeros to buy the phase back. Current-mode control makes the stage look like a single pole, so a simpler compensator does. You check it by injecting a small signal into the feedback divider, or by watching the ringing after a load step.

**Where it breaks.** Margin gets eaten quietly. Swap an electrolytic for ceramics of the same value and the ESR zero moves; that is why internally compensated parts insist on their recommended L and C, and why an LDO has an ESR window. An undamped input filter from [[Common-mode and differential-mode noise and the input filter]] interacts with the converter's negative input impedance. Boost and flyback stages carry a right-half-plane zero that caps crossover, and an optocoupler adds a pole. It must hold across load, input, temperature and tolerance, not at one bench point.

**Nearest thing you already know.** It is steering a boat with a slow rudder: correct too hard and you zigzag. The analogy breaks because a helmsman learns and backs off, while a regulator's gain is fixed by its parts, and its delay is a phase that changes with frequency, so the margin only has to hold where gain crosses one.

## Notes

Shared principle. Kept at black-box level: the transfer functions are in TI SLVA662 if the user opens the layer (Type II gives up to 90 degrees of boost, Type III up to 180; Type II for current-mode or discontinuous plants, Type III for voltage-mode continuous conduction). Input-filter damping per TI AN-2162. The same delayed-correction rule governs the AGC loop in [[Receiver dynamic range: IP3, blocking and AGC]] and the window in [[Congestion control: slow start and AIMD]]; [[The linear regulator and the LDO: dropout, dissipation and PSRR]] is the simplest loop.

## Sources

- [TI SLVA662: Demystifying Type II and Type III compensators](sources/power-electronics-and-protection/ti-slva662-compensators.md)
- [TI AN-2162: conducted EMI (input filter damping)](sources/power-electronics-and-protection/ti-snva489-conducted-emi.md)
- [TI SLVA477C and SLVA372D (compensation and capacitor choice)](sources/power-electronics-and-protection/ti-slva477-slva372-buck-boost-power-stage.md)
- [Wikipedia bundle: phase margin, flyback converter, magnetic saturation](sources/power-electronics-and-protection/wikipedia-converters-and-stability-bundle.md)
