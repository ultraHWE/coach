---
slug: open-architectures-mosa-sosa-face-jaus
name: "Open architectures: MOSA, SOSA, FACE, JAUS and STANAG 4586 as interface standards for a many-vendor fleet"
subjects: [autonomous-edge-systems]
kind: definition
layer: black_box
state: unseen
confirmed: true
source_confidence: thin
is_a: []
part_of: []
requires: ["[[Service, protocol and interface]]", "[[Layering and abstraction]]"]
causes: []
neighbour: ["[[OSI as a reference, not an implementation]]", "[[Cursor on Target: what, when, where, with a stale time]]", "[[The data-centric mission platform pattern: entities, tasks and a mesh, with Lattice as the public example]]"]
same_principle: ["[[Layering and abstraction]]"]
analogy:
  - target: "[[Open API specifications and container standards: any vendor's service can be swapped if it honours the published interface]]"
    breaks_where: "a web API standard is a document anyone can read and a conformance test anyone can run; the defence standards also carry procurement law (data rights, who may verify conformance), hardware form factors and export rules, so conforming is a business decision as much as an engineering one, and the standard's owner is a consortium or a government, not the platform vendor"
criteria_version: 1
criteria:
  - id: c1
    slot: problem
    text: "States the problem the standards answer: a fleet is bought over decades from many vendors, and if each vehicle, sensor and ground station speaks only its maker's interfaces, every new element needs a bespoke integration, the buyer cannot replace one vendor's part with another's, and upgrades wait on the original maker; the statutory definition of the modular open systems approach names the cure, a design that 'employs a modular design that uses modular system interfaces' which 'comply with, if available and suitable, widely supported and consensus-based standards' so that components can 'be incrementally added, removed, or replaced throughout the life cycle'."
    axes: {accuracy: 1, mechanism: 0.5}
    must_not: false
    source: sources/autonomous-edge-systems/open-standards-mosa-sosa-face-jaus-stanag4586.md
    source_confidence: solid
    audience_variant: "a newcomer may say 'agree the plugs and the messages in public, so that any maker's part fits and the buyer is not locked to one supplier'"
  - id: c2
    slot: mechanism
    text: "Explains what each standard fixes and at which layer, as black boxes: FACE fixes a layered software architecture for avionics with standard interfaces between segments and a formal data language (Open UDDL, with 'measurements, units, reference frames, constraints, and conversions'), so a software component moves between computers; SOSA fixes 'architectural modules (containing functions and behaviors) with defined open interfaces' for sensor systems, down to electrical and mechanical form factors, so a sensor card from one vendor slots into another's chassis; JAUS fixes 'a component based message passing architecture that defines a data format' and 'a strictly defined message set' for unmanned systems (transport, core services such as discovery and liveness, mobility, manipulators), so a controller talks to any vehicle; and STANAG 4586 fixes the messages, the UDP transport and the levels of interoperability between a ground station and an unmanned aircraft, with a vehicle-specific module translating each maker's native interface, so one station flies many makers' aircraft."
    axes: {mechanism: 1, accuracy: 0.5}
    must_not: false
    source: sources/autonomous-edge-systems/open-standards-mosa-sosa-face-jaus-stanag4586.md
    source_confidence: thin
  - id: c3
    slot: mechanism
    text: "Explains why the interface, not the implementation, is what is standardised, and why that is the same move as a reference model: a standard that fixed how a vehicle must be built would freeze the technology, so these standards fix the shared boundary (the messages, their meaning, their timing, the connector) and leave the inside to each vendor, which is the service-and-interface split of a reference model, and conformance is tested at the boundary (a message set, a certified products registry) rather than by inspecting the implementation."
    axes: {mechanism: 1, transfer: 0.5}
    must_not: false
    source: sources/autonomous-edge-systems/open-standards-mosa-sosa-face-jaus-stanag4586.md
    source_confidence: thin
  - id: c4
    slot: limits
    text: "Gives the limits: a message-set standard like JAUS or STANAG 4586 defines commands and status between a controller and a vehicle, which fits remote and supervised control well and intent-based tasking across a replicated model poorly, so the data-centric platforms sit above or beside them and claim conformance to open principles while owning their own schema; the standards lag the field, since consensus takes years and the old JAUS reference architecture 'is no longer being maintained'; and a standard interface at one layer does not make two systems interoperate at the next (the same message with different coordinate frames, units or timing assumptions), which is why the data-model standards (UDDL) exist alongside the message standards and why integration testing is never removed by conformance."
    axes: {transfer: 1, accuracy: 0.5}
    must_not: false
    source: sources/autonomous-edge-systems/open-standards-mosa-sosa-face-jaus-stanag4586.md
    source_confidence: thin
  - id: c5
    slot: connection
    text: "Connects it and names the shared principle: the standards fix the interface and leave the implementation free, which is [[Service, protocol and interface]] and the same choice as [[OSI as a reference, not an implementation]]; each standard sits at a layer and depends on the ones below being agreed, the principle of [[Layering and abstraction]]; the simplest lingua franca for position reports is [[Cursor on Target: what, when, where, with a stale time]], and the tension between a vendor-owned replicated model and an open message set is the one in [[The data-centric mission platform pattern: entities, tasks and a mesh, with Lattice as the public example]]."
    axes: {structure: 1, transfer: 1}
    must_not: false
    source: sources/autonomous-edge-systems/open-standards-mosa-sosa-face-jaus-stanag4586.md
    source_confidence: thin
  - id: m1
    text: "'two systems that both conform to the same open standard will interoperate without integration work'"
    axes: {accuracy: 1}
    must_not: true
    source: sources/autonomous-edge-systems/open-standards-mosa-sosa-face-jaus-stanag4586.md
    source_confidence: thin
  - id: m2
    text: "'an open architecture standard specifies how the vehicle's software must be implemented'"
    axes: {accuracy: 1}
    must_not: true
    source: sources/autonomous-edge-systems/open-standards-mosa-sosa-face-jaus-stanag4586.md
    source_confidence: solid
sample_prompts:
  - lens: scenario
    text: "A ground station certified against one interoperability standard controls a new vendor's aircraft for the first time; takeoff and waypoint flight work, but the camera gimbal responds in the wrong direction and the altitude displayed is off by a constant. Explain what the standard did and did not fix, and where the two errors most likely live."
  - lens: what_if
    text: "If a buyer required every fleet element to conform to a single message-set standard and nothing else, what kinds of capability would be easy to add and which kinds would the standard not know how to express?"
  - lens: why_not
    text: "Why not let the fleet's platform vendor publish its SDK and call that the open architecture, since anyone can integrate against it?"
---

# Open architectures: MOSA, SOSA, FACE, JAUS and STANAG 4586 as interface standards for a many-vendor fleet

**In one breath.** These are the defence world's interface standards: agree where the boundaries are and what crosses them, so any vendor's box can be added or swapped. Each one fixes a boundary at a different layer.

**Why it exists.** A fleet is bought over decades from many vendors. If each element speaks only its maker's interfaces, every addition is bespoke, no part can be replaced, and upgrades wait on the original maker. The modular open systems approach, MOSA, is written into US law to stop that. It requires modular interfaces that follow widely supported, consensus-based standards, so components can be added, removed or replaced over the life of the system.

**How it works.** Each standard owns a boundary. FACE defines a layered avionics software architecture with a formal data language. SOSA defines sensor modules with open interfaces, all the way down to form factor. JAUS is a message-passing architecture and message set for unmanned systems. STANAG 4586 covers the messages, transport and interoperability levels between a ground station and an unmanned aircraft, with a vehicle-specific module translating each maker's native interface. All of them standardise the interface, leave the implementation free, and test at the boundary. That is the move of a reference model, [[Layering and abstraction]] applied to procurement, built on the split between [[Service, protocol and interface]].

**Where it breaks.** Message-set standards fit remote and supervised control better than intent-based tasking over a replicated model. They lag the field. And passing at one boundary does not guarantee the next layer up interoperates: frames, units and timing can still disagree. That is why data-model standards such as [[Cursor on Target: what, when, where, with a stale time]] and plain integration testing are still needed, and why vendor platforms like [[The data-centric mission platform pattern: entities, tasks and a mesh, with Lattice as the public example]] are a lock-in worry.

**Nearest thing you already know.** Open API specifications and container standards: any vendor's service can be swapped if it honours the published interface. The analogy stops at ownership. The defence standards also carry procurement law, hardware form factors and export rules, and they are owned by consortia or governments, not by the platform vendor.

## Notes

The statute is 10 U.S.C. 4401 (primary); SOSA and FACE from The Open Group's pages (overview level); JAUS from Wikipedia; STANAG 4586's levels from a vendor explainer because NATO's own documents could not be fetched as text. Hence `thin` overall. Compare [[OSI as a reference, not an implementation]].

## Sources

- [10 U.S.C. 4401, SOSA, FACE, JAUS, STANAG 4586](sources/autonomous-edge-systems/open-standards-mosa-sosa-face-jaus-stanag4586.md)
