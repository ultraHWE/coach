---
subject: internet-transport
date: '2026-10-12'
trigger: add-subject
decisions:
- kind: concept
  what: tcp-reliable-byte-stream
  decision: approved
  note: 'TCP: the reliable byte-stream service (protocol, solid)'
- kind: concept
  what: udp-datagram-service
  decision: approved
  note: 'UDP: the datagram service (protocol, solid)'
- kind: concept
  what: ports-and-demultiplexing
  decision: approved
  note: Ports and demultiplexing (mechanism, solid)
- kind: concept
  what: socket-interface
  decision: approved
  note: The socket interface (interface, thin)
- kind: concept
  what: transport-segment-and-datagram
  decision: approved
  note: TCP segment and UDP datagram headers (data_structure, solid)
- kind: concept
  what: tcp-three-way-handshake
  decision: approved
  note: TCP three-way handshake (mechanism, solid)
- kind: concept
  what: sequence-numbers-and-acknowledgements
  decision: approved
  note: Sequence numbers and cumulative acknowledgements (mechanism, solid)
- kind: concept
  what: retransmission-timeout
  decision: approved
  note: Retransmission and the retransmission timeout (mechanism, conflicting)
- kind: concept
  what: sliding-window-flow-control
  decision: approved
  note: Sliding window and flow control (mechanism, solid)
- kind: concept
  what: congestion-control-slow-start-aimd
  decision: approved
  note: 'Congestion control: slow start and AIMD (algorithm, solid)'
- kind: concept
  what: loss-as-congestion-signal
  decision: approved
  note: 'Loss as the congestion signal: fast retransmit and recovery (mechanism, solid)'
- kind: concept
  what: tcp-connection-teardown
  decision: approved
  note: TCP connection teardown (mechanism, solid)
- kind: concept
  what: transport-checksum
  decision: approved
  note: The transport checksum (mechanism, solid)
- kind: concept
  what: mss-and-path-mtu
  decision: approved
  note: Maximum segment size and path MTU (trade_off, solid)
- kind: concept
  what: head-of-line-blocking
  decision: approved
  note: Head-of-line blocking (failure_mode, solid)
- kind: concept
  what: quic
  decision: approved
  note: QUIC (protocol, solid)
- kind: concept
  what: tcp-vs-udp-choice
  decision: approved
  note: Choosing between TCP and UDP (trade_off, solid)
- kind: link
  what: it3 congestion-control-slow-start-aimd requires network-layer
  decision: approved
  note: cross-topic
- kind: link
  what: it5 congestion-control-slow-start-aimd neighbour routing-and-relaying
  decision: approved
  note: cross-topic
- kind: link
  what: it7 congestion-control-slow-start-aimd same_principle end-to-end-vs-hop-by-hop (principle end-to-end-vs-hop-by-hop)
  decision: approved
  note: cross-topic
- kind: link
  what: it18 mss-and-path-mtu requires encapsulation
  decision: approved
  note: cross-topic
- kind: link
  what: it19 mss-and-path-mtu requires network-layer
  decision: approved
  note: cross-topic
- kind: link
  what: it20 mss-and-path-mtu neighbour protocol-data-unit
  decision: approved
  note: cross-topic
- kind: link
  what: it22 ports-and-demultiplexing part_of tcp-ip-model
  decision: approved
  note: cross-topic
- kind: link
  what: it23 ports-and-demultiplexing requires transport-layer
  decision: approved
  note: cross-topic
- kind: link
  what: it24 ports-and-demultiplexing requires layer-addressing
  decision: approved
  note: cross-topic
- kind: link
  what: it27 ports-and-demultiplexing same_principle service-access-point (principle service-access-point)
  decision: approved
  note: cross-topic
- kind: link
  what: it28 ports-and-demultiplexing same_principle multiplexing-across-layers (principle multiplexing-across-layers)
  decision: approved
  note: cross-topic
- kind: link
  what: it29 quic part_of tcp-ip-model
  decision: approved
  note: cross-topic
- kind: link
  what: it35 quic neighbour osi-tcp-ip-mapping
  decision: approved
  note: cross-topic
- kind: link
  what: it46 sequence-numbers-and-acknowledgements same_principle data-link-layer (principle sequence-numbers-and-acknowledgements)
  decision: approved
  note: cross-topic
- kind: link
  what: it47 sequence-numbers-and-acknowledgements same_principle end-to-end-vs-hop-by-hop (principle end-to-end-vs-hop-by-hop)
  decision: approved
  note: cross-topic
- kind: link
  what: it51 sliding-window-flow-control neighbour session-layer
  decision: approved
  note: cross-topic
- kind: link
  what: it52 sliding-window-flow-control same_principle data-link-layer (principle sliding-window-flow-control)
  decision: approved
  note: cross-topic
- kind: link
  what: it53 socket-interface part_of tcp-ip-model
  decision: approved
  note: cross-topic
- kind: link
  what: it55 socket-interface requires service-protocol-interface
  decision: approved
  note: cross-topic
- kind: link
  what: it58 socket-interface same_principle service-access-point (principle service-access-point)
  decision: approved
  note: cross-topic
- kind: link
  what: it62 tcp-connection-teardown neighbour session-layer
  decision: approved
  note: cross-topic
- kind: link
  what: it63 tcp-reliable-byte-stream part_of tcp-ip-model
  decision: approved
  note: cross-topic
- kind: link
  what: it64 tcp-reliable-byte-stream requires transport-layer
  decision: approved
  note: cross-topic
- kind: link
  what: it65 tcp-reliable-byte-stream requires connection-mode-vs-connectionless
  decision: approved
  note: cross-topic
- kind: link
  what: it66 tcp-reliable-byte-stream requires network-layer
  decision: approved
  note: cross-topic
- kind: link
  what: it71 tcp-reliable-byte-stream same_principle end-to-end-vs-hop-by-hop (principle end-to-end-vs-hop-by-hop)
  decision: approved
  note: cross-topic
- kind: link
  what: it76 tcp-three-way-handshake neighbour session-layer
  decision: approved
  note: cross-topic
- kind: link
  what: it77 tcp-three-way-handshake neighbour connection-mode-vs-connectionless
  decision: approved
  note: cross-topic
- kind: link
  what: it79 tcp-vs-udp-choice part_of tcp-ip-model
  decision: approved
  note: cross-topic
- kind: link
  what: it84 tcp-vs-udp-choice same_principle connection-mode-vs-connectionless (principle connection-mode-vs-connectionless)
  decision: approved
  note: cross-topic
- kind: link
  what: it85 transport-checksum part_of tcp-ip-model
  decision: approved
  note: cross-topic
- kind: link
  what: it87 transport-checksum requires network-layer
  decision: approved
  note: cross-topic
- kind: link
  what: it88 transport-checksum neighbour data-link-layer
  decision: approved
  note: cross-topic
- kind: link
  what: it90 transport-checksum same_principle end-to-end-vs-hop-by-hop (principle end-to-end-vs-hop-by-hop)
  decision: approved
  note: cross-topic
- kind: link
  what: it91 transport-segment-and-datagram is_a protocol-data-unit
  decision: approved
  note: cross-topic
- kind: link
  what: it92 transport-segment-and-datagram part_of tcp-ip-model
  decision: approved
  note: cross-topic
- kind: link
  what: it93 transport-segment-and-datagram requires protocol-data-unit
  decision: approved
  note: cross-topic
- kind: link
  what: it94 transport-segment-and-datagram requires encapsulation
  decision: approved
  note: cross-topic
- kind: link
  what: it98 udp-datagram-service part_of tcp-ip-model
  decision: approved
  note: cross-topic
- kind: link
  what: it99 udp-datagram-service requires transport-layer
  decision: approved
  note: cross-topic
- kind: link
  what: it100 udp-datagram-service requires connection-mode-vs-connectionless
  decision: approved
  note: cross-topic
- kind: link
  what: it101 udp-datagram-service requires network-layer
  decision: approved
  note: cross-topic
- kind: link
  what: it106 transport-layer neighbour tcp-reliable-byte-stream
  decision: approved
  note: cross-topic
- kind: link
  what: it107 transport-layer neighbour udp-datagram-service
  decision: approved
  note: cross-topic
- kind: link
  what: it108 tcp-ip-model neighbour tcp-reliable-byte-stream
  decision: approved
  note: cross-topic
- kind: link
  what: it109 tcp-ip-model neighbour udp-datagram-service
  decision: approved
  note: cross-topic
- kind: link
  what: it110 connection-mode-vs-connectionless neighbour tcp-vs-udp-choice
  decision: approved
  note: cross-topic
- kind: link
  what: it111 connection-mode-vs-connectionless neighbour tcp-three-way-handshake
  decision: approved
  note: cross-topic
- kind: link
  what: it112 service-access-point same_principle ports-and-demultiplexing (principle service-access-point)
  decision: approved
  note: cross-topic
- kind: link
  what: it113 multiplexing-across-layers same_principle ports-and-demultiplexing (principle multiplexing-across-layers)
  decision: approved
  note: cross-topic
- kind: link
  what: it114 layer-addressing neighbour ports-and-demultiplexing
  decision: approved
  note: cross-topic
- kind: link
  what: it115 service-protocol-interface neighbour socket-interface
  decision: approved
  note: cross-topic
- kind: link
  what: it116 protocol-data-unit neighbour transport-segment-and-datagram
  decision: approved
  note: cross-topic
- kind: link
  what: it117 encapsulation neighbour mss-and-path-mtu
  decision: approved
  note: cross-topic
- kind: link
  what: it118 end-to-end-vs-hop-by-hop same_principle tcp-reliable-byte-stream (principle end-to-end-vs-hop-by-hop)
  decision: approved
  note: cross-topic
- kind: link
  what: it119 end-to-end-vs-hop-by-hop same_principle transport-checksum (principle end-to-end-vs-hop-by-hop)
  decision: approved
  note: cross-topic
- kind: link
  what: it120 end-to-end-vs-hop-by-hop same_principle congestion-control-slow-start-aimd (principle end-to-end-vs-hop-by-hop)
  decision: approved
  note: cross-topic
- kind: link
  what: it121 data-link-layer same_principle sliding-window-flow-control (principle sliding-window-flow-control)
  decision: approved
  note: cross-topic
- kind: link
  what: it122 data-link-layer same_principle sequence-numbers-and-acknowledgements (principle sequence-numbers-and-acknowledgements)
  decision: approved
  note: cross-topic
- kind: link
  what: it123 session-layer neighbour tcp-three-way-handshake
  decision: approved
  note: cross-topic
- kind: link
  what: it124 session-layer neighbour tcp-connection-teardown
  decision: approved
  note: cross-topic
- kind: link
  what: it125 session-layer neighbour sliding-window-flow-control
  decision: approved
  note: cross-topic
- kind: link
  what: it126 network-layer neighbour congestion-control-slow-start-aimd
  decision: approved
  note: cross-topic
- kind: link
  what: it127 network-layer neighbour mss-and-path-mtu
  decision: approved
  note: cross-topic
- kind: link
  what: it128 routing-and-relaying neighbour congestion-control-slow-start-aimd
  decision: approved
  note: cross-topic
- kind: link
  what: it129 osi-tcp-ip-mapping neighbour quic
  decision: approved
  note: cross-topic
- kind: link
  what: 63 links within the subject (ids listed in inbox/links-internet-transport.yaml, all not cross-topic)
  decision: approved
  note: frontmatter links of the new concept files
- kind: merge
  what: transport-layer + tcp-reliable-byte-stream
  decision: rejected
  note: No merge recommended. kept separate, as the researcher recommended; user approved all on 2026-10-12
- kind: merge
  what: connection-mode-vs-connectionless + tcp-vs-udp-choice
  decision: rejected
  note: No merge recommended, but it is the closest overlap. kept separate, as the researcher recommended; user approved all
    on 2026-10-12
- kind: merge
  what: transport-checksum into transport-segment-and-datagram
  decision: rejected
  note: Keep separate (optional merge if the user wants fewer, bigger nodes). kept separate, as the researcher recommended;
    user approved all on 2026-10-12
- kind: merge
  what: mss-and-path-mtu into transport-segment-and-datagram
  decision: rejected
  note: Keep separate (optional merge). kept separate, as the researcher recommended; user approved all on 2026-10-12
- kind: criteria
  what: socket-interface c2, c3 (thin)
  decision: approved
  note: The API-level points rest on RFC 9293 3.
- kind: criteria
  what: retransmission-timeout (conflicting)
  decision: approved
  note: RFC 6298 sets the initial RTO to 1 second; the CNP3 chapter still gives 3 seconds from the obsoleted RFC 2988.
added:
- congestion-control-slow-start-aimd
- head-of-line-blocking
- loss-as-congestion-signal
- mss-and-path-mtu
- ports-and-demultiplexing
- quic
- retransmission-timeout
- sequence-numbers-and-acknowledgements
- sliding-window-flow-control
- socket-interface
- tcp-connection-teardown
- tcp-reliable-byte-stream
- tcp-three-way-handshake
- tcp-vs-udp-choice
- transport-checksum
- transport-segment-and-datagram
- udp-datagram-service
merged: []
relinked: []
moved: []
cross_topic_links:
- l109
- l111
- l113
- l124
- l125
- l126
- l128
- l129
- l130
- l133
- l134
- l135
- l141
- l152
- l153
- l157
- l158
- l159
- l161
- l164
- l168
- l169
- l170
- l171
- l172
- l177
- l182
- l183
- l185
- l190
- l191
- l193
- l194
- l196
- l197
- l198
- l199
- l200
- l204
- l205
- l206
- l207
- l212
- l213
- l214
- l215
- l216
- l217
- l218
- l219
- l220
- l221
- l222
- l223
- l224
- l225
- l226
- l227
- l228
- l229
- l230
- l231
- l232
- l233
- l234
- l235
---

# Graph review: internet-transport (2026-10-12, trigger: add-subject)

Researcher's re-check of the whole graph after proposing the second subject. 17 new concepts, 129 proposed links of which 66 join the two subjects, 4 merge questions, 2 criteria notes. Every decision below is `deferred` until the user decides; the agent then flips the frontmatter entries and fills `added`, `merged`, `relinked`, `moved` and `cross_topic_links`. Full tables are in `inbox/proposal-internet-transport.md`.

## Duplicates and merges

### transport-layer + tcp-reliable-byte-stream

No merge recommended. The existing `transport-layer` is the X.200 abstraction (purpose, end-to-end significance, functions that depend on the network service); `tcp-reliable-byte-stream` is one instance with its own mechanisms, limits and misconceptions. The existing c6 (TCP and UDP are the Internet's transport protocols) stays as the bridge; the new concept `requires` it rather than duplicating it.

Decision: ______

### connection-mode-vs-connectionless + tcp-vs-udp-choice

No merge recommended, but it is the closest overlap. The OSI concept defines the two modes and the conversion rules between layers; the new trade-off concept is the engineering decision (what the application can tolerate, the handshake cost, the congestion obligation UDP hands to the application). If the user finds the overlap too large, fold `tcp-vs-udp-choice` c1-c3 into the existing concept as new criteria and drop the new file; the `same_principle` link records the relation either way.

Decision: ______

### transport-checksum into transport-segment-and-datagram

Keep separate (optional merge if the user wants fewer, bigger nodes). The checksum has its own problem (why an end-to-end check beside the link CRC), its own misconceptions (security; redundancy), and the cross-topic `same_principle` to the end-to-end concept, none of which the header concept needs.

Decision: ______

### mss-and-path-mtu into transport-segment-and-datagram

Keep separate (optional merge). Segment sizing is a trade-off with its own failure mode (the PMTUD black hole) and a diagnosis prompt; the header concept is a data structure. Merging would push the header concept past five points.

Decision: ______

## Concepts proposed

- **tcp-reliable-byte-stream** (TCP: the reliable byte-stream service; protocol; solid): part of tcp-ip-model; requires transport-layer, connection-mode-vs-connectionless, network-layer, ports-and-demultiplexing. Decision: ______
- **udp-datagram-service** (UDP: the datagram service; protocol; solid): part of tcp-ip-model; requires transport-layer, connection-mode-vs-connectionless, network-layer, ports-and-demultiplexing. Decision: ______
- **ports-and-demultiplexing** (Ports and demultiplexing; mechanism; solid): part of tcp-ip-model; requires transport-layer, layer-addressing. Decision: ______
- **socket-interface** (The socket interface; interface; thin): part of tcp-ip-model; requires ports-and-demultiplexing, service-protocol-interface. Decision: ______
- **transport-segment-and-datagram** (TCP segment and UDP datagram headers; data_structure; solid): part of tcp-ip-model; requires protocol-data-unit, encapsulation. Decision: ______
- **tcp-three-way-handshake** (TCP three-way handshake; mechanism; solid): part of tcp-reliable-byte-stream; requires tcp-reliable-byte-stream, sequence-numbers-and-acknowledgements. Decision: ______
- **sequence-numbers-and-acknowledgements** (Sequence numbers and cumulative acknowledgements; mechanism; solid): part of tcp-reliable-byte-stream; requires tcp-reliable-byte-stream, transport-segment-and-datagram. Decision: ______
- **retransmission-timeout** (Retransmission and the retransmission timeout; mechanism; conflicting): part of tcp-reliable-byte-stream; requires sequence-numbers-and-acknowledgements. Decision: ______
- **sliding-window-flow-control** (Sliding window and flow control; mechanism; solid): part of tcp-reliable-byte-stream; requires sequence-numbers-and-acknowledgements. Decision: ______
- **congestion-control-slow-start-aimd** (Congestion control: slow start and AIMD; algorithm; solid): part of tcp-reliable-byte-stream; requires sliding-window-flow-control, network-layer. Decision: ______
- **loss-as-congestion-signal** (Loss as the congestion signal: fast retransmit and recovery; mechanism; solid): part of tcp-reliable-byte-stream; requires congestion-control-slow-start-aimd, retransmission-timeout. Decision: ______
- **tcp-connection-teardown** (TCP connection teardown; mechanism; solid): part of tcp-reliable-byte-stream; requires tcp-three-way-handshake, sequence-numbers-and-acknowledgements. Decision: ______
- **transport-checksum** (The transport checksum; mechanism; solid): part of tcp-ip-model; requires transport-segment-and-datagram, network-layer. Decision: ______
- **mss-and-path-mtu** (Maximum segment size and path MTU; trade_off; solid): part of tcp-reliable-byte-stream; requires transport-segment-and-datagram, encapsulation, network-layer. Decision: ______
- **head-of-line-blocking** (Head-of-line blocking; failure_mode; solid): part of tcp-reliable-byte-stream; requires tcp-reliable-byte-stream, sequence-numbers-and-acknowledgements. Decision: ______
- **quic** (QUIC; protocol; solid): part of tcp-ip-model; requires udp-datagram-service, tcp-reliable-byte-stream, head-of-line-blocking. Decision: ______
- **tcp-vs-udp-choice** (Choosing between TCP and UDP; trade_off; solid): part of tcp-ip-model; requires tcp-reliable-byte-stream, udp-datagram-service. Decision: ______

## Links in both directions

The new files carry 105 frontmatter links (`it1`-`it105`). The other direction, from existing OSI concepts to new ones, is proposed as `it106`-`it129` without touching the existing files; if approved, the agent adds the corresponding wikilinks to the existing frontmatter (`neighbour` or `same_principle`; never `requires`, which would risk a cycle). Decision on the 24 reverse links as a block or individually: ______

## Cross-topic links

66 links join `osi-model` and `internet-transport`. The `same_principle` links name their principle: `service-access-point` (ports, sockets), `multiplexing-across-layers` (ports), `end-to-end-vs-hop-by-hop` (TCP reliability, the checksum, congestion control, sequence control), `sliding-window-flow-control` and `sequence-numbers-and-acknowledgements` (shared with the data link layer), `connection-mode-vs-connectionless` (the TCP-or-UDP choice).

| id | from | to | type (principle) | justification | decision |
| --- | --- | --- | --- | --- | --- |
| it3 | congestion-control-slow-start-aimd | network-layer | requires | the problem being solved (queues, drops, a shared bottleneck) is a property of the connectionless network layer | ______ |
| it5 | congestion-control-slow-start-aimd | routing-and-relaying | neighbour | routers keep no per-flow state and forward each datagram independently, which is why the senders must regulate themselves | ______ |
| it7 | congestion-control-slow-start-aimd | end-to-end-vs-hop-by-hop | same_principle (end-to-end-vs-hop-by-hop) | congestion control at the ends with stateless routers is the end-to-end principle applied to a resource-sharing problem | ______ |
| it18 | mss-and-path-mtu | encapsulation | requires | the arithmetic (1500 minus 20 minus 20) is the existing concept's overhead point | ______ |
| it19 | mss-and-path-mtu | network-layer | requires | the MTU, fragmentation and the ICMP too-big message are network-layer facts | ______ |
| it20 | mss-and-path-mtu | protocol-data-unit | neighbour | segmenting an SDU to fit a protocol's maximum PDU size is the existing concept's c4 | ______ |
| it22 | ports-and-demultiplexing | tcp-ip-model | part_of | port numbers are the Internet model's transport-layer addresses, shared by TCP and UDP | ______ |
| it23 | ports-and-demultiplexing | transport-layer | requires | X.200 gives the transport layer the job of identifying session entities by transport addresses, several per network address; ports are that | ______ |
| it24 | ports-and-demultiplexing | layer-addressing | requires | the existing concept's point that several transport addresses map to one network address is the basis of port numbers | ______ |
| it27 | ports-and-demultiplexing | service-access-point | same_principle (service-access-point) | a port is a transport SAP address, the same device as the LLC DSAP/SSAP fields one layer down | ______ |
| it28 | ports-and-demultiplexing | multiplexing-across-layers | same_principle (multiplexing-across-layers) | demultiplexing by port is the transport instance of one lower connection carrying several upper ones, with the identifier carried in the PCI | ______ |
| it29 | quic | tcp-ip-model | part_of | QUIC is an Internet transport protocol (RFC 9000) even though it rides in UDP | ______ |
| it35 | quic | osi-tcp-ip-mapping | neighbour | where QUIC sits in either model is contested; the existing mapping concept already lists TLS as a hard case | ______ |
| it46 | sequence-numbers-and-acknowledgements | data-link-layer | same_principle (sequence-numbers-and-acknowledgements) | a reliable data link numbers frames and acknowledges them for the same reason (lost ACKs would otherwise cause duplicates); the transport does it end to end | ______ |
| it47 | sequence-numbers-and-acknowledgements | end-to-end-vs-hop-by-hop | same_principle (end-to-end-vs-hop-by-hop) | end-to-end sequence control and acknowledgement is the transport layer's version of a function a link may also do hop by hop | ______ |
| it51 | sliding-window-flow-control | session-layer | neighbour | the existing session-layer concept notes it has no flow control of its own and leans on the transport's | ______ |
| it52 | sliding-window-flow-control | data-link-layer | same_principle (sliding-window-flow-control) | a receiver-granted window of outstanding units is the same flow-control principle on a single link and across the path | ______ |
| it53 | socket-interface | tcp-ip-model | part_of | the socket is how the Internet model's application layer reaches its transport layer on a host | ______ |
| it55 | socket-interface | service-protocol-interface | requires | the socket is an interface in the X.200 sense: the local means of accessing a service, distinct from the protocol | ______ |
| it58 | socket-interface | service-access-point | same_principle (service-access-point) | a bound socket is the concrete form of a transport service access point: local, addressed by its port, attachable to one entity at a time | ______ |
| it62 | tcp-connection-teardown | session-layer | neighbour | the existing session-layer concept locates orderly release in TCP's graceful close | ______ |
| it63 | tcp-reliable-byte-stream | tcp-ip-model | part_of | RFC 1122 names TCP as one of the two transport protocols of the Internet model | ______ |
| it64 | tcp-reliable-byte-stream | transport-layer | requires | TCP is the Internet's instance of the transport layer; its purpose (end-to-end transfer at a requested quality over whatever network exists) is the layer's purpose | ______ |
| it65 | tcp-reliable-byte-stream | connection-mode-vs-connectionless | requires | TCP is the connection-mode transport service; the phases of establishment, transfer and release presuppose that distinction | ______ |
| it66 | tcp-reliable-byte-stream | network-layer | requires | every segment travels as an IP datagram, and TCP's jobs are defined by what the connectionless network layer does not promise | ______ |
| it71 | tcp-reliable-byte-stream | end-to-end-vs-hop-by-hop | same_principle (end-to-end-vs-hop-by-hop) | reliability is implemented in the two hosts over a network that keeps no connection state; the end-to-end principle in its purest Internet form | ______ |
| it76 | tcp-three-way-handshake | session-layer | neighbour | the existing session-layer concept notes that connection establishment moved into TCP in the Internet suite | ______ |
| it77 | tcp-three-way-handshake | connection-mode-vs-connectionless | neighbour | the handshake is the establishment phase that defines connection-mode service | ______ |
| it79 | tcp-vs-udp-choice | tcp-ip-model | part_of | the choice between the Internet model's two transports | ______ |
| it84 | tcp-vs-udp-choice | connection-mode-vs-connectionless | same_principle (connection-mode-vs-connectionless) | the Internet instance of the connection-mode versus connectionless trade-off, with reliability as a separate axis | ______ |
| it85 | transport-checksum | tcp-ip-model | part_of | the Internet checksum with pseudo-header is shared by both Internet transports | ______ |
| it87 | transport-checksum | network-layer | requires | the pseudo-header borrows IP addresses, protocol number and length; the IPv6 case depends on IPv6 having no checksum | ______ |
| it88 | transport-checksum | data-link-layer | neighbour | the link CRC is the hop-by-hop check that the transport checksum complements | ______ |
| it90 | transport-checksum | end-to-end-vs-hop-by-hop | same_principle (end-to-end-vs-hop-by-hop) | an end-to-end check is still needed when every hop is checked, because corruption can occur in relays; the existing concept's c4 | ______ |
| it91 | transport-segment-and-datagram | protocol-data-unit | is_a | a segment or datagram is the transport layer's PDU: its PCI plus user data | ______ |
| it92 | transport-segment-and-datagram | tcp-ip-model | part_of | the segment and the datagram are the Internet model's transport-layer units | ______ |
| it93 | transport-segment-and-datagram | protocol-data-unit | requires | the header-plus-payload structure and the PDU-to-SDU handoff are the general concept this instantiates | ______ |
| it94 | transport-segment-and-datagram | encapsulation | requires | the segment becomes the payload of an IP datagram; the header arithmetic (1460 bytes) is encapsulation overhead | ______ |
| it98 | udp-datagram-service | tcp-ip-model | part_of | RFC 1122 names UDP as the Internet model's connectionless transport protocol | ______ |
| it99 | udp-datagram-service | transport-layer | requires | UDP is a (minimal) transport-layer protocol; its one job, addressing a program on a host, is the layer's addressing function | ______ |
| it100 | udp-datagram-service | connection-mode-vs-connectionless | requires | UDP is the connectionless-mode transport service; what it omits is exactly what a connection would have provided | ______ |
| it101 | udp-datagram-service | network-layer | requires | a UDP datagram is one IP packet; its size limit and its lack of guarantees come straight from IP | ______ |
| it106 | transport-layer | tcp-reliable-byte-stream | neighbour | TCP is the layer's Internet instance; the existing c6 names it | ______ |
| it107 | transport-layer | udp-datagram-service | neighbour | UDP is the layer's connectionless Internet instance; the existing c6 names it | ______ |
| it108 | tcp-ip-model | tcp-reliable-byte-stream | neighbour | the model's transport layer is defined by TCP; the subject hangs off this node | ______ |
| it109 | tcp-ip-model | udp-datagram-service | neighbour | the model's transport layer is defined by UDP as well | ______ |
| it110 | connection-mode-vs-connectionless | tcp-vs-udp-choice | neighbour | the existing c4 gives TCP and UDP as the Internet instance; the new concept works the trade-off through | ______ |
| it111 | connection-mode-vs-connectionless | tcp-three-way-handshake | neighbour | the establishment phase the existing c2 describes is concretely the handshake | ______ |
| it112 | service-access-point | ports-and-demultiplexing | same_principle (service-access-point) | the existing c5 already says port numbers are concrete SAP addresses | ______ |
| it113 | multiplexing-across-layers | ports-and-demultiplexing | same_principle (multiplexing-across-layers) | the existing c4 names port numbers as the identifier in the PCI that makes demultiplexing possible | ______ |
| it114 | layer-addressing | ports-and-demultiplexing | neighbour | the existing c4 says several transport addresses per network address is the basis of port numbers | ______ |
| it115 | service-protocol-interface | socket-interface | neighbour | the socket is the Internet's unstandardised interface to the transport service (existing c4) | ______ |
| it116 | protocol-data-unit | transport-segment-and-datagram | neighbour | the existing c5 names the segment and datagram as the transport units | ______ |
| it117 | encapsulation | mss-and-path-mtu | neighbour | the existing c5's 1460-byte example is the MSS arithmetic | ______ |
| it118 | end-to-end-vs-hop-by-hop | tcp-reliable-byte-stream | same_principle (end-to-end-vs-hop-by-hop) | TCP is the end-to-end reliability the existing c2 describes | ______ |
| it119 | end-to-end-vs-hop-by-hop | transport-checksum | same_principle (end-to-end-vs-hop-by-hop) | the existing c4 (errors arise in relays, so the ends must check) is the transport checksum's reason for being | ______ |
| it120 | end-to-end-vs-hop-by-hop | congestion-control-slow-start-aimd | same_principle (end-to-end-vs-hop-by-hop) | the existing c2 (routers keep no state, hosts hold flow-control state) is why congestion control lives in the sender | ______ |
| it121 | data-link-layer | sliding-window-flow-control | same_principle (sliding-window-flow-control) | the existing c5 lists flow control among the link's functions; the window principle is shared | ______ |
| it122 | data-link-layer | sequence-numbers-and-acknowledgements | same_principle (sequence-numbers-and-acknowledgements) | the existing c5 lists sequence control and error recovery; the number-acknowledge-retransmit idea is shared | ______ |
| it123 | session-layer | tcp-three-way-handshake | neighbour | the existing c5 places connection establishment in TCP | ______ |
| it124 | session-layer | tcp-connection-teardown | neighbour | the existing c5 places graceful close in TCP; orderly release is the session concept it absorbs | ______ |
| it125 | session-layer | sliding-window-flow-control | neighbour | the existing c4 says the session layer applies back pressure through transport flow control | ______ |
| it126 | network-layer | congestion-control-slow-start-aimd | neighbour | congestion is a network-layer resource problem solved at the transport ends | ______ |
| it127 | network-layer | mss-and-path-mtu | neighbour | MTU, fragmentation and ICMP too-big are the network-layer side of segment sizing | ______ |
| it128 | routing-and-relaying | congestion-control-slow-start-aimd | neighbour | the existing c5 (routers forward each datagram independently and keep no connection state) is the premise of sender-side control | ______ |
| it129 | osi-tcp-ip-mapping | quic | neighbour | QUIC is a protocol that does not map cleanly, like the TLS case the existing c5 lists | ______ |

## Classification tree

No moves proposed. New Internet-specific concepts hang off `tcp-ip-model` (services, ports, socket, headers, checksum, QUIC, the choice) or off `tcp-reliable-byte-stream` (its mechanisms, MSS, head-of-line blocking). The existing tree (everything `part_of` `osi-reference-model`) is untouched. Decision: ______

## Orphans

None expected: every new concept has at least one `requires` or `part_of` that resolves, and every existing concept keeps its confirmed links. `coach graph check` after approval will confirm. Decision: ______

## Criteria notes

- **socket-interface c2, c3 (thin).** The API-level points rest on RFC 9293 3.9 (which calls its own interface description 'at best, fictional') and RFC 768's 'user interface' paragraph. No API reference is cached. Suggest caching the socket(2) or tcp(7) manual page before confirming c3, or confirming c3 as thin. Decision: ______
- **retransmission-timeout (conflicting).** RFC 6298 sets the initial RTO to 1 second; the CNP3 chapter still gives 3 seconds from the obsoleted RFC 2988. The concept body names the disagreement and the criteria follow RFC 6298. Suggest confirming with source_confidence left as `conflicting` or changed to `solid` with the note kept. Decision: ______
- **existing criteria that the new subject touches (no change proposed).** `transport-layer` c5 and c6, `layer-addressing` c4 and `service-access-point` c5 already state facts that `ports-and-demultiplexing` c1 and c5 restate at the transport level; `session-layer` c4 and c5 anticipate `sliding-window-flow-control` c4, `tcp-three-way-handshake` c4 and `tcp-connection-teardown` c4; `encapsulation` c5 is `mss-and-path-mtu` c4's arithmetic. These are deliberate hooks, not duplicates; the cross-topic links record them. Decision: ______

## Decisions (2026-10-12)

The user approved every concept and every link ("approve all"); the four merge suggestions stayed as the researcher recommended (separate). The criteria of the 25 OSI concepts were replaced by version 2 (four slots) the same day.
