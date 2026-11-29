---
slug: hardware-abstraction-layers
name: "Abstraction layers: hardware, boot, OS, application"
subjects: [embedded-compute-platforms]
kind: principle
layer: black_box
state: unseen
confirmed: true
source_confidence: solid
is_a: []
part_of: []
requires: ["[[Layering and abstraction]]"]
causes: []
neighbour: ["[[Service, protocol and interface]]", "[[Reset and the boot chain]]", "[[Microprocessor and SoC versus microcontroller]]"]
same_principle: ["[[Layering and abstraction]]"]
analogy:
  - target: "[[A building's foundation, services, fit-out and tenants]]"
    breaks_where: "tenants can change without touching the services, but in a computer the layers are also started in order at every power-up, and the lower ones can be absent entirely on a microcontroller"
criteria_version: 1
criteria:
  - id: c1
    slot: problem
    text: "Explains why an embedded product is cut into layers: the silicon with its register map, the boot firmware that brings it to a known state, the operating system or RTOS that owns the hardware, and the application are written by different parties (the SoC vendor's ROM, the board support package, the product team), change at different rates and need different trust, so the system is cut at boundaries where the interface is stable and documented (the datasheet register map, the loader-to-kernel handoff, the driver and library APIs) and each party can work without the others' source."
    axes: {accuracy: 1, mechanism: 0.5}
    must_not: false
    source: sources/embedded-compute-platforms/nvidia-jetson-orin-boot-flow.md
    source_confidence: solid
    audience_variant: "a newcomer may say 'the chip, the start-up code, the operating system and the app are stacked, and each one only has to understand the one directly below it'"
  - id: c2
    slot: mechanism
    text: "Explains how the stack composes at boot and at run time: each layer provides a service using the one below, so the boot ROM initialises the boot medium and hands over to a loader that initialises DRAM and hands over to UEFI and the kernel; the kernel's MMU-backed virtual memory then hides physical addresses, page frames and device registers from applications, and libraries such as CUDA and TensorRT hide the GPU's instruction set from an inference program, which is why what each layer hides is exactly what the layer above must not depend on."
    axes: {mechanism: 1, accuracy: 0.5}
    must_not: false
    source: sources/embedded-compute-platforms/linux-mm-concepts.md
    source_confidence: solid
  - id: c3
    slot: limits
    text: "Explains the cost and the degenerate case: an abstraction hides timing and resource facts the layer above sometimes needs (interrupt latency, cache and DMA behaviour, which rail a peripheral sits on), so hard real-time work pushes down the stack or onto a separate core; a bare-metal microcontroller collapses the stack to application-on-registers, which buys determinism and loses portability, and conversely on a Linux SoC an application cannot reach a register without a driver, because the kernel layer owns the hardware by design."
    axes: {transfer: 1, mechanism: 0.5}
    must_not: false
    source: sources/embedded-compute-platforms/arm-cortex-m-for-beginners.md
    source_confidence: solid
  - id: c4
    slot: connection
    text: "Connects to the graph: it is [[Layering and abstraction]] applied to one machine instead of a network, its instances are [[Reset and the boot chain]] (each stage is a layer that initialises what the next needs), [[Microprocessor and SoC versus microcontroller]] (the MMU is what lets an OS layer exist at all), the JetPack stack on [[Nvidia Jetson Orin NX as a system-on-module]], and a driver API is an interface in the sense of [[Service, protocol and interface]]: the local means of reaching a service, distinct from how the service is produced."
    axes: {transfer: 1, structure: 0.5}
    must_not: false
    source: sources/embedded-compute-platforms/nvidia-jetpack.md
    source_confidence: solid
  - id: m1
    text: "a hardware abstraction layer makes code independent of the hardware's timing as well as of its registers"
    axes: {accuracy: 1}
    must_not: true
    source: sources/embedded-compute-platforms/arm-cortex-m-for-beginners.md
    source_confidence: solid
  - id: m2
    text: "on a Linux SoC an application writes peripheral registers directly, as firmware does on a microcontroller"
    axes: {accuracy: 1}
    must_not: true
    source: sources/embedded-compute-platforms/linux-mm-concepts.md
    source_confidence: solid
sample_prompts:
  - lens: scenario
    text: "A vendor ships a silicon revision in which a peripheral's registers moved. The application team reports no change was needed on the Linux platform, but the bare-metal firmware had to be rebuilt. Explain, layer by layer, where the change was absorbed in each case."
  - lens: what_if
    text: "If the boot firmware handed the kernel a machine whose DRAM was still uninitialised, which layers would have to grow, and what would the kernel lose?"
  - lens: why_not
    text: "Why not let the application own the hardware directly on an SoC, as firmware does on a microcontroller, and skip the kernel? Give what you gain and what you give up."
---

# Abstraction layers: hardware, boot, OS, application

**In one breath.** An embedded product is a stack: the chip, the start-up code, the operating system, the app. Each layer only has to understand the one directly below it.

**Why it exists.** Different people write each layer. The SoC vendor writes the boot ROM, the board vendor writes the board support package, your team writes the app. They change at different speeds and deserve different levels of trust. So the system is cut where the interface is stable and written down: the datasheet register map, the handoff from loader to kernel, the driver and library APIs. Then each party can work without the others' source.

**How it works.** Each layer offers a service built on the one below and hides how it is done. At power-up the stack builds itself from the bottom, which is [[Reset and the boot chain]]: the boot ROM brings up the boot medium and hands over to a loader, the loader brings up DRAM and hands over to UEFI and the kernel. At run time the kernel's virtual memory hides physical addresses and device registers from applications; the MMU from [[Microprocessor and SoC versus microcontroller]] is what makes that OS layer possible at all. Libraries such as CUDA and TensorRT hide the GPU's instruction set from your inference code. Whatever a layer hides is exactly what the layer above must not depend on. A driver API is an interface in the sense of [[Service, protocol and interface]]: the local way to reach a service, separate from how it is produced.

**Where it breaks.** Abstractions hide registers, not time. Interrupt latency, cache and DMA behaviour, which rail a peripheral sits on: the layer above sometimes needs these, so hard real-time work moves down the stack or onto a separate core. A bare-metal microcontroller collapses the stack to the app on the registers, which buys determinism and costs portability. The opposite holds on a Linux SoC: an app cannot touch a register without a driver, because the kernel owns the hardware by design.

**Nearest thing you already know.** It is [[Layering and abstraction]] on one machine, like a building: foundation, services, fit-out, tenants. Tenants change without touching the plumbing. The analogy stops at time: a computer rebuilds its layers in order at every power-up, and on a microcontroller the middle floors may not exist.

## Notes

The principle is the same one the OSI material states for networks; the cached Nvidia boot flow, JetPack page, Linux memory-management overview and ARM whitepaper supply the embedded instances.

## Sources

- [Jetson Orin boot flow (Nvidia)](sources/embedded-compute-platforms/nvidia-jetson-orin-boot-flow.md)
- [JetPack (Nvidia)](sources/embedded-compute-platforms/nvidia-jetpack.md)
- [Linux memory management concepts](sources/embedded-compute-platforms/linux-mm-concepts.md)
- [Cortex-M for Beginners (ARM, 2016)](sources/embedded-compute-platforms/arm-cortex-m-for-beginners.md)
