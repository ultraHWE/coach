---
slug: transport-segment-and-datagram
name: "TCP segment and UDP datagram headers"
subjects: [internet-transport]
kind: data_structure
layer: black_box
state: unseen
confirmed: true
source_confidence: solid
is_a: ["[[Protocol data unit, service data unit and control information]]"]
part_of: ["[[Internet (TCP/IP) model]]"]
requires: ["[[Protocol data unit, service data unit and control information]]", "[[Encapsulation and decapsulation]]"]
causes: []
neighbour: ["[[The transport checksum]]", "[[Maximum segment size and path MTU]]", "[[Ports and demultiplexing]]"]
same_principle: []
analogy: []
criteria_version: 1
criteria:
  - id: c1
    slot: problem
    text: "Explains why the header exists and why the two differ so much: the transport peer needs control information the network layer does not carry (which program, which byte this is, what has been received, how much may be sent), and UDP needs only the first of these, so its header is 8 bytes while TCP's is at least 20"
    axes: {accuracy: 1, mechanism: 0.5}
    must_not: false
    source: sources/internet-transport/rfc9293.md
    source_confidence: solid
    audience_variant: "a newcomer may say 'the envelope the transport layer writes for its twin on the other machine; UDP's envelope only has the desk number on it'"
  - id: c2
    slot: mechanism
    text: "Walks the TCP fields by purpose rather than by name: ports so the receiver can demultiplex, sequence and acknowledgement numbers so loss and duplicates can be seen, the window so the receiver can throttle the sender, the flags (SYN, ACK, FIN, RST) so the connection state machine can be driven, the checksum so corruption is caught, and the data offset so options such as MSS can be appended"
    axes: {mechanism: 1, structure: 0.5}
    must_not: false
    source: sources/internet-transport/rfc9293.md
    source_confidence: solid
  - id: c3
    slot: limits
    text: "Explains what fixed widths cost: 16-bit ports and window and 32-bit sequence numbers bound what the protocol can express, which is why window scaling, timestamps and selective acknowledgements had to be added as negotiated options, and every header byte is payload the IP packet can no longer carry"
    axes: {accuracy: 0.5, transfer: 1}
    must_not: false
    source: sources/internet-transport/cnp3-tcp.md
    source_confidence: solid
  - id: c4
    slot: connection
    text: "Ties it to the model: a segment or datagram is the transport protocol data unit, becomes the IP service data unit when handed down, and the transport and IP headers are kept separate precisely so that host-level protocols other than TCP can exist above IP, which was not true when the two were one protocol"
    axes: {structure: 1, transfer: 0.5}
    must_not: false
    source: sources/internet-transport/rfc9293.md
    source_confidence: solid
  - id: m1
    text: "'the segment carries the destination IP address, which is how TCP knows where to send it'"
    axes: {accuracy: 1}
    must_not: true
    source: sources/internet-transport/rfc9293.md
    source_confidence: solid
  - id: m2
    text: "'UDP has no header; it is just raw data inside IP'"
    axes: {accuracy: 1}
    must_not: true
    source: sources/internet-transport/rfc768.md
    source_confidence: solid
sample_prompts:
  - lens: scenario
    text: "Two captured units leave the same host for the same server: one has an 8-byte transport header, the other 32 bytes. Say what each must contain, what the extra bytes buy, and what that tells you about the two conversations."
  - lens: what_if
    text: "If the window field had been 32 bits wide from the start, which later extension would never have been needed, and what did its absence cost on long, fast paths?"
  - lens: why_not
    text: "Why are the two hosts' addresses not repeated in the transport header, given that the checksum covers them anyway?"
---

# TCP segment and UDP datagram headers

**In one breath.** The transport header is the note one end's TCP or UDP writes for its twin on the other machine. UDP's is 8 bytes and says little more than which program; TCP's is at least 20 and runs a whole conversation.

**Why it exists.** IP gets a packet to a host. The transport peer needs more than that: which program the data is for, which byte this is, what has already arrived, how much more may be sent. UDP needs only the first of those, so its header is tiny. TCP needs all of them. Neither header repeats the IP addresses; those stay in the IP header.

**How it works.** UDP carries four small fields: source port, destination port, length and checksum. TCP starts with the same ports, so the receiver can do [[Ports and demultiplexing]]. Then come sequence and acknowledgement numbers, so loss and duplicates show up. A window lets the receiver throttle the sender. Flags such as SYN, ACK, FIN and RST drive the connection's state machine. A checksum catches corruption; see [[The transport checksum]]. A data offset says where the header ends, so options like the segment size can be tacked on. Each field exists for one job. When the segment is handed down, it is wrapped in an IP datagram, which is [[Encapsulation and decapsulation]] in action.

**Where it breaks.** Fixed widths set hard limits. Ports and the window are 16 bits, sequence numbers 32. That is why window scaling, timestamps and selective acknowledgements had to come later as negotiated options. And every header byte is a byte of payload the packet can no longer carry, which feeds straight into [[Maximum segment size and path MTU]].

**Nearest thing you already know.** It is the envelope inside the envelope: IP writes the street address, the transport writes the desk and the page number. The analogy stops because a TCP header also carries replies to the other side (acknowledgements and window) on every segment, so each envelope is both a letter and a receipt.

## Notes

No user notes yet. In OSI vocabulary the segment is the transport [[Protocol data unit, service data unit and control information]] and becomes the network layer's SDU inside an IP datagram. The field list is RFC 9293 section 3.1 (flags CWR, ECE, URG, ACK, PSH, RST, SYN, FIN; 4-bit data offset; urgent pointer). RFC 9293 notes that the IP header fields were once part of TCP and that splitting them off "allows for the existence of host-level protocols other than TCP".

## Sources

- [RFC 9293](sources/internet-transport/rfc9293.md)
- [RFC 768](sources/internet-transport/rfc768.md)
- [CNP3: TCP](sources/internet-transport/cnp3-tcp.md)
