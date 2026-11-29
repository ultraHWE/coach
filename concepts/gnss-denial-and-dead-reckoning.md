---
slug: gnss-denial-and-dead-reckoning
name: "GNSS denied: jamming, spoofing and navigating by dead reckoning"
subjects: [autonomous-edge-systems]
kind: failure_mode
layer: black_box
state: unseen
confirmed: true
source_confidence: thin
is_a: []
part_of: []
requires: ["[[Time across a fleet: PTP, holdover and drift]]"]
causes: []
neighbour: ["[[Fuel gauging as a black box]]", "[[Entities and tracks: the common operating picture as keyed, expiring facts with provenance]]", "[[Zero trust between nodes: keys provisioned before deployment, mutual authentication, encrypted pub/sub]]"]
same_principle: []
analogy:
  - target: "[[A service that caches a remote config and keeps running on the cache when the config server is down, with the cache getting older]]"
    breaks_where: "the cache stays exactly as correct as it was; a dead-reckoned position gets worse every second by integration of sensor error, and a spoofed fix is worse still, a wrong value that looks fresh, which the cache analogy has no counterpart for"
criteria_version: 1
criteria:
  - id: c1
    slot: problem
    text: "States the dependency and why it fails: a fleet takes position and time from satellite signals that are 'low-power and unencrypted' (DHS), so they are drowned by a modest transmitter nearby (jamming, which removes the fix) or replaced by a counterfeit signal (spoofing, which supplies a wrong fix that looks valid), and because position feeds every report, every track, the geofence, the return-home behaviour and the clock that orders everything, a fleet that trusts the receiver has a single input whose loss or corruption propagates into all of its state at once."
    axes: {accuracy: 1, mechanism: 0.5}
    must_not: false
    source: sources/autonomous-edge-systems/ptp-clock-drift-gnss-denial-ins.md
    source_confidence: thin
    audience_variant: "a newcomer may say 'the satellite signal is faint and unsigned, so it is easy to block or fake, and everything that uses position then goes wrong together'"
  - id: c2
    slot: mechanism
    text: "Explains dead reckoning as the fallback and why its error grows: an inertial unit integrates rotation rates into orientation and accelerations, rotated by that orientation, once into velocity and again into position, so each new position is built on the previous one and sensor bias accumulates roughly in proportion to time (a 10 micro-g accelerometer error gives about 50 metres after 17 minutes), with wheel odometry, airspeed and heading, visual odometry against the camera's view, terrain or map matching, and ranging to other nodes as further sources, each with its own growth of error; a navigation filter combines them with the last trusted fix, and its output must carry an uncertainty that grows while no fix is available."
    axes: {mechanism: 1, accuracy: 0.5}
    must_not: false
    source: sources/autonomous-edge-systems/ptp-clock-drift-gnss-denial-ins.md
    source_confidence: thin
  - id: c3
    slot: mechanism
    text: "Explains detection, which is the harder half: jamming is visible as loss of lock, but spoofing must be caught by consistency, since the counterfeit fix is well formed, so a node checks the fix against its own inertial estimate (a jump the vehicle could not have made), against received signal power and timing that a real satellite could not produce, against other nodes' view of where it is, and against the time the fix implies, and on disagreement it must choose which source to distrust and must publish that choice in the provenance of its reports, because a spoofed vehicle that keeps reporting confidently poisons the whole picture."
    axes: {mechanism: 1, transfer: 0.5}
    must_not: false
    source: sources/autonomous-edge-systems/ptp-clock-drift-gnss-denial-ins.md
    source_confidence: thin
  - id: c4
    slot: limits
    text: "Explains the behavioural consequence and the budget: as uncertainty grows, behaviours that depend on position must degrade in step (a geofence margin widens, an approach is abandoned, a return path is flown by inertial estimate only within its drift budget), so the mission plan carries a maximum position uncertainty per phase, the design computes how long each sensor combination can hold that bound without a fix, and the fleet's own cooperative ranging (nodes with a trusted fix helping those without) is treated as one more fallible source, with the same timeout-and-degrade logic as the clock's holdover."
    axes: {transfer: 1, accuracy: 0.5}
    must_not: false
    source: sources/autonomous-edge-systems/sae-j3016-ooda-and-simplex.md
    source_confidence: thin
  - id: c5
    slot: connection
    text: "Connects it: the same signal is the fleet's usual time reference, so its loss also starts the clock's holdover, [[Time across a fleet: PTP, holdover and drift]]; integrating a rate and correcting with an occasional absolute fix is the estimator structure of [[Fuel gauging as a black box]] (coulomb counting corrected by an open-circuit voltage reading), with drift between fixes in both; the uncertainty and provenance of a position report are what [[Entities and tracks: the common operating picture as keyed, expiring facts with provenance]] carries, and a spoofed input is one of the attack surfaces that [[Zero trust between nodes: keys provisioned before deployment, mutual authentication, encrypted pub/sub]] cannot close, because the signal is not from a node."
    axes: {structure: 1, transfer: 0.5}
    must_not: false
    source: sources/autonomous-edge-systems/ptp-clock-drift-gnss-denial-ins.md
    source_confidence: thin
  - id: m1
    text: "'a GNSS receiver that reports a valid fix with good signal strength can be trusted'"
    axes: {accuracy: 1}
    must_not: true
    source: sources/autonomous-edge-systems/ptp-clock-drift-gnss-denial-ins.md
    source_confidence: thin
  - id: m2
    text: "'an inertial unit gives a position that is accurate for as long as the vehicle keeps moving smoothly'"
    axes: {accuracy: 1}
    must_not: true
    source: sources/autonomous-edge-systems/ptp-clock-drift-gnss-denial-ins.md
    source_confidence: thin
sample_prompts:
  - lens: scenario
    text: "A drone's reported position drifts steadily off its planned track while its own telemetry shows a confident satellite fix and no alarms; a second drone nearby reports the first one hundreds of metres from where the first says it is. Give two hypotheses, say which the second drone's report favours, and name the cheapest check on the first drone."
  - lens: what_if
    text: "If a vehicle's inertial unit were replaced by one with ten times smaller bias, what would change about how long it could continue a mission in a jammed area, and what would not change at all?"
  - lens: why_not
    text: "Why not simply stop every vehicle that loses its satellite fix, since a wrong position is worse than no progress?"
---

# GNSS denied: jamming, spoofing and navigating by dead reckoning

**In one breath.** Satellite positioning is easy to jam and easy to fake, and position feeds almost everything a fleet does. When GNSS goes, you fall back to dead reckoning and watch your uncertainty grow.

**Why it exists.** Satellite signals are faint and unsigned. A modest transmitter nearby can remove the fix, which is jamming, or replace it with a counterfeit that looks valid, which is spoofing. Position feeds every report, every track, every geofence, the return-home behaviour and the clock ([[Time across a fleet: PTP, holdover and drift]]). A fleet that trusts its receiver has one input whose loss corrupts all of its state at once.

**How it works.** The fallback is dead reckoning. An inertial unit integrates rotation and acceleration into orientation, velocity and position. Any bias integrates too, so error piles up with time: tens of metres in minutes, even for a good accelerometer. You add whatever else you have: wheel odometry, visual odometry, map matching, ranging to other nodes. All of it is fused with the last trusted fix into an estimate whose uncertainty keeps growing until a fix returns. Jamming is easy to spot: the receiver loses lock. Spoofing is not. You catch it by consistency: against the inertial estimate, against signal properties, against other nodes, against the time the fix implies. Which source you chose to distrust goes into the provenance of every report, as in [[Entities and tracks: the common operating picture as keyed, expiring facts with provenance]].

**Where it breaks.** Behaviours that depend on position have to degrade in step with the uncertainty. Each mission phase carries a bound on how wrong position may be, and each combination of sensors gives a computed holdover before you blow through it. And a spoofed signal is an attack that [[Zero trust between nodes: keys provisioned before deployment, mutual authentication, encrypted pub/sub]] cannot close, because it does not come from a node.

**Nearest thing you already know.** A service running on a cached config while the config server is down. The analogy stops at decay. The cache stays exactly as correct as it was, while a dead-reckoned position gets worse every second, and a spoofed one is wrong while looking fresh.

## Notes

Marked `thin`: the mechanism is from reference summaries (Wikipedia on inertial navigation and clock drift) and the DHS programme page; no primary navigation standard was fetched. The cooperative-ranging and consistency-check practices are general and not from one source. The operating-domain and fallback framing is from SAE J3016. Compare [[Fuel gauging as a black box]]: coulomb counting corrected by an occasional voltage reading, with drift between fixes in both.

## Sources

- [PTP, clock drift, inertial navigation, DHS PNT](sources/autonomous-edge-systems/ptp-clock-drift-gnss-denial-ins.md)
- [SAE J3016: operational design domain and fallback](sources/autonomous-edge-systems/sae-j3016-ooda-and-simplex.md)
