---
slug: cursor-on-target-and-tak
name: "Cursor on Target: what, when, where, with a stale time"
subjects: [autonomous-edge-systems]
kind: protocol
layer: black_box
state: unseen
confirmed: true
source_confidence: thin
is_a: []
part_of: []
requires: ["[[UDP: the datagram service]]", "[[Publish/subscribe: decoupling producers and consumers in space, time and synchronisation]]"]
causes: []
neighbour: ["[[Entities and tracks: the common operating picture as keyed, expiring facts with provenance]]", "[[Open architectures: MOSA, SOSA, FACE, JAUS and STANAG 4586 as interface standards for a many-vendor fleet]]", "[[Stale world state acted on as fresh: bounded staleness and the expiry on every fact]]"]
same_principle: []
analogy:
  - target: "[[A minimal JSON event with an id, a type, a timestamp and a time-to-live, posted to a topic that anyone may consume]]"
    breaks_where: "the JSON event's time-to-live is a cache hint; a CoT event's stale time is a statement about the world, after which the thing it describes must be assumed to have moved or gone, and its position carries an error radius at a stated confidence that a consumer is expected to use, not display"
criteria_version: 1
criteria:
  - id: c1
    slot: problem
    text: "States the problem it solved and why so little was standardised: systems from many makers each had a rich internal model of what they tracked and none could read the others', so MITRE in 2002 defined the smallest message that every one of them could both produce and consume, what a thing is, when it was seen and where it was ('what, when, where'), as a short XML event, and left everything else to an extensible detail element; the smallness is the point, since a format that demands more than a maker's system knows is one that system cannot emit."
    axes: {accuracy: 1, mechanism: 0.5}
    must_not: false
    source: sources/autonomous-edge-systems/cursor-on-target-and-tak.md
    source_confidence: thin
    audience_variant: "a newcomer may say 'a tiny message that says what it is, when it was seen and where, that every system can read'"
  - id: c2
    slot: mechanism
    text: "Explains the fields and what each one commits the sender to: an event has a uid that identifies the thing across reports, a hierarchical type string whose characters encode affiliation, domain and function (a-f-G-E-S is friendly ground equipment), a time at which the report was made, a start from which it is valid and a stale time after which 'the event should be considered expired', and a how that says how the position was obtained (a human reading a GPS, a machine, a hand entry); the point carries latitude, longitude and height on a stated datum plus ce and le, the horizontal and vertical error in metres at 95 % confidence; so every report states its own identity, age, lifetime, provenance and uncertainty, which is everything a consumer needs to merge it, weigh it and drop it."
    axes: {mechanism: 1, accuracy: 0.5}
    must_not: false
    source: sources/autonomous-edge-systems/cursor-on-target-and-tak.md
    source_confidence: thin
  - id: c3
    slot: mechanism
    text: "Explains how it travels and why that matters at the edge: a CoT event is a self-contained datagram, so it can be sent over UDP multicast on a local or mesh network with no server at all, which is how TAK clients see each other on a radio net, or through a TAK server over TCP with TLS when a server is reachable, and the same event can be relayed by any system that does not understand its detail element because the mandatory part is enough to place it on a map; so it is the fleet's lowest common denominator, the message that still works when nothing else does."
    axes: {mechanism: 1, transfer: 0.5}
    must_not: false
    source: sources/autonomous-edge-systems/cursor-on-target-and-tak.md
    source_confidence: thin
  - id: c4
    slot: limits
    text: "Gives the limits: a stale time is a promise about the world that the sender must set honestly (sixty seconds for a walking person, far less for an aircraft), and a consumer that keeps a stale event on the map is showing a thing that may not be there; the detail element is free-form, so interoperation beyond what-when-where depends on agreed sub-schemas and degrades to display-only between systems that do not share them; XML over UDP is verbose for a thin link and unreliable without a server, so a fleet uses CoT for the position report that must reach everyone and a richer, compact model for its own bus."
    axes: {transfer: 1, accuracy: 0.5}
    must_not: false
    source: sources/autonomous-edge-systems/cursor-on-target-and-tak.md
    source_confidence: thin
  - id: c5
    slot: connection
    text: "Connects it: it rides on [[UDP: the datagram service]] as a datagram and is published to anyone listening, [[Publish/subscribe: decoupling producers and consumers in space, time and synchronisation]]; it is the minimal form of the record in [[Entities and tracks: the common operating picture as keyed, expiring facts with provenance]]; its stale field is the rule of [[Stale world state acted on as fresh: bounded staleness and the expiry on every fact]] made explicit in the message, and it is the smallest of the [[Open architectures: MOSA, SOSA, FACE, JAUS and STANAG 4586 as interface standards for a many-vendor fleet]]."
    axes: {structure: 1, transfer: 0.5}
    must_not: false
    source: sources/autonomous-edge-systems/cursor-on-target-and-tak.md
    source_confidence: thin
  - id: m1
    text: "'a position report with no error field is more precise than one that states a large error'"
    axes: {accuracy: 1}
    must_not: true
    source: sources/autonomous-edge-systems/cursor-on-target-and-tak.md
    source_confidence: thin
  - id: m2
    text: "'the stale time is when the message should be deleted from the log, not when the position stops being believed'"
    axes: {accuracy: 1}
    must_not: true
    source: sources/autonomous-edge-systems/cursor-on-target-and-tak.md
    source_confidence: thin
sample_prompts:
  - lens: scenario
    text: "Two teams' tablets on the same radio net show each other's positions, but one team's markers vanish from the other's screens every minute and reappear a few seconds later, while their own stay solid. Explain what field is producing the behaviour and what each team's sender is doing differently."
  - lens: what_if
    text: "If the position report format dropped the error fields to save bytes on a thin link, what would a fusion engine receiving reports of the same object from a hand-held and a radar have to assume, and what would go wrong?"
  - lens: why_not
    text: "Why not standardise the full track model with all its attributes, so that systems share everything rather than a minimum?"
---

# Cursor on Target: what, when, where, with a stale time

**In one breath.** Cursor on Target (CoT) is the smallest message every system can agree on: what a thing is, when it was seen, where it is, and when to stop believing it. TAK tools speak it, and so does almost everything that has to share a map with them.

**Why it exists.** Each maker's system held a rich model of what it tracked, and none could read the others'. Rather than force one big model on everyone, MITRE defined the minimum any of them could produce and consume: a short XML event, with an extensible detail element for everything else.

**How it works.** An event carries a uid that stays the same across reports of one thing. It has a hierarchical type: a-f-G-E-S reads as friendly ground equipment. It has a time, a start, and a stale time after which the report expires. A "how" field says how the fix was obtained. The point gives position on a stated datum, with horizontal and vertical error in metres at 95 % confidence. So every report states its identity, age, lifetime, provenance and uncertainty, which is exactly what a consumer needs to merge it, weigh it and drop it. Each event is a self-contained datagram over [[UDP: the datagram service]]. It can go out by multicast on a radio net with no server, or through a TAK server when one is reachable. Any system can relay it without understanding its detail.

**Where it breaks.** The stale time is only as good as the sender's honesty about it; see [[Stale world state acted on as fresh: bounded staleness and the expiry on every fact]]. The free-form detail degrades to display-only between systems that share no sub-schema. And XML is verbose on a thin link. So fleets use CoT for the report that must reach everyone, and a compact model on their own bus, such as [[Entities and tracks: the common operating picture as keyed, expiring facts with provenance]].

**Nearest thing you already know.** A minimal JSON event with an id, a type, a timestamp and a time-to-live, posted to a topic anyone may consume, as in [[Publish/subscribe: decoupling producers and consumers in space, time and synchronisation]]. The analogy stops at meaning: the stale time is a statement about the world, not the queue, and the error radius is meant to be used, not displayed.

## Notes

MITRE's own documents and tak.gov blocked fetches; the schema fields are from an open-source TAK server's documentation that restates them, and the transport description is from general TAK documentation. Hence `thin`.

## Sources

- [Cursor on Target and TAK](sources/autonomous-edge-systems/cursor-on-target-and-tak.md)
