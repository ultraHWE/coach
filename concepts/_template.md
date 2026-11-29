---
slug: tls-handshake
name: TLS handshake
subjects: [networking-and-security]
kind: protocol
layer: black_box          # black_box | opened
state: unseen             # unseen | introduced | demonstrated | retained
confirmed: false          # set true only after the user approves
source_confidence: solid  # solid | thin | conflicting | dated
is_a: ["[[Security protocol]]"]
part_of: ["[[TLS]]"]
requires: ["[[Public key cryptography]]", "[[Symmetric encryption]]"]
causes: []
neighbour: ["[[SSH handshake]]"]
same_principle: []
analogy:
  - target: "[[Exchanging a locked box and a key]]"
    breaks_where: "the analogy hides that the server proves identity, not just secrecy"
criteria_version: 1
criteria:
  - id: c1
    text: "States the problem: two parties with no shared secret need a private, authenticated channel"
    axes: {accuracy: 1, mechanism: 0.5}
    must_not: false
    source: sources/networking-and-security/rfc8446.md
    source_confidence: solid
    audience_variant: "a newcomer may say 'agree on a secret without anyone listening in'"
  - id: c2
    text: "Explains that the certificate binds the server's public key to its identity, verified against a trusted CA"
    axes: {accuracy: 1, mechanism: 1}
    must_not: false
    source: sources/networking-and-security/rfc8446.md
    source_confidence: solid
  - id: c3
    text: "Explains why the session key is symmetric even though public keys are available"
    axes: {mechanism: 1, transfer: 1}
    must_not: false
    source: sources/networking-and-security/rfc8446.md
    source_confidence: solid
  - id: m1
    text: "Claims the server decrypts with its public key"
    axes: {accuracy: 1}
    must_not: true
    source: sources/networking-and-security/pkc-basics.md
    source_confidence: solid
sample_prompts:
  - lens: why
    text: "Why is the session key symmetric, when both sides already have public keys?"
  - lens: what_if
    text: "If the client skipped certificate verification, what could an attacker on the path do, step by step?"
  - lens: connection
    text: "Where would a shaky grasp of public key cryptography show up in an explanation of the handshake?"
---

# TLS handshake

One-paragraph definition in the researcher's words, grounded in the cached sources, at the concept's current layer.

## Notes

Anything the user added, and the researcher's note on source conflicts if `source_confidence` is `conflicting`.

## Sources

- [RFC 8446](sources/networking-and-security/rfc8446.md)
