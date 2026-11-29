---
slug: autonomy-levels-and-the-on-board-loop
name: "Levels of autonomy: how much of the sense-decide-act loop runs on board"
subjects: [autonomous-edge-systems]
kind: definition
layer: black_box
state: unseen
confirmed: true
source_confidence: thin
is_a: []
part_of: []
requires: ["[[Feedback control stability: phase margin and compensation]]"]
causes: []
neighbour: ["[[The watchdog timer]]", "[[Intent-based tasking: state the goal and the constraints, let the system plan and act]]", "[[Fail-safe against fail-operational: watchdogs, geofences and the simplex architecture]]"]
same_principle: []
analogy:
  - target: "[[A cron job against a service with a human on call: the question is who decides, not who executes]]"
    breaks_where: "a backend job that fails can wait for a human to look at it; a vehicle that loses its decision-maker is still moving, so every level of autonomy must say what the machine does in the seconds before anyone can intervene"
criteria_version: 1
criteria:
  - id: c1
    slot: problem
    text: "States why levels exist: a remote-controlled robot, a drone that flies waypoints alone, and a vehicle that chooses its own route all get called autonomous, but they differ in which parts of the sense-decide-act (or observe-orient-decide-act) loop run on the machine and which on a human, and the level is a statement about who holds responsibility for the decision step within a declared operating envelope, not about how clever the software is."
    axes: {accuracy: 1, mechanism: 0.5}
    must_not: false
    source: sources/autonomous-edge-systems/sae-j3016-ooda-and-simplex.md
    source_confidence: thin
    audience_variant: "a newcomer may say 'the levels say how much the robot decides for itself and how much a person still has to watch it'"
  - id: c2
    slot: mechanism
    text: "Explains the ladder with its moving boundary: in remote control the human closes the whole loop and the link carries raw commands, so the useful bandwidth and latency of the link bound what the machine can do; in supervised autonomy the machine closes the fast inner loops (stabilisation, obstacle avoidance, waypoint following) and the human sets goals and watches, so the link carries intent and status at a far lower rate; in full autonomy within an envelope the machine also chooses and sequences its own actions and the human is on the loop (informed, able to abort) rather than in it (required to act), which is the distinction SAE J3016 draws between levels 2 and 3 and STANAG 4586 draws between its interoperability levels for payload and vehicle control."
    axes: {mechanism: 1, accuracy: 0.5}
    must_not: false
    source: sources/autonomous-edge-systems/sae-j3016-ooda-and-simplex.md
    source_confidence: thin
  - id: c3
    slot: limits
    text: "Explains the envelope and the fallback as the hard part: a level only has meaning inside an operational design domain (the conditions the system was designed and tested for), and the defining requirement of the higher levels is not driving well but recognising the edge of the domain and reaching a minimal-risk condition without the human, which is why J3016 separates level 3 (the human must take over on request) from level 4 (the machine must be able to stop safely when the human does not), and why a fleet design must state the fallback for every level before it states the capability."
    axes: {transfer: 1, mechanism: 0.5}
    must_not: false
    source: sources/autonomous-edge-systems/sae-j3016-ooda-and-simplex.md
    source_confidence: thin
  - id: c4
    slot: limits
    text: "Gives the tempo argument and its limit: Boyd's point about the OODA loop is that the party which observes, orients, decides and acts faster gets inside the other's cycle, and moving the loop on board removes the link's round trip and the human's reaction time from the cycle; but the orient step depends on a world model that was built from sensors and received reports, so a faster loop fed by a wrong or stale model only acts wrongly sooner, which ties the level of autonomy to the quality and age of the local state of the world."
    axes: {transfer: 1, accuracy: 0.5}
    must_not: false
    source: sources/autonomous-edge-systems/sae-j3016-ooda-and-simplex.md
    source_confidence: thin
  - id: c5
    slot: connection
    text: "Connects it to the graph: the on-board loop is a feedback loop in the sense of [[Feedback control stability: phase margin and compensation]], with the link's delay inside the loop at the lower levels and outside it at the higher ones; the supervision of a loop that may hang is [[The watchdog timer]] idea applied to a whole machine; the goal-level interface the higher levels expose is [[Intent-based tasking: state the goal and the constraints, let the system plan and act]], and the fallback to a minimal-risk condition is where [[Fail-safe against fail-operational: watchdogs, geofences and the simplex architecture]] begins."
    axes: {structure: 1, transfer: 0.5}
    must_not: false
    source: sources/autonomous-edge-systems/sae-j3016-ooda-and-simplex.md
    source_confidence: thin
  - id: m1
    text: "'a level 4 or fully autonomous system is one that never needs a human'"
    axes: {accuracy: 1}
    must_not: true
    source: sources/autonomous-edge-systems/sae-j3016-ooda-and-simplex.md
    source_confidence: thin
  - id: m2
    text: "'the autonomy level is a property of the vehicle rather than of a feature within a declared operating domain'"
    axes: {accuracy: 1}
    must_not: true
    source: sources/autonomous-edge-systems/sae-j3016-ooda-and-simplex.md
    source_confidence: thin
sample_prompts:
  - lens: scenario
    text: "A procurement document says a survey drone is 'fully autonomous' because it flies a planned route and returns on its own, and a second drone is 'only supervised' because an operator can retask it mid-flight. Argue which of the two carries more decision responsibility on board, and what question you would ask the vendor to settle it."
  - lens: what_if
    text: "If the radio link between a ground station and a vehicle went from 50 ms round trip to five seconds, which parts of the control loop would have to move on board for the vehicle to stay useful, and which could stay with the operator?"
  - lens: why_not
    text: "Why not define autonomy by how sophisticated the software is, rather than by who is responsible for the decision inside a stated operating domain?"
---

# Levels of autonomy: how much of the sense-decide-act loop runs on board

**In one breath.** Every autonomous machine runs the same loop: sense, update its model of the world, decide, act, sense again. The "level of autonomy" just tells you which parts of that loop run on the machine and which run on a person, inside a declared operating domain.

**Why it exists.** Where the loop closes decides what the radio has to carry. Under remote control the human closes the whole loop and the link carries raw commands, so link latency and bandwidth cap what the machine can do. Move the fast loops on board and the link only has to carry goals and status at a low rate. Boyd's OODA loop gives the motive: the side with the shorter cycle wins, so you push the loop onto the machine.

**How it works.** Climb the levels one step at a time. In remote control the human does everything. In supervised autonomy the machine closes the fast inner loops, the ones that sit on [[Feedback control stability: phase margin and compensation]], while the human sets goals and watches. Higher up, the machine also picks and sequences its own actions. The human moves from in the loop, where they must act, to on the loop, where they are informed and may abort. The road-vehicle levels draw the line sharply: level 3 may ask the human to take over; level 4 must reach a minimal-risk condition on its own when the human does not. Those levels describe a feature inside its operational design domain, not the whole vehicle. STANAG 4586 draws similar lines for unmanned aircraft: receive data, control the payload, control the vehicle, launch and recover.

**Where it breaks.** A fast loop fed by a stale or wrong world model just acts wrongly sooner. And the human is never instantly available, so every level has to say what happens in the seconds before anyone can intervene. That is where [[Fail-safe against fail-operational: watchdogs, geofences and the simplex architecture]] and [[The watchdog timer]] come in. Higher levels pair naturally with [[Intent-based tasking: state the goal and the constraints, let the system plan and act]], because the human now supplies goals, not steps.

**Nearest thing you already know.** A cron job against a service with a human on call: the real question is who decides, not who executes. The analogy stops at waiting. A failed job can sit until someone looks; a vehicle whose decision-maker goes away is still moving.

## Notes

Sources are reference summaries: SAE J3016 via Wikipedia because sae.org served only headers; OODA via Wikipedia; STANAG 4586 levels via a vendor explainer, hence `thin`. Human on the loop against in the loop is covered here and in the assurance concept.

## Sources

- [SAE J3016, OODA loop and the Simplex architecture (reference summaries)](sources/autonomous-edge-systems/sae-j3016-ooda-and-simplex.md)
- [Open standards: MOSA, SOSA, FACE, JAUS, STANAG 4586](sources/autonomous-edge-systems/open-standards-mosa-sosa-face-jaus-stanag4586.md)
