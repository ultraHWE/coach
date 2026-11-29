---
slug: qos-policies-and-request-offered-compatibility
name: "Quality of service: reliability, durability, history, deadline, liveliness, lifespan and the request-offered match"
subjects: [ros2-and-autonomy]
kind: mechanism
layer: black_box
state: unseen
confirmed: true
source_confidence: solid
is_a: []
part_of: []
requires: ["[[Topics: anonymous, strongly typed publish-subscribe and the msg/srv/action IDL]]", "[[DDS and RTPS under ROS 2: discovery without a broker, UDP transport and the swappable RMW vendors]]"]
causes: ["[[QoS mismatch: incompatible profiles connect nothing and say nothing]]"]
neighbour: ["[[Retransmission and the retransmission timeout]]", "[[Choosing between TCP and UDP]]", "[[Timeouts detect silent failure: liveness is proved only by positive evidence arriving on time]]", "[[Sliding window and flow control]]"]
same_principle: ["[[Negotiate before committing: detect the partner, exchange abilities at the weakest common mode, agree by one rule, then apply the power or the rate]]", "[[End-to-end versus hop-by-hop functions]]"]
analogy:
  - target: "[[Delivery guarantees of a message queue: at-most-once or at-least-once, retention, consumer timeouts]]"
    breaks_where: "the guarantees are not a property of the queue but a contract negotiated per publisher-subscriber pair at discovery time: the subscriber requests a minimum, the publisher offers a maximum, and if the request exceeds the offer the pair simply never connects; there is no broker to buffer for a slow consumer, the history depth is the only buffer, and several policies (deadline, liveliness, lifespan) have no queue equivalent at all"
criteria_version: 1
criteria:
  - id: c1
    slot: problem
    text: "States why QoS exists: ROS 1 ran on TCP and could not serve lossy wireless links or deadline-bound control, so ROS 2 exposes a subset of DDS policies that let a topic be 'as reliable as TCP or as best-effort as UDP, with many, many possible states in between'; the policies are history (keep last N or keep all), depth, reliability (best effort or reliable with retries), durability (volatile or transient local, where 'the publisher becomes responsible for persisting samples for late-joining subscriptions'), deadline (maximum expected gap between messages), lifespan (after which a sample is silently dropped as stale), liveliness (automatic or manual by topic) and lease duration."
    axes: {accuracy: 1, mechanism: 0.5}
    must_not: false
    source: sources/ros2-and-autonomy/ros2-docs-quality-of-service.md
    source_confidence: solid
    audience_variant: "a newcomer may say 'knobs per channel: must every message arrive, how many to keep, should latecomers get old ones, how often must one arrive, how do we know the sender is alive'"
  - id: c2
    slot: mechanism
    text: "Explains the request-offered model: a subscription 'requests' the minimum quality it will accept and a publisher 'offers' the maximum it can provide, and 'connections are only made if every policy of the requested QoS profile is not more stringent than that of the offered'; reliable offered matches either request, best-effort offered matches only best-effort requested, transient-local offered matches either, volatile offered matches only volatile, and a deadline or lease requested shorter than offered fails; compatibility is per pair, so one publisher can serve subscriptions with different requests and 'is unaffected by the presence of other publishers and subscriptions'."
    axes: {mechanism: 1, accuracy: 0.5}
    must_not: false
    source: sources/ros2-and-autonomy/ros2-docs-quality-of-service.md
    source_confidence: solid
  - id: c3
    slot: mechanism
    text: "Explains the profiles and the reasoning in each: the default is keep-last 10, reliable, volatile 'to make the transition from ROS 1 easier'; services are reliable and volatile 'as otherwise service servers that re-start may receive outdated requests'; sensor data is best effort with a small queue because 'developers want the latest samples as soon as they are captured, at the expense of maybe losing some', and a stale lidar scan is worse than a missing one; parameters use a deep reliable queue so set requests are not lost; a late-subscriber map or robot description uses transient local, which is what 'latching' became."
    axes: {mechanism: 1, transfer: 0.5}
    must_not: false
    source: sources/ros2-and-autonomy/ros2-docs-quality-of-service.md
    source_confidence: solid
  - id: c4
    slot: limits
    text: "Says what QoS can and cannot do: reliable is still UDP with retransmission, so over lossy Wi-Fi it costs acknowledgement traffic and can stall when a fragment is lost or a kernel buffer fills, and the tuning guide's first advice is 'use best-effort QoS settings instead of reliable'; a deadline is judged at the rmw layer, not when the callback runs; liveliness and deadline only generate events (offered deadline missed, liveliness lost, incompatible QoS) that the application must subscribe to; lifespan relies on 'the sender and receiving applications having their clocks sufficiently synchronized'; and the common ROS API exposes only these policies, the rest is vendor configuration."
    axes: {transfer: 1, accuracy: 0.5}
    must_not: false
    source: sources/ros2-and-autonomy/design-ros2-actions-qos-names-and-parameters.md
    source_confidence: solid
  - id: c5
    slot: connection
    text: "Connects the mechanism: it is a contract on [[Topics: anonymous, strongly typed publish-subscribe and the msg/srv/action IDL]] enforced by [[DDS and RTPS under ROS 2: discovery without a broker, UDP transport and the swappable RMW vendors]] at matching time; reliable mode is [[Retransmission and the retransmission timeout]] rebuilt above UDP, so the reliable-versus-best-effort choice is [[Choosing between TCP and UDP]] made per topic and done between the endpoints as [[End-to-end versus hop-by-hop functions]] prescribes; liveliness and deadline are [[Timeouts detect silent failure: liveness is proved only by positive evidence arriving on time]]; history depth is the only [[Sliding window and flow control]] a subscriber has; and agreeing capabilities at discovery before any data flows is [[Negotiate before committing: detect the partner, exchange abilities at the weakest common mode, agree by one rule, then apply the power or the rate]]; its failure is [[QoS mismatch: incompatible profiles connect nothing and say nothing]]."
    axes: {structure: 1, transfer: 1}
    must_not: false
    source: sources/ros2-and-autonomy/ros2-docs-quality-of-service.md
    source_confidence: solid
  - id: m1
    text: "'reliable QoS guarantees that every subscriber eventually gets every message'"
    axes: {accuracy: 1}
    must_not: true
    source: sources/ros2-and-autonomy/ros2-docs-quality-of-service.md
    source_confidence: solid
  - id: m2
    text: "'setting transient local on the subscriber alone makes it receive the messages published before it started'"
    axes: {accuracy: 1}
    must_not: true
    source: sources/ros2-and-autonomy/ros2-docs-quality-of-service.md
    source_confidence: solid
sample_prompts:
  - lens: scenario
    text: "A robot streams lidar scans over Wi-Fi to an off-board planner with reliable QoS and the planner's view freezes for several seconds at a time while the robot keeps moving. Explain what the reliable setting makes the middleware do when packets are lost and why the fix for a sensor stream is counter-intuitive to someone used to TCP."
  - lens: what_if
    text: "If a map server that publishes once at startup switched its durability from transient local to volatile, which consumers would notice, when, and what would they see?"
  - lens: why_not
    text: "Why not pick one delivery guarantee for the whole system, as one picks TCP for a web service, instead of negotiating it per publisher and subscriber pair?"
---

# Quality of service: reliability, durability, history, deadline, liveliness, lifespan and the request-offered match

**In one breath.** QoS is the set of knobs on each publisher and subscription that says how hard ROS 2 tries to deliver: retry or drop, keep for late joiners or not, how many to buffer, how stale is too stale. The two sides must agree, or they never connect.

**Why it exists.** ROS 1 ran on TCP. That was fine on a wired desk and wrong on a lossy wireless link or a deadline-bound control loop, where a late message is worse than none. ROS 2 exposes a subset of DDS policies so each stream can pick the trade-off it needs.

**How it works.** History and depth say how many samples to keep. Reliability is best effort, or reliable with retries over UDP. Durability is volatile, or transient local, where the publisher keeps samples for late joiners. Deadline is the longest acceptable gap between samples. Lifespan is how old a sample can get before it is dropped. Liveliness and its lease say how a publisher proves it is alive. Policies come bundled in profiles, and the reasoning matters. Services are reliable and volatile, so a restarted server does not act on stale requests. Sensor data is best effort with a shallow queue, because a late scan is worse than a missing one. A map is transient local, so a planner that starts late still gets it. The match is a contract checked per pair at discovery. The subscription requests a minimum, the publisher offers a maximum, and they connect only if nothing requested is stricter than what is offered.

**Where it breaks.** Reliable is still UDP with acknowledgements, and it can stall on lossy links. Deadlines are judged in the middleware, not in your callback. Lifespan assumes synchronised clocks. The API exposes only these policies. And a mismatch fails silently: [[QoS mismatch: incompatible profiles connect nothing and say nothing]].

**Nearest thing you already know.** It is a message queue's delivery guarantee: at-most-once or at-least-once, retention, consumer timeouts. It stops working because the guarantee is negotiated per publisher-subscriber pair, not set on a broker. There is no broker to buffer a slow consumer, and deadline, liveliness and lifespan have no queue equivalent at all.

## Notes

The deadline, liveliness and lifespan design article and the Jazzy QoS page agree; the article adds that deadline tracking stops at the rmw layer, which the page does not say.

## Sources

- [ROS 2 docs: Quality of Service settings and demo](sources/ros2-and-autonomy/ros2-docs-quality-of-service.md)
- [ROS 2 design: QoS policies; deadline, liveliness and lifespan](sources/ros2-and-autonomy/design-ros2-actions-qos-names-and-parameters.md), 2019
- [ROS 2 docs: DDS tuning (best effort over Wi-Fi)](sources/ros2-and-autonomy/ros2-docs-domain-id-vendors-security-and-tuning.md)
