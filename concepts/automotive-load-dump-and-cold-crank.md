---
slug: automotive-load-dump-and-cold-crank
name: "Automotive transients: load dump and cold crank"
subjects: [power-electronics-and-protection]
kind: failure_mode
layer: black_box
state: unseen
confirmed: true
source_confidence: thin
is_a: []
part_of: []
requires: ["[[The TVS diode: breakdown, clamping voltage and peak pulse power]]", "[[The input protection front end as a system: fuse, reverse polarity, clamp and inrush]]"]
causes: []
neighbour: ["[[Surge immunity per IEC 61000-4-5: the combination wave]]", "[[Protection robustness against voltage drop]]", "[[The boost and the buck-boost: charging the inductor first]]", "[[CAN: differential bus with dominant and recessive arbitration]]", "[[IEC 60945: what maritime equipment must survive beyond the generic standard]]"]
same_principle: []
analogy:
  - target: "[[Letting go of a bicycle pump mid-stroke: the piston springs back because the pressure has nowhere to go]]"
    breaks_where: "the alternator's field is the spring and it keeps delivering current for hundreds of milliseconds because the field current decays slowly; the pump stops in an instant, and nothing in the picture makes the overshoot depend on engine speed and excitation"
criteria_version: 1
criteria:
  - id: c1
    slot: problem
    text: "Explains load dump from its cause: the alternator is charging the battery, the battery connection is lost (a corroded or loose terminal) while loads remain, and because the field winding's inductance keeps the field current flowing the regulator cannot collapse the output fast enough, so the bus rises to 'up to 101V for 12V systems and 202V for 24V systems' unsuppressed, with about 10 ms rise, a 0.5 to 4 ohm source and a decay of up to 400 ms, 'resulting in >10J of energy'; ISO 7637-2 once called this pulse 5a/5b and ISO 16750-2 now defines it as test A (unsuppressed) and test B (alternator with central suppression, clamped at 35 V for 12 V systems), which is why '12 V' electronics must survive 40 V or more."
    axes: {accuracy: 1, mechanism: 0.5}
    must_not: false
    source: sources/power-electronics-and-protection/mccsemi-iso16750-2-load-dump.md
    source_confidence: thin
    audience_variant: "a newcomer may say 'if the battery falls off while the alternator is charging, the alternator keeps pushing and the whole car's 12 V jumps to several times that for almost half a second'"
  - id: c2
    slot: mechanism
    text: "Shows why this is an energy problem rather than a voltage problem: clamping test B at 35 V with a 4 ohm source means IPP = (101 - 35) / 4 = 16.5 A and 578 W for an exponential pulse of 169 ms time constant (an 88 ms equivalent width), which after about 45 percent derating at 105 C and a 50 percent margin lands on a 6.6 kW-class device (MCC Semi's SM8S22CA), whereas an 8/20 us surge clamp of the same peak power would be a fraction of the size; the alternatives are to let the alternator's own avalanche diodes clamp (test B) and rate the converter at 40 to 45 V, or to put a series linear 'surge stopper' holding 37 to 40 V in front of a smaller stage, which is the clamp-versus-series trade."
    axes: {mechanism: 1, accuracy: 0.5}
    must_not: false
    source: sources/power-electronics-and-protection/mccsemi-iso16750-2-load-dump.md
    source_confidence: thin
  - id: c3
    slot: limits
    text: "Explains the other end, cold crank, and what it forces: at -18 C a lead-acid battery has about 60 percent less power while the engine 'may require >200% more power to start', so the starter pulls the bus to about 3 V (worst case 2 V) within 15 ms, recovering to about 6 V by 50 ms and holding there with a 2 Hz ripple for about a second; ISO 16750-2 defines these starting profiles (with the injected sinusoid, which ISO 7637-2's pulse 4 lacks) and OEMs vary them; functions that must survive start-stop (displays, radio) therefore need a buck-boost or pre-boost stage 'that can operate down to 3-4V on the input, and withstand voltages up to 36V or higher', so the same rail must be designed for 3 V and for 40 V."
    axes: {accuracy: 1, transfer: 0.5}
    must_not: false
    source: sources/power-electronics-and-protection/mps-cold-crank-to-load-dump-primer.md
    source_confidence: thin
  - id: c4
    slot: limits
    text: "Lists what else the same rail carries and why the numbers differ from the generic standards: jump start at double battery for an extended time, reverse battery at -14 V for 60 s, the fast inductive-disconnect and burst pulses of ISO 7637-2 which are the automotive counterparts of surge and EFT, and 24 V truck systems where the suppressed clamp sits near 58 V; and the CAN transceiver's 24 V working-voltage protection exists because a bus line can be shorted to the battery during charging."
    axes: {transfer: 1, accuracy: 0.5}
    must_not: false
    source: sources/power-electronics-and-protection/mps-cold-crank-to-load-dump-primer.md
    source_confidence: thin
  - id: c5
    slot: connection
    text: "Connects it: it requires [[The TVS diode: breakdown, clamping voltage and peak pulse power]] and [[The input protection front end as a system: fuse, reverse polarity, clamp and inrush]]; [[Surge immunity per IEC 61000-4-5: the combination wave]] is the same clamping problem a thousand times shorter; [[Protection robustness against voltage drop]] is where clamp-versus-series is decided; cold crank is what forces [[The boost and the buck-boost: charging the inductor first]] onto a 12 V rail; the 24 V parts on [[CAN: differential bus with dominant and recessive arbitration]] lines are its bus-side consequence; and the ship's battery-fed +30 / -25 percent supply band in [[IEC 60945: what maritime equipment must survive beyond the generic standard]] is the marine cousin."
    axes: {structure: 1, transfer: 1}
    must_not: false
    source: sources/power-electronics-and-protection/ti-esd-protection-guides.md
    source_confidence: solid
  - id: m1
    text: "'load dump is a short spike like ESD, so a small TVS handles it'"
    axes: {accuracy: 1}
    must_not: true
    source: sources/power-electronics-and-protection/mccsemi-iso16750-2-load-dump.md
    source_confidence: thin
  - id: m2
    text: "'a 12 V automotive rail stays between 9 and 16 V, so parts rated 20 V are fine'"
    axes: {accuracy: 1}
    must_not: true
    source: sources/power-electronics-and-protection/wikipedia-protection-bundle.md
    source_confidence: solid
sample_prompts:
  - lens: scenario
    text: "An ECU's 5 V buck, rated to 40 V, dies during an ISO 16750-2 test B although a 36 V TVS was fitted and the TVS survived. Reconstruct what happened in the first 50 ms."
  - lens: what_if
    text: "If a module had to keep working through cold crank, where the bus falls to a few volts for tens of milliseconds, what changes in the regulator topology compared with one that only has to survive load dump?"
  - lens: why_not
    text: "Why not design every automotive input for the unsuppressed 100 V pulse, which would be safest?"
---

# Automotive transients: load dump and cold crank

**In one breath.** A car's "12 V" rail is neither 12 V nor steady: it can jump past 100 V when the battery falls off, and sag to 3 V when you start a cold engine. So the same rail is designed for 3 V and for 40 V.

**Why it exists.** The alternator is charging and a corroded battery terminal lets go. The alternator's field winding is an inductor, so its current keeps flowing and the regulator cannot collapse the output fast enough. With nothing to soak it up, the bus rises to about 101 V on a 12 V system (202 V on 24 V), rising in about 10 ms and decaying over up to 400 ms. That is more than 10 J.

**How it works.** Treat it as an energy problem, not a voltage spike. Clamp at 35 V from a 4 ohm source and 16.5 A flows for an equivalent width of about 88 ms. After derating for heat and a margin, that calls for a 6.6 kW-class part, many times the size of a surge clamp with the same peak power; see [[The TVS diode: breakdown, clamping voltage and peak pulse power]]. The alternative is to let avalanche diodes inside the alternator clamp the whole bus at 35 V (on 12 V systems) and rate your converter at 40 to 45 V. The other option is a series "surge stopper" that holds 37 to 40 V in front of a smaller stage. Choosing between them is part of [[The input protection front end as a system: fuse, reverse polarity, clamp and inrush]].

**Where it breaks.** The opposite end bites too. At -18 C the battery has about 60 percent less power and the engine wants more than twice as much. The starter drags the bus to about 3 V within 15 ms, then about 6 V with a ripple for roughly a second. Staying up through that pushes you to [[The boost and the buck-boost: charging the inductor first]].

**Nearest thing you already know.** It is like letting go of a bicycle pump mid-stroke: the pressure has nowhere to go, so the piston springs back. The analogy stops at timing: the alternator's field keeps pushing current for hundreds of milliseconds, and the overshoot depends on engine speed and excitation.

## Notes

Marked thin: ISO 16750-2 and ISO 7637-2 are paywalled, so the numbers come from two vendor summaries (MCC Semi, MPS) and Wikipedia, which agree on the 35 V clamp, the 10 ms / 400 ms shape and the 100 V-class unsuppressed peak but not on an exact cold-crank table (OEM profiles vary). The Analog Devices load-dump article timed out.

ISO 16750-2 test A is the unsuppressed load dump and test B the centrally suppressed one (formerly ISO 7637-2 pulses 5a/5b). The TVS sizing example is MCC Semi's SM8S22CA.

## Sources

- [MCC Semi: ISO 16750-2 load dump and TVS calculation](sources/power-electronics-and-protection/mccsemi-iso16750-2-load-dump.md)
- [MPS: From cold crank to load dump](sources/power-electronics-and-protection/mps-cold-crank-to-load-dump-primer.md)
- [Wikipedia bundle: TVS diode, fuse, load dump](sources/power-electronics-and-protection/wikipedia-protection-bundle.md)
- [TI system-level ESD guide (CAN 24 V working voltage)](sources/power-electronics-and-protection/ti-esd-protection-guides.md)
