---
slug: system-on-module
name: "The system-on-module and its carrier board"
subjects: [embedded-compute-platforms]
kind: component
layer: black_box
state: unseen
confirmed: true
source_confidence: solid
is_a: []
part_of: []
requires: ["[[Microprocessor and SoC versus microcontroller]]"]
causes: ["[[Power sequencing failures]]"]
neighbour: ["[[Physical layer]]", "[[Differential signalling and common-mode rejection]]", "[[Termination as impedance matching]]", "[[Ethernet magnetics and galvanic isolation]]", "[[DDR signalling: strobe, double data rate and training]]", "[[Nvidia Jetson Orin NX as a system-on-module]]"]
same_principle: []
analogy:
  - target: "[[A laptop mainboard sold without its chassis]]"
    breaks_where: "a mainboard has its connectors; a module stops at a board-to-board connector and the carrier must still get every high-speed lane, rail and reset handshake electrically right"
criteria_version: 1
criteria:
  - id: c1
    slot: problem
    text: "Explains why modules exist: the hardest parts of an SoC board are the SoC's immediate neighbourhood, the DDR routing and training, the PMIC and its rail sequence, decoupling, a high-pin-count BGA, and the board support package that matches all of it, and these are the same for every product while connectors, sensors and form factor differ; so the module packages SoC, DRAM, PMIC, storage and often the Ethernet PHY and radio on a small board with a standard connector, and the product designer builds only a carrier."
    axes: {accuracy: 1, mechanism: 0.5}
    must_not: false
    source: sources/embedded-compute-platforms/toradex-verdin-carrier-board-design-guide.md
    source_confidence: solid
    audience_variant: "a newcomer may say 'the processor, its memory and its power supply come as one ready-made card, and you design only the board it plugs into'"
  - id: c2
    slot: mechanism
    text: "Explains the contract the module offers: it takes one main supply (Verdin 3.135 to 5.5 V; Orin NX 5 to 20 V), makes its own rails with an on-module PMIC and owns the sequence, telling the carrier when it may power its rails and when reset is released (Verdin raises CTRL_PWR_EN_MOCI and later releases CTRL_RESET_MOCI#; Orin deasserts SYS_RESET* to say the carrier may power on, and takes POWER_EN as the carrier's statement that VDD_IN is good); and it exposes high-speed lanes (PCIe with a reference clock and reset, USB 3, CSI and DSI D-PHY lanes, Ethernet MDI pairs) and low-speed buses (I2C, SPI, UART, GPIO) at its own logic level (Verdin 1.8 V), with a defined power budget (Verdin 8.25 W sustained, 12.5 W peak)."
    axes: {mechanism: 1, accuracy: 0.5}
    must_not: false
    source: sources/embedded-compute-platforms/toradex-verdin-carrier-board-design-guide.md
    source_confidence: solid
  - id: c3
    slot: limits
    text: "Explains what the carrier must still get right, which is where modules fail: differential pairs at the specified impedance with length matching and the right AC coupling (Toradex's layout guide; PCIe RX and TX naming must be checked against the device), one reference clock per PCIe device with a buffer if more, level shifting between 1.8 V and 3.3 V, a supply sized for the module's peak plus the carrier's own loads, the sequence timing (carrier rails up within 10 ms of the enable; on Orin no I/O above 0.5 V before SYS_RESET* is high and 3.3 V I/O down to 0.5 V within 1.5 ms of reset at power-down), the thermal path, and a pinout that uses only interfaces the fitted module actually provides."
    axes: {transfer: 1, mechanism: 0.5}
    must_not: false
    source: sources/embedded-compute-platforms/nvidia-jetson-orin-nx-datasheet.md
    source_confidence: solid
  - id: c4
    slot: connection
    text: "Connects to the graph: it is [[Microprocessor and SoC versus microcontroller]] with its costs moved onto a standard board, [[Power sequencing failures]] is its failure mode, [[DDR signalling: strobe, double data rate and training]] is what stays on the module, and every carrier interface is an instance of the [[Physical layer]] (the module ends at the connector and the carrier supplies the electrical means), of [[Differential signalling and common-mode rejection]] and [[Termination as impedance matching]], with [[Ethernet magnetics and galvanic isolation]] being the carrier's half of the module's Ethernet; [[Nvidia Jetson Orin NX as a system-on-module]] is the worked instance."
    axes: {transfer: 1, structure: 0.5}
    must_not: false
    source: sources/embedded-compute-platforms/toradex-verdin-carrier-board-design-guide.md
    source_confidence: solid
  - id: m1
    text: "a system-on-module is a finished computer; the carrier board is just a connector breakout"
    axes: {accuracy: 1}
    must_not: true
    source: sources/embedded-compute-platforms/toradex-verdin-carrier-board-design-guide.md
    source_confidence: solid
  - id: m2
    text: "the carrier board may bring its rails up as soon as its own input supply is present"
    axes: {accuracy: 1}
    must_not: true
    source: sources/embedded-compute-platforms/nvidia-jetson-orin-nx-datasheet.md
    source_confidence: solid
sample_prompts:
  - lens: scenario
    text: "A carrier board designed from the module's pinout table works for its I2C and UART peripherals, but the NVMe drive on the PCIe lane is never detected and link training fails. List what the carrier had to provide for that lane beyond wiring the pins, and which item you would check first."
  - lens: what_if
    text: "If a module vendor moved the PMIC onto the carrier board, what would the product designer gain, and what would they now be responsible for?"
  - lens: why_not
    text: "Why not design the SoC straight onto the product board, which saves a connector and a few millimetres, for a product with modest volume?"
---

# The system-on-module and its carrier board

**In one breath.** A system-on-module is the hard, identical-every-time part of an SoC board, sold as a small plug-in card. You design only the carrier board around it, and most bring-up failures are carrier mistakes.

**Why it exists.** The hardest parts of an SoC board sit right around the SoC: DDR routing and training, the PMIC and its rail sequence, decoupling, a high-pin-count BGA, and the board support package to match. Those are the same for every product. The connectors, sensors and form factor are what differ. So a vendor builds the hard part once and you build the rest.

**How it works.** The module carries the SoC, DRAM with the DDR work already done (see [[DDR signalling: strobe, double data rate and training]]), the PMIC, storage, and often the Ethernet PHY and a radio. It stops at a board-to-board connector. It takes one main supply, makes its own rails and owns the sequence. Through a small handshake it tells the carrier when it may power its own rails and when reset is released. It exposes high-speed lanes (PCIe, USB 3, camera and display lanes, Ethernet pairs) and slow buses (I2C, SPI, UART, GPIO) at its own logic level, within a stated power budget. [[Nvidia Jetson Orin NX as a system-on-module]] is the worked example.

**Where it breaks.** The carrier still has to get everything electrical right, because the module ends at the connector and the carrier supplies the [[Physical layer]]. High-speed lanes must be controlled-impedance pairs with length matching and the right AC coupling: [[Differential signalling and common-mode rejection]] and [[Termination as impedance matching]] in practice. PCIe devices need their own reference clock and reset. Signals need level shifting between the module's I/O voltage and 3.3 V parts. The supply must cover the module's peak plus the carrier's loads. Carrier rails must wait for the module's say-so, or you get [[Power sequencing failures]]. Ethernet needs [[Ethernet magnetics and galvanic isolation]] on the carrier side. And there must be a thermal path, plus a pinout that uses only interfaces the fitted module really provides.

**Nearest thing you already know.** It is a laptop mainboard sold without its chassis. The analogy stops at the edge: a mainboard comes with its connectors, while a module stops at a board-to-board connector, and every lane, rail and reset beyond it is yours to get right.

## Notes

It is [[Microprocessor and SoC versus microcontroller]] with its costs moved onto a standard board. The Orin NX uses a 260-pin SO-DIMM connector. The Verdin design guide and the Orin NX data sheet agree on the shape of the contract (single supply, module-owned sequencing, enable and reset handshake, high-speed layout rules). Toradex's separate layout design guide with the impedance and length-matching numbers could not be fetched; the SMARC and COM Express specifications were not reachable either.

## Sources

- [Verdin Carrier Board Design Guide (Toradex)](sources/embedded-compute-platforms/toradex-verdin-carrier-board-design-guide.md)
- [Jetson Orin NX data sheet (Nvidia, Connect Tech mirror)](sources/embedded-compute-platforms/nvidia-jetson-orin-nx-datasheet.md)
- [Power-rail sequencing (TI SLYY101)](sources/embedded-compute-platforms/ti-slyy101-power-rail-sequencing.md)
