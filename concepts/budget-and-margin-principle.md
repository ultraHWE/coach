---
slug: budget-and-margin-principle
name: "The budget and the margin: subtract every known loss from what is available, and design to what remains"
subjects: [rf-engineering, high-speed-digital-design, pcb-layout, power-electronics-and-protection]
kind: principle
layer: black_box
state: unseen
confirmed: true
source_confidence: solid
is_a: []
part_of: []
requires: ["[[Independent noise adds in quadrature]]"]
causes: []
neighbour: ["[[The link budget: path loss, EIRP and fade margin]]", "[[Setup, hold and flight time: the common-clock timing budget]]", "[[Conductor and dielectric loss: skin effect, loss tangent and why loss grows with frequency]]", "[[The PDN hierarchy: bulk, local and plane capacitance against a target impedance]]", "[[The LNA, the noise-figure cascade and receiver sensitivity]]", "[[Skew and length matching: why the rules are what they are]]", "[[Eye diagrams, bathtub curves and BER]]"]
same_principle: []
analogy:
  - target: "[[A household budget: income minus every bill, and the margin is what is left for the month that goes wrong]]"
    breaks_where: "bills add linearly; independent noise and jitter terms add as the root of the sum of squares, and some engineering terms (fading, glass-weave skew) are statistical, so the budget is closed at a stated confidence rather than as a sum of worst cases"
criteria_version: 1
criteria:
  - id: c1
    slot: problem
    text: "States why a budget exists: no single stage can guarantee the whole path, because each stage only knows its own gain, loss or delay, so the only way to promise that a receiver, a flip-flop or a supply pin gets what it needs is to write every contribution in one unit against the quantity available and keep what is left as margin; the link budget is the canonical form, P_rx = P_tx + G_tx - L_tx - L_FS - L_M + G_rx - L_rx compared with the receiver's sensitivity, with the link margin defined as 'a safety margin between the received power and minimum power required by the receiver to accurately detect the signal'."
    axes: {accuracy: 1, mechanism: 0.5}
    must_not: false
    source: sources/rf-engineering/wikipedia-transmitter-and-link.md
    source_confidence: solid
    audience_variant: "a newcomer may say 'add up everything that helps, subtract everything that hurts, and whatever is left over is your safety room'"
  - id: c2
    slot: mechanism
    text: "Explains that the same subtraction appears in every subject with the unit changed and the terms renamed: in dB for radio and for a lossy channel (sensitivity against noise figure and path loss; total insertion loss at the Nyquist frequency), in nanoseconds for a bus ('Setup margin (ns) = CLK period - CLK skew - CLK to Q TPD (max) - MOS TPD - crosstalk - flight time - setup CLK to input'), and in ohms for a power network, where the budget is turned round into a ceiling, 'Z_max(f) = V_NOISEMAX(f) / I_DEVICEMAX(f)', so that the capacitors are chosen to stay under it across the band; a term's sign and its place in the equation say what kind of thing it is (a loss, a delay, a tolerance), and a budget that mixes units or double-counts a term is wrong before any number is entered."
    axes: {mechanism: 1, accuracy: 0.5}
    must_not: false
    source: sources/high-speed-digital-design/source-synchronous-timing-bundle.md
    source_confidence: solid
  - id: c3
    slot: limits
    text: "Says how terms combine and where the simple sum stops being right: deterministic and systematic terms add linearly, but independent random terms (thermal noise, random jitter, a scope's own rise time against the signal's) add as the root of the sum of squares, because for independent sources 'the mean-square values add' and 'when there is an order of magnitude or more difference in value, the lower value can be ignored with very little error'; a random term is unbounded, so its budget entry is a multiple of sigma at a stated error rate, which is why an eye opening and a link margin are only meaningful at a stated BER or fade probability."
    axes: {mechanism: 1, transfer: 0.5}
    must_not: false
    source: sources/rf-engineering/ti-slva043b-noise-analysis.md
    source_confidence: solid
  - id: c4
    slot: limits
    text: "Explains what the finished budget is for: it names the lever, because the largest term is the one worth attacking (loss before the LNA adds dB-for-dB, so the amplifier moves to the antenna; flight time sits inside the clock period, so the bus is widened or the clock is sent with the data; the plane pair alone works to 10 GHz, so the planes are brought closer), and it says what happens when a condition changes (a faster edge or a longer trace eats setup margin, a hotter die lifts a clamp voltage, a laptop's ground plane narrows an antenna's bandwidth); margin that is too small fails in the field and margin that is too large is paid for in watts, pins or layers, so the margin is a design input, not what happens to be left over."
    axes: {transfer: 1, mechanism: 0.5}
    must_not: false
    source: sources/rf-engineering/marki-noise-figure-sensitivity.md
    source_confidence: solid
  - id: c5
    slot: connection
    text: "Connects the principle to its instances: [[The link budget: path loss, EIRP and fade margin]] and [[The LNA, the noise-figure cascade and receiver sensitivity]] are the radio form, [[Setup, hold and flight time: the common-clock timing budget]] and [[Skew and length matching: why the rules are what they are]] the timing form, [[Conductor and dielectric loss: skin effect, loss tangent and why loss grows with frequency]] and [[Eye diagrams, bathtub curves and BER]] the channel form, and [[The PDN hierarchy: bulk, local and plane capacitance against a target impedance]] the power form; the combining rule it needs is [[Independent noise adds in quadrature]]."
    axes: {structure: 1, transfer: 1}
    must_not: false
    source: sources/pcb-layout/hubing-power-bus-decoupling.md
    source_confidence: solid
  - id: m1
    text: "'as long as every stage meets its own datasheet, the whole link will work'"
    axes: {accuracy: 1}
    must_not: true
    source: sources/rf-engineering/wikipedia-transmitter-and-link.md
    source_confidence: solid
  - id: m2
    text: "'independent noise sources add up, so the budget must sum their peak values'"
    axes: {accuracy: 1}
    must_not: true
    source: sources/rf-engineering/ti-slva043b-noise-analysis.md
    source_confidence: solid
sample_prompts:
  - lens: scenario
    text: "A radio link drops out at the far end of its rated range although every block in the chain measures inside its datasheet on the bench. Walk through how you would find which single term is responsible and what you would change."
  - lens: what_if
    text: "If the clock rate of a common-clock bus is doubled with no change to the board, which entries in its timing budget change, which do not, and why does one of them not care about the rate at all?"
  - lens: why_not
    text: "Why not close a marginal radio link by adding 10 dB of transmit power, rather than moving the first amplifier to the antenna?"
---

# The budget and the margin: subtract every known loss from what is available, and design to what remains

**In one breath.** Write down what you start with, subtract everything the path eats, compare what is left with what the far end needs, and the difference is your margin. Radio, timing, channel loss and power integrity all close their designs this way.

**Why it exists.** No single block can promise the whole path works. Each stage knows only its own gain, loss or delay, and every stage can pass its datasheet while the link still drops out. The only way to promise that a receiver, a flip-flop or a supply pin gets enough is to put every contribution in one unit and add it up.

**How it works.** Radio engineers do it in dB as [[The link budget: path loss, EIRP and fade margin]], compared against sensitivity, which is itself a budget of noise figure against thermal noise ([[The LNA, the noise-figure cascade and receiver sensitivity]]). Bus designers do it in nanoseconds: subtract flight time, clock skew and crosstalk from the period, as in [[Setup, hold and flight time: the common-clock timing budget]] and [[Skew and length matching: why the rules are what they are]]. Channel designers set insertion loss at the Nyquist frequency against the equaliser's reach ([[Conductor and dielectric loss: skin effect, loss tangent and why loss grows with frequency]]). Power-integrity designers turn it round into a ceiling, a target impedance the whole network must stay under ([[The PDN hierarchy: bulk, local and plane capacitance against a target impedance]]).

**Where it breaks.** The combining rule. Systematic terms add straight. Independent random terms add in quadrature ([[Independent noise adds in quadrature]]) and have no hard bound, so the budget only closes at a stated error rate or fade probability; that is why an eye opening means nothing without its BER ([[Eye diagrams, bathtub curves and BER]]). Mixing units or counting a term twice makes the budget wrong before you enter a number. And margin is a choice: too little fails in the field, too much costs watts, pins or layers.

**Nearest thing you already know.** A household budget: income minus every bill, and the margin is what is left for the month that goes wrong. It stops at the arithmetic: bills add linearly, but independent noise and jitter add as root-sum-of-squares, and terms like fading are statistical, so you close at a confidence level rather than by summing worst cases.

## Notes

The finished budget also names the lever: the biggest term is the one worth attacking, and the budget shows what moves when a condition changes. Proposed by the cross-subject graph review: four subjects already carry this arithmetic (link budget, timing budget, loss budget, target impedance) without a node that names the shared move. No new sources were fetched; the criteria cite the cached pages the instances already rely on.

## Sources

- [Wikipedia: link budget and free-space path loss](sources/rf-engineering/wikipedia-transmitter-and-link.md)
- [Electronic Design and Static Timing by Example: source-synchronous timing bundle](sources/high-speed-digital-design/source-synchronous-timing-bundle.md)
- [TI SLVA043B: noise analysis in operational amplifier circuits](sources/rf-engineering/ti-slva043b-noise-analysis.md)
- [Marki Microwave: noise figure and receiver sensitivity](sources/rf-engineering/marki-noise-figure-sensitivity.md)
- [Hubing: power bus decoupling](sources/pcb-layout/hubing-power-bus-decoupling.md)
