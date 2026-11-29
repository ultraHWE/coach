---
slug: fleet-updates-rollback-and-schema-evolution
name: "Fleet updates: A/B over-the-air with rollback and schema evolution on the bus"
subjects: [autonomous-edge-systems]
kind: mechanism
layer: black_box
state: unseen
confirmed: true
source_confidence: solid
is_a: []
part_of: []
requires: ["[[Reset and the boot chain]]", "[[The watchdog timer]]", "[[The global data space: data as the interface]]"]
causes: []
neighbour: ["[[QoS mismatch: incompatible profiles connect nothing and say nothing]]", "[[Zero trust between nodes: keys provisioned before deployment, mutual authentication, encrypted pub/sub]]", "[[Store-and-forward: durable sessions, local recording and telemetry that waits for the link]]"]
same_principle: []
analogy:
  - target: "[[A blue-green deployment with a health check and automatic rollback, plus backward-compatible API versioning]]"
    breaks_where: "the deployment pipeline can see the health check and flip the load balancer; a vehicle that bricks itself in the field has no pipeline watching, so the rollback decision must be made by the bootloader and the watchdog on the device, and the fleet may run two schema versions for weeks because half of it could not be reached"
criteria_version: 1
criteria:
  - id: c1
    slot: problem
    text: "States the two problems: an update that fails on a node in the field (power lost mid-write, a new image that boots but hangs, a driver that no longer matches the hardware) leaves a node that nobody can reach to fix, so the update must be unable to brick the node without any help from outside; and an update that changes the shape of the data on the bus reaches the fleet unevenly, since some nodes are out of contact for days, so for a long time old and new nodes must read each other's messages, and a change that one side cannot parse partitions the fleet as surely as a lost link."
    axes: {accuracy: 1, mechanism: 0.5}
    must_not: false
    source: sources/autonomous-edge-systems/protobuf-compat-and-mender-ota.md
    source_confidence: solid
    audience_variant: "a newcomer may say 'the vehicle must be able to undo a bad update by itself, and old and new vehicles must still understand each other'"
  - id: c2
    slot: mechanism
    text: "Explains the A/B scheme and why the commit is separate from the install: the device keeps two root filesystems, 'the client writes the new version to the inactive partition', checks its checksum and sets a bootloader flag so the next boot uses it; on that first boot the client, having confirmed the system works, commits by setting a second flag, and 'If the device reboots before the commit, the bootloader knows that something went wrong and will roll back to the previous version'; the reboot that triggers the rollback when the new image hangs is forced by the hardware watchdog, which the new image must kick only once it has proven itself, so the three parts (two slots, a bootloader that counts boot attempts, a watchdog nobody can disarm) together make a bad image self-correcting; mutable data lives in a separate partition because 'to be updatable, a filesystem needs to be stateless'."
    axes: {mechanism: 1, accuracy: 0.5}
    must_not: false
    source: sources/autonomous-edge-systems/protobuf-compat-and-mender-ota.md
    source_confidence: solid
  - id: c3
    slot: mechanism
    text: "Explains schema evolution on the bus with the Protocol Buffers rules as the instance: a message type is identified by numbered fields, so adding a field is safe because 'old binaries simply ignore the new field when parsing' and new code reads old messages with defaults, removing a field is safe if its number is reserved so that 'future users of your .proto can't accidentally reuse the number', changing a field's number or incompatible type is not safe, and proto3 'preserve[s] unknown fields' so that a relay with an old schema forwards new fields intact; DDS types and IDL carry the same idea with type compatibility rules, and the fleet rule that follows is additive-only changes during a rollout, a version carried in the data or the topic name, and removal only after every node is known to have updated."
    axes: {mechanism: 1, transfer: 0.5}
    must_not: false
    source: sources/autonomous-edge-systems/protobuf-compat-and-mender-ota.md
    source_confidence: solid
  - id: c4
    slot: limits
    text: "Gives the limits and the surrounding practice: an A/B scheme doubles storage and cannot protect against an update that is subtly wrong but boots and kicks (a planner that behaves badly), which only staged rollout to a few nodes with field observation catches; images and configuration must be signed and verified before install, since the update path is otherwise the easiest way into a node; configuration is treated as data on the bus with the same compatibility discipline as messages, so a node can take new parameters without a new image; and the delivery itself is store-and-forward, an image reaching a node by whatever link exists, verified, and applied at a moment the mission allows rather than on arrival."
    axes: {transfer: 1, accuracy: 0.5}
    must_not: false
    source: sources/autonomous-edge-systems/protobuf-compat-and-mender-ota.md
    source_confidence: solid
  - id: c5
    slot: connection
    text: "Connects it: the slot switch and the boot-attempt counter live in [[Reset and the boot chain]], and the forced reboot is [[The watchdog timer]]; the schema that must stay compatible is the contract of [[The global data space: data as the interface]], and a version that one side cannot read fails as silently as [[QoS mismatch: incompatible profiles connect nothing and say nothing]]; signed images are part of [[Zero trust between nodes: keys provisioned before deployment, mutual authentication, encrypted pub/sub]], and the image's journey to the node is [[Store-and-forward: durable sessions, local recording and telemetry that waits for the link]]."
    axes: {structure: 1, transfer: 0.5}
    must_not: false
    source: sources/autonomous-edge-systems/protobuf-compat-and-mender-ota.md
    source_confidence: solid
  - id: m1
    text: "'an update that passed its checksum and booted has succeeded, so the old image can be discarded at once'"
    axes: {accuracy: 1}
    must_not: true
    source: sources/autonomous-edge-systems/protobuf-compat-and-mender-ota.md
    source_confidence: solid
  - id: m2
    text: "'renaming or renumbering a field is harmless as long as the field type stays the same'"
    axes: {accuracy: 1}
    must_not: true
    source: sources/autonomous-edge-systems/protobuf-compat-and-mender-ota.md
    source_confidence: solid
sample_prompts:
  - lens: scenario
    text: "After a fleet-wide update, vehicles that were in the depot work perfectly, while the three that were on patrol come back reporting positions that the depot's new tracker displays in the wrong place by a constant offset. Give two hypotheses about the message schema change and the cheapest check for each."
  - lens: what_if
    text: "If a node's watchdog were disabled during updates to avoid resets while flashing, what new failure would the A/B scheme no longer recover from, and at which step would it occur?"
  - lens: why_not
    text: "Why not require every node in a fleet to be on the same software version before any of them may rejoin the bus, which avoids compatibility rules entirely?"
---

# Fleet updates: A/B over-the-air with rollback and schema evolution on the bus

**In one breath.** Updating a fleet means two things: an update must never brick a node nobody can reach, and old and new software must keep understanding each other's messages for weeks. A/B slots with automatic rollback solve the first; additive-only schema changes solve the second.

**Why it exists.** A failed update on a field node leaves a node nobody can reach to fix. And an update that changes the data on the bus reaches the fleet unevenly, because some nodes are out of contact for days. Until the last one updates, old and new nodes have to read each other. A change one side cannot parse splits the fleet as surely as a lost link.

**How it works.** The device has two slots. The new image is written to the inactive one, verified, and a flag tells the bootloader to try it next boot. On that first boot the new system has to commit. If the device reboots before the commit, the bootloader rolls back. What forces that reboot when the new image hangs is the hardware watchdog ([[The watchdog timer]]), which the new image kicks only once it has proven itself. Two slots, a bootloader that counts attempts ([[Reset and the boot chain]]), and a watchdog nobody can disarm make a bad image self-correcting. Mutable data sits on its own partition. On the bus, schemas follow the Protocol Buffers rules. Fields are numbered. Adding one is safe because old parsers ignore unknown fields. Removing one is safe if you reserve its number. Renumbering is not safe. Relays preserve unknown fields. So during a rollout: additive changes only, a version in the data, removal only once every node has updated.

**Where it breaks.** A/B cannot catch an update that boots fine but behaves badly; only a staged rollout does. Images must be signed, or the update path is the easiest way in ([[Zero trust between nodes: keys provisioned before deployment, mutual authentication, encrypted pub/sub]]). Configuration is data and needs the same discipline. And the image arrives by [[Store-and-forward: durable sessions, local recording and telemetry that waits for the link]], to be applied when the mission allows.

**Nearest thing you already know.** Blue-green deployment with health checks and backward-compatible API versioning. It stops at who is watching: no pipeline watches the vehicle, so the bootloader and watchdog decide the rollback on the device, and two schema versions may live side by side for weeks.

## Notes

Mender documentation and the proto3 guide are primary. The watchdog's role in A/B rollback is standard practice and is the researcher's gloss on the Mender text, stated as such in the source file. A schema one side cannot read fails as silently as [[QoS mismatch: incompatible profiles connect nothing and say nothing]]; the contract being protected is [[The global data space: data as the interface]].

## Sources

- [Protocol Buffers compatibility and Mender A/B updates](sources/autonomous-edge-systems/protobuf-compat-and-mender-ota.md)
