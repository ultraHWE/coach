---
slug: commit-only-after-proof
name: "Commit only after proof: keep the old state in force until the new one has shown it works"
subjects: [embedded-firmware, autonomous-edge-systems, ros2-and-autonomy]
kind: principle
layer: black_box
state: unseen
confirmed: true
source_confidence: solid
is_a: []
part_of: []
requires: ["[[The bootloader as the deploy pipeline: image slots, signatures, update and rollback]]", "[[Fleet updates: A/B over-the-air with rollback and schema evolution on the bus]]"]
causes: []
neighbour: ["[[Storing settings in flash: write granularity, wear and power loss]]", "[[Parameters: declared and typed per node, loaded from YAML, changed at runtime through callbacks]]", "[[Managed lifecycle nodes: the state machine, the bond, and why bringup order matters]]", "[[Negotiate before committing: detect the partner, exchange abilities at the weakest common mode, agree by one rule, then apply the power or the rate]]", "[[The watchdog as a software contract: kick only from a health-checking loop]]", "[[The watchdog timer]]"]
same_principle: []
analogy:
  - target: "[[A database transaction: write to a journal, verify, then flip the pointer, so a crash at any point leaves either the old or the new state and never half of each]]"
    breaks_where: "a database proves a transaction by its own invariants in one process; a firmware image or a fleet node must be proven by something the new state cannot disarm (a self-test, a watchdog, a bootloader that counts attempts), because the thing under test is the only program running and would happily declare itself healthy"
criteria_version: 1
criteria:
  - id: c1
    slot: problem
    text: "States the principle and the failure it prevents: a change applied before it is proven can leave a system that nobody can reach to repair, a field node bricked by an image that boots and hangs, a settings record half written when power failed, a parameter accepted by one validator and refused by the next; so the change is staged beside the current state, an independent check proves it, and only then is it made current, while until that moment the previous state remains the one in force; MCUboot states the purpose directly, test swaps 'provide a rollback mechanism to prevent devices from becoming bricked by bad firmware', and 'if the device crashes immediately upon booting a new (bad) image, MCUboot will revert to the old (working) image at the next device reset'."
    axes: {accuracy: 1, mechanism: 0.5}
    must_not: false
    source: sources/embedded-firmware/mcuboot-design.md
    source_confidence: solid
    audience_variant: "a newcomer may say 'try the new thing somewhere safe first, keep the old one until the new one has proved itself, and make sure the way back does not depend on the new thing cooperating'"
  - id: c2
    slot: mechanism
    text: "Explains the three parts every instance has and why each is needed: a staging place that does not disturb the current state (the second image slot, the inactive partition, the pending value); a proof performed by something the change under test cannot fake (a self-test after which the image marks itself OK, Mender's rule that 'on the first boot following an update, the Mender Client will commit the update' and if the device reboots before that 'the bootloader knows that something went wrong and will roll back', a validation chain that may still refuse); and a way back that is armed before the switch and that the new state cannot disarm, the hardware watchdog that forces the reboot when the new image hangs and the bootloader that counts attempts; remove any one of the three and the rollback is a hope rather than a mechanism."
    axes: {mechanism: 1, transfer: 0.5}
    must_not: false
    source: sources/autonomous-edge-systems/protobuf-compat-and-mender-ota.md
    source_confidence: solid
  - id: c3
    slot: limits
    text: "Explains the costs and the holes: staging doubles storage (two slots, two root filesystems); a proof weaker than the property that matters passes bad changes, so an image that boots and kicks but plans badly is caught only by a self-test of the behaviour or by a staged rollout across the fleet; committing too early removes the way back, which MCUboot allows deliberately ('the first swap can also be made permanent directly. In this case, MCUboot will never attempt to revert'); and some changes cannot be staged at all, the bootloader itself, a message schema that old readers cannot parse, a physical action already taken, so those need a different discipline (an immutable first stage, compatible schema evolution, a forbidden operation while unproven) rather than a pretended rollback."
    axes: {transfer: 1, accuracy: 0.5}
    must_not: false
    source: sources/embedded-firmware/mcuboot-design.md
    source_confidence: solid
  - id: c4
    slot: connection
    text: "Connects the instances across scales: at the chip, [[The bootloader as the deploy pipeline: image slots, signatures, update and rollback]] and the journal of [[Storing settings in flash: write granularity, wear and power loss]], where a record's data is written before the small entry that makes it valid; at the fleet, [[Fleet updates: A/B over-the-air with rollback and schema evolution on the bus]] with [[The watchdog timer]] as the trigger that the new image cannot disarm; inside a running node, the parameter set chain of [[Parameters: declared and typed per node, loaded from YAML, changed at runtime through callbacks]], whose validation 'is expected to return as quickly as possible and only be related to accepting or rejecting the set request' so that nothing acts before the chain has accepted, and the transitions of [[Managed lifecycle nodes: the state machine, the bond, and why bringup order matters]], whose callbacks may fail and leave the node in its previous primary state; and the sibling principle [[Negotiate before committing: detect the partner, exchange abilities at the weakest common mode, agree by one rule, then apply the power or the rate]], which proves an agreement between two partners before applying it, where this one proves a single system's new state before discarding the old."
    axes: {structure: 1, transfer: 0.5}
    must_not: false
    source: sources/ros2-and-autonomy/design-ros2-actions-qos-names-and-parameters.md
    source_confidence: solid
  - id: m1
    text: "'an image that boots and reaches main has proven itself, so the old image can be discarded at once'"
    axes: {accuracy: 1}
    must_not: true
    source: sources/embedded-firmware/mcuboot-design.md
    source_confidence: solid
  - id: m2
    text: "'a validation callback may apply the new value while it checks it, since the value is about to be accepted anyway'"
    axes: {accuracy: 1}
    must_not: true
    source: sources/ros2-and-autonomy/design-ros2-actions-qos-names-and-parameters.md
    source_confidence: solid
sample_prompts:
  - lens: scenario
    text: "A field device receives a firmware image that boots, prints its banner, and then hangs inside the radio driver. Walk through what each part of a well-designed update path does from that hang to the next successful boot, and name the part that must not depend on the new image."
  - lens: what_if
    text: "If the self-test that makes a new image permanent were run by the new image alone, with no external timer or counter involved, what class of failure would silently defeat the rollback?"
  - lens: why_not
    text: "Why not verify the image's signature, write it in place over the running one and reboot, since the signature already proves it came from us?"
---

# Commit only after proof: keep the old state in force until the new one has shown it works

**In one breath.** Try the new thing somewhere safe, keep the old one in charge until the new one has proved itself, and make sure the way back does not need the new thing's cooperation.

**Why it exists.** A change applied before it is proven can leave a system nobody can reach to fix. A field node gets an image that boots and hangs. A settings record is half written when the power drops. A parameter is accepted by one validator and refused by the next. In each case the old good state is already gone.

**How it works.** Every instance has three parts. First, a staging place that leaves the current state alone: a second image slot, an inactive partition, a pending value. Second, a proof the change cannot fake: a self-test after which the image marks itself OK, a commit on the first boot after an update, a validation chain that can still say no. Third, a way back that is armed before the switch and that the new state cannot disarm: a watchdog that forces a reboot, a bootloader that counts attempts, an old record that stays valid until the new record's entry is written. You see it in [[The bootloader as the deploy pipeline: image slots, signatures, update and rollback]] and, at fleet scale, in [[Fleet updates: A/B over-the-air with rollback and schema evolution on the bus]]. Drop any part and rollback becomes a hope.

**Where it breaks.** Staging doubles storage. A proof weaker than the property you care about passes bad changes; an image that kicks the watchdog but plans badly is caught only by a behavioural self-test or a staged rollout. Committing early throws the way back away, and some tools allow it on purpose. Some changes cannot be staged at all: the bootloader itself, a schema old readers cannot parse, a physical action already taken. Those need an immutable first stage, compatible schema evolution, or a ban while unproven.

**Nearest thing you already know.** It is a database transaction: write to a journal, verify, then flip the pointer. The analogy stops at who does the proving. A database checks its own invariants from outside the data; a firmware image is the only program running and would happily declare itself healthy, so the check must sit somewhere it cannot reach.

## Notes

Written at the cross-subject review: the MCU bootloader (test swap, mark OK, revert), the fleet A/B update (commit on first boot, watchdog-forced rollback), the flash journal (data before the validating entry), the ROS 2 parameter set chain (validate without acting) and the lifecycle transition (fail and stay in the previous state) all follow it without naming it. The Mender page does not mention the watchdog; that the hardware watchdog forces the reboot when a new image hangs before committing is the researcher's gloss carried over from the fleet-updates concept. Sources agree; no conflict.

## Sources

- [MCUboot design: image slots, test and permanent swaps, revert](sources/embedded-firmware/mcuboot-design.md)
- [Mender A/B over-the-air updates with rollback; Protocol Buffers compatibility rules](sources/autonomous-edge-systems/protobuf-compat-and-mender-ota.md)
- [ROS 2 design: parameters, validation and rejection](sources/ros2-and-autonomy/design-ros2-actions-qos-names-and-parameters.md)
- [ROS 2 design: managed nodes and transition failure](sources/ros2-and-autonomy/design-ros2-time-lifecycle-and-realtime.md)
- [Zephyr non-volatile storage: the append-only settings journal](sources/embedded-firmware/zephyr-power-management-and-flash-storage.md)
