---
slug: global-data-space
name: "The global data space: data as the interface"
subjects: [autonomous-edge-systems]
kind: definition
layer: black_box
state: unseen
confirmed: true
source_confidence: solid
is_a: []
part_of: []
requires: ["[[Publish/subscribe: decoupling producers and consumers in space, time and synchronisation]]"]
causes: []
neighbour: ["[[CAN: differential bus with dominant and recessive arbitration]]", "[[Keyed instances, late joiners and durability: the bus as a table of latest values]]", "[[Decouple by data, not by calls]]", "[[Brokered against brokerless pub/sub: where the single point of failure sits]]"]
same_principle: []
analogy:
  - target: "[[A shared database table that every service reads and writes, with the schema as the contract]]"
    breaks_where: "there is no table: each node holds only the rows it subscribed to, no transaction spans nodes, and a row can be stale or absent on one node while fresh on another, so the illusion of one shared space is maintained by propagation, not by a store"
criteria_version: 1
criteria:
  - id: c1
    slot: problem
    text: "States what the model replaces and why: in a service-oriented design the interface is a set of operations (get the position of vehicle 7, set the camera mode), so every consumer depends on a provider being up and on the shape of its calls, and the integration of N kinds of node needs N-squared agreements; the data-centric model makes the interface the data itself, a set of typed topics in a shared space that any node may write and any node may read, so a new consumer needs to know only the data model, and the DDS rationale puts the reason as scalability and flexibility together ('applications are added with no need/possibility to reconstruct the whole system')."
    axes: {accuracy: 1, mechanism: 0.5}
    must_not: false
    source: sources/autonomous-edge-systems/omg-dds-spec-and-foundation.md
    source_confidence: solid
    audience_variant: "a newcomer may say 'instead of asking each other questions, every node writes what it knows into a shared notebook and reads what it needs from it'"
  - id: c2
    slot: mechanism
    text: "Explains the space and how the illusion is produced: publishers declare intent to contribute to a topic and subscribers declare interest, 'Each time a Publisher posts new data into this global data space, the middleware propagates the information to all interested Subscribers'; there is no central store ('only an illusion; there is no global place where all the data lives', as the DDS Foundation puts it), each node holds a local cache of the topics it subscribed to, and the middleware's job is to keep those caches as close to one another as the links allow, which is why the model is explicitly contrasted with distributed shared memory ('difficult to implement efficiently over a network')."
    axes: {mechanism: 1, accuracy: 0.5}
    must_not: false
    source: sources/autonomous-edge-systems/omg-dds-spec-and-foundation.md
    source_confidence: solid
  - id: c3
    slot: mechanism
    text: "Explains the difference between publishing state and sending commands, which is the heart of 'data as the interface': a node publishes the state of an entity (its position, its health, the track it holds) and the current value is what matters, so a lost update is repaired by the next one and a late joiner needs only the latest; a command is a request for an action to happen once, so loss and duplication both matter and the sender needs to know the outcome; a data-centric design keeps commands rare, makes them data too (a task record with a status the agent updates), and lets most of the system be built from state that converges rather than calls that must succeed."
    axes: {mechanism: 1, transfer: 0.5}
    must_not: false
    source: sources/autonomous-edge-systems/anduril-lattice-sdk-docs.md
    source_confidence: thin
  - id: c4
    slot: limits
    text: "Gives the limits: the model needs an agreed data model and type system across every vendor on the bus (DDS attaches a type to each topic 'to tell the middleware how to manipulate the data'), which makes schema evolution a fleet-wide concern; it is weakest for interactions that need a reply, a transaction or exclusive ownership, which it bolts on (request/reply topics, ownership strength); and because each node's view is a cache, a node can act on a value that is stale or missing without any call failing to tell it so, which is why the data must carry its own time and expiry."
    axes: {transfer: 1, accuracy: 0.5}
    must_not: false
    source: sources/autonomous-edge-systems/omg-dds-spec-and-foundation.md
    source_confidence: solid
  - id: c5
    slot: connection
    text: "Connects it: it rests on [[Publish/subscribe: decoupling producers and consumers in space, time and synchronisation]]; its unit of state is the keyed instance, [[Keyed instances, late joiners and durability: the bus as a table of latest values]]; the principle it embodies is [[Decouple by data, not by calls]]; it is naturally brokerless, [[Brokered against brokerless pub/sub: where the single point of failure sits]]; and a CAN bus is the same idea in hardware, since a CAN frame is addressed by the identifier of its content and every node that cares reads it, [[CAN: differential bus with dominant and recessive arbitration]]."
    axes: {structure: 1, transfer: 0.5}
    must_not: false
    source: sources/autonomous-edge-systems/omg-dds-spec-and-foundation.md
    source_confidence: solid
  - id: m1
    text: "'the global data space is a database somewhere that all the nodes read from and write to'"
    axes: {accuracy: 1}
    must_not: true
    source: sources/autonomous-edge-systems/omg-dds-spec-and-foundation.md
    source_confidence: solid
  - id: m2
    text: "'a topic is just a queue with a name, so publishing a state update and sending a command are the same operation'"
    axes: {accuracy: 1}
    must_not: true
    source: sources/autonomous-edge-systems/anduril-lattice-sdk-docs.md
    source_confidence: thin
sample_prompts:
  - lens: scenario
    text: "A team integrates a third vendor's sensor into a fleet in a week, with no change to any existing node, while a year earlier adding a second vendor to their old service-based design took months. Explain what the data-centric design changed about where the integration work lives, and what the new vendor still had to agree to."
  - lens: what_if
    text: "If a fleet published its camera-mode changes as commands on the bus rather than as the camera's current mode as state, what would a node that joined mid-mission know about the camera, and what would a lost message cost in each design?"
  - lens: why_not
    text: "Why not give every node a direct API and a service registry, which is how the rest of the company builds systems?"
---

# The global data space: data as the interface

**In one breath.** Instead of services calling each other, every node reads and writes typed topics in what looks like one shared space. The data is the interface; nobody needs to know who is on the other end.

**Why it exists.** In a service-oriented design the interface is a set of calls. Each consumer depends on its provider being up and on the shape of its operations. Integrating many kinds of node multiplies those agreements, and every one of them breaks when a link does.

**How it works.** The space is a set of typed topics that any node may write and read, built on [[Publish/subscribe: decoupling producers and consumers in space, time and synchronisation]]. There is no central store. Each node keeps a local cache of the topics it subscribed to. When someone writes, the middleware pushes the write to interested subscribers and keeps the caches as close as the links allow. The practical heart is publishing state, not sending commands. A lost state update is repaired by the next one, and a late joiner only needs the latest value ([[Keyed instances, late joiners and durability: the bus as a table of latest values]]). A command has to happen exactly once and needs an outcome. So a data-centric fleet keeps commands rare and turns them into data too: a task with a status. That is the habit [[Decouple by data, not by calls]] names.

**Where it breaks.** You need a fleet-wide data model and type system, which someone has to own. Replies, transactions and ownership feel awkward. And the quiet danger: a node can act on a stale or missing cached value without any error. That is why the data carries its own time and expiry. Where the space has no broker, it also inherits the trade-offs of [[Brokered against brokerless pub/sub: where the single point of failure sits]].

**Nearest thing you already know.** A shared database table that every service reads and writes, with the schema as the contract. The analogy stops at the table, which does not exist: each node holds only the rows it subscribed to, no transaction spans nodes, and the illusion of one space is kept up by propagation. The same idea appears on a car's [[CAN: differential bus with dominant and recessive arbitration]], where frames carry content, not destinations.

## Notes

The DDS specification is the primary source; the state-against-command distinction is drawn from the DDS model and the public Lattice data model (entities as state, tasks as data with status), the latter vendor documentation.

## Sources

- [OMG DDS specification and DDS Foundation overview](sources/autonomous-edge-systems/omg-dds-spec-and-foundation.md)
- [Anduril Lattice SDK public documentation](sources/autonomous-edge-systems/anduril-lattice-sdk-docs.md)
- [Zenoh documentation: key expressions and storages](sources/autonomous-edge-systems/zenoh-docs-and-benchmark.md)
