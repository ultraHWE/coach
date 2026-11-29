---
slug: zero-trust-between-nodes
name: "Zero trust between nodes: keys provisioned before deployment, mutual authentication, encrypted pub/sub"
subjects: [autonomous-edge-systems]
kind: design_pattern
layer: black_box
state: unseen
confirmed: true
source_confidence: solid
is_a: []
part_of: []
requires: ["[[Brokered against brokerless pub/sub: where the single point of failure sits]]", "[[DDIL: denied, degraded, intermittent and limited communications, and what must therefore live on the edge]]"]
causes: []
neighbour: ["[[Debug and bring-up: JTAG, SWD, boundary scan and the serial console]]", "[[Discovery without a registry: multicast, gossip, static peers and the discovery storm]]", "[[Fleet updates: A/B over-the-air with rollback and schema evolution on the bus]]"]
same_principle: []
analogy:
  - target: "[[Mutual TLS between microservices with a service mesh issuing short-lived certificates from a central CA]]"
    breaks_where: "the mesh's CA is reachable whenever a certificate expires, so short lifetimes are cheap; a fleet node cannot reach a CA for days, so its credentials, the roots it trusts and the permissions it will honour must all be on it before it leaves, and rotation has to be designed for a node that may miss the window"
criteria_version: 1
criteria:
  - id: c1
    slot: problem
    text: "States the problem: a node in the field can be captured, its radio is in a shared medium that any receiver can hear and any transmitter can inject into, and on a brokerless bus there is no server to be the gatekeeper, so the fact that a message arrived on the fleet's network proves nothing about who sent it; zero trust names the conclusion, 'no implicit trust granted to assets or user accounts based solely on their physical or network location', so every node must prove its identity to every other and every message must be checked, and the DDS Security threat list (unauthorized subscription, unauthorized publication, tampering and replay, unauthorized access by infrastructure) is exactly the list of what an unauthenticated bus permits."
    axes: {accuracy: 1, mechanism: 0.5}
    must_not: false
    source: sources/autonomous-edge-systems/nist-sp-800-207-zero-trust.md
    source_confidence: solid
    audience_variant: "a newcomer may say 'being on the fleet's radio network is not proof of being a friend, so every node must show its credentials to every other'"
  - id: c2
    slot: mechanism
    text: "Explains how a brokerless bus is secured, with DDS Security as the instance: discovery is extended with an authentication handshake, so 'a DomainParticipant that enables the authentication plugin will only communicate with another DomainParticipant that has the authentication plugin enabled', each participant presenting a certificate signed by an identity authority the fleet trusts and deriving a shared secret from the handshake; a signed permissions document says which domains, topics and even key values the participant may read or write, and a governance document says per topic whether discovery, metadata and payload are signed or encrypted; keys for each topic are then exchanged among the authenticated participants, so confidentiality and integrity hold per topic without any server, while MQTT secures the same properties at the broker with TLS to the broker and the broker's own authorisation."
    axes: {mechanism: 1, accuracy: 0.5}
    must_not: false
    source: sources/autonomous-edge-systems/omg-dds-security-1-1.md
    source_confidence: solid
  - id: c3
    slot: mechanism
    text: "Explains provisioning before deployment and rotation without a link: because the node may be unreachable for the whole mission, its identity key, the roots it trusts, its permissions and the current fleet keys are installed before launch (an offline Lattice deployment, for instance, presents a certificate from a private authority that the integration must already trust); rotation is designed for a node that may miss the window, with overlapping validity periods, keys that can be distributed as signed data over the bus when any link exists, and a revocation that works by refusing to match rather than by consulting a server; and compromise of one node is contained by per-topic keys and per-participant permissions, so a captured sensor cannot publish tasks."
    axes: {mechanism: 1, transfer: 0.5}
    must_not: false
    source: sources/autonomous-edge-systems/anduril-lattice-sdk-docs.md
    source_confidence: thin
  - id: c4
    slot: limits
    text: "Gives the limits and the surfaces the bus does not cover: signing and encrypting every sample costs CPU and adds bytes on a thin link, so governance is chosen per topic (position reports of friendly assets encrypted, a public beacon signed only) rather than everything at the maximum; authentication proves a node holds a key, not that its software is sane, so a compromised but credentialed node is inside the trust boundary and only behavioural limits and permissions bound the damage; and the debug and update paths (a serial console or JTAG port on a captured unit, an update image accepted from any source) and inputs that are not from nodes at all (a spoofed satellite signal) bypass the bus entirely, so they need their own closing: disabled or authenticated debug ports, signed images, and consistency checks on sensor inputs."
    axes: {transfer: 1, accuracy: 0.5}
    must_not: false
    source: sources/autonomous-edge-systems/omg-dds-security-1-1.md
    source_confidence: solid
  - id: c5
    slot: connection
    text: "Connects it: the reason there is no gatekeeper is [[Brokered against brokerless pub/sub: where the single point of failure sits]], and the reason keys must be on the node first is [[DDIL: denied, degraded, intermittent and limited communications, and what must therefore live on the edge]]; authentication rides on [[Discovery without a registry: multicast, gossip, static peers and the discovery storm]]; the physical surface it does not cover is [[Debug and bring-up: JTAG, SWD, boundary scan and the serial console]], and the signed image that closes the update surface belongs to [[Fleet updates: A/B over-the-air with rollback and schema evolution on the bus]]."
    axes: {structure: 1, transfer: 0.5}
    must_not: false
    source: sources/autonomous-edge-systems/omg-dds-security-1-1.md
    source_confidence: solid
  - id: m1
    text: "'encrypting the radio link is enough, because only our nodes are on the network'"
    axes: {accuracy: 1}
    must_not: true
    source: sources/autonomous-edge-systems/nist-sp-800-207-zero-trust.md
    source_confidence: solid
  - id: m2
    text: "'a node that has authenticated can be trusted to publish anything, since we know who it is'"
    axes: {accuracy: 1}
    must_not: true
    source: sources/autonomous-edge-systems/omg-dds-security-1-1.md
    source_confidence: solid
sample_prompts:
  - lens: scenario
    text: "A sensor node is recovered after being left in the field for a week. Describe what an adversary who had it could and could not do to the fleet's bus during that week, depending on which of three design choices had been made."
  - lens: what_if
    text: "If fleet keys were valid for exactly one day with no overlap, what would happen to a node that spent thirty hours out of contact, and what would you change?"
  - lens: why_not
    text: "Why not put all authorisation in one well-protected node that every message must pass through, which is easier to audit?"
---

# Zero trust between nodes: keys provisioned before deployment, mutual authentication, encrypted pub/sub

**In one breath.** Being on the fleet's network proves nothing about who you are. Every node authenticates every other with keys it carried from home, and each topic is signed or encrypted as needed.

**Why it exists.** A field node can be captured. Its radio is a shared medium anyone nearby can hear. And a brokerless bus has no gatekeeper at the door ([[Brokered against brokerless pub/sub: where the single point of failure sits]]). So arriving on the network proves nothing about the sender. Zero trust is the name for that conclusion: location grants no trust.

**How it works.** DDS Security shows how a brokerless bus gets secured. Authentication rides on discovery ([[Discovery without a registry: multicast, gossip, static peers and the discovery storm]]): peers run a handshake using certificates from a fleet identity authority. A signed permissions document limits which topics and keys each participant may read or write. A governance document sets, per topic, whether discovery, metadata and payload are signed or encrypted. Per-topic keys are exchanged among authenticated participants. So confidentiality and integrity hold with no server in the loop. MQTT does the same job at the broker with TLS. Because a node may be unreachable for the whole mission, its identity, trusted roots, permissions and current keys are installed before launch. Rotation is designed for a node that misses the window: validity periods overlap, and new keys travel as signed data.

**Where it breaks.** Protection is chosen per topic to spare CPU and bandwidth, so someone has to choose well. Authentication does not prove the software is sane; permissions and behavioural limits are what bound a compromised node. And some doors bypass the bus entirely: the debug port ([[Debug and bring-up: JTAG, SWD, boundary scan and the serial console]]), the update image ([[Fleet updates: A/B over-the-air with rollback and schema evolution on the bus]]), and inputs that do not come from nodes at all, such as satellite signals. Each needs its own closing.

**Nearest thing you already know.** Mutual TLS between microservices, with a service mesh issuing short-lived certificates. The analogy stops at the certificate authority. The mesh's CA is always reachable; a fleet node must carry everything it will ever trust before it leaves, which [[DDIL: denied, degraded, intermittent and limited communications, and what must therefore live on the edge]] makes non-negotiable.

## Notes

DDS Security and NIST SP 800-207 are primary; the provisioning and rotation practice is drawn from Anduril's offline-certificate guidance (vendor) and general practice, marked thin on that criterion.

## Sources

- [OMG DDS Security v1.1](sources/autonomous-edge-systems/omg-dds-security-1-1.md)
- [NIST SP 800-207 Zero Trust Architecture](sources/autonomous-edge-systems/nist-sp-800-207-zero-trust.md)
- [Anduril Lattice SDK: connecting at the edge](sources/autonomous-edge-systems/anduril-lattice-sdk-docs.md)
