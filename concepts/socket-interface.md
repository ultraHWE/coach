---
slug: socket-interface
name: "The socket interface"
subjects: [internet-transport]
kind: interface
layer: black_box
state: unseen
confirmed: true
source_confidence: thin
is_a: []
part_of: ["[[Internet (TCP/IP) model]]"]
requires: ["[[Ports and demultiplexing]]", "[[Service, protocol and interface]]"]
causes: []
neighbour: ["[[TCP: the reliable byte-stream service]]", "[[UDP: the datagram service]]"]
same_principle: ["[[Service access point]]"]
analogy: []
criteria_version: 1
criteria:
  - id: c1
    slot: problem
    text: "Explains why an interface concept is needed at all: the protocols define what crosses the network, not how a program asks for a connection or hands over bytes, so each operating system needs a local boundary where applications create endpoints, attach them to ports and send and receive"
    axes: {accuracy: 1, mechanism: 0.5}
    must_not: false
    source: sources/internet-transport/rfc9293.md
    source_confidence: solid
    audience_variant: "a newcomer may say 'the plug in the wall: the program plugs in, the wiring behind it is the protocol'"
  - id: c2
    slot: mechanism
    text: "Describes the socket as that endpoint: a program creates one with stream or datagram semantics, binds or connects it to an address-and-port pair, and then reads and writes through it much like a file, while the transport entity underneath does the protocol work; RFC 9293 lists the minimum calls (open, send, receive, close, status, abort) every implementation must offer in some form"
    axes: {mechanism: 1}
    must_not: false
    source: sources/internet-transport/rfc9293.md
    source_confidence: thin
  - id: c3
    slot: limits
    text: "Explains what the interface hides and what leaks through: the program never sees segments, retransmissions or windows, but it feels them as a write that blocks when the peer's window is full, as a read on a stream that returns fewer bytes than were sent together, and as errors or resets reported only after the fact"
    axes: {mechanism: 0.5, transfer: 1}
    must_not: false
    source: sources/internet-transport/rfc9293.md
    source_confidence: thin
  - id: c4
    slot: connection
    text: "Places it in the model: the socket is the local interface to the transport service, which both OSI and the TCP specification deliberately leave unstandardised (RFC 9293 calls its own description 'at best, fictional'), and a bound socket is the concrete form of a transport service access point addressed by its port"
    axes: {structure: 1, transfer: 0.5}
    must_not: false
    source: sources/osi-model/itu-t-x200.md
    source_confidence: solid
  - id: m1
    text: "'a socket is the same thing as a TCP connection'"
    axes: {accuracy: 1}
    must_not: true
    source: sources/internet-transport/rfc9293.md
    source_confidence: solid
  - id: m2
    text: "'the socket calls are part of the TCP protocol, so every implementation must offer the same functions'"
    axes: {accuracy: 1}
    must_not: true
    source: sources/internet-transport/rfc9293.md
    source_confidence: solid
sample_prompts:
  - lens: scenario
    text: "A program writes one megabyte and the call does not return for three seconds, though the network is idle and no error appears. Explain what the endpoint is waiting for and which part of the transport is holding it."
  - lens: what_if
    text: "If a listening endpoint and an accepted connection's endpoint were the same object, what would a server be unable to do?"
  - lens: why_not
    text: "Why do neither the OSI model nor the TCP standard fix the calls a host must offer to programs, when they fix every bit that goes on the wire?"
---

# The socket interface

**In one breath.** A socket is the handle a program uses to talk over the network: you open one, point it at an address and port, and read and write it much like a file. The kernel does the TCP or UDP work underneath.

**Why it exists.** The protocols say what crosses the wire. They say nothing about how a program asks for a connection or hands over its bytes. Every operating system still needs a local boundary where applications create endpoints, attach them to ports and send and receive. The standards leave that boundary open on purpose; the TCP spec describes its own user interface only by function and calls the description "at best, fictional" because every system differs.

**How it works.** A program creates a socket with a type: stream for [[TCP: the reliable byte-stream service]], datagram for [[UDP: the datagram service]]. It binds it to a local port, and for a stream it connects to a remote address and port, or listens for others to connect. Then it sends and receives. The functions every implementation must offer in some form are open, send, receive, close, status and abort. The Berkeley sockets API is how almost every system offers them. A bound socket is where [[Ports and demultiplexing]] delivers arriving data.

**Where it breaks.** The socket hides segments, acknowledgements and windows, but you still feel them. A write blocks when the peer's window is full and the sender may not send more. A read on a stream can return any number of bytes, fewer or more than one write put in. A reset shows up only later, as an error on some call. And a socket is not a connection: one listening socket can hand out many connections, each with its own socket.

**Nearest thing you already know.** It is the plug in the wall: the program plugs in, and the wiring behind it is the protocol. The analogy stops because a plug gives you steady power, while a socket pushes back: it blocks, splits your data differently from how you wrote it, and reports failures late.

## Notes

In OSI terms a socket is the interface to the transport service and a bound socket is a transport [[Service access point]]; the model and the TCP standard both leave it unstandardised on purpose ([[Service, protocol and interface]]). RFC 9293 section 3.9 lists the user calls; RFC 768 likewise lists what a UDP user interface "should allow".

Source confidence is thin for the API-level points (c2, c3): the cached primary sources describe the interface only abstractly (RFC 9293 3.9, RFC 768), and no API reference (such as the socket(2) manual page) is cached. Suggest the user adds one before confirming c3.

## Sources

- [RFC 9293](sources/internet-transport/rfc9293.md)
- [RFC 768](sources/internet-transport/rfc768.md)
- [CNP3: UDP and the transport service](sources/internet-transport/cnp3-udp.md)
- [ITU-T X.200](sources/osi-model/itu-t-x200.md)
