---
slug: tcp-three-way-handshake
name: "TCP three-way handshake"
subjects: [internet-transport]
kind: mechanism
layer: black_box
state: unseen
confirmed: true
source_confidence: solid
is_a: []
part_of: ["[[TCP: the reliable byte-stream service]]"]
requires: ["[[TCP: the reliable byte-stream service]]", "[[Sequence numbers and cumulative acknowledgements]]"]
causes: []
neighbour: ["[[TCP connection teardown]]", "[[Session layer]]", "[[Connection-mode and connectionless-mode service]]", "[[Maximum segment size and path MTU]]"]
same_principle: []
analogy: []
criteria_version: 1
criteria:
  - id: c1
    slot: problem
    text: "Explains what the opening must achieve before any byte can be trusted: each side must learn the other's starting sequence number, confirm that the other is really there and willing, and agree parameters such as the segment size, and it must do this on a network that may deliver a stale SYN left over from an earlier connection on the same ports"
    axes: {accuracy: 1, mechanism: 0.5}
    must_not: false
    source: sources/internet-transport/rfc9293.md
    source_confidence: solid
    audience_variant: "a newcomer may say 'I'm here, are you there? Yes, and are you? Yes.'"
  - id: c2
    slot: mechanism
    text: "Narrates the exchange with its reasons: the client sends SYN with its initial sequence number; the server answers SYN+ACK carrying its own number and acknowledging the client's (the SYN itself consumes one sequence number, so the ACK is ISN+1); the client's ACK confirms the server's number, so each side has seen its own number echoed back and knows the other is live, and the ACK costs no sequence number or else ACKs would need ACKs"
    axes: {mechanism: 1, accuracy: 0.5}
    must_not: false
    source: sources/internet-transport/rfc9293.md
    source_confidence: solid
  - id: c3
    slot: limits
    text: "Explains what the three messages cost and where they fail: a full round trip before the first byte of data, state kept for every half-open connection, which SYN flooding exploits and SYN cookies answer by encoding the state in the sequence number, and a reset path for an old duplicate SYN or a port with no listener"
    axes: {mechanism: 0.5, transfer: 1}
    must_not: false
    source: sources/internet-transport/cnp3-tcp.md
    source_confidence: solid
  - id: c4
    slot: connection
    text: "Connects it to the rest: the numbers it agrees are what the acknowledgements then count from, the options it carries (MSS, window scale, SACK, timestamps) hold for the life of the connection, and it is the Internet's form of the connection-establishment phase that OSI describes for connection-mode service and partly placed in the session layer"
    axes: {structure: 1, transfer: 0.5}
    must_not: false
    source: sources/osi-model/itu-t-x200.md
    source_confidence: solid
  - id: m1
    text: "'two messages would be enough; the third one is just politeness'"
    axes: {accuracy: 1}
    must_not: true
    source: sources/internet-transport/rfc9293.md
    source_confidence: solid
  - id: m2
    text: "'the handshake encrypts or authenticates the connection'"
    axes: {accuracy: 1}
    must_not: true
    source: sources/internet-transport/rfc9293.md
    source_confidence: solid
sample_prompts:
  - lens: scenario
    text: "A server's monitoring shows thousands of connections stuck half-open and new clients being refused, yet the link is nearly idle. Explain what state the server is holding, why it must hold it, and what an attacker is exploiting."
  - lens: what_if
    text: "If a stale opening segment from a connection that ended an hour ago arrived at a listening server, walk through what happens on both sides and why no bogus connection results."
  - lens: why_not
    text: "Why does the protocol pick a fresh, hard-to-predict starting number for each connection instead of always starting at zero, which would be simpler for everyone?"
---

# TCP three-way handshake

**In one breath.** SYN, SYN-ACK, ACK: before a byte of data moves, each side learns where the other starts numbering and proves the other is really there.

**Why it exists.** Before any byte can be trusted, each side has to learn the other's starting sequence number, confirm the other is reachable and willing, and agree on settings like the segment size. And it has to do that on a network that might deliver a stale SYN left over from an old connection on the same ports. Two messages cannot do all of that safely.

**How it works.** The client sends SYN with its initial sequence number. The server answers SYN-ACK: its own initial number, plus an acknowledgement of the client's number plus one, because the SYN itself takes up one place in the sequence space. The client sends ACK for the server's number plus one, and may put data in it. Now each side has seen its own number echoed back, which proves the other is live and the numbers are in sync. The final ACK costs no sequence number; otherwise ACKs would need ACKs. The third message is not politeness. Its main job is to stop an old duplicate SYN from creating a false connection, and a reset unwinds that case. The SYNs also carry options that last for the whole connection: chiefly the [[Maximum segment size and path MTU]], and in modern stacks window scaling, selective acknowledgement and timestamps. From here on, [[Sequence numbers and cumulative acknowledgements]] count from the agreed numbers.

**Where it breaks.** You pay a full round trip before the first byte of data. The server keeps state for every half-open connection, which SYN flooding exploits; SYN cookies answer it by encoding that state in the server's sequence number. Starting numbers are randomised to make spoofing harder. And the handshake does not encrypt or authenticate anything.

**Nearest thing you already know.** "I'm here, are you there?" "Yes, and are you?" "Yes." The analogy stops because people do not worry that a "hello" from an hour ago will turn up and start a conversation; TCP has to.

## Notes

No user notes yet. RFC 9293 section 3.5 gives the exchange and the old-duplicate reason. This is the Internet's form of the connection-establishment phase that OSI describes for [[Connection-mode and connectionless-mode service]] and partly placed in the [[Session layer]]; closing is [[TCP connection teardown]].

## Sources

- [RFC 9293](sources/internet-transport/rfc9293.md)
- [CNP3: TCP](sources/internet-transport/cnp3-tcp.md)
- [ITU-T X.200](sources/osi-model/itu-t-x200.md)
