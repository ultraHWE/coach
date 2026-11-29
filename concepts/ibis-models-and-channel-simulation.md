---
slug: ibis-models-and-channel-simulation
name: "Simulating the channel: IBIS models, S-parameter channels and IBIS-AMI"
subjects: [high-speed-digital-design]
kind: tool
layer: black_box
state: unseen
confirmed: true
source_confidence: solid
is_a: []
part_of: []
requires: ["[[Reflections and the termination schemes: series, parallel, Thevenin and AC]]"]
causes: []
neighbour: ["[[S-parameters, return loss and VSWR]]", "[[The vector network analyser]]", "[[Measuring the channel: TDR and the oscilloscope bandwidth rule]]", "[[Eye diagrams, bathtub curves and BER]]", "[[Equalisation as a black box: de-emphasis, CTLE and DFE]]"]
same_principle: ["[[Layering and abstraction]]"]
analogy:
  - target: "[[A driver's test report that records how a car behaves at every speed without showing the engine drawings]]"
    breaks_where: "the report is honest only for the roads it was tested on: an IBIS model has no notion of the supply network or of the equaliser's logic, so it is silent exactly where a modern link's behaviour is decided"
criteria_version: 1
criteria:
  - id: c1
    slot: problem
    text: "States why the model exists and what it is: a board designer needs to simulate how a chip's output drives a trace and how its input loads it, but the silicon vendor will not hand out the transistor-level netlist, so IBIS describes the buffer behaviourally in a plain-text file (the cookbook's phrase: without revealing the underlying circuit's structure or process) as tables of current against voltage for the pull-up, pull-down and the two clamp diodes, the rising and falling edge waveforms into standard loads, the die capacitance C_comp and the package's R, L and C per pin, each at minimum, typical and maximum corners, so that any simulator can reproduce the pin's behaviour into any channel quickly and the vendor's intellectual property stays hidden."
    axes: {accuracy: 1, mechanism: 0.5}
    must_not: false
    source: sources/high-speed-digital-design/ibis-cookbook-and-overview.md
    source_confidence: solid
    audience_variant: "a newcomer may say 'a lookup table of how the chip's pin pushes and pulls, published so you can simulate your board without seeing inside the chip'"
  - id: c2
    slot: mechanism
    text: "Explains how the pieces are used together: the simulator connects the driver's I-V and V-t tables to a model of the interconnect, which is either an RLC extraction of the trace, a transmission-line model from the stack-up, or measured or field-solved S-parameters in a Touchstone file, then to the receiver's clamp and capacitance tables, and solves for the waveform at the receiver pin across the corners, from which the designer reads overshoot, ringing, the series termination value that matches the driver (Altium: take it from a known-good IBIS model or a measurement, not the datasheet), setup and hold margins against the datasheet's thresholds, and crosstalk between coupled traces."
    axes: {mechanism: 1, accuracy: 0.5}
    must_not: false
    source: sources/high-speed-digital-design/altium-qtech-crosstalk-termination-critical-length.md
    source_confidence: solid
  - id: c3
    slot: limits
    text: "Explains what the tables cannot say and why: a table model has no knowledge of the chip's power delivery, so it cannot show simultaneous-switching noise or ground bounce unless the newer power-aware extensions are used; it is only as good as the corners the vendor extracted and the loads they used; it cannot represent a buffer whose behaviour depends on past bits (pre-emphasis) or on decisions (a DFE), because those are algorithms, not static curves; and it describes the pad, so package and connector models must be added separately, which is why the same model gives different answers for different packages and why the cookbook requires a model per package."
    axes: {transfer: 1, accuracy: 0.5}
    must_not: false
    source: sources/high-speed-digital-design/ibis-cookbook-and-overview.md
    source_confidence: solid
  - id: c4
    slot: limits
    text: "Explains the SerDes extension at the black-box level: for multi-gigabit links the equalisers and clock recovery decide the eye, so IBIS 5.0 added an algorithmic model interface (AMI) in which the vendor ships executable code for the transmitter and receiver blocks alongside the analogue tables, the simulator pushes a long bit stream through the channel's S-parameters and the vendor's code, and the result is a statistical or time-domain eye and bathtub at the receiver's slicer rather than a waveform at its pin; later versions added redrivers and retimers, PAM4 and back-channel training, which is how a PCIe Gen 4 or Gen 5 channel is signed off before a board exists."
    axes: {transfer: 1, mechanism: 0.5}
    must_not: false
    source: sources/high-speed-digital-design/ibis-cookbook-and-overview.md
    source_confidence: thin
  - id: c5
    slot: connection
    text: "Connects it to the graph: it answers the questions raised by [[Reflections and the termination schemes: series, parallel, Thevenin and AC]] before the board exists and its predictions are checked by [[Measuring the channel: TDR and the oscilloscope bandwidth rule]]; its channel description is the RF subject's [[S-parameters, return loss and VSWR]], measured on [[The vector network analyser]]; its SerDes extension exists because of [[Equalisation as a black box: de-emphasis, CTLE and DFE]] and its output is the [[Eye diagrams, bathtub curves and BER]]; and a buffer described only by its pin behaviour so that it composes with any channel is [[Layering and abstraction]] applied to silicon."
    axes: {transfer: 1, structure: 0.5}
    must_not: false
    source: sources/rf-engineering/keysight-an1287-1-vna-fundamentals.md
    source_confidence: solid
  - id: m1
    text: "an IBIS model is a simplified SPICE netlist of the output transistors"
    axes: {accuracy: 1}
    must_not: true
    source: sources/high-speed-digital-design/ibis-cookbook-and-overview.md
    source_confidence: solid
  - id: m2
    text: "if the IBIS simulation shows a clean waveform at the pin, the link will work at any speed the chip supports"
    axes: {accuracy: 1}
    must_not: true
    source: sources/high-speed-digital-design/ibis-cookbook-and-overview.md
    source_confidence: solid
sample_prompts:
  - lens: scenario
    text: "A simulation using the vendor's IBIS model predicts 200 mV of overshoot on a 100 MHz bus, but the built board shows 600 mV and a dip on the supply rail every time all 32 lines switch together. Reason through what the model could and could not have captured, and which of the two observations it was never going to predict."
  - lens: what_if
    text: "If a vendor published only the typical corner of a buffer's tables and not the minimum and maximum, which board-level questions could you still answer with confidence and which would you have to pad with margin?"
  - lens: why_not
    text: "Why did the industry add executable code to a model format that was designed to be plain-text tables, instead of extending the tables to cover faster buffers?"
---

# Simulating the channel: IBIS models, S-parameter channels and IBIS-AMI

**In one breath.** IBIS is how a chip vendor tells you how its pins behave without handing over the transistors. You plug those models into a model of your trace and see the waveform before the board exists.

**Why it exists.** You need to simulate how a chip's output drives your trace and how its input loads it. The vendor will not release the transistor netlist. So IBIS describes the buffer by behaviour, in a plain text file: current-against-voltage tables for the pull-up, pull-down and clamp diodes, rising and falling waveforms into standard loads, die capacitance and the package's parasitics per pin. Each comes at minimum, typical and maximum corners. Any simulator can drive any channel with it, and the vendor's design stays hidden.

**How it works.** The simulator joins the driver's tables to a model of the interconnect. That is a trace extraction, a stack-up transmission-line model, or measured or field-solved S-parameters in a Touchstone file. Then it adds the receiver's tables and solves for the waveform at the receiver pin across the corners. You read off overshoot, ringing, timing margins against the datasheet thresholds, and crosstalk between coupled traces. You also get the series resistor value that matches the driver; Altium says take it from a known-good IBIS model or a measurement, not the datasheet.

**Where it breaks.** The tables know nothing about the chip's power delivery, so no ground bounce unless you use the power-aware extensions. They are only as good as the vendor's corners and loads. They cannot describe a buffer that depends on past bits or on decisions, because those are algorithms, not curves. They describe the pad only, so package models are added separately and you need a model per package. For multi-gigabit links the equalisers and clock recovery decide the eye. So IBIS added an algorithmic model interface, AMI: the vendor ships executable transmitter and receiver code, the simulator pushes a long bit stream through the channel and that code, and you get an eye and bathtub at the slicer. That is how a Gen 4 or Gen 5 channel is signed off on paper.

**Nearest thing you already know.** A test report that records how a car behaves at every speed without showing the engine drawings. It is honest only for the roads it was tested on: an IBIS table has no idea of the supply network or the equaliser's logic, which is exactly where a modern link is decided.

## Notes

The cookbook (v4, 2005) predates AMI; c4 rests on the ibis.org version history plus practice and is marked thin. The Keysight VNA note cited for c5 is the RF subject's cached source for S-parameters as a block description. AMI arrived with IBIS 5.0; later versions added redrivers and retimers, PAM4 and back-channel training.

## Sources

- [IBIS Modeling Cookbook v4; About IBIS](sources/high-speed-digital-design/ibis-cookbook-and-overview.md)
- [Altium termination methods (series values from IBIS)](sources/high-speed-digital-design/altium-qtech-crosstalk-termination-critical-length.md)
- [Keysight AN 1287-1 (via the RF subject)](sources/rf-engineering/keysight-an1287-1-vna-fundamentals.md)
