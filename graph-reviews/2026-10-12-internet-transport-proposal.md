---
subject: internet-transport
date: 2026-10-12
trigger: add-subject
decisions:
  - {kind: concept, what: "the researcher's proposal (this document)", decision: approved, note: "see 2026-10-12-internet-transport.md for the per-item decisions"}
---

# Proposal: internet-transport (Internet transport: TCP and UDP)

Researcher proposal, 2026-10-12. 17 concepts, 129 links (66 cross-topic with `osi-model`), 12 cached sources under `sources/internet-transport/`. Everything is `confirmed: false`; nothing is used for gating or scheduling until the user approves. No existing file under `concepts/` was modified; links from existing OSI concepts to new ones live only in `inbox/links-internet-transport.yaml`.

## Sources

| file | title |
| --- | --- |
| sources/internet-transport/cnp3-reliability.md | Computer Networking: Principles, Protocols and Practice (Bonaventure, 3rd ed.) - Connecting two hosts: reliable data transfer |
| sources/internet-transport/cnp3-sharing.md | Computer Networking: Principles, Protocols and Practice (Bonaventure, 3rd ed.) - Sharing resources: network congestion and congestion control |
| sources/internet-transport/cnp3-tcp.md | Computer Networking: Principles, Protocols and Practice (Bonaventure, 3rd ed.) - The Transmission Control Protocol (with the congestion control section) |
| sources/internet-transport/cnp3-udp.md | Computer Networking: Principles, Protocols and Practice (Bonaventure, 3rd ed.) - The User Datagram Protocol (with the transport-service introduction) |
| sources/internet-transport/rfc5681.md | RFC 5681: TCP Congestion Control |
| sources/internet-transport/rfc6298.md | RFC 6298: Computing TCP's Retransmission Timer |
| sources/internet-transport/rfc6335.md | RFC 6335: IANA Procedures for the Service Name and Transport Protocol Port Number Registry |
| sources/internet-transport/rfc768.md | RFC 768: User Datagram Protocol |
| sources/internet-transport/rfc8085.md | RFC 8085: UDP Usage Guidelines |
| sources/internet-transport/rfc9000.md | RFC 9000: QUIC: A UDP-Based Multiplexed and Secure Transport |
| sources/internet-transport/rfc9114.md | RFC 9114: HTTP/3 |
| sources/internet-transport/rfc9293.md | RFC 9293: Transmission Control Protocol (TCP) |

Also cited from the first subject: `sources/osi-model/itu-t-x200.md` (SAP, segmenting, session release) and `sources/osi-model/rfc1122.md` (stateless routers, TCP and UDP as the Internet transports).

## Concepts

| slug | name | kind | layer | is-a | part-of | source confidence | criteria (must_not) |
| --- | --- | --- | --- | --- | --- | --- | --- |
| tcp-reliable-byte-stream | TCP: the reliable byte-stream service | protocol | black_box | - | tcp-ip-model | solid | 4 (2) |
| udp-datagram-service | UDP: the datagram service | protocol | black_box | - | tcp-ip-model | solid | 4 (2) |
| ports-and-demultiplexing | Ports and demultiplexing | mechanism | black_box | - | tcp-ip-model | solid | 5 (2) |
| socket-interface | The socket interface | interface | black_box | - | tcp-ip-model | thin | 4 (2) |
| transport-segment-and-datagram | TCP segment and UDP datagram headers | data_structure | black_box | protocol-data-unit | tcp-ip-model | solid | 4 (2) |
| tcp-three-way-handshake | TCP three-way handshake | mechanism | black_box | - | tcp-reliable-byte-stream | solid | 4 (2) |
| sequence-numbers-and-acknowledgements | Sequence numbers and cumulative acknowledgements | mechanism | black_box | - | tcp-reliable-byte-stream | solid | 4 (2) |
| retransmission-timeout | Retransmission and the retransmission timeout | mechanism | black_box | - | tcp-reliable-byte-stream | conflicting | 4 (2) |
| sliding-window-flow-control | Sliding window and flow control | mechanism | black_box | - | tcp-reliable-byte-stream | solid | 4 (2) |
| congestion-control-slow-start-aimd | Congestion control: slow start and AIMD | algorithm | black_box | - | tcp-reliable-byte-stream | solid | 4 (2) |
| loss-as-congestion-signal | Loss as the congestion signal: fast retransmit and recovery | mechanism | black_box | - | tcp-reliable-byte-stream | solid | 4 (2) |
| tcp-connection-teardown | TCP connection teardown | mechanism | black_box | - | tcp-reliable-byte-stream | solid | 4 (2) |
| transport-checksum | The transport checksum | mechanism | black_box | - | tcp-ip-model | solid | 4 (2) |
| mss-and-path-mtu | Maximum segment size and path MTU | trade_off | black_box | - | tcp-reliable-byte-stream | solid | 4 (2) |
| head-of-line-blocking | Head-of-line blocking | failure_mode | black_box | - | tcp-reliable-byte-stream | solid | 4 (2) |
| quic | QUIC | protocol | black_box | - | tcp-ip-model | solid | 4 (2) |
| tcp-vs-udp-choice | Choosing between TCP and UDP | trade_off | black_box | - | tcp-ip-model | solid | 4 (2) |

All 17 are `layer: black_box`, `state: unseen`, `subjects: [internet-transport]`. Criteria sit in the four slots (problem, mechanism, limits, connection), at most five points plus at most two `must_not` entries phrased as the wrong belief in quotes; each concept has three sample prompts (scenario, what_if, why_not) checked against the quality gate. The `requires` graph including the 106 existing confirmed edges is acyclic (checked by script; every new `requires` edge points from a new concept to an existing or new one, never the reverse).

### How the subject hangs together

- Two service concepts (`tcp-reliable-byte-stream`, `udp-datagram-service`) and the three things they share (`ports-and-demultiplexing`, `socket-interface`, `transport-segment-and-datagram`, `transport-checksum`) attach to the existing `tcp-ip-model` by `part_of`.
- TCP's mechanisms are `part_of` the TCP service concept and form a chain: handshake -> sequence numbers -> (retransmission timeout, sliding window) -> congestion control -> loss signal; teardown mirrors the handshake; MSS and head-of-line blocking hang off the segment and the stream.
- `quic` is the neighbour that requires UDP, TCP and head-of-line blocking; `tcp-vs-udp-choice` is the trade-off over both services.

## Links

129 proposed links in `inbox/links-internet-transport.yaml` (ids `it1`-`it129`). `it1`-`it105` are the frontmatter links of the new files; `it106`-`it129` run from existing OSI concepts to new ones.

| id | from | to | type (principle) | justification |
| --- | --- | --- | --- | --- |
| it1 | congestion-control-slow-start-aimd | tcp-reliable-byte-stream | part_of | RFC 9293 makes slow start and congestion avoidance mandatory parts of TCP |
| it2 | congestion-control-slow-start-aimd | sliding-window-flow-control | requires | the congestion window is a second bound on the same sliding window |
| it3 | congestion-control-slow-start-aimd | network-layer | requires | the problem being solved (queues, drops, a shared bottleneck) is a property of the connectionless network layer |
| it4 | congestion-control-slow-start-aimd | loss-as-congestion-signal | neighbour | the AIMD loop needs a signal; loss detection is where it comes from |
| it5 | congestion-control-slow-start-aimd | routing-and-relaying | neighbour | routers keep no per-flow state and forward each datagram independently, which is why the senders must regulate themselves |
| it6 | congestion-control-slow-start-aimd | udp-datagram-service | neighbour | UDP has no congestion control; RFC 8085 requires its applications to supply it |
| it7 | congestion-control-slow-start-aimd | end-to-end-vs-hop-by-hop | same_principle (end-to-end-vs-hop-by-hop) | congestion control at the ends with stateless routers is the end-to-end principle applied to a resource-sharing problem |
| it8 | head-of-line-blocking | tcp-reliable-byte-stream | part_of | it is the failure mode of TCP's in-order stream under multiplexing |
| it9 | head-of-line-blocking | tcp-reliable-byte-stream | requires | the stream's in-order promise is the cause |
| it10 | head-of-line-blocking | sequence-numbers-and-acknowledgements | requires | the receiver holds data behind a hole because delivery follows the sequence space |
| it11 | head-of-line-blocking | quic | neighbour | QUIC's independent streams are the designed cure |
| it12 | loss-as-congestion-signal | tcp-reliable-byte-stream | part_of | fast retransmit and fast recovery are TCP's loss-recovery algorithms |
| it13 | loss-as-congestion-signal | congestion-control-slow-start-aimd | requires | the reaction to the signal (halve or restart) is defined by AIMD and slow start |
| it14 | loss-as-congestion-signal | retransmission-timeout | requires | the timeout is one of the two loss detectors and the severe case of the signal |
| it15 | loss-as-congestion-signal | sequence-numbers-and-acknowledgements | neighbour | the duplicate ACK heuristic depends on cumulative acknowledgement |
| it16 | mss-and-path-mtu | tcp-reliable-byte-stream | part_of | segmentation is a TCP function; MSS and PMTUD are how it sizes segments |
| it17 | mss-and-path-mtu | transport-segment-and-datagram | requires | the MSS option is a header option and the segment is what is being sized |
| it18 | mss-and-path-mtu | encapsulation | requires | the arithmetic (1500 minus 20 minus 20) is the existing concept's overhead point |
| it19 | mss-and-path-mtu | network-layer | requires | the MTU, fragmentation and the ICMP too-big message are network-layer facts |
| it20 | mss-and-path-mtu | protocol-data-unit | neighbour | segmenting an SDU to fit a protocol's maximum PDU size is the existing concept's c4 |
| it21 | mss-and-path-mtu | tcp-three-way-handshake | neighbour | the MSS option is carried only in SYN segments |
| it22 | ports-and-demultiplexing | tcp-ip-model | part_of | port numbers are the Internet model's transport-layer addresses, shared by TCP and UDP |
| it23 | ports-and-demultiplexing | transport-layer | requires | X.200 gives the transport layer the job of identifying session entities by transport addresses, several per network address; ports are that |
| it24 | ports-and-demultiplexing | layer-addressing | requires | the existing concept's point that several transport addresses map to one network address is the basis of port numbers |
| it25 | ports-and-demultiplexing | socket-interface | neighbour | a socket is bound to a port; the two are often confused and must be told apart |
| it26 | ports-and-demultiplexing | transport-segment-and-datagram | neighbour | the port fields are the first two fields of both headers |
| it27 | ports-and-demultiplexing | service-access-point | same_principle (service-access-point) | a port is a transport SAP address, the same device as the LLC DSAP/SSAP fields one layer down |
| it28 | ports-and-demultiplexing | multiplexing-across-layers | same_principle (multiplexing-across-layers) | demultiplexing by port is the transport instance of one lower connection carrying several upper ones, with the identifier carried in the PCI |
| it29 | quic | tcp-ip-model | part_of | QUIC is an Internet transport protocol (RFC 9000) even though it rides in UDP |
| it30 | quic | udp-datagram-service | requires | QUIC packets are carried in UDP datagrams; ports and transit come from UDP |
| it31 | quic | tcp-reliable-byte-stream | requires | QUIC is defined against TCP: same service goals, different design choices |
| it32 | quic | head-of-line-blocking | requires | independent streams exist to remove head-of-line blocking; the problem comes first |
| it33 | quic | tcp-reliable-byte-stream | neighbour | the neighbour TCP is compared with in every QUIC explanation |
| it34 | quic | tcp-three-way-handshake | neighbour | QUIC's combined crypto-and-transport handshake is the contrast to TCP's three-way handshake plus TLS |
| it35 | quic | osi-tcp-ip-mapping | neighbour | where QUIC sits in either model is contested; the existing mapping concept already lists TLS as a hard case |
| it36 | retransmission-timeout | tcp-reliable-byte-stream | part_of | retransmission is TCP's correction mechanism and the timer decides when to invoke it |
| it37 | retransmission-timeout | sequence-numbers-and-acknowledgements | requires | the timer is restarted and stopped by acknowledgements; without numbering a retransmission would be a duplicate |
| it38 | retransmission-timeout | loss-as-congestion-signal | neighbour | a timeout is the severe congestion signal; fast retransmit is the quicker alternative |
| it39 | retransmission-timeout | congestion-control-slow-start-aimd | neighbour | RFC 9293 lists exponential RTO backoff among the mandatory congestion-control algorithms |
| it40 | sequence-numbers-and-acknowledgements | tcp-reliable-byte-stream | part_of | numbering and acknowledgement are the core of TCP's reliability mechanism |
| it41 | sequence-numbers-and-acknowledgements | tcp-reliable-byte-stream | requires | the numbers count bytes of the TCP stream; the stream abstraction comes first |
| it42 | sequence-numbers-and-acknowledgements | transport-segment-and-datagram | requires | the sequence and acknowledgement fields are header fields with fixed widths |
| it43 | sequence-numbers-and-acknowledgements | retransmission-timeout | neighbour | acknowledgements are what the timer waits for |
| it44 | sequence-numbers-and-acknowledgements | sliding-window-flow-control | neighbour | the window is measured from the acknowledged point in the same byte units |
| it45 | sequence-numbers-and-acknowledgements | loss-as-congestion-signal | neighbour | duplicate ACKs, the fast-retransmit trigger, are a consequence of cumulative acknowledgement |
| it46 | sequence-numbers-and-acknowledgements | data-link-layer | same_principle (sequence-numbers-and-acknowledgements) | a reliable data link numbers frames and acknowledges them for the same reason (lost ACKs would otherwise cause duplicates); the transport does it end to end |
| it47 | sequence-numbers-and-acknowledgements | end-to-end-vs-hop-by-hop | same_principle (end-to-end-vs-hop-by-hop) | end-to-end sequence control and acknowledgement is the transport layer's version of a function a link may also do hop by hop |
| it48 | sliding-window-flow-control | tcp-reliable-byte-stream | part_of | end-to-end flow control is one of TCP's defining functions |
| it49 | sliding-window-flow-control | sequence-numbers-and-acknowledgements | requires | the window is a range of sequence numbers beyond the acknowledged point |
| it50 | sliding-window-flow-control | congestion-control-slow-start-aimd | neighbour | the sender obeys the smaller of the receiver's window and the congestion window; the two are routinely confused |
| it51 | sliding-window-flow-control | session-layer | neighbour | the existing session-layer concept notes it has no flow control of its own and leans on the transport's |
| it52 | sliding-window-flow-control | data-link-layer | same_principle (sliding-window-flow-control) | a receiver-granted window of outstanding units is the same flow-control principle on a single link and across the path |
| it53 | socket-interface | tcp-ip-model | part_of | the socket is how the Internet model's application layer reaches its transport layer on a host |
| it54 | socket-interface | ports-and-demultiplexing | requires | a socket is attached to a port; binding and connecting are operations on port pairs |
| it55 | socket-interface | service-protocol-interface | requires | the socket is an interface in the X.200 sense: the local means of accessing a service, distinct from the protocol |
| it56 | socket-interface | tcp-reliable-byte-stream | neighbour | stream sockets expose the TCP service |
| it57 | socket-interface | udp-datagram-service | neighbour | datagram sockets expose the UDP service |
| it58 | socket-interface | service-access-point | same_principle (service-access-point) | a bound socket is the concrete form of a transport service access point: local, addressed by its port, attachable to one entity at a time |
| it59 | tcp-connection-teardown | tcp-reliable-byte-stream | part_of | the teardown is TCP's connection-release phase |
| it60 | tcp-connection-teardown | tcp-three-way-handshake | requires | the close mirrors the open and reuses its state machine and numbering of control flags |
| it61 | tcp-connection-teardown | sequence-numbers-and-acknowledgements | requires | the FIN occupies a sequence number and is retransmitted until acknowledged |
| it62 | tcp-connection-teardown | session-layer | neighbour | the existing session-layer concept locates orderly release in TCP's graceful close |
| it63 | tcp-reliable-byte-stream | tcp-ip-model | part_of | RFC 1122 names TCP as one of the two transport protocols of the Internet model |
| it64 | tcp-reliable-byte-stream | transport-layer | requires | TCP is the Internet's instance of the transport layer; its purpose (end-to-end transfer at a requested quality over whatever network exists) is the layer's purpose |
| it65 | tcp-reliable-byte-stream | connection-mode-vs-connectionless | requires | TCP is the connection-mode transport service; the phases of establishment, transfer and release presuppose that distinction |
| it66 | tcp-reliable-byte-stream | network-layer | requires | every segment travels as an IP datagram, and TCP's jobs are defined by what the connectionless network layer does not promise |
| it67 | tcp-reliable-byte-stream | ports-and-demultiplexing | requires | a TCP connection is identified by a pair of sockets (address and port); without ports there is no way to name the two programs |
| it68 | tcp-reliable-byte-stream | head-of-line-blocking | causes | the single in-order byte stream is what forces data behind a lost segment to wait |
| it69 | tcp-reliable-byte-stream | udp-datagram-service | neighbour | the two Internet transports are always compared; they share ports, checksum and IP and differ in everything else |
| it70 | tcp-reliable-byte-stream | quic | neighbour | QUIC provides the same reliable, congestion-controlled service in a different shape and was designed against TCP's deployed limits |
| it71 | tcp-reliable-byte-stream | end-to-end-vs-hop-by-hop | same_principle (end-to-end-vs-hop-by-hop) | reliability is implemented in the two hosts over a network that keeps no connection state; the end-to-end principle in its purest Internet form |
| it72 | tcp-three-way-handshake | tcp-reliable-byte-stream | part_of | the handshake is TCP's connection-establishment phase |
| it73 | tcp-three-way-handshake | tcp-reliable-byte-stream | requires | the handshake exists to set up the TCP service; what it establishes cannot be explained without the service |
| it74 | tcp-three-way-handshake | sequence-numbers-and-acknowledgements | requires | the handshake synchronises initial sequence numbers and uses the ACK field; the numbering scheme comes first |
| it75 | tcp-three-way-handshake | tcp-connection-teardown | neighbour | opening and closing mirror each other (SYN and FIN both occupy a sequence number) |
| it76 | tcp-three-way-handshake | session-layer | neighbour | the existing session-layer concept notes that connection establishment moved into TCP in the Internet suite |
| it77 | tcp-three-way-handshake | connection-mode-vs-connectionless | neighbour | the handshake is the establishment phase that defines connection-mode service |
| it78 | tcp-three-way-handshake | mss-and-path-mtu | neighbour | the MSS option is exchanged only in SYN segments |
| it79 | tcp-vs-udp-choice | tcp-ip-model | part_of | the choice between the Internet model's two transports |
| it80 | tcp-vs-udp-choice | tcp-reliable-byte-stream | requires | one of the two options being weighed |
| it81 | tcp-vs-udp-choice | udp-datagram-service | requires | the other option being weighed |
| it82 | tcp-vs-udp-choice | quic | neighbour | the third option when neither fits |
| it83 | tcp-vs-udp-choice | congestion-control-slow-start-aimd | neighbour | the obligation to control congestion is what the UDP choice hands to the application |
| it84 | tcp-vs-udp-choice | connection-mode-vs-connectionless | same_principle (connection-mode-vs-connectionless) | the Internet instance of the connection-mode versus connectionless trade-off, with reliability as a separate axis |
| it85 | transport-checksum | tcp-ip-model | part_of | the Internet checksum with pseudo-header is shared by both Internet transports |
| it86 | transport-checksum | transport-segment-and-datagram | requires | the checksum is a header field computed over the rest of the unit |
| it87 | transport-checksum | network-layer | requires | the pseudo-header borrows IP addresses, protocol number and length; the IPv6 case depends on IPv6 having no checksum |
| it88 | transport-checksum | data-link-layer | neighbour | the link CRC is the hop-by-hop check that the transport checksum complements |
| it89 | transport-checksum | udp-datagram-service | neighbour | the checksum is UDP's only reliability feature and is optional only in IPv4 |
| it90 | transport-checksum | end-to-end-vs-hop-by-hop | same_principle (end-to-end-vs-hop-by-hop) | an end-to-end check is still needed when every hop is checked, because corruption can occur in relays; the existing concept's c4 |
| it91 | transport-segment-and-datagram | protocol-data-unit | is_a | a segment or datagram is the transport layer's PDU: its PCI plus user data |
| it92 | transport-segment-and-datagram | tcp-ip-model | part_of | the segment and the datagram are the Internet model's transport-layer units |
| it93 | transport-segment-and-datagram | protocol-data-unit | requires | the header-plus-payload structure and the PDU-to-SDU handoff are the general concept this instantiates |
| it94 | transport-segment-and-datagram | encapsulation | requires | the segment becomes the payload of an IP datagram; the header arithmetic (1460 bytes) is encapsulation overhead |
| it95 | transport-segment-and-datagram | transport-checksum | neighbour | the checksum field is one of the header fields and the pseudo-header reaches outside it |
| it96 | transport-segment-and-datagram | mss-and-path-mtu | neighbour | the MSS option lives in the header and bounds the segment's size |
| it97 | transport-segment-and-datagram | ports-and-demultiplexing | neighbour | the port fields are what the header is for in UDP's case |
| it98 | udp-datagram-service | tcp-ip-model | part_of | RFC 1122 names UDP as the Internet model's connectionless transport protocol |
| it99 | udp-datagram-service | transport-layer | requires | UDP is a (minimal) transport-layer protocol; its one job, addressing a program on a host, is the layer's addressing function |
| it100 | udp-datagram-service | connection-mode-vs-connectionless | requires | UDP is the connectionless-mode transport service; what it omits is exactly what a connection would have provided |
| it101 | udp-datagram-service | network-layer | requires | a UDP datagram is one IP packet; its size limit and its lack of guarantees come straight from IP |
| it102 | udp-datagram-service | ports-and-demultiplexing | requires | ports are nearly all that UDP adds to IP; without them the protocol has no purpose |
| it103 | udp-datagram-service | tcp-reliable-byte-stream | neighbour | the other Internet transport; the comparison defines both |
| it104 | udp-datagram-service | quic | neighbour | QUIC is carried in UDP datagrams and shows what can be built on the datagram service |
| it105 | udp-datagram-service | transport-checksum | neighbour | the checksum is UDP's only reliability feature and the reason 'unreliable' does not mean 'corrupt' |
| it106 | transport-layer | tcp-reliable-byte-stream | neighbour | TCP is the layer's Internet instance; the existing c6 names it |
| it107 | transport-layer | udp-datagram-service | neighbour | UDP is the layer's connectionless Internet instance; the existing c6 names it |
| it108 | tcp-ip-model | tcp-reliable-byte-stream | neighbour | the model's transport layer is defined by TCP; the subject hangs off this node |
| it109 | tcp-ip-model | udp-datagram-service | neighbour | the model's transport layer is defined by UDP as well |
| it110 | connection-mode-vs-connectionless | tcp-vs-udp-choice | neighbour | the existing c4 gives TCP and UDP as the Internet instance; the new concept works the trade-off through |
| it111 | connection-mode-vs-connectionless | tcp-three-way-handshake | neighbour | the establishment phase the existing c2 describes is concretely the handshake |
| it112 | service-access-point | ports-and-demultiplexing | same_principle (service-access-point) | the existing c5 already says port numbers are concrete SAP addresses |
| it113 | multiplexing-across-layers | ports-and-demultiplexing | same_principle (multiplexing-across-layers) | the existing c4 names port numbers as the identifier in the PCI that makes demultiplexing possible |
| it114 | layer-addressing | ports-and-demultiplexing | neighbour | the existing c4 says several transport addresses per network address is the basis of port numbers |
| it115 | service-protocol-interface | socket-interface | neighbour | the socket is the Internet's unstandardised interface to the transport service (existing c4) |
| it116 | protocol-data-unit | transport-segment-and-datagram | neighbour | the existing c5 names the segment and datagram as the transport units |
| it117 | encapsulation | mss-and-path-mtu | neighbour | the existing c5's 1460-byte example is the MSS arithmetic |
| it118 | end-to-end-vs-hop-by-hop | tcp-reliable-byte-stream | same_principle (end-to-end-vs-hop-by-hop) | TCP is the end-to-end reliability the existing c2 describes |
| it119 | end-to-end-vs-hop-by-hop | transport-checksum | same_principle (end-to-end-vs-hop-by-hop) | the existing c4 (errors arise in relays, so the ends must check) is the transport checksum's reason for being |
| it120 | end-to-end-vs-hop-by-hop | congestion-control-slow-start-aimd | same_principle (end-to-end-vs-hop-by-hop) | the existing c2 (routers keep no state, hosts hold flow-control state) is why congestion control lives in the sender |
| it121 | data-link-layer | sliding-window-flow-control | same_principle (sliding-window-flow-control) | the existing c5 lists flow control among the link's functions; the window principle is shared |
| it122 | data-link-layer | sequence-numbers-and-acknowledgements | same_principle (sequence-numbers-and-acknowledgements) | the existing c5 lists sequence control and error recovery; the number-acknowledge-retransmit idea is shared |
| it123 | session-layer | tcp-three-way-handshake | neighbour | the existing c5 places connection establishment in TCP |
| it124 | session-layer | tcp-connection-teardown | neighbour | the existing c5 places graceful close in TCP; orderly release is the session concept it absorbs |
| it125 | session-layer | sliding-window-flow-control | neighbour | the existing c4 says the session layer applies back pressure through transport flow control |
| it126 | network-layer | congestion-control-slow-start-aimd | neighbour | congestion is a network-layer resource problem solved at the transport ends |
| it127 | network-layer | mss-and-path-mtu | neighbour | MTU, fragmentation and ICMP too-big are the network-layer side of segment sizing |
| it128 | routing-and-relaying | congestion-control-slow-start-aimd | neighbour | the existing c5 (routers forward each datagram independently and keep no connection state) is the premise of sender-side control |
| it129 | osi-tcp-ip-mapping | quic | neighbour | QUIC is a protocol that does not map cleanly, like the TLS case the existing c5 lists |

## Cross-topic links

Every link that joins an `osi-model` concept and an `internet-transport` concept, in either direction (66 links). After approval the agent lists their ids in the graph review's `cross_topic_links`.

| id | from | to | type (principle) | justification |
| --- | --- | --- | --- | --- |
| it3 | congestion-control-slow-start-aimd | network-layer | requires | the problem being solved (queues, drops, a shared bottleneck) is a property of the connectionless network layer |
| it5 | congestion-control-slow-start-aimd | routing-and-relaying | neighbour | routers keep no per-flow state and forward each datagram independently, which is why the senders must regulate themselves |
| it7 | congestion-control-slow-start-aimd | end-to-end-vs-hop-by-hop | same_principle (end-to-end-vs-hop-by-hop) | congestion control at the ends with stateless routers is the end-to-end principle applied to a resource-sharing problem |
| it18 | mss-and-path-mtu | encapsulation | requires | the arithmetic (1500 minus 20 minus 20) is the existing concept's overhead point |
| it19 | mss-and-path-mtu | network-layer | requires | the MTU, fragmentation and the ICMP too-big message are network-layer facts |
| it20 | mss-and-path-mtu | protocol-data-unit | neighbour | segmenting an SDU to fit a protocol's maximum PDU size is the existing concept's c4 |
| it22 | ports-and-demultiplexing | tcp-ip-model | part_of | port numbers are the Internet model's transport-layer addresses, shared by TCP and UDP |
| it23 | ports-and-demultiplexing | transport-layer | requires | X.200 gives the transport layer the job of identifying session entities by transport addresses, several per network address; ports are that |
| it24 | ports-and-demultiplexing | layer-addressing | requires | the existing concept's point that several transport addresses map to one network address is the basis of port numbers |
| it27 | ports-and-demultiplexing | service-access-point | same_principle (service-access-point) | a port is a transport SAP address, the same device as the LLC DSAP/SSAP fields one layer down |
| it28 | ports-and-demultiplexing | multiplexing-across-layers | same_principle (multiplexing-across-layers) | demultiplexing by port is the transport instance of one lower connection carrying several upper ones, with the identifier carried in the PCI |
| it29 | quic | tcp-ip-model | part_of | QUIC is an Internet transport protocol (RFC 9000) even though it rides in UDP |
| it35 | quic | osi-tcp-ip-mapping | neighbour | where QUIC sits in either model is contested; the existing mapping concept already lists TLS as a hard case |
| it46 | sequence-numbers-and-acknowledgements | data-link-layer | same_principle (sequence-numbers-and-acknowledgements) | a reliable data link numbers frames and acknowledges them for the same reason (lost ACKs would otherwise cause duplicates); the transport does it end to end |
| it47 | sequence-numbers-and-acknowledgements | end-to-end-vs-hop-by-hop | same_principle (end-to-end-vs-hop-by-hop) | end-to-end sequence control and acknowledgement is the transport layer's version of a function a link may also do hop by hop |
| it51 | sliding-window-flow-control | session-layer | neighbour | the existing session-layer concept notes it has no flow control of its own and leans on the transport's |
| it52 | sliding-window-flow-control | data-link-layer | same_principle (sliding-window-flow-control) | a receiver-granted window of outstanding units is the same flow-control principle on a single link and across the path |
| it53 | socket-interface | tcp-ip-model | part_of | the socket is how the Internet model's application layer reaches its transport layer on a host |
| it55 | socket-interface | service-protocol-interface | requires | the socket is an interface in the X.200 sense: the local means of accessing a service, distinct from the protocol |
| it58 | socket-interface | service-access-point | same_principle (service-access-point) | a bound socket is the concrete form of a transport service access point: local, addressed by its port, attachable to one entity at a time |
| it62 | tcp-connection-teardown | session-layer | neighbour | the existing session-layer concept locates orderly release in TCP's graceful close |
| it63 | tcp-reliable-byte-stream | tcp-ip-model | part_of | RFC 1122 names TCP as one of the two transport protocols of the Internet model |
| it64 | tcp-reliable-byte-stream | transport-layer | requires | TCP is the Internet's instance of the transport layer; its purpose (end-to-end transfer at a requested quality over whatever network exists) is the layer's purpose |
| it65 | tcp-reliable-byte-stream | connection-mode-vs-connectionless | requires | TCP is the connection-mode transport service; the phases of establishment, transfer and release presuppose that distinction |
| it66 | tcp-reliable-byte-stream | network-layer | requires | every segment travels as an IP datagram, and TCP's jobs are defined by what the connectionless network layer does not promise |
| it71 | tcp-reliable-byte-stream | end-to-end-vs-hop-by-hop | same_principle (end-to-end-vs-hop-by-hop) | reliability is implemented in the two hosts over a network that keeps no connection state; the end-to-end principle in its purest Internet form |
| it76 | tcp-three-way-handshake | session-layer | neighbour | the existing session-layer concept notes that connection establishment moved into TCP in the Internet suite |
| it77 | tcp-three-way-handshake | connection-mode-vs-connectionless | neighbour | the handshake is the establishment phase that defines connection-mode service |
| it79 | tcp-vs-udp-choice | tcp-ip-model | part_of | the choice between the Internet model's two transports |
| it84 | tcp-vs-udp-choice | connection-mode-vs-connectionless | same_principle (connection-mode-vs-connectionless) | the Internet instance of the connection-mode versus connectionless trade-off, with reliability as a separate axis |
| it85 | transport-checksum | tcp-ip-model | part_of | the Internet checksum with pseudo-header is shared by both Internet transports |
| it87 | transport-checksum | network-layer | requires | the pseudo-header borrows IP addresses, protocol number and length; the IPv6 case depends on IPv6 having no checksum |
| it88 | transport-checksum | data-link-layer | neighbour | the link CRC is the hop-by-hop check that the transport checksum complements |
| it90 | transport-checksum | end-to-end-vs-hop-by-hop | same_principle (end-to-end-vs-hop-by-hop) | an end-to-end check is still needed when every hop is checked, because corruption can occur in relays; the existing concept's c4 |
| it91 | transport-segment-and-datagram | protocol-data-unit | is_a | a segment or datagram is the transport layer's PDU: its PCI plus user data |
| it92 | transport-segment-and-datagram | tcp-ip-model | part_of | the segment and the datagram are the Internet model's transport-layer units |
| it93 | transport-segment-and-datagram | protocol-data-unit | requires | the header-plus-payload structure and the PDU-to-SDU handoff are the general concept this instantiates |
| it94 | transport-segment-and-datagram | encapsulation | requires | the segment becomes the payload of an IP datagram; the header arithmetic (1460 bytes) is encapsulation overhead |
| it98 | udp-datagram-service | tcp-ip-model | part_of | RFC 1122 names UDP as the Internet model's connectionless transport protocol |
| it99 | udp-datagram-service | transport-layer | requires | UDP is a (minimal) transport-layer protocol; its one job, addressing a program on a host, is the layer's addressing function |
| it100 | udp-datagram-service | connection-mode-vs-connectionless | requires | UDP is the connectionless-mode transport service; what it omits is exactly what a connection would have provided |
| it101 | udp-datagram-service | network-layer | requires | a UDP datagram is one IP packet; its size limit and its lack of guarantees come straight from IP |
| it106 | transport-layer | tcp-reliable-byte-stream | neighbour | TCP is the layer's Internet instance; the existing c6 names it |
| it107 | transport-layer | udp-datagram-service | neighbour | UDP is the layer's connectionless Internet instance; the existing c6 names it |
| it108 | tcp-ip-model | tcp-reliable-byte-stream | neighbour | the model's transport layer is defined by TCP; the subject hangs off this node |
| it109 | tcp-ip-model | udp-datagram-service | neighbour | the model's transport layer is defined by UDP as well |
| it110 | connection-mode-vs-connectionless | tcp-vs-udp-choice | neighbour | the existing c4 gives TCP and UDP as the Internet instance; the new concept works the trade-off through |
| it111 | connection-mode-vs-connectionless | tcp-three-way-handshake | neighbour | the establishment phase the existing c2 describes is concretely the handshake |
| it112 | service-access-point | ports-and-demultiplexing | same_principle (service-access-point) | the existing c5 already says port numbers are concrete SAP addresses |
| it113 | multiplexing-across-layers | ports-and-demultiplexing | same_principle (multiplexing-across-layers) | the existing c4 names port numbers as the identifier in the PCI that makes demultiplexing possible |
| it114 | layer-addressing | ports-and-demultiplexing | neighbour | the existing c4 says several transport addresses per network address is the basis of port numbers |
| it115 | service-protocol-interface | socket-interface | neighbour | the socket is the Internet's unstandardised interface to the transport service (existing c4) |
| it116 | protocol-data-unit | transport-segment-and-datagram | neighbour | the existing c5 names the segment and datagram as the transport units |
| it117 | encapsulation | mss-and-path-mtu | neighbour | the existing c5's 1460-byte example is the MSS arithmetic |
| it118 | end-to-end-vs-hop-by-hop | tcp-reliable-byte-stream | same_principle (end-to-end-vs-hop-by-hop) | TCP is the end-to-end reliability the existing c2 describes |
| it119 | end-to-end-vs-hop-by-hop | transport-checksum | same_principle (end-to-end-vs-hop-by-hop) | the existing c4 (errors arise in relays, so the ends must check) is the transport checksum's reason for being |
| it120 | end-to-end-vs-hop-by-hop | congestion-control-slow-start-aimd | same_principle (end-to-end-vs-hop-by-hop) | the existing c2 (routers keep no state, hosts hold flow-control state) is why congestion control lives in the sender |
| it121 | data-link-layer | sliding-window-flow-control | same_principle (sliding-window-flow-control) | the existing c5 lists flow control among the link's functions; the window principle is shared |
| it122 | data-link-layer | sequence-numbers-and-acknowledgements | same_principle (sequence-numbers-and-acknowledgements) | the existing c5 lists sequence control and error recovery; the number-acknowledge-retransmit idea is shared |
| it123 | session-layer | tcp-three-way-handshake | neighbour | the existing c5 places connection establishment in TCP |
| it124 | session-layer | tcp-connection-teardown | neighbour | the existing c5 places graceful close in TCP; orderly release is the session concept it absorbs |
| it125 | session-layer | sliding-window-flow-control | neighbour | the existing c4 says the session layer applies back pressure through transport flow control |
| it126 | network-layer | congestion-control-slow-start-aimd | neighbour | congestion is a network-layer resource problem solved at the transport ends |
| it127 | network-layer | mss-and-path-mtu | neighbour | MTU, fragmentation and ICMP too-big are the network-layer side of segment sizing |
| it128 | routing-and-relaying | congestion-control-slow-start-aimd | neighbour | the existing c5 (routers forward each datagram independently and keep no connection state) is the premise of sender-side control |
| it129 | osi-tcp-ip-mapping | quic | neighbour | QUIC is a protocol that does not map cleanly, like the TLS case the existing c5 lists |

## Suggested merges and reclassifications

- **transport-layer + tcp-reliable-byte-stream.** No merge recommended. The existing `transport-layer` is the X.200 abstraction (purpose, end-to-end significance, functions that depend on the network service); `tcp-reliable-byte-stream` is one instance with its own mechanisms, limits and misconceptions. The existing c6 (TCP and UDP are the Internet's transport protocols) stays as the bridge; the new concept `requires` it rather than duplicating it.
- **connection-mode-vs-connectionless + tcp-vs-udp-choice.** No merge recommended, but it is the closest overlap. The OSI concept defines the two modes and the conversion rules between layers; the new trade-off concept is the engineering decision (what the application can tolerate, the handshake cost, the congestion obligation UDP hands to the application). If the user finds the overlap too large, fold `tcp-vs-udp-choice` c1-c3 into the existing concept as new criteria and drop the new file; the `same_principle` link records the relation either way.
- **transport-checksum into transport-segment-and-datagram.** Keep separate (optional merge if the user wants fewer, bigger nodes). The checksum has its own problem (why an end-to-end check beside the link CRC), its own misconceptions (security; redundancy), and the cross-topic `same_principle` to the end-to-end concept, none of which the header concept needs.
- **mss-and-path-mtu into transport-segment-and-datagram.** Keep separate (optional merge). Segment sizing is a trade-off with its own failure mode (the PMTUD black hole) and a diagnosis prompt; the header concept is a data structure. Merging would push the header concept past five points.

No move in the classification tree is proposed: the new concepts are all `part_of` either `tcp-ip-model` or `tcp-reliable-byte-stream`, which is where the existing graph expects Internet instances to hang.

## Criteria notes and what could not be sourced well

- **socket-interface c2, c3 (thin).** The API-level points rest on RFC 9293 3.9 (which calls its own interface description 'at best, fictional') and RFC 768's 'user interface' paragraph. No API reference is cached. Suggest caching the socket(2) or tcp(7) manual page before confirming c3, or confirming c3 as thin.
- **retransmission-timeout (conflicting).** RFC 6298 sets the initial RTO to 1 second; the CNP3 chapter still gives 3 seconds from the obsoleted RFC 2988. The concept body names the disagreement and the criteria follow RFC 6298. Suggest confirming with source_confidence left as `conflicting` or changed to `solid` with the note kept.
- **existing criteria that the new subject touches (no change proposed).** `transport-layer` c5 and c6, `layer-addressing` c4 and `service-access-point` c5 already state facts that `ports-and-demultiplexing` c1 and c5 restate at the transport level; `session-layer` c4 and c5 anticipate `sliding-window-flow-control` c4, `tcp-three-way-handshake` c4 and `tcp-connection-teardown` c4; `encapsulation` c5 is `mss-and-path-mtu` c4's arithmetic. These are deliberate hooks, not duplicates; the cross-topic links record them.
- **Port ranges in practice.** RFC 6335 gives 49152-65535 as the dynamic range; CNP3 notes implementations differ. The concept teaches the registry's figure and says so.
- **Initial congestion window.** RFC 5681 allows up to 4 segments; CNP3 reports RFC 6928's 10. Not a conflict, noted in the concept body.
- **QUIC's limits (c3).** RFC 9000's overview supports the design points; the operational costs (user-space CPU, operator visibility, UDP blocking) are stated in RFC 9000 and RFC 9114 only in passing. Marked solid on the strength of the two RFCs together, but a secondary source on QUIC deployment would make c3 firmer.
- **Not covered on purpose.** Nagle's algorithm, delayed ACKs, SACK, window scaling and ECN appear inside criteria of the concepts above but have no node of their own; they are opened-layer material for later.

