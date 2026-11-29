---
subject: autonomous-edge-systems
date: '2026-10-13'
trigger: add-subject
decisions:
- kind: concept
  what: assume-disconnection-local-authority-global-intent
  decision: approved
  note: new principle concept, concepts/assume-disconnection-local-authority-global-intent.md (thin); 6 criteria
- kind: concept
  what: autonomy-levels-and-the-on-board-loop
  decision: approved
  note: new definition concept, concepts/autonomy-levels-and-the-on-board-loop.md (thin); 7 criteria
- kind: concept
  what: brokered-vs-brokerless-pubsub
  decision: approved
  note: new trade_off concept, concepts/brokered-vs-brokerless-pubsub.md (solid); 7 criteria
- kind: concept
  what: cap-for-a-fleet-that-must-act-now
  decision: approved
  note: new trade_off concept, concepts/cap-for-a-fleet-that-must-act-now.md (solid); 7 criteria
- kind: concept
  what: crdts-and-ordering-under-partition
  decision: approved
  note: new mechanism concept, concepts/crdts-and-ordering-under-partition.md (solid); 7 criteria
- kind: concept
  what: cursor-on-target-and-tak
  decision: approved
  note: new protocol concept, concepts/cursor-on-target-and-tak.md (thin); 7 criteria
- kind: concept
  what: data-centric-mission-platform
  decision: approved
  note: new definition concept, concepts/data-centric-mission-platform.md (thin); 7 criteria
- kind: concept
  what: ddil-environment-and-the-edge-cloud-split
  decision: approved
  note: new definition concept, concepts/ddil-environment-and-the-edge-cloud-split.md (conflicting); 7 criteria
- kind: concept
  what: decouple-by-data-not-by-calls
  decision: approved
  note: new principle concept, concepts/decouple-by-data-not-by-calls.md (solid); 7 criteria
- kind: concept
  what: delay-tolerant-networking-and-why-tcp-fails-there
  decision: approved
  note: new protocol concept, concepts/delay-tolerant-networking-and-why-tcp-fails-there.md (solid); 7 criteria
- kind: concept
  what: delivery-semantics-ordering-and-backpressure
  decision: approved
  note: new mechanism concept, concepts/delivery-semantics-ordering-and-backpressure.md (solid); 7 criteria
- kind: concept
  what: discovery-without-a-registry
  decision: approved
  note: new mechanism concept, concepts/discovery-without-a-registry.md (solid); 7 criteria
- kind: concept
  what: entities-tracks-and-the-common-operating-picture
  decision: approved
  note: new data_structure concept, concepts/entities-tracks-and-the-common-operating-picture.md (thin); 7 criteria
- kind: concept
  what: fail-safe-fail-operational-and-runtime-assurance
  decision: approved
  note: new trade_off concept, concepts/fail-safe-fail-operational-and-runtime-assurance.md (thin); 7 criteria
- kind: concept
  what: fleet-time-sync-ptp-holdover-and-drift
  decision: approved
  note: new mechanism concept, concepts/fleet-time-sync-ptp-holdover-and-drift.md (thin); 7 criteria
- kind: concept
  what: fleet-updates-rollback-and-schema-evolution
  decision: approved
  note: new mechanism concept, concepts/fleet-updates-rollback-and-schema-evolution.md (solid); 7 criteria
- kind: concept
  what: global-data-space
  decision: approved
  note: new definition concept, concepts/global-data-space.md (solid); 7 criteria
- kind: concept
  what: gnss-denial-and-dead-reckoning
  decision: approved
  note: new failure_mode concept, concepts/gnss-denial-and-dead-reckoning.md (thin); 7 criteria
- kind: concept
  what: intent-based-tasking
  decision: approved
  note: new design_pattern concept, concepts/intent-based-tasking.md (thin); 6 criteria
- kind: concept
  what: keyed-instances-late-joiners-and-durability
  decision: approved
  note: new data_structure concept, concepts/keyed-instances-late-joiners-and-durability.md (solid); 7 criteria
- kind: concept
  what: loss-of-link-behaviours
  decision: approved
  note: new mechanism concept, concepts/loss-of-link-behaviours.md (solid); 7 criteria
- kind: concept
  what: multi-hop-mesh-and-manet-routing
  decision: approved
  note: new mechanism concept, concepts/multi-hop-mesh-and-manet-routing.md (solid); 7 criteria
- kind: concept
  what: open-architectures-mosa-sosa-face-jaus
  decision: approved
  note: new definition concept, concepts/open-architectures-mosa-sosa-face-jaus.md (thin); 7 criteria
- kind: concept
  what: perception-at-the-edge
  decision: approved
  note: new mechanism concept, concepts/perception-at-the-edge.md (solid); 7 criteria
- kind: concept
  what: publish-subscribe-decoupling
  decision: approved
  note: new design_pattern concept, concepts/publish-subscribe-decoupling.md (solid); 6 criteria
- kind: concept
  what: qos-mismatch-silent-no-match
  decision: approved
  note: new failure_mode concept, concepts/qos-mismatch-silent-no-match.md (solid); 7 criteria
- kind: concept
  what: split-brain-across-a-partitioned-fleet
  decision: approved
  note: new failure_mode concept, concepts/split-brain-across-a-partitioned-fleet.md (solid); 7 criteria
- kind: concept
  what: stale-world-state-acted-on-as-fresh
  decision: approved
  note: new failure_mode concept, concepts/stale-world-state-acted-on-as-fresh.md (solid); 7 criteria
- kind: concept
  what: store-and-forward-and-deferred-telemetry
  decision: approved
  note: new mechanism concept, concepts/store-and-forward-and-deferred-telemetry.md (solid); 6 criteria
- kind: concept
  what: zero-trust-between-nodes
  decision: approved
  note: new design_pattern concept, concepts/zero-trust-between-nodes.md (solid); 7 criteria
- kind: link
  what: 'aes-001: assume-disconnection-local-authority-global-intent -> ddil-environment-and-the-edge-cloud-split (requires)'
  decision: approved
  note: the principle is a response to the environment; one must know that disconnection is the normal condition before the
    placement of authority makes sense
- kind: link
  what: 'aes-002: assume-disconnection-local-authority-global-intent -> intent-based-tasking (neighbour)'
  decision: approved
  note: intent tasking is the operational form of carrying global intent to a node that holds local authority
- kind: link
  what: 'aes-003: assume-disconnection-local-authority-global-intent -> loss-of-link-behaviours (neighbour)'
  decision: approved
  note: the moment the principle is exercised is the moment the node decides it is alone
- kind: link
  what: 'aes-004: assume-disconnection-local-authority-global-intent -> cap-for-a-fleet-that-must-act-now (neighbour)'
  decision: approved
  note: CAP states the consistency price of acting locally under partition
- kind: link
  what: 'aes-005: assume-disconnection-local-authority-global-intent -> end-to-end-vs-hop-by-hop (same_principle)'
  decision: approved
  note: 'both place the state a function needs at the point that must survive the failure of everything between: hosts for
    reliability, nodes for authority; principle end-to-end-vs-hop-by-hop'
- kind: link
  what: 'aes-006: autonomy-levels-and-the-on-board-loop -> feedback-control-stability (requires)'
  decision: approved
  note: the sense-decide-act loop is a feedback loop; the learner needs the loop vocabulary (measure, compare, act, delay
    inside the loop) before the levels mean anything
- kind: link
  what: 'aes-007: autonomy-levels-and-the-on-board-loop -> watchdog-timer (neighbour)'
  decision: approved
  note: supervision of a loop that may hang, applied to a whole machine instead of a program
- kind: link
  what: 'aes-008: autonomy-levels-and-the-on-board-loop -> intent-based-tasking (neighbour)'
  decision: approved
  note: the interface the higher levels expose to the operator
- kind: link
  what: 'aes-009: autonomy-levels-and-the-on-board-loop -> fail-safe-fail-operational-and-runtime-assurance (neighbour)'
  decision: approved
  note: the minimal-risk fallback that defines the higher levels is where assurance begins
- kind: link
  what: 'aes-010: brokered-vs-brokerless-pubsub -> publish-subscribe-decoupling (requires)'
  decision: approved
  note: the trade-off is about how the pub/sub pattern is realised; the pattern comes first
- kind: link
  what: 'aes-011: brokered-vs-brokerless-pubsub -> end-systems-and-relay-systems (requires)'
  decision: approved
  note: a broker is a relay system; the end/relay distinction is what the trade-off turns on
- kind: link
  what: 'aes-012: brokered-vs-brokerless-pubsub -> end-to-end-vs-hop-by-hop (neighbour)'
  decision: approved
  note: keeping the state that matters in the ends rather than in the relay is the same argument
- kind: link
  what: 'aes-013: brokered-vs-brokerless-pubsub -> discovery-without-a-registry (neighbour)'
  decision: approved
  note: the first function a brokerless design must add
- kind: link
  what: 'aes-014: brokered-vs-brokerless-pubsub -> global-data-space (neighbour)'
  decision: approved
  note: the model that lets peers share state without a relay holding it
- kind: link
  what: 'aes-015: cap-for-a-fleet-that-must-act-now -> ddil-environment-and-the-edge-cloud-split (requires)'
  decision: approved
  note: partition is routine only because of DDIL; the restatement depends on that
- kind: link
  what: 'aes-016: cap-for-a-fleet-that-must-act-now -> assume-disconnection-local-authority-global-intent (neighbour)'
  decision: approved
  note: the principle the trade-off justifies
- kind: link
  what: 'aes-017: cap-for-a-fleet-that-must-act-now -> loss-of-link-behaviours (neighbour)'
  decision: approved
  note: entering partition mode is the loss-of-link decision
- kind: link
  what: 'aes-018: cap-for-a-fleet-that-must-act-now -> split-brain-across-a-partitioned-fleet (neighbour)'
  decision: approved
  note: the failure when the sorting of operations is wrong
- kind: link
  what: 'aes-019: crdts-and-ordering-under-partition -> cap-for-a-fleet-that-must-act-now (requires)'
  decision: approved
  note: CRDTs are the mechanism for the availability side; one chooses that side first
- kind: link
  what: 'aes-020: crdts-and-ordering-under-partition -> fleet-time-sync-ptp-holdover-and-drift (neighbour)'
  decision: approved
  note: the physical clock that a hybrid logical clock leans on
- kind: link
  what: 'aes-021: crdts-and-ordering-under-partition -> keyed-instances-late-joiners-and-durability (neighbour)'
  decision: approved
  note: the latest-value table on the bus is a last-writer-wins register per instance
- kind: link
  what: 'aes-022: crdts-and-ordering-under-partition -> split-brain-across-a-partitioned-fleet (neighbour)'
  decision: approved
  note: the failure CRDTs prevent for commuting data and cannot prevent for the rest
- kind: link
  what: 'aes-023: cursor-on-target-and-tak -> udp-datagram-service (requires)'
  decision: approved
  note: a CoT event is a self-contained datagram sent over UDP multicast when no server exists
- kind: link
  what: 'aes-024: cursor-on-target-and-tak -> publish-subscribe-decoupling (requires)'
  decision: approved
  note: events are published to anyone listening, not sent to a recipient
- kind: link
  what: 'aes-025: cursor-on-target-and-tak -> entities-tracks-and-the-common-operating-picture (neighbour)'
  decision: approved
  note: CoT is the minimal form of the entity record
- kind: link
  what: 'aes-026: cursor-on-target-and-tak -> open-architectures-mosa-sosa-face-jaus (neighbour)'
  decision: approved
  note: the smallest of the interoperability standards
- kind: link
  what: 'aes-027: cursor-on-target-and-tak -> stale-world-state-acted-on-as-fresh (neighbour)'
  decision: approved
  note: the stale attribute is bounded staleness made explicit in the message
- kind: link
  what: 'aes-028: data-centric-mission-platform -> entities-tracks-and-the-common-operating-picture (requires)'
  decision: approved
  note: the entity is the platform's state record
- kind: link
  what: 'aes-029: data-centric-mission-platform -> intent-based-tasking (requires)'
  decision: approved
  note: the task is the platform's action record
- kind: link
  what: 'aes-030: data-centric-mission-platform -> global-data-space (requires)'
  decision: approved
  note: data as the contract is what the platform generalises
- kind: link
  what: 'aes-031: data-centric-mission-platform -> open-architectures-mosa-sosa-face-jaus (neighbour)'
  decision: approved
  note: 'tension over who owns the schema: a vendor platform against consensus standards'
- kind: link
  what: 'aes-032: data-centric-mission-platform -> multi-hop-mesh-and-manet-routing (neighbour)'
  decision: approved
  note: the network the platform's mesh is carried over
- kind: link
  what: 'aes-033: data-centric-mission-platform -> assume-disconnection-local-authority-global-intent (neighbour)'
  decision: approved
  note: the vendor's stated local-first principle is this principle
- kind: link
  what: 'aes-034: ddil-environment-and-the-edge-cloud-split -> link-budget (requires)'
  decision: approved
  note: denied, degraded and intermittent are one link margin at different values; the budget is the physics behind the words
- kind: link
  what: 'aes-035: ddil-environment-and-the-edge-cloud-split -> timeout-as-the-failure-detector (neighbour)'
  decision: approved
  note: the node learns the link is gone only by a deadline passing
- kind: link
  what: 'aes-036: ddil-environment-and-the-edge-cloud-split -> multi-hop-mesh-and-manet-routing (neighbour)'
  decision: approved
  note: the network that survives DDIL
- kind: link
  what: 'aes-037: ddil-environment-and-the-edge-cloud-split -> store-and-forward-and-deferred-telemetry (neighbour)'
  decision: approved
  note: what cannot be sent now is held
- kind: link
  what: 'aes-038: decouple-by-data-not-by-calls -> global-data-space (requires)'
  decision: approved
  note: the principle is abstracted from the data-centric model; the model is its concrete case
- kind: link
  what: 'aes-039: decouple-by-data-not-by-calls -> connection-mode-vs-connectionless (neighbour)'
  decision: approved
  note: the datagram is the transport-level form of a fact that needs no partner at an instant
- kind: link
  what: 'aes-040: decouple-by-data-not-by-calls -> can-bus (neighbour)'
  decision: approved
  note: a CAN frame is addressed by its content, not a destination; the principle in hardware
- kind: link
  what: 'aes-041: decouple-by-data-not-by-calls -> assume-disconnection-local-authority-global-intent (neighbour)'
  decision: approved
  note: the data-side twin of the control-side principle
- kind: link
  what: 'aes-042: decouple-by-data-not-by-calls -> publish-subscribe-decoupling (neighbour)'
  decision: approved
  note: the pattern the principle motivates
- kind: link
  what: 'aes-043: delay-tolerant-networking-and-why-tcp-fails-there -> multi-hop-mesh-and-manet-routing (requires)'
  decision: approved
  note: the bundle layer sits above the mesh and handles the case where it has no path
- kind: link
  what: 'aes-044: delay-tolerant-networking-and-why-tcp-fails-there -> congestion-control-slow-start-aimd (requires)'
  decision: approved
  note: why TCP halves its rate on radio loss is needed to see why it fails there
- kind: link
  what: 'aes-045: delay-tolerant-networking-and-why-tcp-fails-there -> retransmission-timeout (requires)'
  decision: approved
  note: the timer estimated from an unstable round trip is one of TCP's three failures on these links
- kind: link
  what: 'aes-046: delay-tolerant-networking-and-why-tcp-fails-there -> loss-as-congestion-signal (neighbour)'
  decision: approved
  note: the misread of radio loss as congestion
- kind: link
  what: 'aes-047: delay-tolerant-networking-and-why-tcp-fails-there -> tcp-vs-udp-choice (neighbour)'
  decision: approved
  note: the same choice, which leans to UDP under a bus on these links
- kind: link
  what: 'aes-048: delay-tolerant-networking-and-why-tcp-fails-there -> store-and-forward-and-deferred-telemetry (neighbour)'
  decision: approved
  note: the bundle layer is the network form of store-and-forward
- kind: link
  what: 'aes-049: delay-tolerant-networking-and-why-tcp-fails-there -> end-to-end-vs-hop-by-hop (same_principle)'
  decision: approved
  note: custody transfer is hop-by-hop recovery chosen because the links are bad enough, the case the principle reserves for
    it; principle end-to-end-vs-hop-by-hop
- kind: link
  what: 'aes-050: delivery-semantics-ordering-and-backpressure -> publish-subscribe-decoupling (requires)'
  decision: approved
  note: the promises are what the pattern cannot give for free
- kind: link
  what: 'aes-051: delivery-semantics-ordering-and-backpressure -> sequence-numbers-and-acknowledgements (requires)'
  decision: approved
  note: identifiers and acknowledgements are the machinery of at-least-once, lifted into the message layer
- kind: link
  what: 'aes-052: delivery-semantics-ordering-and-backpressure -> sliding-window-flow-control (requires)'
  decision: approved
  note: receive limits are flow control rebuilt where pub/sub removed the back channel
- kind: link
  what: 'aes-053: delivery-semantics-ordering-and-backpressure -> head-of-line-blocking (neighbour)'
  decision: approved
  note: reliable in-order delivery stalls every later sample behind one lost packet
- kind: link
  what: 'aes-054: delivery-semantics-ordering-and-backpressure -> store-and-forward-and-deferred-telemetry (neighbour)'
  decision: approved
  note: holding messages for an absent receiver
- kind: link
  what: 'aes-055: delivery-semantics-ordering-and-backpressure -> qos-mismatch-silent-no-match (neighbour)'
  decision: approved
  note: the two sides asking for different levels and silently never matching
- kind: link
  what: 'aes-056: discovery-without-a-registry -> publish-subscribe-decoupling (requires)'
  decision: approved
  note: discovery exists to match publishers and subscribers that do not know each other
- kind: link
  what: 'aes-057: discovery-without-a-registry -> timeout-as-the-failure-detector (requires)'
  decision: approved
  note: a peer's presence is a lease; its removal is a timeout
- kind: link
  what: 'aes-058: discovery-without-a-registry -> usb-host-device-and-enumeration (neighbour)'
  decision: approved
  note: 'the contrast: host-centred enumeration against peer-centred discovery'
- kind: link
  what: 'aes-059: discovery-without-a-registry -> brokered-vs-brokerless-pubsub (neighbour)'
  decision: approved
  note: the function the brokerless side must supply first
- kind: link
  what: 'aes-060: discovery-without-a-registry -> multi-hop-mesh-and-manet-routing (neighbour)'
  decision: approved
  note: multicast discovery works only if the mesh forwards multicast
- kind: link
  what: 'aes-061: entities-tracks-and-the-common-operating-picture -> keyed-instances-late-joiners-and-durability (requires)'
  decision: approved
  note: an entity is a keyed instance with lifecycle
- kind: link
  what: 'aes-062: entities-tracks-and-the-common-operating-picture -> cursor-on-target-and-tak (neighbour)'
  decision: approved
  note: the minimal cross-vendor form of a track
- kind: link
  what: 'aes-063: entities-tracks-and-the-common-operating-picture -> stale-world-state-acted-on-as-fresh (neighbour)'
  decision: approved
  note: why every entity carries an expiry
- kind: link
  what: 'aes-064: entities-tracks-and-the-common-operating-picture -> data-centric-mission-platform (neighbour)'
  decision: approved
  note: the platform built around entities and tasks
- kind: link
  what: 'aes-065: fail-safe-fail-operational-and-runtime-assurance -> autonomy-levels-and-the-on-board-loop (requires)'
  decision: approved
  note: which fallback applies depends on the level and its operating domain
- kind: link
  what: 'aes-066: fail-safe-fail-operational-and-runtime-assurance -> loss-of-link-behaviours (requires)'
  decision: approved
  note: the commonest trigger of a fallback in a fleet is a lost link
- kind: link
  what: 'aes-067: fail-safe-fail-operational-and-runtime-assurance -> watchdog-timer (requires)'
  decision: approved
  note: the on-chip ancestor of the monitor; fleet health monitoring is its escalation
- kind: link
  what: 'aes-068: fail-safe-fail-operational-and-runtime-assurance -> intent-based-tasking (neighbour)'
  decision: approved
  note: the constraints the safety controller enforces arrive with the task
- kind: link
  what: 'aes-069: fail-safe-fail-operational-and-runtime-assurance -> perception-at-the-edge (neighbour)'
  decision: approved
  note: the unverifiable primary controller is often a learned perception stack
- kind: link
  what: 'aes-070: fail-safe-fail-operational-and-runtime-assurance -> fleet-updates-rollback-and-schema-evolution (neighbour)'
  decision: approved
  note: rollback of a bad image is the same shape applied to software
- kind: link
  what: 'aes-071: fleet-time-sync-ptp-holdover-and-drift -> mcu-clocks-and-pll (requires)'
  decision: approved
  note: the disciplined oscillator and the PLL-style steering loop
- kind: link
  what: 'aes-072: fleet-time-sync-ptp-holdover-and-drift -> gnss-denial-and-dead-reckoning (neighbour)'
  decision: approved
  note: the usual reference is the signal lost there
- kind: link
  what: 'aes-073: fleet-time-sync-ptp-holdover-and-drift -> stale-world-state-acted-on-as-fresh (neighbour)'
  decision: approved
  note: skew makes tracks jump and fresh facts look stale
- kind: link
  what: 'aes-074: fleet-time-sync-ptp-holdover-and-drift -> crdts-and-ordering-under-partition (neighbour)'
  decision: approved
  note: the escape from absolute time is a hybrid logical clock
- kind: link
  what: 'aes-075: fleet-time-sync-ptp-holdover-and-drift -> propagation-delay-against-the-unit-time (same_principle)'
  decision: approved
  note: whether path delay can be ignored or must be measured and subtracted is the ratio of that delay to the precision required;
    principle propagation-delay-against-the-unit-time
- kind: link
  what: 'aes-076: fleet-updates-rollback-and-schema-evolution -> reset-and-boot-chain (requires)'
  decision: approved
  note: the slot switch and boot-attempt counter live in the bootloader
- kind: link
  what: 'aes-077: fleet-updates-rollback-and-schema-evolution -> watchdog-timer (requires)'
  decision: approved
  note: the forced reboot that triggers rollback when the new image hangs
- kind: link
  what: 'aes-078: fleet-updates-rollback-and-schema-evolution -> global-data-space (requires)'
  decision: approved
  note: the schema that must stay compatible is the bus's contract
- kind: link
  what: 'aes-079: fleet-updates-rollback-and-schema-evolution -> qos-mismatch-silent-no-match (neighbour)'
  decision: approved
  note: a version one side cannot read fails as silently as a QoS no-match
- kind: link
  what: 'aes-080: fleet-updates-rollback-and-schema-evolution -> zero-trust-between-nodes (neighbour)'
  decision: approved
  note: signed images close the update attack surface
- kind: link
  what: 'aes-081: fleet-updates-rollback-and-schema-evolution -> store-and-forward-and-deferred-telemetry (neighbour)'
  decision: approved
  note: the image reaches the node by store-and-forward
- kind: link
  what: 'aes-082: global-data-space -> publish-subscribe-decoupling (requires)'
  decision: approved
  note: the data-centric model is built on the pub/sub pattern
- kind: link
  what: 'aes-083: global-data-space -> can-bus (neighbour)'
  decision: approved
  note: a CAN frame is addressed by its content identifier; the same idea in hardware
- kind: link
  what: 'aes-084: global-data-space -> keyed-instances-late-joiners-and-durability (neighbour)'
  decision: approved
  note: the unit of state in the space
- kind: link
  what: 'aes-085: global-data-space -> decouple-by-data-not-by-calls (neighbour)'
  decision: approved
  note: the principle the model embodies
- kind: link
  what: 'aes-086: global-data-space -> brokered-vs-brokerless-pubsub (neighbour)'
  decision: approved
  note: the model is naturally brokerless
- kind: link
  what: 'aes-087: gnss-denial-and-dead-reckoning -> fleet-time-sync-ptp-holdover-and-drift (requires)'
  decision: approved
  note: losing the signal also starts the clock's holdover; the drift budget idea is shared
- kind: link
  what: 'aes-088: gnss-denial-and-dead-reckoning -> fuel-gauging (neighbour)'
  decision: approved
  note: 'integrate a rate and correct with an occasional absolute fix: coulomb counting with OCV correction has the same estimator
    shape as inertial navigation with GNSS fixes'
- kind: link
  what: 'aes-089: gnss-denial-and-dead-reckoning -> entities-tracks-and-the-common-operating-picture (neighbour)'
  decision: approved
  note: uncertainty and provenance of a position report live in the entity record
- kind: link
  what: 'aes-090: gnss-denial-and-dead-reckoning -> zero-trust-between-nodes (neighbour)'
  decision: approved
  note: a spoofed input is an attack surface the bus's authentication cannot close
- kind: link
  what: 'aes-091: intent-based-tasking -> autonomy-levels-and-the-on-board-loop (requires)'
  decision: approved
  note: the pattern presupposes a level at which the node plans
- kind: link
  what: 'aes-092: intent-based-tasking -> assume-disconnection-local-authority-global-intent (neighbour)'
  decision: approved
  note: the operational face of the principle
- kind: link
  what: 'aes-093: intent-based-tasking -> data-centric-mission-platform (neighbour)'
  decision: approved
  note: the task is one of the platform's two record types
- kind: link
  what: 'aes-094: keyed-instances-late-joiners-and-durability -> global-data-space (requires)'
  decision: approved
  note: instances are the rows of the space
- kind: link
  what: 'aes-095: keyed-instances-late-joiners-and-durability -> bus-arbitration-as-distributed-priority (neighbour)'
  decision: approved
  note: exclusive ownership by strength is a priority carried in the message rather than a central arbiter
- kind: link
  what: 'aes-096: keyed-instances-late-joiners-and-durability -> entities-tracks-and-the-common-operating-picture (neighbour)'
  decision: approved
  note: entities are keyed instances with provenance and expiry
- kind: link
  what: 'aes-097: keyed-instances-late-joiners-and-durability -> store-and-forward-and-deferred-telemetry (neighbour)'
  decision: approved
  note: durability is the latest-value form of holding
- kind: link
  what: 'aes-098: loss-of-link-behaviours -> ddil-environment-and-the-edge-cloud-split (requires)'
  decision: approved
  note: the environment that makes the decision routine
- kind: link
  what: 'aes-099: loss-of-link-behaviours -> timeout-as-the-failure-detector (requires)'
  decision: approved
  note: the detector is the principle applied to a link
- kind: link
  what: 'aes-100: loss-of-link-behaviours -> watchdog-timer (neighbour)'
  decision: approved
  note: the on-chip form of the detector
- kind: link
  what: 'aes-101: loss-of-link-behaviours -> fail-safe-fail-operational-and-runtime-assurance (neighbour)'
  decision: approved
  note: the fail-safe branch of the behaviour menu
- kind: link
  what: 'aes-102: loss-of-link-behaviours -> split-brain-across-a-partitioned-fleet (neighbour)'
  decision: approved
  note: both sides continuing on their own view
- kind: link
  what: 'aes-103: multi-hop-mesh-and-manet-routing -> routing-and-relaying (requires)'
  decision: approved
  note: routing with every end system also a relay
- kind: link
  what: 'aes-104: multi-hop-mesh-and-manet-routing -> link-budget (requires)'
  decision: approved
  note: a link exists while the margin holds; mobility changes it by the second
- kind: link
  what: 'aes-105: multi-hop-mesh-and-manet-routing -> ddil-environment-and-the-edge-cloud-split (neighbour)'
  decision: approved
  note: the network that makes DDIL survivable rather than fatal
- kind: link
  what: 'aes-106: multi-hop-mesh-and-manet-routing -> discovery-without-a-registry (neighbour)'
  decision: approved
  note: whether the mesh carries multicast decides what discovery can use
- kind: link
  what: 'aes-107: multi-hop-mesh-and-manet-routing -> delay-tolerant-networking-and-why-tcp-fails-there (neighbour)'
  decision: approved
  note: when no path exists at all, the next layer
- kind: link
  what: 'aes-108: open-architectures-mosa-sosa-face-jaus -> service-protocol-interface (requires)'
  decision: approved
  note: the standards fix the interface and leave the implementation; the three-way distinction is needed to see what is fixed
- kind: link
  what: 'aes-109: open-architectures-mosa-sosa-face-jaus -> layering-and-abstraction (requires)'
  decision: approved
  note: each standard sits at a layer and depends on the ones below being agreed
- kind: link
  what: 'aes-110: open-architectures-mosa-sosa-face-jaus -> osi-as-reference-not-implementation (neighbour)'
  decision: approved
  note: 'the same choice: a reference at the boundary, not an implementation'
- kind: link
  what: 'aes-111: open-architectures-mosa-sosa-face-jaus -> cursor-on-target-and-tak (neighbour)'
  decision: approved
  note: the simplest lingua franca for position reports
- kind: link
  what: 'aes-112: open-architectures-mosa-sosa-face-jaus -> data-centric-mission-platform (neighbour)'
  decision: approved
  note: the tension between a vendor-owned replicated model and an open message set
- kind: link
  what: 'aes-113: open-architectures-mosa-sosa-face-jaus -> layering-and-abstraction (same_principle)'
  decision: approved
  note: modular interfaces at defined boundaries with free implementation inside is the layering principle applied to procurement;
    principle layering-and-abstraction
- kind: link
  what: 'aes-114: perception-at-the-edge -> hailo-15h-and-npu-accelerators (requires)'
  decision: approved
  note: the dedicated accelerator the compiled model targets
- kind: link
  what: 'aes-115: perception-at-the-edge -> jetson-orin-nx-module (requires)'
  decision: approved
  note: the GPU-based module that TensorRT engines are built for
- kind: link
  what: 'aes-116: perception-at-the-edge -> ddil-environment-and-the-edge-cloud-split (requires)'
  decision: approved
  note: the reason the pixels stay on the device
- kind: link
  what: 'aes-117: perception-at-the-edge -> power-performance-trade-off (neighbour)'
  decision: approved
  note: the accelerator's throughput at a power budget bounds the model
- kind: link
  what: 'aes-118: perception-at-the-edge -> choosing-mcu-mpu-accelerator (neighbour)'
  decision: approved
  note: the platform choice that decides which toolchain applies
- kind: link
  what: 'aes-119: perception-at-the-edge -> entities-tracks-and-the-common-operating-picture (neighbour)'
  decision: approved
  note: a detection becomes a track record
- kind: link
  what: 'aes-120: perception-at-the-edge -> budget-and-margin-principle (same_principle)'
  decision: approved
  note: frame period minus capture, pre- and post-processing and publication, with thermal margin, is what the model may take;
    principle budget-and-margin-principle
- kind: link
  what: 'aes-121: publish-subscribe-decoupling -> layering-and-abstraction (requires)'
  decision: approved
  note: the pattern is an abstraction above the transport that hides where the partner is
- kind: link
  what: 'aes-122: publish-subscribe-decoupling -> ports-and-demultiplexing (neighbour)'
  decision: approved
  note: a topic is a demultiplexing key chosen by meaning rather than endpoint
- kind: link
  what: 'aes-123: publish-subscribe-decoupling -> brokered-vs-brokerless-pubsub (neighbour)'
  decision: approved
  note: whether a relay sits between the parties
- kind: link
  what: 'aes-124: publish-subscribe-decoupling -> delivery-semantics-ordering-and-backpressure (neighbour)'
  decision: approved
  note: what delivery promises can be kept across it
- kind: link
  what: 'aes-125: qos-mismatch-silent-no-match -> global-data-space (requires)'
  decision: approved
  note: the failure exists because matching is by discovery in a shared space, not by a call
- kind: link
  what: 'aes-126: qos-mismatch-silent-no-match -> delivery-semantics-ordering-and-backpressure (neighbour)'
  decision: approved
  note: the semantics being matched
- kind: link
  what: 'aes-127: qos-mismatch-silent-no-match -> fleet-updates-rollback-and-schema-evolution (neighbour)'
  decision: approved
  note: type and schema mismatches fail the same silent way
- kind: link
  what: 'aes-128: qos-mismatch-silent-no-match -> negotiate-before-committing (same_principle)'
  decision: approved
  note: discovery detects the partner, QoS profiles are the abilities, offered >= requested is the one rule; the difference
    is that a failed bus match is silent; principle negotiate-before-committing
- kind: link
  what: 'aes-129: split-brain-across-a-partitioned-fleet -> cap-for-a-fleet-that-must-act-now (requires)'
  decision: approved
  note: the characteristic failure of the availability side
- kind: link
  what: 'aes-130: split-brain-across-a-partitioned-fleet -> loss-of-link-behaviours (requires)'
  decision: approved
  note: entered through the loss-of-link decision on each side
- kind: link
  what: 'aes-131: split-brain-across-a-partitioned-fleet -> crdts-and-ordering-under-partition (neighbour)'
  decision: approved
  note: the merge that follows
- kind: link
  what: 'aes-132: split-brain-across-a-partitioned-fleet -> discovery-without-a-registry (neighbour)'
  decision: approved
  note: invisible to discovery because a departed half looks like a dead half
- kind: link
  what: 'aes-133: split-brain-across-a-partitioned-fleet -> stale-world-state-acted-on-as-fresh (neighbour)'
  decision: approved
  note: the stale authority it leaves behind
- kind: link
  what: 'aes-134: stale-world-state-acted-on-as-fresh -> entities-tracks-and-the-common-operating-picture (requires)'
  decision: approved
  note: the record that carries the expiry
- kind: link
  what: 'aes-135: stale-world-state-acted-on-as-fresh -> fleet-time-sync-ptp-holdover-and-drift (requires)'
  decision: approved
  note: comparing a fact's time to one's own clock needs the clocks to agree
- kind: link
  what: 'aes-136: stale-world-state-acted-on-as-fresh -> cursor-on-target-and-tak (neighbour)'
  decision: approved
  note: the explicit stale field
- kind: link
  what: 'aes-137: stale-world-state-acted-on-as-fresh -> store-and-forward-and-deferred-telemetry (neighbour)'
  decision: approved
  note: the backlog that arrives looking fresh
- kind: link
  what: 'aes-138: stale-world-state-acted-on-as-fresh -> split-brain-across-a-partitioned-fleet (neighbour)'
  decision: approved
  note: the frozen far half of the picture is split-brain residue
- kind: link
  what: 'aes-139: stale-world-state-acted-on-as-fresh -> charge-storage-and-leakage (analogy)'
  decision: rejected
  note: analogies stay as text in the concept file
- kind: link
  what: 'aes-140: store-and-forward-and-deferred-telemetry -> delivery-semantics-ordering-and-backpressure (requires)'
  decision: approved
  note: knowing what was not delivered needs the identifier and acknowledgement machinery
- kind: link
  what: 'aes-141: store-and-forward-and-deferred-telemetry -> ddil-environment-and-the-edge-cloud-split (requires)'
  decision: approved
  note: exists because the link is routinely absent
- kind: link
  what: 'aes-142: store-and-forward-and-deferred-telemetry -> delay-tolerant-networking-and-why-tcp-fails-there (neighbour)'
  decision: approved
  note: the network-layer form with lifetimes and custody
- kind: link
  what: 'aes-143: store-and-forward-and-deferred-telemetry -> keyed-instances-late-joiners-and-durability (neighbour)'
  decision: approved
  note: the latest-value form of holding
- kind: link
  what: 'aes-144: store-and-forward-and-deferred-telemetry -> stale-world-state-acted-on-as-fresh (neighbour)'
  decision: approved
  note: the danger of delivering old data as if current
- kind: link
  what: 'aes-145: zero-trust-between-nodes -> brokered-vs-brokerless-pubsub (requires)'
  decision: approved
  note: the reason there is no gatekeeper to delegate security to
- kind: link
  what: 'aes-146: zero-trust-between-nodes -> ddil-environment-and-the-edge-cloud-split (requires)'
  decision: approved
  note: the reason keys and roots must be on the node before it leaves
- kind: link
  what: 'aes-147: zero-trust-between-nodes -> debug-and-bring-up (neighbour)'
  decision: approved
  note: the physical debug surface the bus's security does not cover
- kind: link
  what: 'aes-148: zero-trust-between-nodes -> discovery-without-a-registry (neighbour)'
  decision: approved
  note: authentication rides on the discovery handshake
- kind: link
  what: 'aes-149: zero-trust-between-nodes -> fleet-updates-rollback-and-schema-evolution (neighbour)'
  decision: approved
  note: the signed image that closes the update surface
- kind: link
  what: 'aes-150: timeout-as-the-failure-detector -> loss-of-link-behaviours (neighbour)'
  decision: approved
  note: 'a fourth appearance of the detector: a lost radio link, with keep-alive, Will and liveliness leases as the evidence'
- kind: link
  what: 'aes-151: timeout-as-the-failure-detector -> discovery-without-a-registry (neighbour)'
  decision: approved
  note: a peer's presence on a brokerless bus is a lease that expires when announcements stop
- kind: link
  what: 'aes-152: watchdog-timer -> fail-safe-fail-operational-and-runtime-assurance (neighbour)'
  decision: approved
  note: the watchdog escalated to a fleet health monitor and paired with a verified fallback controller
- kind: link
  what: 'aes-153: watchdog-timer -> fleet-updates-rollback-and-schema-evolution (neighbour)'
  decision: approved
  note: the watchdog is what forces the reboot that lets an A/B bootloader roll back a hung image
- kind: link
  what: 'aes-154: end-to-end-vs-hop-by-hop -> assume-disconnection-local-authority-global-intent (same_principle)'
  decision: approved
  note: the fleet puts authority and state in the node for the reason the Internet puts reliability state in the hosts; principle
    end-to-end-vs-hop-by-hop
- kind: link
  what: 'aes-155: end-to-end-vs-hop-by-hop -> delay-tolerant-networking-and-why-tcp-fails-there (same_principle)'
  decision: approved
  note: DTN custody transfer is the hop-by-hop recovery the principle reserves for links too bad for end-to-end retransmission;
    principle end-to-end-vs-hop-by-hop
- kind: link
  what: 'aes-156: negotiate-before-committing -> qos-mismatch-silent-no-match (same_principle)'
  decision: approved
  note: DDS requested/offered matching is a negotiation at discovery with one rule, offered >= requested, and a silent failure
    mode; principle negotiate-before-committing
- kind: link
  what: 'aes-157: budget-and-margin-principle -> perception-at-the-edge (same_principle)'
  decision: approved
  note: 'the inference budget: frame period minus every known cost, with margin for throttling; principle budget-and-margin-principle'
- kind: link
  what: 'aes-158: propagation-delay-against-the-unit-time -> fleet-time-sync-ptp-holdover-and-drift (same_principle)'
  decision: approved
  note: PTP subtracts the path delay because it is large against the precision sought; over an asymmetric radio path it cannot;
    principle propagation-delay-against-the-unit-time
- kind: link
  what: 'aes-159: layering-and-abstraction -> open-architectures-mosa-sosa-face-jaus (same_principle)'
  decision: approved
  note: open architecture standards fix boundaries between layers and leave the inside to the vendor; principle layering-and-abstraction
- kind: link
  what: 'aes-160: congestion-control-slow-start-aimd -> delay-tolerant-networking-and-why-tcp-fails-there (neighbour)'
  decision: approved
  note: where AIMD's assumption that loss means congestion fails and what replaces the session
- kind: link
  what: 'aes-161: loss-as-congestion-signal -> delay-tolerant-networking-and-why-tcp-fails-there (neighbour)'
  decision: approved
  note: radio loss misread as congestion is one of TCP's three failures on tactical links
- kind: link
  what: 'aes-162: retransmission-timeout -> delay-tolerant-networking-and-why-tcp-fails-there (neighbour)'
  decision: approved
  note: the timer estimated from a round trip that swings and vanishes
- kind: link
  what: 'aes-163: tcp-vs-udp-choice -> delay-tolerant-networking-and-why-tcp-fails-there (neighbour)'
  decision: approved
  note: the same choice made for a bus over mesh radios, with a third option, the bundle layer
- kind: link
  what: 'aes-164: jetson-orin-nx-module -> perception-at-the-edge (neighbour)'
  decision: approved
  note: 'what runs on the module: a TensorRT engine built for its GPU'
- kind: link
  what: 'aes-165: hailo-15h-and-npu-accelerators -> perception-at-the-edge (neighbour)'
  decision: approved
  note: 'what the NPU is for: a compiled, quantised perception model within a power budget'
- kind: link
  what: 'aes-166: fuel-gauging -> gnss-denial-and-dead-reckoning (neighbour)'
  decision: approved
  note: 'the same estimator shape: integrate a rate, drift, correct with an occasional absolute fix'
- kind: link
  what: 'aes-167: can-bus -> global-data-space (neighbour)'
  decision: approved
  note: CAN's content-addressed broadcast is the data-centric bus in hardware
- kind: link
  what: 'aes-168: osi-as-reference-not-implementation -> open-architectures-mosa-sosa-face-jaus (neighbour)'
  decision: approved
  note: the defence open-architecture standards make the same reference-not-implementation choice
- kind: link
  what: 'aes-169: link-budget -> multi-hop-mesh-and-manet-routing (neighbour)'
  decision: approved
  note: a mesh link exists while the margin holds; mobility spends and restores it by the second
- kind: link
  what: 'aes-170: routing-and-relaying -> multi-hop-mesh-and-manet-routing (neighbour)'
  decision: approved
  note: routing where every end system is also a relay and the topology moves
- kind: link
  what: 'aes-171: mcu-clocks-and-pll -> fleet-time-sync-ptp-holdover-and-drift (neighbour)'
  decision: approved
  note: the oscillator's drift sets the fleet's holdover budget; PTP steers it like a PLL
- kind: link
  what: 'aes-172: reset-and-boot-chain -> fleet-updates-rollback-and-schema-evolution (neighbour)'
  decision: approved
  note: the boot chain's slot flag and attempt counter are the A/B rollback mechanism
- kind: link
  what: 'aes-173: debug-and-bring-up -> zero-trust-between-nodes (neighbour)'
  decision: approved
  note: the debug port on a captured node is an attack surface the bus's security does not cover
- kind: link
  what: 'aes-174: usb-host-device-and-enumeration -> discovery-without-a-registry (neighbour)'
  decision: approved
  note: host-centred enumeration against peer-centred discovery
- kind: link
  what: 'aes-175: sliding-window-flow-control -> delivery-semantics-ordering-and-backpressure (neighbour)'
  decision: approved
  note: receive limits in MQTT and DDS are flow control rebuilt at the message layer
- kind: link
  what: 'aes-176: head-of-line-blocking -> delivery-semantics-ordering-and-backpressure (neighbour)'
  decision: approved
  note: reliable in-order topics stall behind a lost sample on a radio
- kind: link
  what: 'aes-177: ports-and-demultiplexing -> publish-subscribe-decoupling (neighbour)'
  decision: approved
  note: a topic is a demultiplexing key by meaning rather than by endpoint
- kind: link
  what: 'aes-178: charge-storage-and-leakage -> stale-world-state-acted-on-as-fresh (neighbour)'
  decision: approved
  note: a store that decays unless refreshed, in a cell and in a cached fact; the refresh differs
- kind: link
  what: 'aes-179: bus-arbitration-as-distributed-priority -> keyed-instances-late-joiners-and-durability (neighbour)'
  decision: approved
  note: DDS exclusive ownership by strength is distributed priority carried in the writer
- kind: link
  what: 'aes-180: feedback-control-stability -> autonomy-levels-and-the-on-board-loop (neighbour)'
  decision: approved
  note: the sense-decide-act loop is a feedback loop whose delay moves inside or outside the link with the level
- kind: link
  what: 'aes-181: end-systems-and-relay-systems -> brokered-vs-brokerless-pubsub (neighbour)'
  decision: approved
  note: a broker is a relay system; the trade-off is whether to have one
- kind: link
  what: 'aes-182: connection-mode-vs-connectionless -> decouple-by-data-not-by-calls (neighbour)'
  decision: approved
  note: the datagram is the transport form of a fact that needs no partner at an instant
- kind: link
  what: 'aes-183: service-protocol-interface -> open-architectures-mosa-sosa-face-jaus (neighbour)'
  decision: approved
  note: the standards fix the interface and leave the implementation free
- kind: merge
  what: discovery-without-a-registry into a ROS 2 'DDS discovery' node, if the ros2-and-autonomy proposal contains one
  decision: rejected
  note: only if near-identical; otherwise keep both and link neighbour both ways (see inbox/links-pending-autonomous-edge-systems.yaml)
    kept as the researcher recommended; blanket approval 2026-10-13
- kind: merge
  what: ddil-environment-and-the-edge-cloud-split with assume-disconnection-local-authority-global-intent
  decision: rejected
  note: optional; kept separate because one defines the environment and the other is a cross-subject principle kept as the
    researcher recommended; blanket approval 2026-10-13
- kind: link
  what: hardware-abstraction-layers <-> layering-and-abstraction (same_principle), outside this subject
  decision: approved
  note: flagged for the cross-subject review; not proposed in this subject's links file
- kind: link
  what: pending links to ros2-and-autonomy and embedded-firmware (34, targets remapped to the confirmed slugs)
  decision: approved
  note: applied 2026-10-13 once both subjects were confirmed; each link also added in reverse
added:
- assume-disconnection-local-authority-global-intent
- autonomy-levels-and-the-on-board-loop
- brokered-vs-brokerless-pubsub
- cap-for-a-fleet-that-must-act-now
- crdts-and-ordering-under-partition
- cursor-on-target-and-tak
- data-centric-mission-platform
- ddil-environment-and-the-edge-cloud-split
- decouple-by-data-not-by-calls
- delay-tolerant-networking-and-why-tcp-fails-there
- delivery-semantics-ordering-and-backpressure
- discovery-without-a-registry
- entities-tracks-and-the-common-operating-picture
- fail-safe-fail-operational-and-runtime-assurance
- fleet-time-sync-ptp-holdover-and-drift
- fleet-updates-rollback-and-schema-evolution
- global-data-space
- gnss-denial-and-dead-reckoning
- intent-based-tasking
- keyed-instances-late-joiners-and-durability
- loss-of-link-behaviours
- multi-hop-mesh-and-manet-routing
- open-architectures-mosa-sosa-face-jaus
- perception-at-the-edge
- publish-subscribe-decoupling
- qos-mismatch-silent-no-match
- split-brain-across-a-partitioned-fleet
- stale-world-state-acted-on-as-fresh
- store-and-forward-and-deferred-telemetry
- zero-trust-between-nodes
merged: []
relinked:
- l1905
- l1906
- l1907
- l1908
- l1909
- l1910
- l1911
- l1912
- l1913
- l1914
- l1915
- l1916
- l1917
- l1918
- l1919
- l1920
- l1921
- l1922
- l1923
- l1924
- l1925
- l1926
- l1927
- l1928
- l1929
- l1930
- l1931
- l1932
- l1933
- l1934
- l1935
- l1936
- l1937
- l1938
- l1939
- l1940
- l1941
- l1942
- l1943
- l1944
- l1945
- l1946
- l1947
- l1948
- l1949
- l1950
- l1951
- l1952
- l1953
- l1954
- l1955
- l1956
- l1957
- l1958
- l1959
- l1960
- l1961
- l1962
- l1963
- l1964
- l1965
- l1966
- l1967
- l1968
- l1969
- l1970
- l1971
- l1972
- l1973
- l1974
- l1975
- l1976
- l1977
- l1978
- l1979
- l1980
- l1981
- l1982
- l1983
- l1984
- l1985
- l1986
- l1987
- l1988
- l1989
- l1990
- l1991
- l1992
- l1993
- l1994
- l1995
- l1996
- l1997
- l1998
- l1999
- l2000
- l2001
- l2002
- l2003
- l2004
- l2005
- l2006
- l2007
- l2008
- l2009
- l2010
- l2011
- l2012
- l2013
- l2014
- l2015
- l2016
- l2017
- l2018
- l2019
- l2020
- l2021
- l2022
- l2023
- l2024
- l2025
- l2026
- l2027
- l2028
- l2029
- l2030
- l2031
- l2032
- l2033
- l2034
- l2035
- l2036
- l2037
- l2038
- l2039
- l2040
- l2041
- l2042
- l2043
- l2044
- l2045
- l2046
- l2047
- l2048
- l2049
- l2050
- l2051
- l2052
- l2053
- l2054
- l2055
- l2056
- l2057
- l2058
- l2059
- l2060
- l2061
- l2062
- l2063
- l2064
- l2065
- l2066
- l2067
- l2068
- l2069
- l2070
- l2071
- l2072
- l2073
- l2074
- l2075
- l2076
- l2077
- l2078
- l2079
- l2080
- l2081
- l2082
- l2083
- l2084
- l2085
- l2086
- l2087
- l2088
- l2089
- l2090
- l2091
- l2092
- l2093
- l2094
- l2095
- l2096
- l2097
- l2098
- l2099
- l2100
- l2101
- l2102
- l2103
- l2104
- l2105
- l2106
- l2107
- l2108
- l2109
- l2110
- l2111
- l2112
- l2113
- l2114
- l2115
- l2116
- l2117
- l2118
- l2119
- l2120
moved: []
cross_topic_links:
- l1909
- l1910
- l1911
- l1915
- l1916
- l1927
- l1938
- l1939
- l1943
- l1944
- l1948
- l1949
- l1950
- l1951
- l1953
- l1955
- l1956
- l1957
- l1961
- l1962
- l1971
- l1975
- l1979
- l1980
- l1981
- l1987
- l1992
- l1999
- l2003
- l2004
- l2007
- l2008
- l2012
- l2013
- l2014
- l2017
- l2018
- l2019
- l2021
- l2022
- l2024
- l2025
- l2026
- l2032
- l2050
- l2053
- l2054
- l2055
- l2056
- l2057
- l2058
- l2059
- l2060
- l2061
- l2062
- l2063
- l2064
- l2065
- l2066
- l2067
- l2068
- l2069
- l2070
- l2071
- l2072
- l2073
- l2074
- l2075
- l2076
- l2077
- l2078
- l2079
- l2080
- l2081
- l2082
- l2083
- l2084
- l2085
- l2086
- l2087
- l2088
- l2089
- l2090
- l2091
- l2092
- l2093
- l2094
- l2095
- l2096
- l2097
- l2098
- l2099
- l2100
- l2101
- l2102
- l2103
- l2104
- l2105
- l2106
- l2107
- l2108
- l2109
- l2110
- l2111
- l2112
- l2113
- l2114
- l2115
- l2116
- l2117
- l2118
- l2119
- l2120
---

# Graph review: autonomous-edge-systems (add-subject, 2026-10-13)

Thirty concepts proposed, 183 links proposed (149 from the new concepts' frontmatter, 34 from existing confirmed concepts back to the new ones), three merge or cross-review notes. The researcher proposes; every decision below is `deferred` until the user decides. Full concept table, link table and learning order: `inbox/proposal-autonomous-edge-systems.md`. Link justifications: `inbox/links-autonomous-edge-systems.yaml`.

## Duplicates to merge

- None of the thirty duplicates an existing confirmed concept. Checked against all 253 confirmed concepts by name and by idea: the nearest existing nodes (timeout-as-the-failure-detector, watchdog-timer, end-to-end-vs-hop-by-hop, negotiate-before-committing, budget-and-margin-principle, propagation-delay-against-the-unit-time, layering-and-abstraction, the Jetson and Hailo components) are linked, not duplicated.
- Possible future duplicate: the ros2-and-autonomy proposal will carry DDS discovery and QoS nodes. If one is near-identical to `discovery-without-a-registry`, merge and keep this subject's gossip and discovery-storm criteria. Decision line: ___
- Optional merge within the subject: `ddil-environment-and-the-edge-cloud-split` + `assume-disconnection-local-authority-global-intent`. Recommended: keep separate. Decision line: ___

## Links in both directions

Every new concept's frontmatter link is in the links file (149). Reverse links from existing confirmed concepts to the new ones (34, neighbour or same_principle only) are aes-150 to aes-183; approving them edits the frontmatter of those existing concepts, which the researcher has not touched. Decision line (approve all reverse links / approve some / reject): ___

## Cross-topic same_principle links (10, five pairs)

| existing principle | new concept | shared principle |
| --- | --- | --- |
| end-to-end-vs-hop-by-hop | assume-disconnection-local-authority-global-intent | state at the point that must survive the failure of everything between |
| end-to-end-vs-hop-by-hop | delay-tolerant-networking-and-why-tcp-fails-there | hop-by-hop recovery where links are bad enough (custody transfer) |
| negotiate-before-committing | qos-mismatch-silent-no-match | detect, exchange abilities, one rule (offered >= requested), then commit |
| budget-and-margin-principle | perception-at-the-edge | the inference budget with thermal margin |
| propagation-delay-against-the-unit-time | fleet-time-sync-ptp-holdover-and-drift | path delay against the precision sought |
| layering-and-abstraction | open-architectures-mosa-sosa-face-jaus | boundaries fixed, inside free |

Decision line: ___

## Concepts that should move in the classification tree

- None proposed. All thirty are flat (no `is_a`, no `part_of`); the subject is organised by kind and by the learning order in the proposal. If the user wants a tree, the natural parents are "messaging architecture" (concepts 6 to 13, 30), "operating disconnected" (3, 4, 5, 9, 16, 17, 18, 29), "the network and the clock" (19 to 22), "autonomy and assurance" (1, 2, 23, 24) and "the fleet as a product" (14, 15, 25 to 28). Decision line: ___

## Orphans

- None. Every new concept has at least one `requires` to a confirmed concept or to another new one, and at least one neighbour.

## Source confidence summary

solid 18, thin 11, conflicting 1 (ddil: the acronym's expansion differs across DoD and industry documents; the concept names the variants). The thin ones are those resting on vendor documentation (Lattice, AuraNet, mesh radios), on reference summaries (J3016, OODA, PTP, inertial navigation, Simplex) or on secondary restatements (CoT, STANAG 4586). Nothing about the named products' internals is asserted.

## Pending links to subjects being written in parallel

No `confirmed: false` concept files for ros2-and-autonomy or embedded-firmware existed under `concepts/` at the time of writing. `inbox/links-pending-autonomous-edge-systems.yaml` holds the links this subject would propose to them, with provisional target slugs that the agent must map to the actual slugs once those proposals land.

## Decisions ({DATE})

Applied under the user's blanket approval: every concept and every non-analogy link confirmed; merges and moves kept as the researcher recommended; analogy links kept as text in the concept files.

## Pending links applied (2026-10-13)

The links to ROS 2 and embedded firmware proposed with provisional slugs were remapped to the confirmed concepts and confirmed in both directions.
