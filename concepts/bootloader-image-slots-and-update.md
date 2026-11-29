---
slug: bootloader-image-slots-and-update
name: "The bootloader as the deploy pipeline: image slots, signatures, update and rollback"
subjects: [embedded-firmware]
kind: mechanism
layer: black_box
state: unseen
confirmed: true
source_confidence: solid
is_a: []
part_of: []
requires: ["[[Startup: from the reset vector to main()]]", "[[Reset and the boot chain]]", "[[Storing settings in flash: write granularity, wear and power loss]]"]
causes: []
neighbour: ["[[Device security basics: attack surface, secure boot, debug-port locking and secrets in flash]]", "[[Debug and bring-up: JTAG, SWD, boundary scan and the serial console]]", "[[The watchdog as a software contract: kick only from a health-checking loop]]", "[[The cross toolchain and the linker script as the placement of code and data]]"]
same_principle: []
analogy:
  - target: "[[A blue-green deployment with a health check and automatic rollback]]"
    breaks_where: "a deployment pipeline runs on infrastructure that outlives any one release and can always redeploy; the bootloader is itself a release that cannot be updated safely, runs on the same chip as the image it judges, and must survive power loss at any byte of the swap, so its state machine lives in flash and is re-entered on every reset"
criteria_version: 1
criteria:
  - id: c1
    slot: problem
    text: "States why a separate first-stage program exists and the four rules it must satisfy: a device in the field must be able to receive a new program over a radio or serial link, store it, verify it, run it, and recover if it is bad, and the code that does this cannot be the application it is replacing; Interrupt's rules are that update logic 'should be separate from the application', should itself be updatable, 'should use minimal code space', and 'failures should not brick the device', and MCUboot's design adds the security reason, that the bootloader is the immutable root of trust that 'verifies that an image was signed with a private key that corresponds to the embedded' public key before anything else runs."
    axes: {accuracy: 1, mechanism: 0.5}
    must_not: false
    source: sources/embedded-firmware/interrupt-firmware-update-and-code-signing.md
    source_confidence: solid
    audience_variant: "a newcomer may say 'a tiny first program that never changes, checks the real program's signature, swaps in a new one when asked, and swaps back if the new one does not confirm it is working'"
  - id: c2
    slot: mechanism
    text: "Explains the mechanism in MCUboot's terms: flash holds a primary slot the application runs from and a secondary slot an update is written into; each image carries a header, a hash and a signature in trailing records, and the bootloader 'verifies the following aspects of an image' (magic, hash over header and body, signature against a built-in key) before it will copy it; on a request the bootloader swaps the two slots sector by sector through a scratch area, writing a swap-status record after each step so that 'if the bootloader resets in the middle of a swap operation' it can resume from the trailers; the new image boots in a test state and must 'mark itself OK' at run time, otherwise 'MCUboot will perform a revert swap during the next boot', which is the anti-brick rule; ESP-IDF implements the same idea with an otadata partition, a pending-verify state and a confirmation call, and warns to 'perform the self-test procedure as quickly as possible, to prevent rollback due to power loss'."
    axes: {mechanism: 1, accuracy: 0.5}
    must_not: false
    source: sources/embedded-firmware/mcuboot-design.md
    source_confidence: solid
  - id: c3
    slot: limits
    text: "Explains the constraints and the places it goes wrong: the bootloader region must end on a flash sector boundary and is fixed for the life of the product, so 'make this as small as you possibly can'; the application's vector table must be relocated (VTOR) and the bootloader must de-initialise every peripheral it used before jumping or 'you risk breaking assumptions the app code is making'; a swap costs an erase of every sector in both images, so upgrades consume flash life ('10000 / (150 / 4) ~ 267' upgrades with a 4 kB scratch); verifying a signature takes 'about 1-2 seconds on a Cortex-M0', tempting designers to cache the result at the cost of security; the confirm-after-boot step only proves what the self-test checks, and a watchdog is what catches an image that confirms and then hangs; and anti-rollback (a security counter that must not decrease) stops an attacker reinstalling an old signed image with a known hole, at the price that a downgrade is impossible."
    axes: {transfer: 1, mechanism: 0.5}
    must_not: false
    source: sources/embedded-firmware/interrupt-zero-to-main-and-bootloader.md
    source_confidence: solid
  - id: c4
    slot: connection
    text: "Connects to the graph: it runs the sequence of [[Startup: from the reset vector to main()]] twice, once for itself and once by loading the application's stack pointer and entry from its vector table, and is the software stage of [[Reset and the boot chain]]; its slots, trailers and swap status obey [[Storing settings in flash: write granularity, wear and power loss]]; the two link scripts sharing a memory map come from [[The cross toolchain and the linker script as the placement of code and data]]; its signature check is the root of [[Device security basics: attack surface, secure boot, debug-port locking and secrets in flash]]; it is bypassed in development by the probe of [[Debug and bring-up: JTAG, SWD, boundary scan and the serial console]]; and the hang its confirmation cannot see is caught by [[The watchdog as a software contract: kick only from a health-checking loop]]."
    axes: {structure: 1, transfer: 0.5}
    must_not: false
    source: sources/embedded-firmware/espressif-esp-idf-ota.md
    source_confidence: solid
  - id: m1
    text: "'if the new image boots and reaches main, the update has succeeded and the old image can be discarded'"
    axes: {accuracy: 1}
    must_not: true
    source: sources/embedded-firmware/mcuboot-design.md
    source_confidence: solid
  - id: m2
    text: "'a hash over the image is enough for the bootloader to know the image is genuine'"
    axes: {accuracy: 1}
    must_not: true
    source: sources/embedded-firmware/interrupt-firmware-update-and-code-signing.md
    source_confidence: solid
sample_prompts:
  - lens: scenario
    text: "A fleet receives an update; most devices come back on the new version, a few come back on the old one, and two never come back. The bootloader swaps images through a scratch area and the application confirms itself after bringing up its radio. Give the most likely story for each of the three groups and what each tells you about the design."
  - lens: what_if
    text: "If the bootloader were allowed to run the new image directly from the secondary slot instead of swapping it into the primary slot, what would be saved, and what new requirement would that place on how the application is built?"
  - lens: why_not
    text: "Why not let the application update itself by writing the new image over its own flash, which needs no bootloader and no second slot?"
---

# The bootloader as the deploy pipeline: image slots, signatures, update and rollback

**In one breath.** The bootloader is a tiny program at the start of flash that never changes. It checks the real program's signature, swaps in a new version when one arrives, and swaps back if the new one never says it is healthy.

**Why it exists.** A device in the field has to take a new program over a radio or a serial link, store it, verify it, run it, and recover if it is bad. The code doing that cannot be the application it is replacing. It is also where trust starts: nothing runs until your signature checks out.

**How it works.** Flash holds two slots: the primary one the application runs from, and a secondary one the download lands in. Each image carries a header, a hash and a signature. At boot the bootloader checks all three against a public key built into itself. When an update is requested, it swaps the two slots sector by sector through a scratch area, writing a progress record after every step. Pull the power mid-swap and the next boot picks up where it stopped. The new image then boots in a test state and has to mark itself OK at run time. If it does not, the next boot swaps the old image back, so a bad release cannot brick the device.

**Where it breaks.** Its region is fixed for the product's life, so keep it tiny. Before jumping, it must relocate the vector table and shut down every peripheral it touched. Every swap erases both images, so upgrades eat flash life. A signature check can take a second or two on a slow core, which tempts people to cache the result. "Marked OK" proves only what the self-test checked; an image that confirms and then hangs is caught by [[The watchdog as a software contract: kick only from a health-checking loop]]. Anti-rollback stops anyone reinstalling an old signed image with a known hole, and also means you can never downgrade.

**Nearest thing you already know.** It is a blue-green deployment with a health check and automatic rollback. The analogy stops at the infrastructure: a pipeline outlives every release, while the bootloader is a release that cannot safely change, runs on the chip it judges, and keeps its state in flash because power can fail at any byte.

## Notes

Slots, trailers, swap, reset recovery, signature checks and the test/permanent/revert states come from the MCUboot design document; the four rules and the de-initialisation warning from Interrupt; the pending-verify state, confirmation call and power-loss advice from ESP-IDF.

## Sources

- [MCUboot design](sources/embedded-firmware/mcuboot-design.md)
- [Interrupt: device firmware update cookbook; code signing](sources/embedded-firmware/interrupt-firmware-update-and-code-signing.md)
- [Interrupt: how to write a bootloader from scratch](sources/embedded-firmware/interrupt-zero-to-main-and-bootloader.md)
- [ESP-IDF: over the air updates, app rollback](sources/embedded-firmware/espressif-esp-idf-ota.md)
