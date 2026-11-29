---
slug: ports-and-demultiplexing
name: "Ports and demultiplexing"
subjects: [internet-transport]
kind: mechanism
layer: black_box
state: unseen
confirmed: true
source_confidence: solid
is_a: []
part_of: ["[[Internet (TCP/IP) model]]"]
requires: ["[[Transport layer]]", "[[Addressing at each layer]]"]
causes: []
neighbour: ["[[The socket interface]]", "[[TCP segment and UDP datagram headers]]"]
same_principle: ["[[Service access point]]", "[[Multiplexing and splitting between layers]]"]
analogy: []
criteria_version: 1
criteria:
  - id: c1
    slot: problem
    text: "Explains the gap ports fill: an IP address names a host, but many programs on one host talk to many programs elsewhere at the same time, so the transport layer needs a second identifier that says which program a unit is for and keeps the conversations apart"
    axes: {accuracy: 1, mechanism: 0.5}
    must_not: false
    source: sources/internet-transport/cnp3-udp.md
    source_confidence: solid
    audience_variant: "a newcomer may say 'the address gets the letter to the building, the port gets it to the right desk'"
  - id: c2
    slot: mechanism
    text: "Describes how delivery works: every segment and datagram carries a 16-bit source and destination port; a UDP receiver delivers by destination port alone, while a TCP receiver looks up the full four-tuple of both addresses and both ports, which is why one listening port can hold thousands of distinct connections"
    axes: {mechanism: 1}
    must_not: false
    source: sources/internet-transport/cnp3-tcp.md
    source_confidence: solid
  - id: c3
    slot: mechanism
    text: "Explains the conventions and why they exist: servers listen on system (0-1023) or registered (1024-49151) numbers so that clients can find them without a directory, clients take an ephemeral port from the dynamic range chosen by the operating system because nobody needs to find them, and the reply simply swaps source and destination"
    axes: {accuracy: 1, mechanism: 0.5}
    must_not: false
    source: sources/internet-transport/rfc6335.md
    source_confidence: solid
  - id: c4
    slot: limits
    text: "Explains the scope and the limits: a port means something only within one host and one transport protocol (TCP 53 and UDP 53 are different doors), the 16-bit space bounds concurrent endpoints and ephemeral reuse, and because ports are the only transport field a middlebox understands, NATs rewrite them and firewalls filter on them"
    axes: {accuracy: 0.5, transfer: 1}
    must_not: false
    source: sources/internet-transport/rfc768.md
    source_confidence: solid
  - id: c5
    slot: connection
    text: "Ties it to the model: a port is a transport service access point address, the same device as the LLC SAP fields one layer down, and demultiplexing by port is the transport instance of the generic mechanism by which one lower connection carries several upper ones"
    axes: {structure: 1, transfer: 1}
    must_not: false
    source: sources/osi-model/itu-t-x200.md
    source_confidence: solid
  - id: m1
    text: "'a server can only serve one client at a time on port 80 because the port is in use'"
    axes: {accuracy: 1}
    must_not: true
    source: sources/internet-transport/cnp3-tcp.md
    source_confidence: solid
  - id: m2
    text: "'a port is a physical socket on the network card'"
    axes: {accuracy: 1}
    must_not: true
    source: sources/internet-transport/rfc768.md
    source_confidence: solid
sample_prompts:
  - lens: scenario
    text: "A web server has 20,000 clients connected and all of them are talking to port 443. Explain how each arriving segment finds its own connection and what the operating system must have stored for that to work."
  - lens: what_if
    text: "If the transport header carried only a destination port and no source port, what would still work for a one-way stream and what would break for a request-reply exchange?"
  - lens: why_not
    text: "Why not let addresses alone do the job by giving every program on a host its own address?"
---

# Ports and demultiplexing

**In one breath.** The IP address gets a packet to the machine; the port gets it to the right program on that machine. "It is listening on 443" is a statement about ports.

**Why it exists.** An address names a host. But one host runs a browser, a mail client and a DNS lookup all at once, each talking to different programs elsewhere. Without a second identifier the transport layer could not tell which program a packet is for or keep the conversations apart. Giving every program its own IP address would be the alternative, and nobody wants that.

**How it works.** Every TCP segment and UDP datagram carries a 16-bit source port and destination port, as laid out in [[TCP segment and UDP datagram headers]]. When a unit arrives, the transport looks it up. UDP delivers by destination port alone. TCP looks up all four values: both addresses and both ports. That is why one server port can hold thousands of connections at once; each client's address and port make its four-tuple unique. Servers sit on well-known or registered numbers so clients can find them without a directory. Clients take an ephemeral port the operating system picks, because nobody needs to find them. The reply simply swaps source and destination. The program sees all this through [[The socket interface]], where binding to a port is how it claims its door.

**Where it breaks.** A port means something only within one host and one transport protocol: TCP 53 and UDP 53 are different doors. It is a number in a header, not a physical socket on the card. The 16-bit space limits how many concurrent endpoints a host can have and how soon ephemeral ports get reused. And because ports are the only transport field most middleboxes understand, NATs rewrite them and firewalls filter on them, so changing how ports are used is hard.

**Nearest thing you already know.** The address is the building, the port is the desk. The analogy stops for TCP: a letter goes to a desk, but a TCP segment goes to one conversation at that desk, picked by who sent it as well as where it is going.

## Notes

In OSI vocabulary a port is a transport [[Service access point]] address, and demultiplexing by port is the transport instance of [[Multiplexing and splitting between layers]]. The registry (RFC 6335) splits the space into system ports (0-1023), user ports (1024-49151) and dynamic ports (49152-65535).

Implementations differ from the registry on the ephemeral range (CNP3 notes this; Linux, for example, uses a different default range), so the "officially 49152-65535" figure is the standard's, not every host's.

## Sources

- [RFC 768](sources/internet-transport/rfc768.md)
- [RFC 6335](sources/internet-transport/rfc6335.md)
- [CNP3: UDP](sources/internet-transport/cnp3-udp.md)
- [CNP3: TCP](sources/internet-transport/cnp3-tcp.md)
- [ITU-T X.200](sources/osi-model/itu-t-x200.md)
