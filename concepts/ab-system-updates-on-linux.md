---
slug: ab-system-updates-on-linux
name: "A/B system updates on Linux: SWUpdate, RAUC and Mender, the boot counter and rollback"
subjects: [embedded-linux]
kind: mechanism
layer: black_box
state: unseen
confirmed: false
source_confidence: solid
is_a: []
part_of: []
requires: ["[[U-Boot: the second-stage bootloader, its environment, boot scripts and network boot]]", "[[The root filesystem on flash: read-only root, overlayfs for state, and a filesystem per medium]]", "[[The bootloader as the deploy pipeline: image slots, signatures, update and rollback]]"]
causes: []
neighbour: ["[[Fleet updates: A/B over-the-air with rollback and schema evolution on the bus]]", "[[The watchdog as a software contract: kick only from a health-checking loop]]", "[[PID 1: systemd units, dependencies and restarts, or BusyBox init on a small system]]"]
same_principle: ["[[Commit only after proof: keep the old state in force until the new one has shown it works]]"]
analogy:
  - target: "[[A blue-green deployment with a health check and automatic rollback]]"
    breaks_where: "the load balancer and the health checker live outside the release and can always flip traffic back; on a device the switch is a bootloader variable, the health check is a service the new release runs on itself, the rollback trigger is a boot counter that only advances when the device reboots (so a hang needs a watchdog to force that reboot), and the counter's own storage must survive a power cut"
criteria_version: 1
criteria:
  - id: c1
    slot: problem
    text: "States the problem: software on an embedded system must be updated 'in an absolutely reliable way', surviving an interrupted transfer, a power cut during the write and a release that turns out broken, with no operator present; package-manager upgrades fail this because the system 'is not anymore atomic, but split into a long list of packages', so a device can end up on a combination of versions nobody tested, and SWUpdate's author concludes that 'An atomic update is generally a must feature for an embedded system'; keeping a complete second copy of the system means 'there is always a working copy even if the software update is interrupted or a power off occurs'."
    axes: {accuracy: 1, mechanism: 0.5}
    must_not: false
    source: sources/embedded-linux/swupdate-overview.md
    source_confidence: solid
    audience_variant: "a newcomer may say 'there are two copies of the system; the update goes into the spare one, and the device only keeps using it once the new one has shown that it works'"
  - id: c2
    slot: mechanism
    text: "Explains the install and the switch with RAUC as the instance: the update bundle is signed, and 'signing a bundle is mandatory'; the updater must know which slot it is running from, because the target mapping 'must contain only inactive slots, and not accidentally a slot that the system currently runs from', which is why the bootloader should tell user space explicitly which slot it booted; after writing, RAUC sets U-Boot environment variables that U-Boot's boot script reads, BOOT_ORDER (the order in which to try the slots) and BOOT_<bootname>_LEFT, 'the number of remaining boot attempts'; once the system is fully up, a service that runs 'rauc status mark-good', ordered by systemd after the services that matter, confirms the slot; and because 'Detecting system hangs during runtime requires to have a watchdog', the system watchdog is part of the design."
    axes: {mechanism: 1, accuracy: 0.5}
    must_not: false
    source: sources/embedded-linux/rauc-basics-and-integration.md
    source_confidence: solid
  - id: c3
    slot: mechanism
    text: "Explains the boot counter as the rollback trigger: with U-Boot's Boot Count Limit, once an update has set upgrade_available, 'each reboot will increment the value by 1', and when bootcount exceeds bootlimit U-Boot runs altbootcmd, the fallback, instead of the normal boot; the bootloader cannot judge health itself, so 'It is the responsibility of some application code (typically a Linux application) to reset the variable bootcount to 0 when the system booted successfully'; systemd's boot assessment does the same with a tries-left counter per boot entry, marking the entry good only through boot-complete.target, which a health check such as systemd-boot-check-no-failures.service can hold back so that 'the boot will not be considered successful if there are any failed services'."
    axes: {mechanism: 1, transfer: 0.5}
    must_not: false
    source: sources/embedded-linux/boot-counting-u-boot-and-systemd.md
    source_confidence: solid
  - id: c4
    slot: limits
    text: "Explains the costs and the holes: two full copies mean 'The available space for each copy is less than half the size of the storage'; the single-copy alternative, a small rescue system that rewrites the main one, saves space but 'does not guarantee a fall-back without updating again the software'; the bootloader normally sits outside the scheme, and 'updating the boot loader is quite always risky, because a failure in the update breaks the board'; the switch is only as safe as the storage of the boot variables, which must survive a power cut mid-write (RAUC recommends U-Boot's redundant environment, kept outside the bootloader partition); and the rollback catches only what the confirmation checks: a release that marks itself good and then misbehaves stays installed, so the mark-good has to come after the application has shown it works, and a hang before it needs the watchdog to force the reboot that advances the counter."
    axes: {transfer: 1, mechanism: 0.5}
    must_not: false
    source: sources/embedded-linux/swupdate-overview.md
    source_confidence: solid
  - id: c5
    slot: connection
    text: "Connects it: the slot switch and the counter live in the environment and boot script of [[U-Boot: the second-stage bootloader, its environment, boot scripts and network boot]]; the slots must be stateless, the pattern of [[The root filesystem on flash: read-only root, overlayfs for state, and a filesystem per medium]]; it is the Linux-scale form of [[The bootloader as the deploy pipeline: image slots, signatures, update and rollback]], and Mender states the shared rule, 'On the first boot following an update, the Mender Client will commit the update', a reboot before that commit making the bootloader roll back, which is [[Commit only after proof: keep the old state in force until the new one has shown it works]]; the hang the confirmation cannot see is caught by [[The watchdog as a software contract: kick only from a health-checking loop]]; the confirming service is ordered by [[PID 1: systemd units, dependencies and restarts, or BusyBox init on a small system]]; and [[Fleet updates: A/B over-the-air with rollback and schema evolution on the bus]] is the fleet-level layer that stages these updates and keeps data compatible across versions."
    axes: {structure: 1, transfer: 0.5}
    must_not: false
    source: sources/embedded-linux/mender-introduction.md
    source_confidence: solid
  - id: m1
    text: "'the bootloader can tell by itself whether the new system is healthy, and rolls back if it is not'"
    axes: {accuracy: 1}
    must_not: true
    source: sources/embedded-linux/boot-counting-u-boot-and-systemd.md
    source_confidence: solid
  - id: m2
    text: "'upgrading the packages on the device one by one is as safe as an image update, because each package installs atomically'"
    axes: {accuracy: 1}
    must_not: true
    source: sources/embedded-linux/swupdate-overview.md
    source_confidence: solid
sample_prompts:
  - lens: scenario
    text: "A device installs an update and reboots into the new slot. Every service starts, but the main application crashes a minute after start-up and systemd keeps restarting it. The device never rolls back. Explain why, and what you would change."
  - lens: what_if
    text: "If the board lost power exactly while the updater was writing the variables that tell the bootloader which slot to try next, what would have to be true of the design for the next boot to still work?"
  - lens: why_not
    text: "Why not update an embedded Linux device the way a server is updated, by running the distribution's package upgrade on it?"
---

# A/B system updates on Linux: SWUpdate, RAUC and Mender, the boot counter and rollback

**In one breath.** Keep two copies of the system. Write the update into the one you are not running, tell the bootloader to try it a limited number of times, and let the new system confirm itself once it is really up. If it never does, the bootloader goes back to the old copy.

**Why it exists.** A device in the field must survive a power cut mid-update and a release that boots but does not work, with nobody there to fix it. Package-by-package upgrades are not atomic: the device ends up on a mix of versions nobody tested. So the update is a whole tested image, and the old one stays bootable until the new one has proved itself.

**How it works.** The updater, SWUpdate, RAUC or Mender, checks the update's signature and writes the inactive slot, never the running one. Then it sets variables in the environment of [[U-Boot: the second-stage bootloader, its environment, boot scripts and network boot]]: try the other slot first, with so many attempts left. The boot script counts down on every boot. Once the new system is up, a service that [[PID 1: systemd units, dependencies and restarts, or BusyBox init on a small system]] starts after the important ones marks the slot good and stops the counting. If the attempts run out first, the bootloader boots the old slot. This only works if the root holds no state, as in [[The root filesystem on flash: read-only root, overlayfs for state, and a filesystem per medium]].

```mermaid
flowchart LR
  U[Updater: SWUpdate, RAUC or Mender] -->|verify signature, write| B[Inactive slot B]
  U -->|try B first, N attempts left| E[Bootloader environment]
  E -->|boot script tries B and counts down| K[New system boots]
  K -->|services up: mark good| E
  K -->|hang: watchdog forces reboot| E
  E -->|attempts used up| A[Old slot A boots]
```

**Where it breaks.** The counter only moves on a reboot, so a system that hangs needs [[The watchdog as a software contract: kick only from a health-checking loop]] to force one. Mark good too early and you commit a release whose application is broken. The environment holding the counter must be written redundantly, or a power cut there leaves no valid choice. You pay for two copies of the system. And the bootloader itself usually is not A/B, so updating it stays risky.

**Nearest thing you already know.** It is a blue-green deploy with a health check and automatic rollback. The analogy stops at who judges: the load balancer and the health checker live outside the release, while here the new release checks itself, and the rollback trigger is a counter in flash that only moves when the device reboots.

## Notes

The scheme is [[The bootloader as the deploy pipeline: image slots, signatures, update and rollback]] at Linux scale and an instance of [[Commit only after proof: keep the old state in force until the new one has shown it works]]; the fleet side (staged rollout, schema compatibility) is [[Fleet updates: A/B over-the-air with rollback and schema evolution on the bus]]. RAUC drives U-Boot through `BOOT_ORDER` and `BOOT_<name>_LEFT` and recommends barebox's bootchooser when free to choose; U-Boot's generic mechanism is `bootcount`, `bootlimit`, `altbootcmd` and `upgrade_available`; systemd-boot keeps the counter in the boot entry's file name. SWUpdate also supports a single-copy mode with a rescue initramfs; Mender commits on the first boot after the update.

## Sources

- [SWUpdate: Software Management on embedded systems](sources/embedded-linux/swupdate-overview.md)
- [RAUC: basics and integration](sources/embedded-linux/rauc-basics-and-integration.md)
- [U-Boot Boot Count Limit; systemd Automatic Boot Assessment](sources/embedded-linux/boot-counting-u-boot-and-systemd.md)
- [Mender: Introduction](sources/embedded-linux/mender-introduction.md)
