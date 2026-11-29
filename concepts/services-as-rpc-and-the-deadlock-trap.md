---
slug: services-as-rpc-and-the-deadlock-trap
name: "Services: request-reply as RPC, and why a blocking call inside a callback deadlocks"
subjects: [ros2-and-autonomy]
kind: mechanism
layer: black_box
state: unseen
confirmed: true
source_confidence: solid
is_a: []
part_of: []
requires: ["[[Nodes, callbacks, callback groups and executors: why one slow callback stalls a node]]", "[[Topics: anonymous, strongly typed publish-subscribe and the msg/srv/action IDL]]"]
causes: []
neighbour: ["[[Actions: long-running goals with feedback, result, cancellation and preemption]]", "[[Parameters: declared and typed per node, loaded from YAML, changed at runtime through callbacks]]", "[[Connection-mode and connectionless-mode service]]"]
same_principle: []
analogy:
  - target: "[[A remote procedure call (gRPC, an HTTP request): send a typed request, wait for a typed reply]]"
    breaks_where: "there is no load balancer and exactly one server per name is allowed ('it is undefined which service server will receive client requests' with two), the call is transported over the same middleware queues as topics so it has QoS and no TCP connection, the C++ API is asynchronous only, and a synchronous call made from inside a callback on the executor that must deliver the reply waits forever without any error"
criteria_version: 1
criteria:
  - id: c1
    slot: problem
    text: "States what services are for and are not for: 'a node can make a remote procedure call to another node which will do a computation and return a result', defined by a .srv with request and response parts, and 'services are expected to return quickly, as the client is generally waiting on the result'; they 'should never be used for longer running processes, in particular processes that might need to be preempted', which is what actions exist for, so the design rule is short, idempotent-when-possible calls such as reset, set a parameter, load a map or switch a controller."
    axes: {accuracy: 1, mechanism: 0.5}
    must_not: false
    source: sources/ros2-and-autonomy/ros2-docs-basic-concepts.md
    source_confidence: solid
    audience_variant: "a newcomer may say 'a function call to another program: send the arguments, get the answer back'"
  - id: c2
    slot: mechanism
    text: "Explains the deadlock mechanism: a synchronous call() blocks the calling thread until the reply arrives, but the reply is delivered by the same executor's spin as a callback; if the call is made from a subscription, timer or service callback on a single-threaded executor, 'rclpy.spin will not preempt the callback with the send_request call', the reply can never be processed, and 'you will not receive any indication that the service is blocked', no exception and nothing in the stack trace, so the node hangs silently; the same trap exists in C++ when spinning is awaited inside a callback."
    axes: {mechanism: 1, accuracy: 0.5}
    must_not: false
    source: sources/ros2-and-autonomy/ros2-docs-executors-and-composition.md
    source_confidence: solid
  - id: c3
    slot: mechanism
    text: "Explains the correct patterns and why each works: call_async returns a future immediately, so the callback finishes, the executor keeps spinning, and the result is picked up in a done-callback, a timer or a spin_once loop; a synchronous call is safe only from a thread that is not the spinning thread; and in C++ a client in its own reentrant callback group on a multi-threaded executor can wait while another thread serves the reply; underneath, the request and reply travel as middleware samples with the services QoS (reliable, volatile) so a restarted server does not process stale requests."
    axes: {mechanism: 1, transfer: 0.5}
    must_not: false
    source: sources/ros2-and-autonomy/ros2-docs-executors-and-composition.md
    source_confidence: solid
  - id: c4
    slot: limits
    text: "Says where services stop being the right tool: a call has no progress or cancellation, a slow server blocks the client's logic for an unbounded time (the design's ideal RPC lists timeouts as a requirement precisely because 'a calling thread may be hung indefinitely'), service calls are point to point so they are not seen on topics and rosbag records them only with service introspection enabled, and a long operation behind a service cannot be preempted by a safety stop, which is why Nav2 exposes planning and control as actions and keeps services for configuration."
    axes: {transfer: 1, accuracy: 0.5}
    must_not: false
    source: sources/ros2-and-autonomy/design-ros2-actions-qos-names-and-parameters.md
    source_confidence: solid
  - id: c5
    slot: connection
    text: "Connects the mechanism: it is built from the typed messages of [[Topics: anonymous, strongly typed publish-subscribe and the msg/srv/action IDL]] and its hazard comes entirely from [[Nodes, callbacks, callback groups and executors: why one slow callback stalls a node]]; [[Actions: long-running goals with feedback, result, cancellation and preemption]] is what to use when the call is long, [[Parameters: declared and typed per node, loaded from YAML, changed at runtime through callbacks]] are implemented as services on every node; request-reply over a connectionless middleware is the service type examined in [[Connection-mode and connectionless-mode service]]."
    axes: {structure: 1, transfer: 1}
    must_not: false
    source: sources/ros2-and-autonomy/ros2-docs-basic-concepts.md
    source_confidence: solid
  - id: m1
    text: "'calling a service synchronously from inside a subscription callback is fine as long as the service is fast'"
    axes: {accuracy: 1}
    must_not: true
    source: sources/ros2-and-autonomy/ros2-docs-executors-and-composition.md
    source_confidence: solid
  - id: m2
    text: "'running two servers under the same service name gives automatic failover or load balancing'"
    axes: {accuracy: 1}
    must_not: true
    source: sources/ros2-and-autonomy/ros2-docs-basic-concepts.md
    source_confidence: solid
sample_prompts:
  - lens: scenario
    text: "A Python node calls a map-loading service from inside the callback that handles a 'new mission' message, and the whole node freezes with no error on the first mission. Walk through what the executor is doing at that moment and the smallest change that makes the node keep running."
  - lens: what_if
    text: "If a service that returned in ten milliseconds in the lab is moved to a server across a congested Wi-Fi link and now takes two seconds, what happens to every other callback of a single-threaded client that waits synchronously, and what would the asynchronous form change?"
  - lens: why_not
    text: "Why not implement every request-reply exchange as a pair of topics, one for requests and one for replies, and skip the service abstraction?"
---

# Services: request-reply as RPC, and why a blocking call inside a callback deadlocks

**In one breath.** A service is ROS 2's RPC: send a typed request, get a typed reply. The trap is calling one synchronously from inside a callback, which hangs your node forever with no error.

**Why it exists.** Some things are a question with an answer: reset, load a map, set a parameter, switch a controller. A topic cannot carry that, because it has no reply. A `.srv` file names a request and a reply; one server per name answers, and any number of clients ask. It is for short work, because the client is waiting. Long or cancellable work belongs to [[Actions: long-running goals with feedback, result, cancellation and preemption]].

**How it works.** The reply does not come back as a return value off the wire. It arrives as a callback that the executor delivers when it spins. Underneath, requests and replies are middleware samples with reliable, volatile QoS, so a restarted server does not act on stale requests. There is no TCP connection and no load balancer.

**Where it breaks.** Here is the trap every backend engineer falls into. You make a blocking call from a subscription, timer or service callback on a single-threaded executor. The call waits for the reply. But the reply can only be delivered by the executor, and the executor's one thread is the one waiting. The node hangs, with no exception, no log line and nothing in the stack trace. The fixes: make the asynchronous call that returns a future and finish in a done-callback; make the synchronous call from a thread that is not spinning; or, in C++, put the client in its own reentrant group on a multi-threaded executor. The C++ client is asynchronous only, which removes the simplest form of the trap, but waiting on its future inside a callback still deadlocks. The general rule is [[Run to completion and never block the dispatcher: capture the event, hand the wait on, return]]. Also: with two servers on one name, which one gets a request is undefined.

**Nearest thing you already know.** It is gRPC or an HTTP request: typed request, typed reply. It stops there: there is no load balancer, only one server per name, no connection, and a blocking call in the wrong place deadlocks silently instead of timing out.

## Notes

The deadlock explanation is quoted from the Jazzy sync-versus-async guide, which is written for rclpy.

## Sources

- [ROS 2 docs: services](sources/ros2-and-autonomy/ros2-docs-basic-concepts.md)
- [ROS 2 docs: synchronous vs. asynchronous service clients](sources/ros2-and-autonomy/ros2-docs-executors-and-composition.md)
- [ROS 2 design: RPC API design, actions](sources/ros2-and-autonomy/design-ros2-actions-qos-names-and-parameters.md)
