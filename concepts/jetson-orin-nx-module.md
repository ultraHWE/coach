---
slug: jetson-orin-nx-module
name: "Nvidia Jetson Orin NX as a system-on-module"
subjects: [embedded-compute-platforms]
kind: component
layer: black_box
state: unseen
confirmed: true
source_confidence: solid
is_a: ["[[The system-on-module and its carrier board]]"]
part_of: []
requires: ["[[The system-on-module and its carrier board]]", "[[Abstraction layers: hardware, boot, OS, application]]", "[[Power versus performance]]"]
causes: []
neighbour: ["[[Hailo-15H and neural-network accelerators]]", "[[Reset and the boot chain]]", "[[Power sequencing failures]]", "[[Ethernet MAC and PHY split (MII, RGMII, SGMII and MDIO)]]", "[[Ethernet magnetics and galvanic isolation]]", "[[USB host and device roles, enumeration and descriptors]]"]
same_principle: ["[[Power versus performance]]"]
analogy:
  - target: "[[A graphics workstation shrunk to a memory stick]]"
    breaks_where: "a workstation has a case and a fan you did not design; here the thermal solution, the power budget and every connector are the product designer's problem, and the advertised performance assumes they were solved"
criteria_version: 1
criteria:
  - id: c1
    slot: problem
    text: "Explains why this part exists: an edge product that must run several neural networks on multiple camera streams at a few tens of watts needs a GPU-class parallel engine, a multicore CPU for the application and operating system, and gigabytes of fast memory, and no product team wants to lay out LPDDR5 and a PMIC for each design; the Orin NX is that compute packaged as a 69.6 by 45 mm module on a 260-pin SO-DIMM connector, rated at 100 (16 GB) or 70 (8 GB) sparse INT8 TOPS, half that dense, within a software-selectable 10 to 25 W."
    axes: {accuracy: 1, mechanism: 0.5}
    must_not: false
    source: sources/embedded-compute-platforms/nvidia-jetson-orin-nx-datasheet.md
    source_confidence: solid
    audience_variant: "a newcomer may say 'a small plug-in card with a GPU, CPUs and memory that runs AI on cameras in a product, drawing about as much power as a bright light bulb'"
  - id: c2
    slot: mechanism
    text: "Explains what is inside as a black box: an Ampere GPU with 1024 CUDA cores and 32 third-generation Tensor cores (matrix units for INT8, FP16 and TF32; structured sparsity lets them skip zeroed weights, which is why the TOPS figure comes as a sparse and a dense pair) at up to 918 MHz (765 on the 8 GB part), two deep-learning accelerators, eight Cortex-A78AE cores (six on the 8 GB), 16 or 8 GB of 128-bit LPDDR5, video codecs and an image signal processor; all of them share the LPDDR5 through one memory controller, which is why memory bandwidth, not TOPS, often bounds a pipeline."
    axes: {mechanism: 1, accuracy: 0.5}
    must_not: false
    source: sources/embedded-compute-platforms/nvidia-jetson-orin-nx-datasheet.md
    source_confidence: solid
  - id: c3
    slot: mechanism
    text: "Explains what the carrier board gets and must provide: eight MIPI CSI-2 lanes on D-PHY 2.1 at 2.5 Gbit/s per pair (20 Gbit/s aggregate) for up to four cameras, eight with virtual channels; four PCIe controllers with seven lanes at Gen4 16 GT/s arranged as one x4 plus three x1, root port or endpoint, with NVMe over one of them; three USB 3.2 Gen2 ports at 10 Gbit/s plus USB 2.0; Gigabit Ethernet with the MAC and PHY on the module so the carrier adds only the transformer at the MDI pins; one shared HDMI 2.1 or DisplayPort 1.4a output; I2C, SPI, UART and GPIO at 1.8 V; a single 5 to 20 V VDD_IN; and the POWER_EN, SYS_RESET* and SHUTDOWN_REQ* handshake that the module uses to own the power sequence."
    axes: {mechanism: 1, accuracy: 0.5}
    must_not: false
    source: sources/embedded-compute-platforms/nvidia-jetson-orin-nx-datasheet.md
    source_confidence: solid
  - id: c4
    slot: limits
    text: "Explains power and heat as design inputs, not afterthoughts: nvpmodel modes cap online cores and CPU, GPU and memory clocks to fit a budget (16 GB: 10 W with four cores at 1.19 GHz and the GPU at 612 MHz, 15 W as the default, 25 W with eight cores at 1.5 GHz and all GPU clusters at 408 MHz), MaxN removes the caps but hardware throttling engages above the TDP budget so it is not a performance guarantee; the thermal ladder runs fan first, then software throttling by voltage and frequency scaling at 99.0 C, hardware throttling at 103.0 C, software shutdown at 104.5 C and hardware shutdown at 105.0 C, so a heatsink and fan are part of the design and a module without a thermal path simply runs below its TOPS figure."
    axes: {transfer: 1, mechanism: 0.5}
    must_not: false
    source: sources/embedded-compute-platforms/nvidia-jetson-power-and-thermal.md
    source_confidence: solid
  - id: c5
    slot: connection
    text: "Connects to the graph: it is an instance of [[The system-on-module and its carrier board]] with [[Power sequencing failures]] as its bring-up risk; its software is JetPack, a stack of Jetson Linux (kernel 6.8 on Ubuntu 24.04 in JetPack 7) over the boot chain of [[Reset and the boot chain]], with CUDA, cuDNN and TensorRT above, which is [[Abstraction layers: hardware, boot, OS, application]] made concrete; its power modes instantiate [[Power versus performance]]; its Ethernet is the on-module half of [[Ethernet MAC and PHY split (MII, RGMII, SGMII and MDIO)]] with [[Ethernet magnetics and galvanic isolation]] on the carrier; its ports are [[USB host and device roles, enumeration and descriptors]] including the ROM's USB recovery mode; and [[Hailo-15H and neural-network accelerators]] is the specialised alternative."
    axes: {transfer: 1, structure: 0.5}
    must_not: false
    source: sources/embedded-compute-platforms/nvidia-jetpack.md
    source_confidence: solid
  - id: m1
    text: "the module delivers its full TOPS in every power mode; the modes only change how much power is drawn"
    axes: {accuracy: 1}
    must_not: true
    source: sources/embedded-compute-platforms/nvidia-jetson-power-and-thermal.md
    source_confidence: solid
  - id: m2
    text: "the TOPS figure is what a network will achieve, and sparse and dense TOPS are the same number"
    axes: {accuracy: 1}
    must_not: true
    source: sources/embedded-compute-platforms/nvidia-jetson-orin-nx-datasheet.md
    source_confidence: solid
sample_prompts:
  - lens: scenario
    text: "A customer's Orin NX product passes its inference benchmark on the bench, but inside the sealed enclosure the frame rate halves after ten minutes with no software change. Explain the mechanism, and name the thresholds and settings involved."
  - lens: what_if
    text: "If the module exposed only USB and Ethernet to the carrier, which classes of product would it no longer suit, and why does the camera interface in particular matter?"
  - lens: why_not
    text: "Why does the vendor ship fixed power modes that cap cores and clocks, rather than letting the kernel's frequency governor use whatever the thermal solution allows?"
---

# Nvidia Jetson Orin NX as a system-on-module

**In one breath.** The Orin NX is a GPU computer the size of a laptop memory stick that you plug into your own board. It runs several networks on several cameras inside 10 to 25 W, provided you give it power and a way to shed heat.

**Why it exists.** An edge product that runs neural networks on multiple camera streams needs three things: a GPU-class parallel engine, a multicore CPU for Linux and the application, and gigabytes of fast memory. No product team wants to lay out LPDDR5 and a PMIC for every design. So Nvidia does it once and sells it as [[The system-on-module and its carrier board]]: you design the carrier, they own the hard part.

**How it works.** On the module sit an Ampere GPU with CUDA and Tensor cores, two deep-learning accelerators, eight Arm cores and 16 GB of LPDDR5; the smaller part has six cores and 8 GB. Everything shares that memory through one controller, so memory bandwidth, not TOPS, often limits a pipeline. The headline is 100 sparse INT8 TOPS, 50 dense; sparse counts the Tensor cores skipping zeroed weights. Your carrier gets camera lanes, PCIe, USB, Gigabit Ethernet with the PHY already on the module, a display output and the slow buses. It feeds one 5 to 20 V input and takes part in a three-signal handshake through which the module owns the power sequence. Software is JetPack: Jetson Linux over [[Reset and the boot chain]], with CUDA, cuDNN and TensorRT on top, which is [[Abstraction layers: hardware, boot, OS, application]] in one box.

**Where it breaks.** Performance depends on the power mode and the thermal path. Power modes cap cores and clocks to a budget, so the low mode is genuinely slower, not just thriftier; that is [[Power versus performance]] made selectable. The maximum mode removes the caps, but hardware throttling still engages above the budget. Past 99 C the module throttles itself in stages, down to a hard shutdown at 105 C. A module without a heatsink and fan simply runs below its TOPS figure. Bring-up risk sits in [[Power sequencing failures]] on the carrier.

**Nearest thing you already know.** It is a graphics workstation shrunk to a memory stick. The analogy stops at the case: the workstation came with a fan and a power supply someone else designed, while here cooling, power budget and every connector are your problem.

## Notes

Numbers are from the Connect Tech mirror of the preliminary data sheet and the r36.3 developer guide; Nvidia's own product page (fetched but not cached, since its table could not be mapped to models reliably) agrees on TOPS, memory, PCIe and power ranges. The data sheet's note that USB 3.2, Ethernet and PCIe share UPHY lanes, so that not every combination is available at once, comes from the product design guide, which was not fetched. Module size is 69.6 by 45 mm on a 260-pin SO-DIMM connector.

## Sources

- [Jetson Orin NX data sheet (Nvidia, Connect Tech mirror)](sources/embedded-compute-platforms/nvidia-jetson-orin-nx-datasheet.md)
- [Jetson power and thermal (Nvidia r36.3)](sources/embedded-compute-platforms/nvidia-jetson-power-and-thermal.md)
- [JetPack (Nvidia)](sources/embedded-compute-platforms/nvidia-jetpack.md)
- [Jetson Orin boot flow (Nvidia)](sources/embedded-compute-platforms/nvidia-jetson-orin-boot-flow.md)
