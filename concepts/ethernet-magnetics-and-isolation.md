---
slug: ethernet-magnetics-and-isolation
name: "Ethernet magnetics and galvanic isolation"
subjects: [embedded-interfaces]
kind: component
layer: black_box
state: unseen
confirmed: true
source_confidence: solid
is_a: []
part_of: []
requires: ["[[Ethernet MAC and PHY split (MII, RGMII, SGMII and MDIO)]]", "[[Differential signalling and common-mode rejection]]"]
causes: []
neighbour: ["[[Termination as impedance matching]]", "[[Power over Ethernet]]", "[[RS-232 and RS-485: electrical layers under the UART]]"]
same_principle: ["[[Differential signalling and common-mode rejection]]"]
analogy: []
criteria_version: 1
criteria:
  - id: c1
    slot: problem
    text: "Explains why a transformer sits between every PHY and its RJ-45: a 100 m cable joins two buildings' grounds, which may differ by volts or, in a fault, by mains, and carries lightning-induced surges, so the standard requires the cable side to be galvanically isolated from the board (a 1500 Vrms hi-pot requirement in the TI magnetics table) and a transformer does that while still passing the AC data, which a wire never could."
    axes: {accuracy: 1}
    must_not: false
    source: sources/embedded-interfaces/ti-snla079-phyter-design-guide.md
    source_confidence: solid
    audience_variant: "a newcomer may say 'a small transformer passes the signal but blocks any voltage between the cable and the board, so a fault on the cable cannot reach the chip'"
  - id: c2
    slot: mechanism
    text: "Explains what the transformer and choke each do: the 1:1 transformer couples the differential signal magnetically while blocking DC and any common-mode voltage, and the common-mode choke in series presents high impedance to currents flowing the same way on both wires and almost none to the differential current, so it strips common-mode noise before it radiates from the cable or reaches the receiver; the TI table asks for about -1 dB insertion loss, -16 dB return loss and -30 dB differential-to-common rejection at 50 to 150 MHz."
    axes: {mechanism: 1, accuracy: 0.5}
    must_not: false
    source: sources/embedded-interfaces/ti-snla079-phyter-design-guide.md
    source_confidence: solid
  - id: c3
    slot: mechanism
    text: "Explains the centre taps and the Bob Smith network: the PHY-side centre tap feeds the transmit driver's supply (through 49.9 ohm resistors per line on the TI PHYTER, which also terminate the 100 ohm differential line), and the cable-side centre taps are tied through 75 ohm resistors to a 1000 pF capacitor rated at least 2 kV to chassis ground, which gives common-mode energy on the cable and on unused pairs a matched path to chassis instead of letting it radiate, while the capacitor keeps the isolation."
    axes: {mechanism: 1, structure: 0.5}
    must_not: false
    source: sources/embedded-interfaces/ti-snla079-phyter-design-guide.md
    source_confidence: solid
  - id: c4
    slot: limits
    text: "Explains the limits and the layout rules: the transformer's open-circuit inductance must stay high at the lowest signal frequency, which is why DC through the winding (as in phantom-fed PoE) needs PoE-rated magnetics and why the Bob Smith network does not apply unchanged to PoE ports; the planes must be voided under the magnetics and the chassis and circuit grounds kept apart so that the isolation is not bridged by the board itself, and a backplane link that needs no cable may replace the transformer with capacitors."
    axes: {transfer: 1, accuracy: 0.5}
    must_not: false
    source: sources/embedded-interfaces/ti-snla079-phyter-design-guide.md
    source_confidence: solid
  - id: c5
    slot: connection
    text: "Connects it to the graph: it is the analogue end of the PHY in [[Ethernet MAC and PHY split (MII, RGMII, SGMII and MDIO)]], an application of [[Differential signalling and common-mode rejection]] in which the choke rejects common-mode current as the receiver rejects common-mode voltage, a site of [[Termination as impedance matching]] on both the 100 ohm pair and the centre taps, the answer to the ground-potential problem that [[RS-232 and RS-485: electrical layers under the UART]] also faces, and the component through which [[Power over Ethernet]] is injected and extracted."
    axes: {transfer: 1, structure: 0.5}
    must_not: false
    source: sources/embedded-interfaces/ti-slla272-rs485-design-guide.md
    source_confidence: solid
  - id: m1
    text: "the Ethernet transformer is there to step the signal voltage up for the long cable"
    axes: {accuracy: 1}
    must_not: true
    source: sources/embedded-interfaces/ti-snla079-phyter-design-guide.md
    source_confidence: solid
  - id: m2
    text: "the cable-side centre taps should be tied straight to board ground to drain noise"
    axes: {accuracy: 1}
    must_not: true
    source: sources/embedded-interfaces/ti-snla079-phyter-design-guide.md
    source_confidence: solid
sample_prompts:
  - lens: scenario
    text: "A product passes every data test but fails radiated emissions at the Ethernet port, and the only difference from the reference design is a solid ground plane run under the magnetics and a centre-tap capacitor rated 50 V. Explain what each of those two changes did."
  - lens: what_if
    text: "If the transformer were replaced by direct copper with the same 100 ohm termination, what would happen the first time the cable's far end sat at a different ground potential, and what would change for the receiver even on a clean day?"
  - lens: why_not
    text: "Why does the board use a transformer rather than optocouplers, which also isolate and are cheaper per channel?"
---

# Ethernet magnetics and galvanic isolation

**In one breath.** The little transformer block behind every RJ-45 lets the data through and keeps the cable's ground, surges and common-mode noise off your board.

**Why it exists.** A 100 m cable can join two buildings whose grounds differ by volts, or by mains voltage in a fault, and it picks up surges from lightning. Wire that straight to the PHY and the board becomes part of that circuit. So the cable side must be galvanically isolated from the board; the TI parts table asks for a 1500 Vrms hi-pot rating. A transformer isolates and still passes the AC data, which a plain wire never could.

**How it works.** A 1:1 transformer couples the differential signal magnetically and blocks DC and common-mode voltage. In series sits a common-mode choke. It looks like a high impedance to current flowing the same way on both wires and almost nothing to the differential signal. So common-mode noise gets stripped before it radiates from the cable or reaches the receiver. On the PHY side, the centre tap feeds the driver's supply through resistors that also terminate the 100 ohm pair. On the cable side, the centre taps go through 75 ohm resistors to a high-voltage capacitor to chassis ground. That gives common-mode energy on the cable and the unused pairs a matched path to chassis instead of radiating, while the capacitor keeps the isolation intact.

**Where it breaks.** The transformer only works while its inductance stays high at the lowest signal frequency. DC through the winding, as when [[Power over Ethernet]] is fed through the centre taps, needs PoE-rated magnetics, and the centre-tap network cannot be copied unchanged onto a PoE port. Layout can undo the isolation: run a ground plane under the magnetics or join chassis and circuit ground, and the board bridges the barrier itself. A short backplane link with no cable can swap the transformer for capacitors.

**Nearest thing you already know.** It is [[Differential signalling and common-mode rejection]] applied to current: the choke rejects common-mode current the way the receiver rejects common-mode voltage. The edge: a differential receiver gives up once the ground difference leaves its input range, which is the ground-potential problem [[RS-232 and RS-485: electrical layers under the UART]] also faces, while the transformer has no shared ground to leave. It is the analogue end of the PHY in [[Ethernet MAC and PHY split (MII, RGMII, SGMII and MDIO)]] and a site of [[Termination as impedance matching]].

## Notes

TI figures: 49.9 ohm per line on the PHY side; Bob Smith termination on the cable side with a 1000 pF capacitor rated at least 2 kV; about -1 dB insertion loss, -16 dB return loss and -30 dB differential-to-common rejection at 50 to 150 MHz. The 1500 Vrms figure is read from the TI magnetics requirements table (HPOT 1,500 Vrms); the IEEE 802.3 clause itself was not fetched.

## Sources

- [TI SNLA079D: PHYTER Design and Layout Guide](sources/embedded-interfaces/ti-snla079-phyter-design-guide.md)
- [TI SLLA272D: The RS-485 Design Guide (grounding and isolation)](sources/embedded-interfaces/ti-slla272-rs485-design-guide.md)
