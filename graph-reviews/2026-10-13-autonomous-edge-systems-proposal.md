---
subject: autonomous-edge-systems
date: 2026-10-13
trigger: add-subject
decisions:
  - {kind: concept, what: "the researcher's proposal (this document)", decision: approved, note: "per-item decisions in 2026-10-13-autonomous-edge-systems.md"}
---

# Proposal: autonomous-edge-systems

Researcher output, 2026-10-13. Subject: autonomous systems at the edge, operating without the cloud, and the publish/subscribe and data-centric architectures they rest on. Thirty concept files under `concepts/` with `confirmed: false`, 183 proposed links in `inbox/links-autonomous-edge-systems.yaml`, 25 cached sources under `sources/autonomous-edge-systems/`, the graph review in `graph-reviews/2026-10-13-autonomous-edge-systems.md`, and pending links to the two subjects being written in parallel in `inbox/links-pending-autonomous-edge-systems.yaml`. Nothing here is used for gating or scheduling until approved.

## Concepts (30)

All are `layer: black_box`, `state: unseen`, `subjects: [autonomous-edge-systems]`; none has an `is_a` or `part_of` (the subject is flat; the classification is by kind and by the learning order below). Criteria: five slotted points each plus one or two misconceptions.

| # | slug | kind | confidence | criteria | one line |
| --- | --- | --- | --- | --- | --- |
| 1 | autonomy-levels-and-the-on-board-loop | definition | thin | 5 + 2 | who holds the decision step of the sense-decide-act loop, within a declared domain (J3016, STANAG 4586 LOI, OODA) |
| 2 | intent-based-tasking | design_pattern | thin | 5 + 1 | goal and constraints as data, status read back; Lattice Tasks API as the public example |
| 3 | ddil-environment-and-the-edge-cloud-split | definition | conflicting | 5 + 2 | denied, degraded, intermittent, limited as the normal condition; what must live on the node |
| 4 | assume-disconnection-local-authority-global-intent | principle | thin | 5 + 1 | authority local, intent global, carried in advance; same principle as end-to-end |
| 5 | loss-of-link-behaviours | mechanism | solid | 5 + 2 | keep-alive, Will, liveliness leases as detectors; return, hold, continue, fail safe |
| 6 | publish-subscribe-decoupling | design_pattern | solid | 5 + 1 | decoupling in space, time, synchronisation; topic against content filtering; what it cannot give free |
| 7 | brokered-vs-brokerless-pubsub | trade_off | solid | 5 + 2 | the broker paradox at the edge; what the brokerless side must do itself; hybrids |
| 8 | delivery-semantics-ordering-and-backpressure | mechanism | solid | 5 + 2 | QoS 0/1/2 mechanics, exactly-once as a fiction at the effect, ordering stalls, receive limits |
| 9 | store-and-forward-and-deferred-telemetry | mechanism | solid | 5 + 1 | persistent sessions, durable writers and storages, local recording; the drain by value, not order |
| 10 | global-data-space | definition | solid | 5 + 2 | data as the interface; no store, propagated caches; publish state, not commands |
| 11 | keyed-instances-late-joiners-and-durability | data_structure | solid | 5 + 2 | the topic as a table; dispose against unregister; subscribe, snapshot, apply newer; ownership |
| 12 | qos-mismatch-silent-no-match | failure_mode | solid | 5 + 2 | requested against offered, offered >= requested, the silent no-match; same principle as negotiate-before-committing |
| 13 | discovery-without-a-registry | mechanism | solid | 5 + 2 | multicast SPDP/SEDP, gossip (SWIM), leases, the discovery storm, server and static escapes |
| 14 | entities-tracks-and-the-common-operating-picture | data_structure | thin | 5 + 2 | entity as composed, keyed, expiring fact with provenance; fusion as a black box; conflicting reports |
| 15 | data-centric-mission-platform | definition | thin | 5 + 2 | entities, tasks, mesh; Lattice as the public example; what is and is not public; AuraNet |
| 16 | crdts-and-ordering-under-partition | mechanism | solid | 5 + 2 | CvRDT and CmRDT, strong eventual consistency, HLC for ordering, what CRDTs cannot do |
| 17 | cap-for-a-fleet-that-must-act-now | trade_off | solid | 5 + 2 | partition mode as the normal mode; sort operations by reversibility; timeouts disagree |
| 18 | split-brain-across-a-partitioned-fleet | failure_mode | solid | 5 + 2 | each half looks complete; quorum, leases, pre-assignment, commuting types as defences |
| 19 | multi-hop-mesh-and-manet-routing | mechanism | solid | 5 + 2 | OLSR and MPRs, Babel, B.A.T.M.A.N.; the radio as a black box; capacity per hop |
| 20 | delay-tolerant-networking-and-why-tcp-fails-there | protocol | solid | 5 + 2 | TCP's three failures; bundles, contacts, late binding, lifetime, custody; same principle as end-to-end |
| 21 | fleet-time-sync-ptp-holdover-and-drift | mechanism | thin | 5 + 2 | offset from four timestamps, symmetry assumption, holdover budget from drift |
| 22 | gnss-denial-and-dead-reckoning | failure_mode | thin | 5 + 2 | jamming against spoofing; inertial drift grows with time; consistency checks; degrade with uncertainty |
| 23 | perception-at-the-edge | mechanism | solid | 5 + 2 | why inference stays on the device; ONNX to engine; size, latency, power budget; same principle as budget-and-margin |
| 24 | fail-safe-fail-operational-and-runtime-assurance | trade_off | thin | 5 + 2 | inert safe state against reduced capability; Simplex; watchdogs and geofences below the planner |
| 25 | zero-trust-between-nodes | design_pattern | solid | 5 + 2 | DDS Security handshake, permissions, per-topic keys; provisioning before deployment; surfaces the bus misses |
| 26 | fleet-updates-rollback-and-schema-evolution | mechanism | solid | 5 + 2 | A/B slots, commit after proof, watchdog-forced rollback; proto3 compatibility rules |
| 27 | open-architectures-mosa-sosa-face-jaus | definition | thin | 5 + 2 | MOSA by statute; FACE, SOSA, JAUS, STANAG 4586 at their layers; interface, not implementation |
| 28 | cursor-on-target-and-tak | protocol | thin | 5 + 2 | what, when, where; uid, type, time, start, stale, how; ce and le; UDP multicast without a server |
| 29 | stale-world-state-acted-on-as-fresh | failure_mode | solid | 5 + 2 | bounded staleness; expiry, deadline, lifespan, lifetime; three ways the rule is defeated |
| 30 | decouple-by-data-not-by-calls | principle | solid | 5 + 2 | fact against call; desired and actual state; the residue of true calls |

Coverage against the brief: every bullet of the requested coverage is carried by at least one concept. Two requested items were folded rather than given their own node: "human on the loop against in the loop" sits in 1 and 24; "observability without a central log" sits in 9 (local recording, the drain, the union of local records); "discovery storms" and "broker loss" sit in 13 and 7; "clock skew making tracks jump" sits in 21 and 29; "an update that bricks a node" sits in 26. Bounded staleness is the failure-mode node 29 rather than a third principle.

## Links (183)

Full list with justifications: `inbox/links-autonomous-edge-systems.yaml` (ids aes-001 to aes-183). By type: requires 49, neighbour 118, same_principle 10 (5 forward, 5 reverse), analogy 1 (to a concept node; the other 29 analogies are free-text targets with `breaks_where` in the frontmatter). Forward links (from the new concepts) 149; reverse links from existing confirmed concepts 34. Every new concept has at least one `requires` that resolves to a confirmed file or to one of the thirty; the `requires` graph, confirmed plus proposed, is acyclic (checked by script and by `coach graph check`).

Intra-subject `requires` spine (read downward): publish-subscribe-decoupling -> global-data-space -> keyed-instances -> entities-tracks -> data-centric-mission-platform; ddil -> assume-disconnection, loss-of-link, cap -> crdts, split-brain; mesh -> dtn; time-sync -> gnss-denial, stale-world-state.

## Cross-topic links (80)

Links that join autonomous-edge-systems to another subject: 46 forward, 34 reverse. Grouped by the existing concept they touch.

| existing concept (subject) | new concept | types | why it is real |
| --- | --- | --- | --- |
| timeout-as-the-failure-detector (embedded-compute, internet-transport, embedded-interfaces) | loss-of-link-behaviours, discovery-without-a-registry, ddil | requires x2, neighbour x3 | keep-alive, Will, liveliness leases and discovery leases are the same detector applied to links and peers |
| watchdog-timer (embedded-compute) | fail-safe, fleet-updates, loss-of-link, autonomy-levels | requires x2, neighbour x4 | fleet health monitoring and A/B rollback are the watchdog escalated |
| end-to-end-vs-hop-by-hop (osi-model) | assume-disconnection, dtn, brokered-vs-brokerless | same_principle x4, neighbour x1 | fate-sharing of state and custody transfer are the two sides of the principle |
| negotiate-before-committing (four subjects) | qos-mismatch | same_principle x2 | requested/offered matching with one rule |
| budget-and-margin-principle (four subjects) | perception-at-the-edge | same_principle x2 | the inference budget |
| propagation-delay-against-the-unit-time (three subjects) | fleet-time-sync | same_principle x2 | path delay against required precision |
| layering-and-abstraction (osi-model) | open-architectures, publish-subscribe-decoupling | requires x2, same_principle x2 | boundaries fixed, inside free |
| link-budget (rf-engineering) | ddil, mesh | requires x2, neighbour x1 | the physics behind denied, degraded, intermittent |
| routing-and-relaying, end-systems-and-relay-systems, service-protocol-interface, osi-as-reference-not-implementation, connection-mode-vs-connectionless, ports-and-demultiplexing (osi-model) | mesh, brokered-vs-brokerless, open-architectures, decouple-by-data, publish-subscribe | requires x4, neighbour x8 | relays, interfaces and datagrams reappear one layer up |
| congestion-control-slow-start-aimd, retransmission-timeout, loss-as-congestion-signal, tcp-vs-udp-choice, sequence-numbers-and-acknowledgements, sliding-window-flow-control, head-of-line-blocking, udp-datagram-service (internet-transport) | dtn, delivery-semantics, cursor-on-target | requires x5, neighbour x8 | TCP's assumptions failing on radio; acknowledgements and windows lifted into the message layer |
| jetson-orin-nx-module, hailo-15h-and-npu-accelerators, power-performance-trade-off, choosing-mcu-mpu-accelerator (embedded-compute) | perception-at-the-edge | requires x2, neighbour x4 | the chip the engine is built for |
| mcu-clocks-and-pll, reset-and-boot-chain, debug-and-bring-up, feedback-control-stability, fuel-gauging (embedded-compute, power-electronics) | time-sync, fleet-updates, zero-trust, autonomy-levels, gnss-denial | requires x3, neighbour x6 | oscillator drift, A/B boot slots, the debug surface, the control loop, the integrate-and-correct estimator |
| can-bus, bus-arbitration-as-distributed-priority, usb-host-device-and-enumeration (embedded-interfaces) | global-data-space, decouple-by-data, keyed-instances, discovery | neighbour x6 | content-addressed broadcast, ownership strength, enumeration against discovery |
| charge-storage-and-leakage (memory-technologies) | stale-world-state | analogy x1, neighbour x1 | a store that decays unless refreshed; the refresh differs |

## What could not be sourced well

- Anduril Lattice, Lattice SDK, Lattice Mesh: public are the SDK surface (Entities, Tasks, Objects APIs; REST and gRPC; expiry, provenance, task status; local-first and open-data principles; offline certificate guidance), a DoD CDAO press release and interviews. Not public: how nodes replicate, resolve conflicts, prioritise per link, discover over radios, or perform under partition. Concepts 2, 14, 15 and 29 cite only the public surface and say so; concept 15 carries a `must_not` against inferring the internals.
- Dominion Dynamics AuraNet: product-level description only (distributed platform, store-and-forward, shared operating picture, designed for zero connectivity, Arctic deployments). No architecture, protocol, data model or performance detail exists publicly. Mentioned in concept 15 only, marked thin.
- DDIL: no official DoD dictionary entry found; the expansion of the acronym differs across DoD and industry documents. Concept 3 is marked `conflicting` on terminology and names the variants.
- STANAG 4586 levels of interoperability: NATO's own documents could not be fetched as text; levels from a vendor explainer and search summaries (thin).
- Cursor on Target: MITRE's documents and tak.gov blocked fetches; the schema is from an open-source TAK server's restatement (thin).
- IEEE 1588, holdover, inertial navigation: from reference summaries (Wikipedia, DHS programme page); the standard is paywalled and NIST's definitions page returned 404 (thin).
- Simplex architecture: Sha's 2001 paper reached through lecture slides and the Neural Simplex abstract (thin).
- Kafka design: the Apache page serves its text by script; the Confluent-hosted copy of the same text and the 2011 paper were used.
- Mesh radios: vendor marketing pages (Persistent Systems, Doodle Labs); Silvus returned 404. Used only for black-box claims the vendors agree on.
- Not fetched: Eugster et al. 2003 (the many faces of pub/sub), SWIM 2002 paper, RFC 5050, FACE and SOSA technical standards themselves, J3016 text (sae.org returned headers only).

## Suggested merges and reclassifications

1. None of the thirty duplicates an existing confirmed concept; the closest neighbours are linked rather than merged (loss-of-link-behaviours against timeout-as-the-failure-detector; fail-safe against watchdog-timer; perception-at-the-edge against the Jetson and Hailo components).
2. Watch for overlap with the ROS 2 subject once it lands: its DDS discovery, QoS and durability concepts will overlap concepts 11, 12 and 13 here. Proposal: keep these three at the architecture level (as written) and let the ROS 2 concepts carry the per-policy detail, with `neighbour` links both ways (listed in the pending file). If the ROS 2 researcher produced a near-identical "DDS discovery" node, merge 13 into it and keep the gossip and discovery-storm criteria.
3. Sources: `sources/ros2-and-autonomy/dds-foundation-and-fastdds-discovery.md` (the other researcher's) and this subject's `omg-dds-spec-and-foundation.md` and `fastdds-discovery-qos-and-instances.md` overlap; consolidating is optional, since criteria cite by path.
4. Optional merge for the user to decide: concepts 3 (ddil) and 4 (assume-disconnection) could be one node, "DDIL and the principle it forces". Kept separate because one is a definition of the environment and the other a cross-subject principle with a same_principle link to end-to-end-vs-hop-by-hop.
5. Possible pre-existing duplication noticed in passing (outside this subject): `hardware-abstraction-layers` (embedded-compute-platforms, principle) and `layering-and-abstraction` (osi-model, principle) state the same principle at two scales; a same_principle link between them, if absent, would be real. Not proposed here; flagged for the cross-subject review.

## Suggested learning order for the software engineer

Start from what is known and move outward; each step's prerequisites are confirmed concepts or earlier steps.

1. The bus they already know, made precise: publish-subscribe-decoupling (6), delivery-semantics-ordering-and-backpressure (8), brokered-vs-brokerless-pubsub (7). Kafka, RabbitMQ and NATS are the examples; DDS and Zenoh enter as the brokerless contrast.
2. The data-centric turn: global-data-space (10), keyed-instances-late-joiners-and-durability (11), decouple-by-data-not-by-calls (30), qos-mismatch-silent-no-match (12), discovery-without-a-registry (13).
3. The environment: ddil-environment-and-the-edge-cloud-split (3), loss-of-link-behaviours (5), assume-disconnection-local-authority-global-intent (4), store-and-forward-and-deferred-telemetry (9).
4. State under partition, from the databases they know: cap-for-a-fleet-that-must-act-now (17), crdts-and-ordering-under-partition (16), split-brain-across-a-partitioned-fleet (18), stale-world-state-acted-on-as-fresh (29).
5. The network underneath: multi-hop-mesh-and-manet-routing (19), delay-tolerant-networking-and-why-tcp-fails-there (20), fleet-time-sync-ptp-holdover-and-drift (21), gnss-denial-and-dead-reckoning (22).
6. What autonomy means: autonomy-levels-and-the-on-board-loop (1), intent-based-tasking (2), fail-safe-fail-operational-and-runtime-assurance (24), perception-at-the-edge (23).
7. The fleet as a product: entities-tracks-and-the-common-operating-picture (14), cursor-on-target-and-tak (28), data-centric-mission-platform (15), open-architectures-mosa-sosa-face-jaus (27), zero-trust-between-nodes (25), fleet-updates-rollback-and-schema-evolution (26).

Interview readiness: after steps 1 to 4 the learner can answer "how does the fleet keep working when the cloud is gone" from first principles; steps 5 to 7 add the follow-ups on radios, time, safety, security, updates and standards.

## Validation

`coach validate`: all records valid. `coach graph check`: no cycle; the only "missing from links.yaml" items are two pre-existing analogy links in confirmed concepts outside this subject (dram-refresh, soft-errors-and-ecc). The links file was checked against `schema/links.schema.json`, for slug existence, for coverage of every frontmatter link, and for cycles in confirmed-plus-proposed `requires`.
