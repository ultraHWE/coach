---
slug: mss-and-path-mtu
name: "Maximum segment size and path MTU"
subjects: [internet-transport]
kind: trade_off
layer: black_box
state: unseen
confirmed: true
source_confidence: solid
is_a: []
part_of: ["[[TCP: the reliable byte-stream service]]"]
requires: ["[[TCP segment and UDP datagram headers]]", "[[Encapsulation and decapsulation]]", "[[Network layer]]"]
causes: []
neighbour: ["[[Protocol data unit, service data unit and control information]]", "[[TCP three-way handshake]]"]
same_principle: []
analogy: []
criteria_version: 1
criteria:
  - id: c1
    slot: problem
    text: "Explains the sizing problem: TCP must cut the stream into segments, and a segment that makes an IP packet larger than the smallest link on the path is either fragmented, which is costly and fragile because losing one fragment loses the whole packet and some middleboxes drop fragments, or dropped outright; yet segments that are too small waste header bytes and per-packet work, so the size is a trade-off with a hard upper edge"
    axes: {accuracy: 1, mechanism: 0.5}
    must_not: false
    source: sources/internet-transport/rfc9293.md
    source_confidence: solid
    audience_variant: "a newcomer may say 'parcels as big as the narrowest door on the route allows, and no bigger'"
  - id: c2
    slot: mechanism
    text: "Describes the two mechanisms: each end announces in its SYN the largest segment it can receive (the MSS option, defaulting to 536 bytes for IPv4 and 1220 for IPv6 if absent), and the sender uses the smaller of that and what its own IP layer can send; path MTU discovery then sends with the don't-fragment bit set and shrinks the segment when a router reports the packet too big"
    axes: {mechanism: 1, accuracy: 0.5}
    must_not: false
    source: sources/internet-transport/rfc9293.md
    source_confidence: solid
  - id: c3
    slot: limits
    text: "Explains the failure modes: if the routers' too-big messages are filtered, discovery stalls and large transfers hang while small exchanges work (the black-hole symptom), which is why packetization-layer discovery probes with the segments themselves; and the MSS is a receive limit announced by a host, not a promise about any link on the path"
    axes: {mechanism: 0.5, transfer: 1}
    must_not: false
    source: sources/internet-transport/rfc9293.md
    source_confidence: solid
  - id: c4
    slot: connection
    text: "Connects it: the arithmetic is encapsulation overhead (a 1500-byte Ethernet MTU less 20 bytes of IP and 20 of TCP header leaves 1460), it is the transport instance of segmenting a service data unit to fit a protocol's maximum unit, and it is settled during the handshake because the MSS option is only valid on SYN segments"
    axes: {structure: 1, transfer: 1}
    must_not: false
    source: sources/internet-transport/cnp3-tcp.md
    source_confidence: solid
  - id: m1
    text: "'the MSS is the size of the whole packet including the headers'"
    axes: {accuracy: 1}
    must_not: true
    source: sources/internet-transport/rfc9293.md
    source_confidence: solid
  - id: m2
    text: "'IP fragmentation makes segment sizing unnecessary, since IP will split anything too big'"
    axes: {accuracy: 1}
    must_not: true
    source: sources/internet-transport/rfc8085.md
    source_confidence: solid
sample_prompts:
  - lens: scenario
    text: "Users can log in to a site and browse small pages, but every large download hangs after the first few kilobytes, and only through one particular tunnel. Give the mechanism, the message that is going missing, and the cheapest check."
  - lens: what_if
    text: "If both ends announced a 9000-byte limit but a 1500-byte link lay in the middle, what happens to the first large segment under each of the two discovery mechanisms?"
  - lens: why_not
    text: "Why not always send the smallest safe segment and avoid the whole discovery problem?"
---

# Maximum segment size and path MTU

**In one breath.** MSS is the biggest chunk of payload TCP will put in one segment, and path MTU is the biggest packet that fits through every link on the route. You want segments as large as the narrowest link allows, and no larger.

**Why it exists.** TCP has to cut its byte stream into segments. Make them big and you send fewer packets, take fewer interrupts and waste fewer bytes on headers. But if a segment makes the IP packet bigger than the smallest link on the path, it is either fragmented or dropped. Fragmentation is fragile: lose one fragment and the whole packet is gone, and some firewalls and middleboxes drop fragments, or the ICMP messages about them. So the size is a trade-off with a hard upper edge.

**How it works.** During the [[TCP three-way handshake]], each end puts in its SYN the largest segment it can receive. The sender then uses the smaller of that number and what its own IP layer can send. The usual 1460 comes from [[Encapsulation and decapsulation]] arithmetic: a 1500-byte Ethernet frame payload minus 20 bytes of IP header and 20 of TCP. If the option is missing, the default is 536 bytes for IPv4 and 1220 for IPv6. Path MTU discovery handles the links in between: send with the don't-fragment bit set, and when a router reports "packet too big", shrink the segment.

**Where it breaks.** Many networks filter those "too big" messages. Then discovery stalls: logins and small pages work, large downloads hang. That is the black-hole symptom, and it is why packetization-layer discovery probes with the segments themselves instead of trusting the router's report. Also, the MSS is a host's receive limit, not a promise about any link on the path, and it counts payload only, not headers. It is the transport's version of cutting a [[Protocol data unit, service data unit and control information]] down to a protocol's maximum unit over the [[Network layer]], as laid out in [[TCP segment and UDP datagram headers]].

**Nearest thing you already know.** It is sizing parcels for the narrowest door on the delivery route. The analogy stops because a courier can see the door, while TCP often learns about the narrow link only from a router's error message, and that message may never arrive.

## Notes

No user notes yet. Path MTU discovery is RFC 1191 (IPv4) and RFC 8201 (IPv6); packetization-layer PMTUD is RFC 4821. The goals and the MSS rules are in RFC 9293 section 3.7.

## Sources

- [RFC 9293](sources/internet-transport/rfc9293.md)
- [CNP3: TCP](sources/internet-transport/cnp3-tcp.md)
- [RFC 8085](sources/internet-transport/rfc8085.md)
- [ITU-T X.200](sources/osi-model/itu-t-x200.md)
