---
slug: soft-errors-and-ecc
name: "Soft errors and ECC"
subjects: [memory-technologies]
kind: failure_mode
layer: black_box
state: unseen
confirmed: true
source_confidence: conflicting
is_a: []
part_of: []
requires: ["[[DRAM: the one-transistor, one-capacitor cell]]", "[[Charge as a leaky store]]"]
causes: []
neighbour: ["[[Row hammer]]", "[[Static noise margin: the SRAM cell's stability limit]]"]
same_principle: []
analogy:
  - target: "[[The transport checksum]]"
    breaks_where: "a checksum only detects and relies on the sender to retransmit, and it guards data in flight; a stored word has no sender to ask again, so ECC must carry enough redundancy to repair in place (8 check bits per 64) and still cannot see errors beyond its design distance"
criteria_version: 1
criteria:
  - id: c1
    slot: problem
    text: "States what a soft error is and where it comes from: a stored bit changed by a transient event that leaves the cell undamaged, caused at ground level mostly by cosmic-ray neutrons (about 95 percent of the particle flux) that collide with silicon nuclei and deposit charge, and historically by alpha particles from package materials, so that a cell whose critical charge is smaller than the deposited charge flips; the rate scales with the memory size and with altitude (about ten times higher in Denver than at sea level), so a gigabyte system sees an error every few weeks and a terabyte system every few minutes."
    axes: {accuracy: 1, mechanism: 0.5}
    must_not: false
    source: sources/memory-technologies/tezzaron-soft-errors.md
    source_confidence: solid
    audience_variant: "a newcomer may say 'a stray particle from space knocks the charge out of one bucket; the bucket is fine, the value is wrong'"
  - id: c2
    slot: mechanism
    text: "Explains how error-correcting memory repairs in place: the controller computes a single-error-correcting, double-error-detecting Hamming code over each 64-bit word and stores the 8 check bits in a ninth chip, recomputes the syndrome on every read, flips the one bit the syndrome points to, logs the event, and reports an uncorrectable error when two bits differ; scrubbing walks all of memory in the background so that corrected words are rewritten before a second strike can land in the same word, and chipkill spreads a word's bits across chips so that a whole failed device still costs only one bit per word."
    axes: {mechanism: 1, accuracy: 0.5}
    must_not: false
    source: sources/memory-technologies/wikipedia-ecc-memory.md
    source_confidence: solid
  - id: c3
    slot: limits
    text: "Explains why the physics has moved and why the code has limits: shrinking DRAM cells collect less charge and their capacitance ratio has improved, so DRAM soft-error rates per bit have fallen, while SRAM, whose latch flips when a strike exceeds its noise margin, has become the more vulnerable memory, which is why caches carry their own ECC; and SECDED is blind to errors beyond its distance, so three flipped bits in a word pass silently and a disturbance that produces multiple victims per word defeats it, which is why DDR5 adds on-die ECC inside the chip and still needs link and controller ECC above it."
    axes: {accuracy: 1, transfer: 0.5}
    must_not: false
    source: sources/memory-technologies/tezzaron-soft-errors.md
    source_confidence: solid
  - id: c4
    slot: limits
    text: "Explains the field evidence and its consequence for design: Google's fleet data found 25,000 to 70,000 errors per billion device-hours per megabit, more than 8 percent of DIMMs affected per year, and errors dominated by hard, repeatable faults rather than by soft ones, so an ECC system that only corrects on read and never reports is hiding a failing module; logging, scrubbing and page retirement matter as much as the code, and the laboratory soft-error figure of 1,000 to 5,000 FIT per megabit undercounts what deployed memory sees."
    axes: {transfer: 1, accuracy: 0.5}
    must_not: false
    source: sources/memory-technologies/google-dram-errors-in-the-wild.md
    source_confidence: solid
  - id: c5
    slot: connection
    text: "Connects to the graph: a strike on a [[DRAM: the one-transistor, one-capacitor cell]] is an instant version of [[Charge as a leaky store]] losing its charge, and its SRAM counterpart is a disturbance exceeding the [[Static noise margin: the SRAM cell's stability limit]]; [[Row hammer]] is the deliberate, multi-bit relative that SECDED does not stop; and the code is the stored-data cousin of [[The transport checksum]], differing in that it must repair without any sender to ask for a retransmission."
    axes: {transfer: 1, structure: 0.5}
    must_not: false
    source: sources/memory-technologies/kim-isca14-rowhammer.md
    source_confidence: solid
  - id: m1
    text: "ECC memory makes memory errors impossible"
    axes: {accuracy: 1}
    must_not: true
    source: sources/memory-technologies/wikipedia-ecc-memory.md
    source_confidence: solid
  - id: m2
    text: "soft errors are caused by faulty cells, so a module that shows one should be replaced"
    axes: {accuracy: 1}
    must_not: true
    source: sources/memory-technologies/tezzaron-soft-errors.md
    source_confidence: solid
sample_prompts:
  - lens: scenario
    text: "An instrument that was reliable in the valley lab logs corrected memory events every day once installed at a mountain observatory, and once a month an uncorrectable one. Explain both rates from first principles and say what the uncorrectable events imply about the protection in use."
  - lens: what_if
    text: "If a server's firmware were changed to correct errors on read but never to rewrite the corrected word back to memory, what would happen to the uncorrectable-error rate over the following months, and why?"
  - lens: why_not
    text: "Why does memory protection add eight check bits to every 64 and correct in hardware, rather than using the simpler parity bit and asking software to reload the data when a mismatch is found?"
---

# Soft errors and ECC

**In one breath.** A soft error is a bit that flips with nothing wrong with the cell, usually because a particle from space dumped charge into it. ECC memory stores extra check bits so it can fix one bad bit per word on the fly.

**Why it exists.** At ground level most of the particle flux is cosmic-ray neutrons; historically alpha particles from the package mattered too. A strike deposits charge in the silicon. If that is more than the cell's critical charge, the bit flips, and the cell is fine afterwards. The rate grows with how much memory you have and with altitude, roughly ten times higher at mountain altitude. A gigabyte system sees one every few weeks; a terabyte system every few minutes. On a [[DRAM: the one-transistor, one-capacitor cell]] it is an instant version of [[Charge as a leaky store]] losing its charge.

**How it works.** On every write the controller computes a Hamming code over each 64-bit word and stores 8 check bits in a ninth chip. On every read it recomputes the code. If one bit is wrong, the result points at it, the controller flips it back and logs the event. If two are wrong, it reports an uncorrectable error. Scrubbing walks all of memory in the background and rewrites corrected words before a second strike lands in the same word. Chipkill spreads each word across chips so a whole dead chip costs one bit per word.

**Where it breaks.** The code is blind past its design: three flipped bits can pass silently, and [[Row hammer]] can make several victims in one word. The physics has also moved. Shrinking DRAM cells collect less charge and got more robust; SRAM latches got more vulnerable, which is why caches carry their own ECC. Their flip point is the [[Static noise margin: the SRAM cell's stability limit]]. And field data from a large server fleet show deployed errors dominated by hard, repeating faults, at rates far above lab soft-error figures. An ECC system that silently corrects and never reports is hiding a dying module. Logging, scrubbing and retiring bad pages matter as much as the code.

**Nearest thing you already know.** ECC is a cousin of [[The transport checksum]]: extra bits that reveal corruption. It breaks on the fix: a checksum only detects and relies on the sender to retransmit, but a stored word has no sender to ask again, so ECC must carry enough redundancy to repair in place.

## Notes

Numbers: neutrons are about 95 percent of the ground-level flux; Denver sees about ten times the sea-level rate; Google fleet data found 25,000 to 70,000 errors per billion device-hours per megabit and more than 8 percent of DIMMs affected per year, against 1,000-5,000 FIT per megabit in the lab. DDR5 adds on-die ECC inside the chip and still needs controller ECC above it. The code is SECDED (single-error-correcting, double-error-detecting).

Source conflict: the Tezzaron white paper (lab and vendor data) puts hard errors at about 2 percent of memory errors, while the Google field study finds hard errors dominate. They measure different things (accelerated radiation tests versus all logged errors in a fleet), so which type "dominates" depends on the measurement meant. Baumann's survey, which would settle the soft-error physics, is paywalled.

## Sources

- [Tezzaron: Soft Errors in Electronic Memory](sources/memory-technologies/tezzaron-soft-errors.md) (2004)
- [Wikipedia: ECC memory](sources/memory-technologies/wikipedia-ecc-memory.md)
- [Schroeder, Pinheiro, Weber: DRAM Errors in the Wild (abstract)](sources/memory-technologies/google-dram-errors-in-the-wild.md) (2009)
- [Kim et al. ISCA 2014, section 6.3](sources/memory-technologies/kim-isca14-rowhammer.md)
- [Wikipedia: Dynamic random-access memory, error detection and correction](sources/memory-technologies/wikipedia-dram.md)
- Baumann, 2005 survey on soft errors (paywalled, not cached).
