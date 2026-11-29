---
slug: device-security-basics
name: "Device security basics: attack surface, secure boot, debug-port locking and secrets in flash"
subjects: [embedded-firmware]
kind: definition
layer: black_box
state: unseen
confirmed: true
source_confidence: thin
is_a: []
part_of: []
requires: ["[[The bootloader as the deploy pipeline: image slots, signatures, update and rollback]]", "[[Debugging real-time code: probe, breakpoints, trace and the cost of printf]]"]
causes: []
neighbour: ["[[The MPU as the only process isolation you get]]", "[[Debug and bring-up: JTAG, SWD, boundary scan and the serial console]]", "[[Storing settings in flash: write granularity, wear and power loss]]"]
same_principle: []
analogy:
  - target: "[[Hardening a server: signed artefacts, no SSH in production, secrets in a vault]]"
    breaks_where: "a server sits in a building the attacker does not enter, so its physical ports are not the threat; a device is in the attacker's hands, so the debug port, the flash chip and the power rail are the attack surface, and a secret stored in plain flash is readable by anyone with a probe unless the port is locked and the memory is protected"
criteria_version: 1
criteria:
  - id: c1
    slot: problem
    text: "States the attack surface and why it differs from a server's: the device is physically in the attacker's hands, so the debug access port can read every byte of flash and RAM and halt the core, the firmware image can be replaced through the update channel, an old signed image with a known hole can be reinstalled, the bus between chip and external flash can be probed, and Interrupt's list of what a malicious update can do is 'brick the device, or the whole fleet', 'snoop on end users' and 'strategically malfunction at a critical time', effected 'at scale due to the internet of things'; so the minimum design closes three doors: only authentic code runs, the debug port is shut in production, and secrets are not readable."
    axes: {accuracy: 1, mechanism: 0.5}
    must_not: false
    source: sources/embedded-firmware/interrupt-firmware-update-and-code-signing.md
    source_confidence: solid
    audience_variant: "a newcomer may say 'the attacker owns the box, so the questions are: can they run their own code on it, can they read what is inside it, and can they roll it back to a version they can break'"
  - id: c2
    slot: mechanism
    text: "Explains the three mechanisms: secure boot is a chain in which an immutable first stage, in ROM or write-protected flash, holds a public key and verifies the hash and signature of the next stage before running it, and that stage verifies the next, so that 'less trusted components are prevented from accessing or compromising more critical parts' (TF-M's root-of-trust hierarchy, with MCUboot as the verifying second stage); debug-port locking is a fuse or configuration word (Nordic's UICR.APPROTECT) after which 'access port protection blocks the debugger from read and write access to all CPU registers' and memory, lifted only by a command that erases flash, UICR and RAM, so the secrets go with the lock; and secrets are kept out of readable flash by a key stored in a protected region or a hardware key store, with a security counter in the image that must never decrease (anti-rollback), and on parts with TrustZone a separate secure world that holds keys and exposes only an API to the application."
    axes: {mechanism: 1, accuracy: 0.5}
    must_not: false
    source: sources/embedded-firmware/nordic-nrf52840-approtect.md
    source_confidence: thin
  - id: c3
    slot: limits
    text: "Explains the costs and the holes that remain: signature verification 'takes about 1-2 seconds on a Cortex-M0', so boot time and power are spent on it and caching the result 'is reducing the security level'; a locked debug port makes field failure analysis impossible without erasing the evidence, so a product needs a logging and crash-record path that does not depend on the probe; anti-rollback means a bad release can never be undone by downgrading; the private signing key is now the most valuable asset the company holds, with key storage, rotation and separate development keys to manage; an external flash chip can be desoldered and read regardless of the core's locks unless the image is encrypted; and none of this protects against a bug in the authentic code, which is what the MPU and input validation are for."
    axes: {transfer: 1, mechanism: 0.5}
    must_not: false
    source: sources/embedded-firmware/mcuboot-design.md
    source_confidence: solid
  - id: c4
    slot: connection
    text: "Connects to the graph: secure boot is the verifying path of [[The bootloader as the deploy pipeline: image slots, signatures, update and rollback]]; the port that is locked is the one used by [[Debugging real-time code: probe, breakpoints, trace and the cost of printf]] and [[Debug and bring-up: JTAG, SWD, boundary scan and the serial console]]; sandboxing untrusted code and marking flash read-only use [[The MPU as the only process isolation you get]]; and where keys and counters live is a question for [[Storing settings in flash: write granularity, wear and power loss]]."
    axes: {structure: 1, transfer: 0.5}
    must_not: false
    source: sources/embedded-firmware/zephyr-testing-native-sim-coredump-tfm.md
    source_confidence: solid
  - id: m1
    text: "'a firmware image that passes a hash check has been verified as genuine'"
    axes: {accuracy: 1}
    must_not: true
    source: sources/embedded-firmware/interrupt-firmware-update-and-code-signing.md
    source_confidence: solid
  - id: m2
    text: "'a key stored in the microcontroller's flash is safe because the flash is inside the chip'"
    axes: {accuracy: 1}
    must_not: true
    source: sources/embedded-firmware/nordic-nrf52840-approtect.md
    source_confidence: thin
sample_prompts:
  - lens: scenario
    text: "A company ships a device with signed updates but an open debug port and a Wi-Fi password stored in a settings page in flash. A unit is bought on an auction site. Walk through what the buyer can learn and do with a 20-dollar probe, and which single change closes the most."
  - lens: what_if
    text: "If a product locked its debug port but had no crash-record path other than the debugger, what happens to the engineering team's ability to fix field failures, and what should have been designed in first?"
  - lens: why_not
    text: "Why not encrypt the firmware image and skip signing, since an attacker cannot modify what they cannot read?"
---

# Device security basics: attack surface, secure boot, debug-port locking and secrets in flash

**In one breath.** The attacker owns the box. So you make sure only your signed code runs, you shut the debug port before shipping, and you keep keys where a probe cannot read them.

**Why it exists.** A server sits in a building the attacker never enters. A device sits on their bench. Its debug port reads every byte of flash and RAM. The update channel can carry a forged image, or an old signed one with a known hole. An external flash chip can be read directly. A malicious update can brick a whole fleet, snoop on users, or fail on purpose at the worst moment, at internet scale.

**How it works.** Three doors get closed. Secure boot is a chain: an immutable first stage, in ROM or write-protected flash, holds a public key and checks the hash and signature of the next stage before running it, and that stage checks the next. That verifying stage is [[The bootloader as the deploy pipeline: image slots, signatures, update and rollback]]. Debug-port locking is a configuration word: once set, the debugger can read nothing. The only way to unlock it erases the chip, so the secrets go with the lock. Secrets live in a protected region or a hardware key store, next to a security counter that must never go down. On parts with TrustZone, a separate secure world holds the keys and gives the application only an API.

**Where it breaks.** Checking a signature costs a second or two at boot on a slow core, and caching the result weakens it. A locked port means you cannot probe a field failure without erasing the evidence, so the product needs its own crash-record path. Anti-rollback means a bad release cannot be undone by downgrading. Your private signing key becomes the company's most valuable asset, with storage, rotation and separate development keys to manage. An external flash chip can be desoldered and read unless the image is encrypted. And none of this stops a bug in your own authentic code; that is what [[The MPU as the only process isolation you get]] and input validation are for.

**Nearest thing you already know.** It is hardening a server: signed artefacts, no SSH in production, secrets in a vault. The analogy stops at the building: the server's physical ports are not the threat, but the device's debug port, flash chip and power rail are, because the attacker holds it.

## Notes

Source confidence is thin overall. Code signing and the root-of-trust chain are solid (Interrupt, MCUboot, TF-M overview). The debug-port locking mechanism is cited from a fetch-tool summary of the Nordic product specification, because the page sits behind a JavaScript challenge. The secret-storage and flash-encryption points come from the MCUboot encrypted-image feature and general practice, not a dedicated cached source. Fault injection and side channels are out of scope at this layer.

## Sources

- [Interrupt: secure firmware updates with code signing](sources/embedded-firmware/interrupt-firmware-update-and-code-signing.md)
- [MCUboot design: security, hardware keys, validation caching](sources/embedded-firmware/mcuboot-design.md)
- [Zephyr: Trusted Firmware-M overview](sources/embedded-firmware/zephyr-testing-native-sim-coredump-tfm.md)
- [Nordic nRF52840: access port protection (summary)](sources/embedded-firmware/nordic-nrf52840-approtect.md)
