---
slug: qos-mismatch-silent-no-match
name: "QoS mismatch: requested against offered, and the silent no-match"
subjects: [autonomous-edge-systems]
kind: failure_mode
layer: black_box
state: unseen
confirmed: true
source_confidence: solid
is_a: []
part_of: []
requires: ["[[The global data space: data as the interface]]"]
causes: []
neighbour: ["[[Delivery semantics: at most once, at least once, the exactly-once fiction, ordering and backpressure]]", "[[Fleet updates: A/B over-the-air with rollback and schema evolution on the bus]]"]
same_principle: ["[[Negotiate before committing: detect the partner, exchange abilities at the weakest common mode, agree by one rule, then apply the power or the rate]]"]
analogy:
  - target: "[[A client that requires TLS 1.3 against a server offering only 1.2: the handshake fails and both sides log it]]"
    breaks_where: "the TLS failure is loud and happens at connect time on the one call you made; a QoS no-match between a writer and a reader on a bus is silent, the writer keeps publishing to everyone else, the reader waits for data that never comes, and nothing in the application's normal flow fails"
criteria_version: 1
criteria:
  - id: c1
    slot: problem
    text: "States the failure: on a bus where endpoints are matched by discovery rather than connected by a call, a reader and a writer on the same topic can both be healthy, both be discovered, and still never exchange a sample because the reader requested a quality (reliable, transient-local, a deadline, exclusive ownership) that the writer did not offer; there is no failed call to see, the writer serves its other readers normally, and the symptom is a consumer that simply has no data, which looks like a dead sensor or a slow start."
    axes: {accuracy: 1, mechanism: 0.5}
    must_not: false
    source: sources/autonomous-edge-systems/omg-dds-spec-and-foundation.md
    source_confidence: solid
    audience_variant: "a newcomer may say 'the sender and the receiver are both fine, but they asked for different service levels, so the bus quietly never connected them'"
  - id: c2
    slot: mechanism
    text: "Explains the matching rule and the direction of the inequality: DDS matching 'follows the subscriber-requested, publisher-offered pattern', communication is established only when the offered value is compatible with the requested one, and for each ordered policy compatibility means the writer offers at least what the reader asks (reliable offered satisfies best-effort requested, not the reverse; durability VOLATILE < TRANSIENT_LOCAL < TRANSIENT < PERSISTENT with 'offered kind >= requested kind'; liveliness AUTOMATIC < MANUAL_BY_PARTICIPANT < MANUAL_BY_TOPIC and the writer's lease no longer than the reader's; the offered deadline period no longer than the requested), while ownership must be equal on both sides; when they do not match 'the Service will not establish communication' and records the fact only as a status (offered-incompatible on the writer, requested-incompatible on the reader) that the application must look at."
    axes: {mechanism: 1, accuracy: 0.5}
    must_not: false
    source: sources/autonomous-edge-systems/fastdds-discovery-qos-and-instances.md
    source_confidence: solid
  - id: c3
    slot: limits
    text: "Explains why defaults and upgrades cause it and what detects it: library defaults differ per side (Fast DDS defaults readers to best-effort and writers to reliable, which matches, but a reader defaulted to reliable against a sensor driver publishing best-effort does not), a vendor's node and another vendor's node bring their own profiles, and an update that tightens one side's profile breaks matches that worked yesterday, so the detection is a check at integration and at startup that every expected pair has matched (the incompatible-QoS status, a tool that lists matched endpoints), and the design rule is to decide QoS per topic in the fleet's data model, not per node."
    axes: {transfer: 1, mechanism: 0.5}
    must_not: false
    source: sources/autonomous-edge-systems/fastdds-discovery-qos-and-instances.md
    source_confidence: solid
  - id: c4
    slot: connection
    text: "Names the shared principle: the requested-against-offered match is one more case of [[Negotiate before committing: detect the partner, exchange abilities at the weakest common mode, agree by one rule, then apply the power or the rate]], with discovery as the detection, the QoS profiles as the abilities, and the inequality as the one rule, except that where a link negotiation that fails is visible as a link that does not come up, a bus match that fails is invisible unless the application asks; the semantics being matched are those of [[Delivery semantics: at most once, at least once, the exactly-once fiction, ordering and backpressure]]."
    axes: {structure: 1, transfer: 1}
    must_not: false
    source: sources/autonomous-edge-systems/omg-dds-spec-and-foundation.md
    source_confidence: solid
  - id: c5
    slot: connection
    text: "Connects it to the type side of the same failure: a reader and a writer whose topic types or schema versions differ also never match or silently drop fields, so the failure mode belongs with [[Fleet updates: A/B over-the-air with rollback and schema evolution on the bus]], and both rest on the data model being the contract in [[The global data space: data as the interface]]."
    axes: {structure: 1, accuracy: 0.5}
    must_not: false
    source: sources/autonomous-edge-systems/protobuf-compat-and-mender-ota.md
    source_confidence: solid
  - id: m1
    text: "'if a publisher and a subscriber are on the same topic name they will exchange data'"
    axes: {accuracy: 1}
    must_not: true
    source: sources/autonomous-edge-systems/omg-dds-spec-and-foundation.md
    source_confidence: solid
  - id: m2
    text: "'a reliable reader can receive from a best-effort writer because reliable is the stronger setting'"
    axes: {accuracy: 1}
    must_not: true
    source: sources/autonomous-edge-systems/fastdds-discovery-qos-and-instances.md
    source_confidence: solid
sample_prompts:
  - lens: scenario
    text: "After a firmware update to one vendor's lidar driver, the mapping node on a robot shows no lidar data, while the vendor's own viewer on the same robot shows the scans fine and the bus tooling shows both endpoints present. Give two hypotheses and the cheapest check that separates them."
  - lens: what_if
    text: "If a fleet standardised every reader on reliable and transient-local to be safe, which writers would stop matching, and what would the operators notice first?"
  - lens: why_not
    text: "Why not have the bus pick the stronger of the two settings automatically whenever a reader and a writer disagree?"
---

# QoS mismatch: requested against offered, and the silent no-match

On a bus matched by discovery rather than connected by a call, a reader and a writer on the same topic can both be healthy and never exchange a sample. DDS matches by the subscriber-requested, publisher-offered pattern: communication is established only if what the writer offers is compatible with what the reader requests, which for ordered policies means offered at least requested (reliable offered serves a best-effort request, not the reverse; durability and liveliness are ordered the same way; the writer's lease and deadline must be no longer than the reader's), while ownership must be equal. On no-match the service does nothing and records only a status on each side. Mismatches come from per-side library defaults, from different vendors' profiles, and from updates that tighten one side, and are found only by checking that every expected pair has matched. The rule is to decide QoS per topic in the fleet's data model, not per node. Type and schema differences fail the same silent way.

Nearest software idea: a TLS version mismatch between client and server. The mapping breaks because that failure is loud and happens on the call you made; a bus no-match is silent and nothing in the application's flow fails.

## Notes

The architecture-level rule only; the ROS 2 subject carries the per-policy detail. No source conflicts.

## Sources

- [OMG DDS specification: requested/offered compatibility](sources/autonomous-edge-systems/omg-dds-spec-and-foundation.md)
- [Fast DDS: QoS compatibility tables and defaults](sources/autonomous-edge-systems/fastdds-discovery-qos-and-instances.md)
- [Protocol Buffers compatibility rules](sources/autonomous-edge-systems/protobuf-compat-and-mender-ota.md)
