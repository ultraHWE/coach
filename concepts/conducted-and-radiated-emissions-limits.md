---
slug: conducted-and-radiated-emissions-limits
name: "Conducted and radiated emissions: CISPR 32, 11 and 25 as black boxes"
subjects: [power-electronics-and-protection]
kind: definition
layer: black_box
state: unseen
confirmed: true
source_confidence: solid
is_a: []
part_of: []
requires: ["[[Common-mode and differential-mode noise and the input filter]]", "[[The loop-area principle: every current returns]]"]
causes: []
neighbour: ["[[Conducted versus radiated testing and the anechoic chamber]]", "[[Harmonics and spurious emissions]]", "[[The spectrum analyser: occupied bandwidth, spurs and ACLR]]", "[[IEC 60945: what maritime equipment must survive beyond the generic standard]]", "[[Grounding and shielding]]"]
same_principle: []
analogy:
  - target: "[[A noise bylaw: a decibel limit at the property line, measured with a specified meter at a specified distance]]"
    breaks_where: "a noise meter gives one number; EMC limits are a curve against frequency with two detectors, and the conducted test measures what comes down the mains cable through a defined impedance rather than what travels through the air"
criteria_version: 1
criteria:
  - id: c1
    slot: problem
    text: "Explains what the emission standards protect and how they are split: they exist to keep receivers working (broadcast and services on the mains and in the air), so CISPR 32 covers multimedia equipment and 'replaces and combines the popular CISPR 22 and CISPR 13 specifications', CISPR 11 covers industrial, scientific and medical equipment with Group 1 (incidental RF) and Group 2 (intentional RF, relaxed only inside the ISM bands), and CISPR 25 covers components inside vehicles and boats to protect the vehicle's own receivers; each has classes, B for residential and A for everything else in CISPR 32 and 11, and five severity classes in CISPR 25; immunity (the IEC 61000-4-x tests) is the other half of compatibility and a product needs both."
    axes: {accuracy: 1, mechanism: 0.5}
    must_not: false
    source: sources/power-electronics-and-protection/cispr-32-11-25-summaries.md
    source_confidence: solid
    audience_variant: "a newcomer may say 'there are limits on how much noise a product may send back down its power cord and out through the air, stricter at home than in a factory and strictest inside a car next to the radio'"
  - id: c2
    slot: mechanism
    text: "Describes the two measurements as black boxes and why each is set up as it is: conducted emissions are measured from 150 kHz to 30 MHz at the mains port through a line impedance stabilisation network (50 uH / 50 ohm), which 'establishes consistent source and measurement impedance allowing for repeatability', blocks the DC and gives the analyser a 50 ohm port, with quasi-peak and average detectors at 9 kHz bandwidth; radiated emissions from 30 MHz to 1 GHz are measured at 10 m or 3 m with a quasi-peak detector at 120 kHz bandwidth and above 1 GHz with peak and average at 3 m; CISPR 25 instead uses a 5 uH artificial network, a 1 m distance in an absorber-lined shielded room and limits written per broadcast band."
    axes: {mechanism: 1, accuracy: 0.5}
    must_not: false
    source: sources/power-electronics-and-protection/ti-slyy202-emi-isolated-dcdc.md
    source_confidence: solid
  - id: c3
    slot: limits
    text: "Carries the class numbers that an engineer uses without deriving: CISPR 32 Class B conducted quasi-peak 66 falling to 56 dBuV from 150 to 500 kHz, 56 dBuV to 5 MHz, 60 dBuV to 30 MHz, with average limits 10 dB lower, Class A 79 and 73 dBuV; radiated at 10 m Class B 30 dBuV/m below 230 MHz and 37 above, Class A 40 and 47; CISPR 11 the same conducted numbers with Group 2 relaxations only at 13.56, 27.12, 40.68 MHz and the microwave ISM bands; CISPR 25 FM-band radiated limits at 1 m stepping about 6 dB per class from about 42 dBuV/m (class 1) to about 18 dBuV/m (class 5, next to the antenna)."
    axes: {accuracy: 1, transfer: 0.5}
    must_not: false
    source: sources/power-electronics-and-protection/cispr-32-11-25-summaries.md
    source_confidence: solid
  - id: c4
    slot: limits
    text: "Explains why a product passes one test and fails another: conducted emissions are current-driven, so a lower input voltage at the same power is worse and the cure is the input filter; radiated emissions are loop- and dV/dt-driven, so the cure is layout and shielding; the quasi-peak detector weights repetition rate, so spreading the switching frequency lowers the reading; a switching frequency near 70 kHz keeps the first two harmonics below the 150 kHz start of the conducted range; and product-family standards add their own ranges, the marine standard starting conducted limits at 10 kHz and notching 156 to 165 MHz for the VHF band."
    axes: {transfer: 1, accuracy: 0.5}
    must_not: false
    source: sources/power-electronics-and-protection/ti-slyy202-emi-isolated-dcdc.md
    source_confidence: solid
  - id: c5
    slot: connection
    text: "Connects it: it requires [[Common-mode and differential-mode noise and the input filter]] and [[The loop-area principle: every current returns]] because those are what the two measurements see; [[Conducted versus radiated testing and the anechoic chamber]] is the same split from the transmitter's side and [[Harmonics and spurious emissions]] the transmitter's version of the problem; [[The spectrum analyser: occupied bandwidth, spurs and ACLR]] is the instrument behind the LISN; [[IEC 60945: what maritime equipment must survive beyond the generic standard]] sits above as a product-family standard; and [[Grounding and shielding]] is the radiated remedy."
    axes: {structure: 1, transfer: 1}
    must_not: false
    source: sources/power-electronics-and-protection/iacs-ur-e10-marine-type-approval.md
    source_confidence: solid
  - id: m1
    text: "'a product that meets the conducted limits will also meet the radiated ones'"
    axes: {accuracy: 1}
    must_not: true
    source: sources/power-electronics-and-protection/ti-snva489-conducted-emi.md
    source_confidence: solid
  - id: m2
    text: "'Class A limits are stricter than Class B because A comes first'"
    axes: {accuracy: 1}
    must_not: true
    source: sources/power-electronics-and-protection/cispr-32-11-25-summaries.md
    source_confidence: solid
sample_prompts:
  - lens: scenario
    text: "A benchtop instrument with a 65 kHz flyback passes CISPR 11 Class A in the lab, and the customer now wants it in a home clinic. Which limits change, by how much, which measurement is most likely to fail first and why?"
  - lens: what_if
    text: "If the same DC-DC module were moved from a mains-powered multimedia product to a dashboard-mounted automotive unit, what changes in the standard applied, the measurement setup and the severity of the limit?"
  - lens: why_not
    text: "Why not measure conducted emissions by connecting the spectrum analyser straight to the power lead instead of through a LISN?"
---

# Conducted and radiated emissions: CISPR 32, 11 and 25 as black boxes

**In one breath.** Emissions limits say how much noise your product may push down its power cable and into the air, so that radios, TVs and the car's own receivers keep working. You pick the standard by where the product lives, then you have to pass two tests: conducted and radiated.

**Why it exists.** Every switching edge is a small transmitter. Without a shared limit, one noisy power supply could deafen every receiver near it. So each standard is written for an environment. CISPR 32 covers multimedia equipment and replaced CISPR 22 and 13. CISPR 11 covers industrial, scientific and medical kit. CISPR 25 covers modules inside vehicles, with five severity classes set by how close you sit to the car's antennas. Class B is residential and stricter; Class A is everything else. Emissions are half of compatibility; immunity is the other half.

**How it works.** Conducted emissions run from 150 kHz to 30 MHz. You measure them through a LISN, which fixes the source impedance so results repeat, blocks the DC and gives the receiver a clean 50 ohm port. Radiated emissions run from 30 MHz to 1 GHz at 10 m or 3 m, and above 1 GHz at 3 m with peak and average detectors. The numbers a power designer carries: Class B conducted quasi-peak 66 falling to 56 dBuV, then 56, then 60; radiated 30 and 37 dBuV/m at 10 m.

**Where it breaks.** Passing one test says little about the other. Conducted noise is driven by current, so you fix it with the input filter from [[Common-mode and differential-mode noise and the input filter]]. Radiated noise is driven by loop area and edge speed, so you fix it with layout and [[Grounding and shielding]], following [[The loop-area principle: every current returns]]. The quasi-peak detector weights repetition rate, so spreading the switching frequency lowers the reading. Product-family standards add their own twists: the marine one starts conducted limits much lower in frequency, at 10 kHz, and notches the VHF band, see [[IEC 60945: what maritime equipment must survive beyond the generic standard]].

**Nearest thing you already know.** It is like a noise bylaw: a decibel limit at the property line, measured with a set meter at a set distance. The analogy breaks because an EMC limit is a curve against frequency with two detectors, and the conducted test measures what comes down the cable through a defined impedance, not what travels through the air.

## Notes

The CISPR documents are paywalled; the limit values come from TI SLYY202 (a certified test report is its reference) and two test-lab summaries that agree with it. Wikipedia has no CISPR 32 page. The CISPR 25 setup differs (5 uH network, 1 m distance, per-band limits); the full class tables sit in the criteria.

## Sources

- [TI SLYY202: EMI requirements for an isolated DC/DC converter](sources/power-electronics-and-protection/ti-slyy202-emi-isolated-dcdc.md)
- [Secondary summaries of CISPR 32, 11 and 25](sources/power-electronics-and-protection/cispr-32-11-25-summaries.md)
- [TI AN-2162: conducted EMI from DC-DC converters](sources/power-electronics-and-protection/ti-snva489-conducted-emi.md)
- [IACS UR E10: marine type-approval tests](sources/power-electronics-and-protection/iacs-ur-e10-marine-type-approval.md)
