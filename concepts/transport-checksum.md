---
slug: transport-checksum
name: "The transport checksum"
subjects: [internet-transport]
kind: mechanism
layer: black_box
state: unseen
confirmed: true
source_confidence: solid
is_a: []
part_of: ["[[Internet (TCP/IP) model]]"]
requires: ["[[TCP segment and UDP datagram headers]]", "[[Network layer]]"]
causes: []
neighbour: ["[[Data link layer]]", "[[UDP: the datagram service]]"]
same_principle: ["[[End-to-end versus hop-by-hop functions]]"]
analogy: []
criteria_version: 1
criteria:
  - id: c1
    slot: problem
    text: "Explains why an end-to-end integrity check exists although every link already has a CRC: corruption can happen inside routers, in memory, on buses and in software between the link checks, and only a check computed by the sending host and verified by the receiving host covers the whole path"
    axes: {accuracy: 1, mechanism: 0.5}
    must_not: false
    source: sources/internet-transport/rfc8085.md
    source_confidence: solid
    audience_variant: "a newcomer may say 'each courier checks the parcel on their leg, but the recipient still counts the contents against the packing list'"
  - id: c2
    slot: mechanism
    text: "Describes what it covers and how: a 16-bit ones'-complement sum over the transport header, the payload and a pseudo-header borrowed from IP (the two addresses, the protocol number and the length), so that a unit delivered to the wrong host or wrong protocol, or truncated, fails the check and is discarded instead of delivered"
    axes: {mechanism: 1, accuracy: 0.5}
    must_not: false
    source: sources/internet-transport/rfc768.md
    source_confidence: solid
  - id: c3
    slot: limits
    text: "States what it does not do: it is a weak code that misses some multi-bit errors and detects no deliberate change, so applications that care add a CRC or a cryptographic hash; the UDP checksum is optional in IPv4 (zero means none was computed) but mandatory in IPv6, because the IPv6 header has no checksum of its own"
    axes: {accuracy: 1, transfer: 0.5}
    must_not: false
    source: sources/internet-transport/rfc8085.md
    source_confidence: solid
  - id: c4
    slot: connection
    text: "Connects it: it is the end-to-end counterpart of the hop-by-hop link CRC and catches what the links cannot; the pseudo-header is a deliberate layering violation left from when TCP and IP were one protocol; and it is the one reliability feature UDP has, which is why unreliable does not mean may deliver garbage"
    axes: {structure: 1, transfer: 1}
    must_not: false
    source: sources/internet-transport/cnp3-udp.md
    source_confidence: solid
  - id: m1
    text: "'the checksum protects against tampering with the packet'"
    axes: {accuracy: 1}
    must_not: true
    source: sources/internet-transport/rfc8085.md
    source_confidence: solid
  - id: m2
    text: "'the link-layer CRC makes a transport checksum redundant'"
    axes: {accuracy: 1}
    must_not: true
    source: sources/internet-transport/rfc8085.md
    source_confidence: solid
sample_prompts:
  - lens: scenario
    text: "A file server disables its datagram checksums for speed, and some clients begin to see silently corrupted files although every link reports zero CRC errors. Explain where the corruption can arise and why the link checks never saw it."
  - lens: what_if
    text: "If the pseudo-header were dropped from the computation, what class of error would a receiver stop catching? Give one concrete way it could occur."
  - lens: why_not
    text: "Why did the designers accept a weak 16-bit sum rather than the stronger CRC that data links use?"
---

# The transport checksum

**In one breath.** TCP and UDP each carry a small checksum that the sending host computes and the receiving host checks, so corruption anywhere along the path gets caught at the end. It also catches packets that land at the wrong host.

**Why it exists.** Every link already has a CRC, so why another check? Because corruption also happens between the links: inside routers, in memory, on buses, in software. The link CRCs never see that. Only a check computed by the sender and verified by the receiver covers the whole path. CNP3 tells the story of NFS servers that turned off UDP checksums for speed and got corruption that was very hard to track down.

**How it works.** The sender adds up the transport header and the data as 16-bit words in ones'-complement arithmetic, then takes the complement. It also folds in a pseudo-header borrowed from IP: both addresses, the protocol number and the length. Those fields are never sent twice; both ends just include them in the sum. So a unit delivered to the wrong host, handed to the wrong transport protocol, or truncated fails the check. A unit that fails is discarded, not delivered. For UDP this is the one reliability feature it has, which is why "unreliable" means "may be lost", not "may be garbage". The field sits in the [[TCP segment and UDP datagram headers]].

**Where it breaks.** It is a weak code. It misses some multi-bit errors, and it detects no deliberate change at all; it is not tamper protection. Applications that care add their own CRC or cryptographic hash. In IPv4 a UDP sender may put zero to mean "no checksum computed". In IPv6 the checksum is mandatory, because the IPv6 header has no checksum of its own. And the pseudo-header is a deliberate layering violation, left over from when TCP and IP were one protocol and the transport still reached into the [[Network layer]].

**Nearest thing you already know.** Each courier checks the parcel on their own leg, but the recipient still counts the contents against the packing list. The analogy stops because a packing list catches a missing item for certain, while a 16-bit sum only makes most errors visible, and anyone who changes the contents on purpose can fix the sum too.

## Notes

No user notes yet. It is the end-to-end counterpart of the hop-by-hop link CRC in the [[Data link layer]] ([[End-to-end versus hop-by-hop functions]]), and the datagram service that leans on it is [[UDP: the datagram service]]. The checksum definition is RFC 768 and RFC 9293 section 3.1; RFC 9293 says the pseudo-header "gives protection against misrouted segments". RFC 8085 calls the check a "statistical guarantee", "not strong from a coding or cryptographic perspective".

## Sources

- [RFC 768](sources/internet-transport/rfc768.md)
- [RFC 9293](sources/internet-transport/rfc9293.md)
- [RFC 8085](sources/internet-transport/rfc8085.md)
- [CNP3: UDP](sources/internet-transport/cnp3-udp.md)
- [CNP3: reliable data transfer](sources/internet-transport/cnp3-reliability.md)
