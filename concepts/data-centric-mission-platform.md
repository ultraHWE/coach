---
slug: data-centric-mission-platform
name: "The data-centric mission platform pattern: entities, tasks and a mesh, with Lattice as the public example"
subjects: [autonomous-edge-systems]
kind: design_pattern
layer: black_box
state: unseen
confirmed: true
source_confidence: thin
is_a: []
part_of: []
requires: ["[[Entities and tracks: the common operating picture as keyed, expiring facts with provenance]]", "[[Intent-based tasking: state the goal and the constraints, let the system plan and act]]", "[[The global data space: data as the interface]]"]
causes: []
neighbour: ["[[Open architectures: MOSA, SOSA, FACE, JAUS and STANAG 4586 as interface standards for a many-vendor fleet]]", "[[Multi-hop mesh and MANET routing: proactive against reactive on links that change by the second]]", "[[Assume disconnection: local authority under global intent]]"]
same_principle: []
analogy:
  - target: "[[An event-sourced platform with a canonical domain model, an API gateway and integrations that publish and subscribe]]"
    breaks_where: "the platform's event store is one place; a mission platform's nodes each hold a partial, expiring copy of the world and must act on it while partitioned, so the canonical model is a contract between nodes, not a store any node can consult"
criteria_version: 1
criteria:
  - id: c1
    slot: problem
    text: "States what the pattern answers: a fleet is assembled from sensors, vehicles, operator tools and analytics from many vendors and eras, so integration by pairwise APIs does not scale and a central server does not survive the field; the pattern fixes a small set of shared record types (what exists: entities; what is to be done: tasks; large blobs: objects) as the only interface, lets every integration publish into and subscribe from that model over a network of nodes that replicate it, and keeps the operator's tools as one more consumer, so that adding a sensor or a vehicle is adding a publisher of entities and an acceptor of tasks."
    axes: {accuracy: 1, mechanism: 0.5}
    must_not: false
    source: sources/autonomous-edge-systems/anduril-lattice-sdk-docs.md
    source_confidence: thin
    audience_variant: "a newcomer may say 'everything plugs into one shared model of what exists and what should be done, and the model is copied around the fleet'"
  - id: c2
    slot: mechanism
    text: "Explains the public shape of the example without inferring internals: the Lattice SDK exposes an Entities API (create, update and watch entities, each with identifier, components, provenance and expiry), a Tasks API (create a task with a specification, route it to a taskable agent that declared a catalogue of task types, and read the status the agent reports) and an Objects API, over REST for operator tools and gRPC with Protocol Buffers for high-rate hardware integrations ('Lattice uses gRPC and Protobuf internally to efficiently transmit data between Lattice nodes'); an integration runs 'unidirectional or bidirectional', apps and data services are consumers and enrichers of the same model; and the stated design principles are local-first ('the network conditions under which your code runs can be intermittently unavailable') and open data exchange with standardised models."
    axes: {mechanism: 1, accuracy: 0.5}
    must_not: false
    source: sources/autonomous-edge-systems/anduril-lattice-sdk-docs.md
    source_confidence: thin
  - id: c3
    slot: mechanism
    text: "Explains the mesh as it is publicly described and marks the boundary of what is known: Lattice Mesh is described by the vendor and a DoD press release as 'a decentralised networking capability' that distributes data across platforms and partners, 'intelligently prioritising data paths', running on the nodes themselves rather than through 'cloud or hub/spoke connectivity', self-healing so that when part of it is denied 'another part of it can transmit the data that's required by an edge node', and eventually consistent ('It might not be in real time, but at some point, this will heal itself'); how nodes replicate, resolve conflicts, prioritise per link or discover each other over radios is not published, and a correct answer says so rather than filling it in from DDS or gossip by assumption."
    axes: {mechanism: 1, accuracy: 1}
    must_not: false
    source: sources/autonomous-edge-systems/anduril-lattice-mesh-public-statements.md
    source_confidence: thin
  - id: c4
    slot: limits
    text: "Gives the limits of the pattern and of the evidence: a shared model is a contract that every vendor must adopt, so the platform's owner controls the schema and its evolution, which is the lock-in that open-architecture programmes exist to counter and why such platforms are pushed to publish their SDKs and claim conformance to open principles; the pattern says nothing by itself about safety, time or security, which each node must supply; and the public claims about resilience come from the vendors and from procurement announcements, not from independent measurement, which is also the state of the other named example, Dominion Dynamics' AuraNet, for which only a product-level description (distributed platform, store-and-forward, shared operating picture, designed for zero connectivity) is public."
    axes: {transfer: 1, accuracy: 0.5}
    must_not: false
    source: sources/autonomous-edge-systems/dominion-dynamics-auranet-public-statements.md
    source_confidence: thin
  - id: c5
    slot: connection
    text: "Connects it: the pattern composes [[The global data space: data as the interface]] (data as the contract), [[Entities and tracks: the common operating picture as keyed, expiring facts with provenance]] (the state record) and [[Intent-based tasking: state the goal and the constraints, let the system plan and act]] (the action record), carried over [[Multi-hop mesh and MANET routing: proactive against reactive on links that change by the second]], under the principle [[Assume disconnection: local authority under global intent]], and sits in tension with [[Open architectures: MOSA, SOSA, FACE, JAUS and STANAG 4586 as interface standards for a many-vendor fleet]] over who owns the schema."
    axes: {structure: 1, transfer: 0.5}
    must_not: false
    source: sources/autonomous-edge-systems/anduril-lattice-sdk-docs.md
    source_confidence: thin
  - id: m1
    text: "'Lattice Mesh is documented as running DDS (or gossip, or a particular CRDT) between nodes'"
    axes: {accuracy: 1}
    must_not: true
    source: sources/autonomous-edge-systems/anduril-lattice-mesh-public-statements.md
    source_confidence: thin
  - id: m2
    text: "'a mission platform is a central server that the vehicles report to and take orders from'"
    axes: {accuracy: 1}
    must_not: true
    source: sources/autonomous-edge-systems/anduril-lattice-mesh-public-statements.md
    source_confidence: thin
sample_prompts:
  - lens: scenario
    text: "A company wants to add its radar to a fleet that runs on a mission platform of this kind. Describe what its integration must publish, what it must be able to accept, which protocol it would choose for each, and what it cannot find out about how its data will travel between nodes."
  - lens: what_if
    text: "If the platform's entity schema changed in a way old nodes could not parse, what would happen to the picture on a partitioned fleet where half the nodes had updated?"
  - lens: why_not
    text: "Why not build the fleet from a standard message set between every vehicle and the ground station, as STANAG 4586 does, instead of a shared replicated model?"
---

# The data-centric mission platform pattern: entities, tasks and a mesh, with Lattice as the public example

**In one breath.** Pick a small set of shared records, "what exists" and "what is to be done", make them the only interface, and replicate them across every node. Anduril's Lattice is the public example of this pattern.

**Why it exists.** A fleet built from many vendors cannot be integrated with pairwise APIs; the number of agreements explodes. Nor can it depend on a central server in the field. You need one model that everyone writes into and reads from, and that keeps working when nodes are cut off.

**How it works.** The record types are entities (what exists, see [[Entities and tracks: the common operating picture as keyed, expiring facts with provenance]]) and tasks (what is to be done, see [[Intent-based tasking: state the goal and the constraints, let the system plan and act]]). Every integration publishes into that model and subscribes from it. The model is replicated across a network of nodes, so the operator's screen is just one more consumer. It is [[The global data space: data as the interface]] applied to a whole mission. In Lattice the SDK exposes Entities, Tasks and Objects APIs over REST and gRPC with Protocol Buffers, and states local-first and open data exchange as principles. Lattice Mesh carries it, and is publicly described as decentralised, running on the nodes, prioritising data paths, self-healing and eventually consistent.

**Where it breaks.** The internals are not public. How nodes replicate, resolve conflicts, prioritise per link or find each other over radios is not published, and a correct answer says so rather than guessing. The schema is a contract the platform owner controls, which is the lock-in that [[Open architectures: MOSA, SOSA, FACE, JAUS and STANAG 4586 as interface standards for a many-vendor fleet]] push against. And the resilience claims are vendor and procurement statements, not independent measurement. AuraNet is the same story with even less: only a product-level description is public.

**Nearest thing you already know.** An event-sourced platform with a canonical domain model and integrations that publish and subscribe. The analogy stops at the store: an event store is one place, while each mission node holds a partial, expiring copy and keeps acting on it while partitioned.

## Notes

Marked `thin`: the only sources for the example are the vendor's public SDK documentation, a DoD press release and interviews; AuraNet has no public architecture at all. Nothing here describes internals of either product. Related: [[Assume disconnection: local authority under global intent]], [[Multi-hop mesh and MANET routing: proactive against reactive on links that change by the second]].

## Sources

- [Anduril Lattice SDK public documentation](sources/autonomous-edge-systems/anduril-lattice-sdk-docs.md)
- [Anduril Lattice Mesh public statements](sources/autonomous-edge-systems/anduril-lattice-mesh-public-statements.md)
- [Dominion Dynamics AuraNet public statements](sources/autonomous-edge-systems/dominion-dynamics-auranet-public-statements.md)
