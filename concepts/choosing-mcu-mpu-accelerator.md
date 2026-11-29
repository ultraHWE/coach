---
slug: choosing-mcu-mpu-accelerator
name: "Choosing between an MCU, an MPU or SoM, and an accelerator"
subjects: [embedded-compute-platforms]
kind: trade_off
layer: black_box
state: unseen
confirmed: true
source_confidence: solid
is_a: []
part_of: []
requires: ["[[The microcontroller as a system]]", "[[Microprocessor and SoC versus microcontroller]]", "[[Nvidia Jetson Orin NX as a system-on-module]]", "[[Hailo-15H and neural-network accelerators]]", "[[Power versus performance]]"]
causes: []
neighbour: ["[[The system-on-module and its carrier board]]", "[[Choosing between TCP and UDP]]"]
same_principle: []
analogy:
  - target: "[[Choosing a vehicle: bicycle, van or articulated lorry]]"
    breaks_where: "vehicles do not combine, but embedded products routinely pair a microcontroller for I/O and safety with an SoC or accelerator for the heavy work"
criteria_version: 1
criteria:
  - id: c1
    slot: problem
    text: "Names the axes and why they conflict: reaction latency and determinism (a control loop at tens of kilohertz), power (microamps asleep versus watts), unit and board cost (one chip versus DRAM, PMIC and a module), tooling and software (bare metal or an RTOS versus a Linux board support package versus CUDA and TensorRT or a dataflow compiler), and model size (none, kilobytes, or hundreds of megabytes); the wrong pick shows up as a product that cannot sleep, cannot meet its deadline, or cannot run next year's model."
    axes: {accuracy: 1, mechanism: 0.5}
    must_not: false
    source: sources/embedded-compute-platforms/arm-cortex-m-for-beginners.md
    source_confidence: solid
    audience_variant: "a newcomer may say 'small, cheap and instant; big with an operating system; or a special chip for AI, and you pick by what the product must do fastest, longest or most'"
  - id: c2
    slot: mechanism
    text: "Explains the decision as reasoning from the hard constraint: a deterministic deadline below about 100 microseconds or a sleep budget in microamps forces a microcontroller core (interrupt latency of 6 to 16 cycles, under 2 microamps in LPM3) with at most tiny models; megabytes of memory, a network stack, a file system, a display or a process model forces an MPU or SoC with Linux and DRAM, costing a boot chain, a PMIC and tens of milliwatts to watts at idle; sustained inference beyond a few GOPS forces an accelerator, a dataflow NPU when the model is fixed and the budget is a few watts (20 TOPS under 5 W) or a GPU module when models change, need floating point or CUDA libraries, and 10 to 25 W with a heatsink is acceptable (70 to 100 TOPS); and many products combine them, a microcontroller for I/O and safety beside the SoC or accelerator."
    axes: {mechanism: 1, transfer: 0.5}
    must_not: false
    source: sources/embedded-compute-platforms/nvidia-jetson-orin-nx-datasheet.md
    source_confidence: solid
  - id: c3
    slot: limits
    text: "Explains where the obvious answer fails: compute per dollar misleads without utilisation and model coverage; a module saves engineering but costs per unit and fixes the pinout and supply (Verdin peak 12.5 W); a Linux SoC's idle is milliwatts, so a battery product needs a sleep architecture or a microcontroller co-processor; a microcontroller chosen for cost may lack the memory to grow; anything above a few watts needs a thermal path, which changes the enclosure; and an accelerator's compiler decides which layer types you may use, so the model roadmap is part of the hardware choice."
    axes: {transfer: 1, mechanism: 0.5}
    must_not: false
    source: sources/embedded-compute-platforms/electronicdesign-neural-inferencing-misconceptions.md
    source_confidence: solid
  - id: c4
    slot: connection
    text: "Connects to the graph: the options are [[The microcontroller as a system]], [[Microprocessor and SoC versus microcontroller]] (packaged as [[The system-on-module and its carrier board]]), [[Nvidia Jetson Orin NX as a system-on-module]] and [[Hailo-15H and neural-network accelerators]]; [[Power versus performance]] is the axis they are arranged along; and [[Choosing between TCP and UDP]] is the same shape of decision one subject away, pick the service by what the application can tolerate rather than by the larger number."
    axes: {transfer: 1, structure: 0.5}
    must_not: false
    source: sources/embedded-compute-platforms/hailo-15h-product-page.md
    source_confidence: solid
  - id: m1
    text: "the right platform is the one with the most compute per dollar"
    axes: {accuracy: 1}
    must_not: true
    source: sources/embedded-compute-platforms/electronicdesign-neural-inferencing-misconceptions.md
    source_confidence: solid
  - id: m2
    text: "a microcontroller is always the cheapest choice for any product"
    axes: {accuracy: 1}
    must_not: true
    source: sources/embedded-compute-platforms/toradex-verdin-carrier-board-design-guide.md
    source_confidence: solid
sample_prompts:
  - lens: scenario
    text: "A product must read four sensors at 10 kHz with a 50 microsecond reaction time, run a small anomaly-detection network, last a year on a battery, and occasionally serve a web dashboard. Propose a compute architecture and justify each part by the axis that forces it."
  - lens: what_if
    text: "If the inference model doubled in size every year for five years, which of the three platform classes would survive the growth, and what would it cost at each step?"
  - lens: why_not
    text: "Why not pick the GPU module for every AI product, since it runs everything and has the most mature tooling?"
---

# Choosing between an MCU, an MPU or SoM, and an accelerator

**In one breath.** Find the one constraint you cannot bend and let it pick the chip class. Microcontroller, Linux processor or accelerator is rarely a matter of taste; usually one requirement forces it.

**Why it exists.** The axes fight each other. Reaction time, sleep current, unit cost, tooling and model size all pull in different directions. Pick wrong and you find out late: the product cannot sleep, misses its deadline, or cannot run next year's model. The headline numbers do not save you, because TOPS and compute per dollar ignore utilisation, model coverage, idle power and the enclosure.

**How it works.** Start from the hardest requirement. A reaction time in microseconds or a sleep budget in microamps picks [[The microcontroller as a system]]: it answers an interrupt in a dozen cycles and idles below two microamps, but holds kilobytes and runs no operating system. Needing megabytes, a network stack, a display or isolated processes picks an application processor with Linux and DRAM, the other side of [[Microprocessor and SoC versus microcontroller]]. You usually buy that as [[The system-on-module and its carrier board]], and pay with a boot chain, a PMIC, a thermal path and idle power in milliwatts or more. Sustained neural inference picks an accelerator. A dataflow NPU like [[Hailo-15H and neural-network accelerators]] fits when the model is fixed and the budget is a few watts. A GPU module like [[Nvidia Jetson Orin NX as a system-on-module]] fits when models change or need CUDA, and 10 to 25 W with a heatsink is acceptable.

**Where it breaks.** Real products rarely pick just one. The common shape is a microcontroller for I/O and safety beside the SoC or accelerator. A module saves engineering but costs per unit and fixes your pinout and supply. A Linux SoC never idles low enough for a battery product without a sleep architecture or a microcontroller co-processor. A microcontroller chosen for cost may lack memory to grow. Anything above a few watts changes the enclosure. And an accelerator's compiler decides which layer types you may use, so the model roadmap is part of the hardware choice. All of this sits along [[Power versus performance]].

**Nearest thing you already know.** It is choosing a vehicle: bicycle, van or articulated lorry, picked by the load, not by horsepower. The analogy stops because vehicles do not combine, while embedded boards routinely pair a small controller with a big processor.

## Notes

The numbers are those cited in the linked concepts (ARM latency table, MSP430 currents, Orin NX and Hailo-15H figures, Verdin power budget); the decision rule itself is the researcher's synthesis of those sources and of the Electronic Design piece on edge power classes. The same shape of decision appears in [[Choosing between TCP and UDP]]: pick by what the application can tolerate, not by the larger number.

## Sources

- [Cortex-M for Beginners (ARM, 2016)](sources/embedded-compute-platforms/arm-cortex-m-for-beginners.md)
- [Jetson Orin NX data sheet (Nvidia, Connect Tech mirror)](sources/embedded-compute-platforms/nvidia-jetson-orin-nx-datasheet.md)
- [Hailo-15H product page](sources/embedded-compute-platforms/hailo-15h-product-page.md)
- [Top Four Misconceptions About Neural Inferencing (Electronic Design)](sources/embedded-compute-platforms/electronicdesign-neural-inferencing-misconceptions.md)
- [Verdin Carrier Board Design Guide (Toradex)](sources/embedded-compute-platforms/toradex-verdin-carrier-board-design-guide.md)
