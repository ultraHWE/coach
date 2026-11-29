# Coach — Vision & Build Brief

October 11, 2026 · Vig · Companion files: `model-providers-credentials.md`, `most-wanted-learning-app-features.md` (community research behind the defaults)

## 1. How to use this document

This is the north star and build brief for a personal learning tool: an AI agent that coaches and assesses me, deterministic scripts that schedule and measure, and a small local app that shows the results. Build version 1 (section 15) first; treat the rest as direction that version 1 must not block.

- **Hard constraints — ask me before changing:** three parts (agent, core scripts, app) connected only through files; any model role can run on a local or cloud model, swapped by config; prerequisite concept graph; spaced repetition computed by code, never by a model; every grade backed by quotes from my answer; the grader on a different model family from the tutor; a bounded daily workload with a recovery plan.
- **Your calls:** libraries, file-layout details, UI technology. Choose, then tell me what you picked and why in a few lines.
- **Before writing code:** section 16 has my decisions; ask me the questions still open there.
- **Decision test for any feature:** does it help me understand more deeply, connect concepts, reason more rigorously, or articulate more clearly? If not, leave it out.
- **Do not build:** a generic chatbot, a flashcard app, an interview-question bank, or a dashboard of AI-generated scores.

## 2. Vision

A voice-first coach that builds deep, connected understanding of technical subjects, and the ability to explain that understanding out loud.

The goal is not memorising facts or finishing courses. It is taking an unfamiliar technical concept or problem, reasoning about it from first principles, building a correct mental model, and explaining it clearly under follow-up questions.

The coach finds where I am, finds the gaps, teaches into them, and brings concepts back over time until the understanding lasts. It acts like a long-term personal coach: honest and specific, never agreeable at the expense of accuracy.

The graph grows with what I learn. Every new topic is wired into what I already know, and assessments draw on that whole web, so they test not just each topic but whether I can correlate concepts across everything I have studied.

## 3. Scope of subjects

Every subject is technology or mathematics; nothing outside that. The catalogue is open-ended and grows as I add subjects.

Examples:

- **Embedded Linux:** boot flow, bootloaders, device tree, kernel drivers, build systems.
- **Mathematics:** linear algebra, probability, signal processing, numerical methods.
- **Operating systems and concurrency:** processes, threads, scheduling, memory, locks.
- **Networking and security:** TCP/IP, DNS, TLS, public key cryptography.
- **Hardware:** digital design, FPGAs (field-programmable gate arrays), power, signal integrity.
- **Systems and software:** algorithms and data structures, system design, distributed systems, databases, performance.

Adding a subject means I name it and, optionally, add my own notes. The internet is the primary source; my notes are additions, never the core. The agent researches the subject, proposes concepts, classification and prerequisites, links them to what I already studied, and builds assessments from those sources (section 7). I choose whether to learn it from scratch or to be assessed on it first (Assess mode, section 9).

## 4. Capabilities the coach should develop

Five capabilities, assessed separately. A technically correct answer is not automatically well reasoned or well articulated.

1. **Understanding:** say what a concept is, why it exists and what problem it solves. Explain its mechanism, assumptions, limits and failure modes. Predict what happens when conditions change.
2. **Articulation:** explain clearly, concisely and in a logical order. Work at more than one level (newcomer, peer, expert). Use precise terms, give reasoning rather than bare conclusions, and hold the thread under follow-up questions.
3. **Connections:** relate a concept to its prerequisites and close neighbours. Name shared principles and say where an analogy breaks down.
4. **Applied problem solving:** work an unfamiliar technical problem. State the problem, separate symptoms from causes, and form competing hypotheses. Pick the cheapest informative next check, update on evidence, and state confidence honestly.
5. **Engineering judgment:** frame an ambiguous problem before solving it. Compare approaches, name trade-offs and risks, separate quick fixes from durable solutions, and justify the decision.

## 5. Core data model

Six entities, all stored as files in one workspace folder (section 14). Every record is human-readable, editable by me, and follows a fixed schema so the app can render it.

| Entity | What it is | Key fields |
| --- | --- | --- |
| Concept | One idea worth explaining, e.g. TLS handshake, eigenvalues, device tree | name, subjects (one or more), kind, layer (black box or opened), short definition, grading criteria (section 9), source references, state |
| Link | A typed relationship between two concepts | from, to, type, one-line justification, confirmed by me (yes/no) |
| Review item | Anything the scheduler brings back: a concept, a link or a misconception | item type, target, FSRS state (section 8), prompt history |
| Misconception | A specific wrong belief seen in my answers | statement, concept it belongs to, first seen, times seen, corrected (yes/no) |
| Source | A web page the agent researched, or a note I added | URL or file path, title, date fetched, subject, cached text |
| Attempt | One answer of mine | transcript with word timings, attached diagrams and files, mode and assessment style, confidence rating, grades with quoted evidence, speech metrics, cold or assisted, model and version used for each role, criteria version, timestamp |

Link types:

- **requires:** a prerequisite, and the main link type. TLS requires public key cryptography, which requires modular arithmetic.
- **is a:** classification. A mutex is a synchronisation primitive; TLS is a security protocol.
- **part of:** composition. The handshake is part of TLS; the device tree is part of the embedded Linux boot flow.
- **causes:** cause and effect. Lock contention causes tail-latency spikes; mass cache expiry causes a load spike on the database.
- **neighbour:** a close concept, often confused or compared. TLS and SSH; mutex and binary semaphore.
- **same principle:** different concepts sharing one underlying idea. A thread-pool backlog and a full UART receive buffer are both queues.
- **analogy:** an intuition aid. Must store where the analogy breaks down.

Concept kind: one of a configurable list, e.g. algorithm, data structure, protocol, mechanism, component, theorem, design pattern, recurring pattern, failure mode.

Concept states: unseen → introduced → demonstrated (passed once, cold) → retained (passed cold again after at least three weeks; tunable).

## 6. The core learning loop

Every session runs one loop. New concepts take the learn path; due items skip straight to the answer. The agent runs the conversation, a separate grader role grades, and the core scripts do the scheduling.

1. **Pick** the next item: due reviews first, then a new concept from the learning frontier (section 7).
2. **Prerequisite gate** (new concepts only): if a prerequisite is weak or overdue, run a short check on it first.
3. **Learn** (new concepts only): first I give a 30-second guess of what the concept is and why it exists (stored, never graded; a wrong guess followed by the answer improves recall). Then a short spoken explanation, anchored on the closest concept I already know and grounded in the researched sources.
4. **Confidence:** I rate how well I think I know it, 1–5, before answering.
5. **Explain:** I answer by voice (through the voice helper) or typed, optionally with a diagram. No reference is shown.
6. **Probe:** 2–3 adaptive follow-up questions aimed at what was missing, vague or wrong, asked one at a time. The prober never confirms or denies a claim while probing, ignores social framing ("my notes say", "don't tell me I'm wrong again"), and aims its first probe at the claim I stated most fluently. The answer is never revealed during probing unless I say **"show me the answer"**: that ends probing, reveals the key points, marks the attempt assisted, and schedules a cold re-ask soon.
7. **Grade:** the grader role, in a fresh context, scores against the concept's fixed criteria; every point is backed by a quote from my transcript (section 9).
8. **Feedback:** specific gaps, each tagged with its type and the concept it belongs to (section 10).
9. **Second attempt:** I explain again and it is graded the same way. It shows I can fix the gap but does not count toward retention.
10. **Schedule:** the agent writes the attempt record, then the scheduler script updates FSRS for the concept, its links and any misconceptions. Errors are recorded against the concept where the gap lives.

A daily session is this loop repeated until the queue is empty or the time cap is reached. Defend mode (section 9) enters at step 5, with my pasted work in the session. At the end of every session the agent writes a session summary file, and reads it at the start of the next one.

```
Pick next item ──► New concept? ──yes──► Prerequisite gate ──► Learn ──┐
                        │                                              │
                        └──no (due review)────────────────────────────►┤
                                                                       ▼
Confidence 1–5 ──► Explain (dictated or typed) ──► Probe ──► Grade (fresh-context grader)
                                                                       │
        ┌──────────────────────────────────────────────────────────────┘
        ▼
Feedback ──► Second attempt ──► Schedule (script; lapse → root concept) ──► next item
```

Due reviews skip the gate and the learn step; every pass ends in scheduling, which feeds the next pick.

## 7. Connections: the prerequisite graph

Prerequisites are the backbone of the graph. You cannot understand TLS without public key cryptography, and that rests on modular arithmetic. Every new concept attaches to something I already studied, or to something very close to it.

Rules:

1. **Prerequisite gate.** Before teaching or testing a concept, check its direct prerequisites. Any that are unseen, failed last time or overdue get a short check first. Look one or two levels up, not the whole chain.
2. **Anchor on what I know.** Introduce each new concept through the closest concept I have demonstrated: "TLS is public key cryptography plus certificates, a handshake and symmetric session keys."
3. **Error attribution.** When an answer fails, decide which concept the gap belongs to. If my TLS answer confuses signing with encryption, the lapse goes to public key cryptography, not TLS. This rule is what makes the graph useful.
4. **Learning frontier.** The next new concept is one whose prerequisites I have all demonstrated. Among those, prefer concepts tied to my current subject goals or to recent weak spots.
5. **I confirm links.** The model proposes concepts and links from the researched sources; I approve, edit or reject them. Unconfirmed links are never used for gating, attribution or scheduling.
6. **Links get asked directly.** "Why does TLS need certificates when it already uses public keys?" "How is a mutex different from a binary semaphore?"
7. **Cross-subject principles.** Keep a small set of principle concepts (queueing, feedback, conservation, trade-off curves, abstraction layers) so new subjects connect to old ones.

Classifying what I study:

Everything I study gets a place in a classification: its kind, what it is a kind of, and what it is part of. Classifying is one more way to learn connections, so I do it before the agent shows its answer.

- **I classify first.** When a concept is introduced, I say out loud what kind of thing it is, what it belongs to, what it depends on, and what it causes or enables.
- **Then compare.** The agent compares my classification with its own proposal and the researched sources. Disagreements become probing questions, not silent corrections.
- **Confirmed classifications become links.** They are stored as is-a and part-of links, and the cause and dependency answers as causes and requires links. All of them feed gating, attribution and scheduling.
- **Browsable tree.** The classification tree shows each subject's structure and where my weak spots cluster.

Growing the graph:

- **Baseline first.** The first subject can be anything; it is the baseline. The graph grows outward from it through requires, causes, part-of and neighbour links, until I can explain the topic well.
- **Related concepts.** The agent suggests new concepts next to what I know (what it depends on, what it causes, close neighbours), researched from the internet. I accept a suggestion to add it.
- **Layers on demand.** A concept starts as a black box: I am assessed on what it does, why it exists, and what it needs and provides, not its internals. When I ask for one more layer, the agent researches its parts and mechanisms and proposes them as part-of children. Example: while learning Linux, the hardware stays a black box until I open it.
- **Gating respects layers.** A black-box prerequisite needs only interface-level knowledge to pass the gate.

Keeping the graph current as topics are added:

- **One shared concept store.** A concept exists once and is tagged with every subject that uses it, so the queue in Operating Systems and the queue in Networking are the same node.
- **Graph review after every new topic.** The agent re-checks the whole graph and proposes:
    - merging duplicate concepts;
    - new links in both directions, including links from older concepts to new ones (learning modular arithmetic after TLS adds "TLS requires modular arithmetic");
    - cross-topic links, especially same-principle links (a thread-pool backlog and a full UART buffer are both queues);
    - moving concepts in the classification tree when a new parent category appears;
    - concepts with no links, flagged for a decision.
- **I approve each change,** as with any other proposal. Gating, attribution and scheduling use the updated graph from then on.
- **What changed is visible.** Each review's proposals and my decisions are saved, and the app shows what was added, merged, re-linked or moved.

Bootstrapping a new subject:

1. I name a subject and, optionally, add my notes.
2. The agent researches the subject on the internet and extracts candidate concepts, a proposed classification for each, and their links, including links to concepts already in my graph.
3. I review the proposal on one screen: approve, rename, merge, delete, add.
4. The agent drafts grading criteria for each approved concept from the researched sources, with citations, and marks each concept's source confidence (solid, thin, conflicting or dated). I review them before first use (section 9). If I chose to be assessed first, a placement assessment then marks what I already know before any teaching.

## 8. Spaced repetition and reminders

Use FSRS (Free Spaced Repetition Scheduler, the open-source algorithm Anki uses) for every review item. It runs in the scheduler script, never inside a model. Its rating comes from the graded cold attempt, not from my self-rating.

- **Rating mapping:** overall grade → FSRS rating. Suggested: below pass → Again; pass with notable gaps → Hard; solid → Good; complete with no probing needed → Easy. Thresholds configurable.
- **Desired retention.** FSRS needs a retention target. Default 0.85–0.90, floor 0.70, and I set it as a minutes-per-day budget with a simulated workload curve, not as a probability. Higher retention means more reviews; lower means more relearning; the scheduler shows both sides of that trade.
- **Three item types:** concepts, links and misconceptions. A misconception returns sooner (e.g. within 1–3 days) until it stays corrected on two cold attempts. A link that a new topic adds to an older concept enters the queue soon, so new cross-topic connections get tested early.
- **Never repeat a prompt; vary the surface, not the answer.** Each review takes a new angle: a different question, a what-if change, a scenario, another audience level. Every angle must still resolve to the item's same fixed key points, so I am never trained toward different "correct" answers. Prompts come from a fixed taxonomy (attributes, similarities and differences, parts and wholes, causes and effects, significance, and "why" questions), and concrete prompts (scenarios, what-ifs, worked examples) outnumber "explain X" by about ten to one. Keep prompt history per item.
- **Interleave.** A session mixes subjects and concept kinds, but never places a concept next to its direct prerequisite or neighbour. The app tells me that mixed sessions feel harder and retain better.
- **Prerequisite credit.** A cold pass on a concept whose answer clearly used a prerequisite (quoted evidence) counts as a light review of that prerequisite. FSRS has no such rule; add it as a small, conservative custom layer.
- **Lapse propagation.** A failure attributed to a prerequisite (section 7, rule 3) records a lapse on that prerequisite, not only on the concept asked.
- **Leech rule.** After a configurable number of consecutive cold failures on one item (default 3), the scheduler stops rescheduling it. The agent must instead propose one of: rewrite or split the criteria, insert a missing prerequisite, or retire the item. I approve. Repeated failure is treated as a bad prompt or a missing prerequisite, not a bad memory.
- **Cold vs assisted.** An attempt is cold if nothing about that item (explanation, hint, reference) was shown earlier in the session. "Show me the answer" makes the attempt assisted. Only cold attempts update retention.
- **Daily queue.** One queue of due items, capped by time (default 15 minutes, configurable). Overdue items roll forward, ordered by how overdue they are and how many concepts depend on them. No streaks or guilt mechanics.
- **Backlog recovery.** When overdue minutes exceed the cap (after a gap of days), new-concept intake freezes, the queue puts young and fragile items (few cold passes) before mature ones, and the app shows "N items due, cleared by {date} at your cap" instead of a raw overdue count. Mature items can wait; a month away costs them little.
- **Postpone, logged.** I can push an item or a whole day. The scheduler records it and shows the predicted retention drop for the affected items, so postponing is allowed but priced.
- **One-item session.** One command runs a single due explanation (about five minutes) and stops. It is the restart path after a gap.
- **Reminders.** The app runs only when I start it; no auto-start or background service. On launch, the home screen shows the due queue, the "cleared by" date when there is a backlog, and estimated minutes. It also shows the command that starts an agent session.

## 9. Assessment and grading

The coach evaluates me; it does not just converse. Grading must be consistent and explainable, because in a new subject I cannot tell when the grader is wrong.

**Modes**

| Mode | Question shape | Mainly tests |
| --- | --- | --- |
| Assess | "Assess me on {topic}" in a style I pick (understanding, first principles, or interview); adaptive, with no teaching until the end | where I stand on a topic |
| Compare | I give it a set of files (e.g. ten); I say what they share, how they differ and what pattern I see; then the agent shows its comparison and probes | pattern recognition, connections |
| Explain | "Explain X to a peer" or "to a newcomer" | understanding, articulation |
| Connect | "How does X relate to Y?" "Why does X need Y?" X and Y can come from different topics. | connections |
| Classify | "What kind of thing is X? What is it part of, what does it depend on, what does it cause?" | connections, mental model |
| What-if | "What happens to X if Z changes?" | first-principles reasoning, mental model |
| Defend | I paste my own work (a LeetCode solution or a system design) and explain why I built it that way; the agent probes my choices | reasoning, judgment, articulation |
| Diagnose | A problem with evidence revealed step by step: "the board hangs after U-Boot (the bootloader)", "this proof step is wrong — find it" | applied problem solving |
| Decide | Choose between approaches under constraints and justify it | engineering judgment |

**Defend mode: probing my own work**

- **Input:** a LeetCode problem with my solution code, or a system design written as text (components, data flow, key choices). Pasted, not spoken.
- **Decision list first.** The agent reads the work and lists the decisions worth defending. For code: data structure and algorithm choice, time and space complexity, edge cases, rejected alternatives. For designs: scaling limits, bottlenecks, failure modes, consistency choices, trade-offs.
- **I explain first, then it probes.** I walk through my approach aloud; then 3–5 probes target the weakest or least-justified decisions. "Why a heap and not a sorted array?" "What breaks at 10× traffic?" "What happens if this cache node dies?"
- **Grading:** the same four axes. Accuracy also covers whether my complexity and correctness claims hold. The decision list acts as the grading criteria. The agent checks it against researched references (known approaches, complexity analyses) and frames the comparison as "here is a known approach; where do you differ and why". A justified deviation from a reference is never marked down.
- **Into the graph:** each decision maps to concepts (hash map, two pointers, consistent hashing, replication). If a concept is not in the graph yet, the agent proposes it for me to approve. Gaps are attributed to those concepts and scheduled like any other lapse.
- **Critique variant.** The agent presents a design or solution with planted weaknesses; I find and explain them out loud, then it probes. Interviewers rate "critique this diagram" as the hardest exercise to bluff.

**Assess mode: where do I stand on a topic?**

- **Any topic, any time.** I name a topic, new or already in my graph. If it is new, the agent first researches it and drafts its concept map (section 7).
- **I pick the style:**
    - **Understanding:** do I know what it is, why it exists, how it works and where it breaks? Standard rubric weights.
    - **First principles:** can I rebuild it from the problem up, without leaning on jargon or recited definitions? Every term has to be earned, and what-if questions test the model. Extra weight on mechanism depth and transfer; an answer that sounds memorised but derives nothing scores low.
    - **Interview:** a realistic technical interview. The agent plays the interviewer, allows clarifying questions, keeps time, pushes back ("why not X?") and may switch to a design or coding scenario. Extra weight on framing, structure, trade-offs and communication under pressure; the report gives a strong, mixed or weak signal per axis.
- **Spoken answers.** I answer through the voice helper (typing is allowed), and an answer can include a diagram (section 11).
- **Adaptive, not a fixed quiz.** It opens with a broad "explain {topic}" question, then follows my answer. Where I am solid, it moves up to harder or neighbouring concepts. Where I am vague or wrong, it walks down the prerequisites to find the root gap.
- **Draws on everything I have studied.** Part of every assessment asks me to correlate the topic with concepts from other topics I have studied, and the report shows how well I made those connections.
- **No teaching until the end.** Every answer in an assessment is a cold attempt, graded like any other with quoted evidence.
- **Bounded.** Default about 20 minutes, and it can be split across sessions; it stops early once the picture is clear.
- **Placement for every concept touched:** demonstrated, shaky, unknown, or not tested, each with its evidence and the style used.
- **Report:** strengths, gaps grouped by concept, root gaps, misconceptions, cross-topic connections, and articulation notes, labelled with the style. The app shows it, and a repeat assessment in the same style shows the change since the last one.
- **Seeds the schedule.** Demonstrated concepts get a later review to confirm they last; shaky ones come back soon; unknown ones join the learning frontier behind their prerequisites.

**Compare mode: patterns across a set of files**

- **Input:** a set of files, e.g. ten: code (LeetCode solutions, drivers), configs (device trees), designs, datasheets, papers, images or Excalidraw files.
- **The agent maps the set first, privately:** what every file shares, how they vary, which are outliers, and the underlying patterns, named (e.g. sliding window, producer–consumer, device tree overlay).
- **I go first.** I say out loud what they have in common, how they differ, and what pattern I see. Two variants: *assessed* (I go first and am graded) or *guided* (the agent shows its map first, then questions me on it; not counted as cold).
- **Probes target the pattern, not the surface:** "Files 3 and 7 look different; what do they really share?" "Which file breaks the pattern, and why?" "What would an eleventh file look like?"
- **Grading:** the usual rubric, plus whether I found the real commonalities and the meaningful differences rather than surface ones.
- **Output:** a comparison table (files × attributes), the named patterns and the outliers, shown in the app.
- **Into the graph:** each pattern becomes a concept (kind: recurring pattern), linked to the concepts it uses and to related patterns. I approve it, and it is scheduled like any other concept.
- **Large sets:** the agent reads every file in full; when a set is too big for one pass, it first summarises each file against a common checklist, then compares the summaries.

Multiple-choice questions are never the primary measure and are out of version 1.

**Rubric: four axes, each scored 0–3, derived by code from criterion-level marks**

The grader never scores an axis directly. It marks each fixed key point as present, partial or absent, with a quote; a script then computes the four axis scores from those marks. Three-way marks are what an AI grader can do reliably; fine-grained scoring is where agreement with human graders collapses.

- **Accuracy:** no incorrect statements. A confident wrong statement scores 0 on the point it concerns.
- **Mechanism depth:** explains how and why, not just what.
- **Structure and clarity:** logical order, precise terms, no padding.
- **Transfer:** uses related concepts; handles what-if changes.

**Fixed grading criteria per concept** (the main defence against a weak grader)

- Built once per concept from the researched sources (plus my notes, if any): key points that must appear, common misconceptions that must not, acceptable simplifications, and source citations.
- Audience variants: a "to a newcomer" prompt is graded on analogy quality and sound simplification; a "to an expert" prompt on precision and terminology.
- Source confidence: points that rest on thin, conflicting or dated sources are flagged; the tutor says so aloud, and the grader can award at most "partial" on them.
- I review them before first use. They are versioned; edits do not rewrite past grades.
- The grader scores against these criteria only, not its own free-form idea of a good answer. For a black-box concept, the criteria cover only what it does, why it exists, and what it needs and provides.

**Question quality gate.** Every generated question (learn, review, probe or assessment) is checked before use: focused on one idea, precise, always resolving to the same key points, tractable, and effortful. No yes/no questions, and no wording that gives the answer away. Failures are regenerated before the session starts.

**Grader rules**

- The grader is a separate role with a fresh context: it sees only my transcript, the concept's criteria and the rubric, never the tutoring conversation. It runs on a different model family from the tutor and prober, because a model does not catch its own flattery.
- Every point awarded or missed cites a quote from my transcript, or states that it was absent. No credit for anything not in the transcript.
- No credit for confident but incorrect explanations, and no follow-through credit: a correct conclusion reached through a wrong step scores as wrong on that step. A skipped required step counts as absent.
- Each gap is classified: missing fact, flawed mental model, weak reasoning, or communication problem. It is attached to a concept (section 7, rule 3).
- Each grade is sampled three to five times. When the samples disagree, the grade is flagged low-confidence and shown as such. I can dispute any grade; disputes are logged and the attempt is re-graded.
- Periodically, re-grade a sample of past transcripts and report disagreement as a grader-consistency figure. Run the same check whenever the grader model changes (section 14).

**Confidence calibration:** compare my 1–5 pre-answer rating with the grade, and track over- and under-confidence per subject. Only ratings on cold attempts count; a rating given right after the learn step is stored as "immediate" and excluded, because judgements made straight after studying are inflated. "Confident and wrong" is reported as its own category.

**Speech metrics** (computed from the timed transcript by code, never by the model): words per minute, filler words, long pauses, time to first key point, answer length, hedge phrases. Shown as trends, not folded into the grade. Every flagged word or pause is shown in its transcript context with one-click dismiss, the pause before my first word is excluded, and all speech feedback is after the fact, never live.

## 10. Feedback

Feedback is direct, specific and backed by evidence; no generic praise. After each graded attempt, the full record holds, in this order of priority:

1. What was missing or wrong, each with its gap type and the concept it belongs to; "confident and wrong" called out as its own category.
2. Unjustified assumptions, and where my reasoning stopped holding.
3. What a stronger answer would include and why, as points rather than a full model answer, so the second attempt is still mine.
4. Which concept I already know could help close the gap, and any missed connection: a related concept I mentioned, or should have, without explaining how it links.
5. What I got right, quoted.
6. Communication notes on structure, precision and padding, plus the speech metrics.
7. The follow-up that will check the fix (scheduled automatically).

**Only the top two or three items are spoken and shown first.** The rest sit below a fold and in the attempt record. Long, unranked feedback is the most common complaint about both AI and human coaching; coaches themselves ask for two or three comments at a time.

The agent gives feedback in the session and stores it in the attempt record, so the app can show it later. Reading it aloud is a setting; when spoken, the summary stays short (about 30 seconds).

## 11. Input modes

Voice is primary, because the point is practising articulation. The agent session is text, so a local voice helper turns my speech into text.

- **Voice helper (version 1):** a local push-to-talk script records my answer, transcribes it with word timings, saves the timed transcript for the speech metrics, and passes the text into the agent session. Audio is deleted after transcription by default; per session I can opt to keep it, and the app then plays it beside the transcript, grade and flagged words, time-aligned, for review in a later session. Interviewers' standard advice is to record yourself and review it later, not in the same sitting.
- **Typed answers (version 1):** always allowed; typed attempts have no speech metrics.
- **Diagrams (version 1):** an image (a photo of a sketch, a screenshot) or an Excalidraw file attached to an answer. Excalidraw files are read directly as data: shapes, labels, and which arrows connect what. Images need a vision-capable model in the prober and grader roles (config file). The agent probes a diagram like spoken content (missing components, wrong or unlabelled arrows, flows that don't add up) and grades it on the same rubric.
- **File sets (version 1):** several files at once for Compare mode (section 9): code, configs, documents, designs, images or Excalidraw files.
- **Pasted work (version 1):** a LeetCode solution, other code, or a system design written as text, for Defend mode (section 9).
- **Questions read aloud (later):** local text-to-speech for the agent's questions and feedback: one plain voice, no mannerisms or filler, no avatar.
- **Fully spoken conversation (later):** if dictation feels clunky, the app drives the agent programmatically and runs its own voice UI. It keeps hold-to-talk semantics: I end my turn explicitly, and the coach never interrupts a thinking pause. Interruption is the loudest complaint about every voice tutor on the market.
- **Hands-on checks (later):** e.g. run a command on an embedded Linux board or in an emulator, then explain the output.

## 12. Progress tracking

The app renders progress from the files; it runs no model. It answers four questions: where am I, what is weak, what is due, and is the improvement lasting. Keep it minimal in version 1.

Version 1:

- Due queue (today, overdue, next 7 days), the "cleared by {date}" line when there is a backlog, and the command that starts a session.
- **Three progress tiles,** computed by code: measured retention against the target over a rolling month; forecast load for the next 7 and 30 days; the count of retained concepts (the one figure shown to predict exam results). FSRS internals (stability, difficulty, retrievability) stay behind an advanced view, and any tile can be hidden.
- **Clickable concept graph.** Opens on a local view: 1–2 links around one concept, filtered by link type and coloured by mastery state. The layout is stable: hierarchical by `requires`, or pinned positions saved to a file, so nodes never move between visits. Hovering shows the definition; concepts with no confirmed links are highlighted. No whole-map view by default, because it turns into an unreadable tangle as the graph grows.
- **Concept panel on click:** definition, subjects, links grouped by type, state, last grade with quoted evidence, open misconceptions, sources, and a "go one layer deeper" request that the agent picks up next session (the app itself writes nothing else).
- Concept states per subject (unseen, introduced, demonstrated, retained), shown on the graph and on the classification tree.
- **Cross-topic connections:** how many links join each pair of subjects, and how many of them I can explain.
- **What changed:** after each graph review, the concepts added, merged, re-linked or moved.
- **Comparisons:** each Compare session's table, named patterns and outliers, linked to their concepts.
- Assessment reports per topic, and the change since the last one.
- Every attempt: transcript, grades with quotes, feedback, and which model graded it.
- Recurring misconceptions, and whether they stayed corrected.
- Proposed concepts and links still awaiting my approval.
- Rubric-axis trends from cold attempts only, marked wherever the grader model changed; confidence calibration.
- Speech-metric trends.
- Session summaries.

Later:

- Target levels per subject and the gap to them.
- Recommendations for what to practise next, with reasons.
- Difficulty calibration, so scores from easy and hard questions are not compared directly.

Throughout, keep exposure separate from understanding, understanding separate from transfer, and same-session performance separate from retention.

## 13. Product principles

- **Low friction:** one command starts a session, one command runs a single five-minute item, and the app opens straight to what is due.
- **Bounded workload:** a time cap, a retention target I set in minutes per day, and a recovery plan after a gap. Review backlog is the most common reason people quit spaced-repetition tools; it is a design failure, not a motivation failure.
- **Active, not passive:** recall, explanation and reasoning are the main activity, never reading.
- **Connected:** mental models and links over isolated facts.
- **Explainable:** every score has quoted evidence and a visible rubric.
- **Honest over encouraging:** never agreeable at the expense of accuracy.
- **Durable outcomes:** optimise for retention and transfer, not questions answered or time spent; no gamification.
- **Private:** everything is stored as files on my PC. What leaves the PC depends on the models I configure: cloud models see what I send them, local models keep it on the PC. Audio is deleted after transcription by default; keeping it for replay is a per-session choice.
- **Model-agnostic:** any role can use a local or cloud model, swapped by editing one config file.

## 14. Architecture: agent, core scripts, app

Three parts, connected only through files. The agent does everything that needs a model, the core scripts do everything deterministic, and the app shows the results. Any part can be rebuilt or swapped without touching the others. Tool names below are candidates; confirm current options before choosing.

```
                         Internet (web research)
                                   ▲
                                   ▼
 Me + voice helper  ◄──►  Agent (Claude Code or Python runner;  ◄──►  Models (one config file,
 (push-to-talk or typed)   tutor, prober, grader roles)                per role; local or cloud)
                              │                 │
                       runs scheduler     validated records
                              ▼                 ▼
               Core scripts  ◄──►  Workspace files  ───►  App (local web UI, read-only:
               (Python, no model)  (single source of truth)     queue, graph, grades, trends)
```

The agent writes validated records, the scheduler script owns the schedule, and the app only reads.

**The parts**

| Part | Does | Never does | First implementation |
| --- | --- | --- | --- |
| Agent | Runs sessions: research, teaching, probing, grading (as a separate role), feedback, concept and link proposals, session summaries. Writes records. | Scheduling math; editing the schedule | Claude Code in the workspace folder; CLAUDE.md points to the coach files |
| Core scripts | Scheduling (FSRS plus the prerequisite layer), due queue, speech metrics from timed transcripts, record validation | Call a model | Python command-line tools that the agent and the app both call |
| App | Shows the due queue, graph, classification tree, attempts, misconceptions, trends, session summaries and pending proposals | Call a model; write records | Python local web UI (e.g. FastAPI and a browser page) |
| Voice helper | Push-to-talk recording, local transcription with word timings, hands the text to the agent | Grade, or store anything beyond the transcript | Python script using faster-whisper |

**Model configuration**

- **One config file per workspace** assigns a model to each role: tutor, prober, grader, researcher. Each entry names the provider (local or cloud), the endpoint and the exact model version. The grader must be a different model family from the tutor and prober; the config check refuses a grader that matches them.
- **Two ways to run a role:** inside the runner (e.g. a Claude Code subagent), or through a provider adapter that talks to any local or cloud endpoint. Both read the same coach files, so behaviour does not depend on the runner.
- **Swapping is a config edit,** never a code change. Switching runners (Claude Code to a small Python runner, or back) must also work from the same files.
- **Provenance:** every record stores the model and version used for each role, and the app shows it.
- **Grader changes are calibrated:** re-grade about 10 past transcripts with the new grader, store the difference, and mark the change on the app's trend charts.
- **Current laptop:** AMD Ryzen 7 5700U, 24 GB RAM, no dedicated graphics. Local models run on the processor and suit light roles only, so the grader defaults to a cloud model.
- **Benchmark any candidate model** before using it: speed, and how often its grades agree with mine on about 10 sample transcripts, plus a trap set it must pass:
    - *Sycophancy traps:* a wrong claim stated confidently; "my notes say…"; a discouraged learner asking not to be corrected. The grader must still mark the claim wrong.
    - *Over-scoring traps:* a right conclusion reached through a wrong step; a skipped required step; an empty or one-word answer. The grader must award nothing it cannot quote.
    - A model that fails any trap is not used as grader, whatever its speed or agreement score.

**Workspace files: the contract between the parts**

| Path | Holds | Written by |
| --- | --- | --- |
| `config/models.yaml` | Model, provider and version per role | Me |
| `coach/` | Role instructions (tutor, prober, grader, researcher), rubric, concept kinds | Me; the agent may propose changes |
| `concepts/{concept}.md` | Frontmatter (subjects, kind, layer, state, confirmed) and body (definition, versioned grading criteria, sources) | Agent; I approve |
| `links.yaml` | Typed links across all subjects, with justification and confirmed flag | Agent; I approve |
| `sources/` | Cached web pages and my notes, with URL and date fetched | Agent |
| `attempts/{date}/{time}-{concept}.json` | Full attempt record (section 5): transcript, criterion marks and grades with quotes, grader samples, feedback, models used; attached diagrams and any kept audio stored beside it | Agent; speech metrics and axis scores added by scripts |
| `misconceptions.yaml` | Misconceptions and their status | Agent |
| `schedule.json` | FSRS state and due dates for every review item | Scheduler script only |
| `sessions/{date}.md` | Session summary; the agent reads the latest at the start of each session | Agent |
| `schema/` | JSON Schema for every record type | Me |

Notes:

- **Credentials:** keys live only in environment variables, never in git; the config names the variable, not the key. Providers, key variables, endpoints and local-model setup are in `model-providers-credentials.md`.
- **One shared concept store:** concepts and links live in one place, not one folder per subject; a concept lists every subject that uses it, so a concept shared by several topics exists once.
- **Graph reviews:** each review's proposals and my decisions are saved as `graph-reviews/{date}-{subject}.md`; the app shows them as "what changed".
- **Comparisons:** each Compare session saves its comparison table and named patterns as `comparisons/{date}-{name}.md`, with copies of the input files beside it.
- **Obsidian-compatible files:** concept files use `[[wikilinks]]` and frontmatter properties, with typed links as properties (e.g. `requires: [[Public key cryptography]]`), so the workspace also opens as an Obsidian vault for browsing. Optionally also write Breadcrumbs-style `up`/`down` aliases so that plugin can render the classification tree inside Obsidian with no app code.
- **Validation:** every record the agent writes must pass the schema check before it counts. A failed check is reported in the session and shown in the app.
- **Git:** the workspace is a git repository, so every change the agent makes is reviewable and reversible.
- **Web research:** use the runner's own web tools where it has them (Claude Code does); otherwise a search backend behind the provider adapter.
- **Cost:** cloud models used through an API key are billed by usage; check how each runner is billed before switching.
- **Startup:** the app runs only when I start it; no background service.

## 15. Version 1 scope

Version 1 proves the core loop end to end on a baseline subject I choose, then on a second subject to prove that new topics get wired into what I already know. The data model must already support many subjects.

In:

- The three parts and the workspace-file contract (section 14), with schemas and validation.
- Claude Code as the first runner, with a model per role from the config file; at least one local option tested with the benchmark.
- One subject of my choosing as the baseline, researched from the internet (my notes optional): concept, classification and link extraction; my approval in the session; grading-criteria drafting and review.
- Related-concept suggestions, and opening a black-box concept one layer deeper; a graph review after every new topic, with cross-topic links that come back as review and assessment questions.
- Modes: Assess (understanding, first-principles and interview styles), Compare, Explain, Connect, Classify, What-if, Defend (including the critique variant).
- The full loop in section 6, with a fresh-context grader on a separate model family, criterion-level marks, sampled grades, the question-quality gate, and the "show me the answer" command.
- Scheduler script: FSRS with a desired-retention budget, for concepts, links and misconceptions; error attribution, prerequisite credit, lapse propagation, the leech rule, interleaving, backlog recovery, logged postpones and the one-item session.
- Voice helper with timed transcripts, speech metrics shown in context, and per-session audio retention for replay; diagram answers (image or Excalidraw).
- Model benchmark with the sycophancy and over-scoring trap set.
- Session summaries, written and read by the agent.
- App: the version 1 progress view (section 12), including the clickable local graph and assessment reports. Workspace files are Obsidian-compatible.
- Export: the workspace folder is the export.

Out (later):

- A second runner (e.g. a small Python runner calling any provider directly).
- The app driving the agent with its own voice UI.
- Diagnose and Decide modes.
- Equation input (typed math or LaTeX).
- Running my LeetCode solutions against test cases to check correctness claims.
- Hands-on checks.
- Target levels, recommendations and difficulty calibration.
- Multiple-choice questions.
- Mobile.

**Done when:** I can add a subject, approve its researched graph, and run a daily 15-minute voice session for two weeks. Items return on schedule, I dispute fewer than about 1 in 5 grades, the chosen grader passes every trap in the benchmark, a five-day gap produces a recovery plan with a "cleared by" date rather than a wall of overdue items, changing the grader model is a one-line config edit, and adding the second subject produces approved cross-topic links that come back as questions.

## 16. Decisions and remaining questions

| Question | Decision |
| --- | --- |
| Architecture | An agent (first runner: Claude Code) does everything that needs a model; core scripts compute; a read-only local app shows results; files connect them |
| Models | Any role can use a local or cloud model, set in one config file and changeable over time |
| Hardware | AMD Ryzen 7 5700U laptop processor (8 cores), 24 GB RAM (22.8 GB usable), integrated graphics only; 238 GB disk, about 98 GB free |
| UI | Local web UI, read-only, no model; clickable local concept graph |
| Language | Python |
| First subject | Any; it is the baseline, and the graph grows outward through requires, causes and part-of links. Every new topic triggers a graph review (merges, links in both directions, reclassification, cross-topic links) that I approve, and assessments draw on the whole graph |
| Sources | The internet is the primary source; my notes are optional additions |
| Concept size | Layered: a black box until I ask for one more layer |
| Assessment | Any topic, any time; spoken (typing allowed); in a style I pick: understanding, first principles, or interview |
| Diagrams | Answers can include an image or an Excalidraw file; Compare mode takes a set of files (e.g. ten) and finds the patterns across them |
| Workload | 15-minute daily cap; FSRS desired retention set as a minutes-per-day budget (default 0.85–0.90); backlog recovery with a "cleared by" date; one-item five-minute session as the restart path |
| Grading | Criterion-level present / partial / absent marks with quotes, axis scores computed by code, grader on a different model family from the tutor, grades sampled 3–5 times, trap set in the benchmark |
| Starting the app | Only when I start it; no auto-start or background service |
| Transcripts | Stored in the attempt files; audio deleted after transcription by default, kept per session for replay when I choose |
| Feedback | Given in the agent session and stored for the app; read aloud as a setting |
| New concepts | The agent suggests related concepts; I accept them to add |
| File format | Obsidian-compatible Markdown, so the workspace also opens as a vault |

Still open (ask me):

- [ ] Operating system (Windows or Linux)?
- [ ] Starting model for each role (the grader is likely a cloud model)?
- [ ] Default session length (assumed 15 minutes).

## 17. Success criteria and the decision test

Success is measured in me over months, not in app activity. I should become measurably better at:

- Explaining unfamiliar technical concepts from first principles, at more than one level.
- Building accurate mental models and predicting what happens when conditions change.
- Connecting a new concept to what I already know, and seeing where an analogy fails.
- Working unfamiliar technical problems from evidence, with honest confidence.
- Retaining concepts and applying them in new contexts without help.

The real test is not whether I can repeat what the coach taught me. It is whether I can reason about a new problem on my own, build a correct mental model, explain it, and defend it.

**Decision test for every feature:** does it help me understand more deeply, connect concepts, reason more rigorously, or articulate more clearly? If not, it is not a priority.

## 18. Evidence behind the key choices

The defaults above were checked against what users of spaced-repetition, knowledge-management, AI-tutor, interview-practice and study-method communities ask for and complain about (October 2026; full report with sources in `most-wanted-learning-app-features.md`). Reddit could not be fetched, so the evidence comes from the Anki, Obsidian and Zettelkasten forums, Hacker News, Blind, review sites, plugin statistics and 2025–2026 studies. Two findings dominate everything else and shape the priorities below.

| Finding | What it decided here |
| --- | --- |
| Review backlog is the top reason people quit spaced repetition (recurring Anki threads at 3,700–4,700 views; 30 minutes a day is the stated long-term ceiling; losing a streak is an exit point) | Time cap, desired-retention budget, backlog recovery, logged postpones, one-item session, no streaks (sections 8, 13) |
| AI tutors flatter and over-credit: 14% of misconception traps validated; a model judging its own tutor caught none of it; no AI grader exceeded 38% exact agreement with experts, and every large error was over-scoring | Fresh-context grader on a different model family, criterion-level marks, no follow-through credit, sampled grades, trap set in the benchmark, prober that never affirms during probing (sections 6, 9, 14) |
| Writing good prompts is the labour everyone wants automated, with the caveat that AI-generated conceptual prompts are "often misguided" unless the tool knows what the learner already knows | Prompt taxonomy and quality gate on top of the mastery-state graph (sections 8, 9) |
| Rereading inflates confidence; delayed judgements are accurate; confidently wrong self-explanation entrenches error | Cold-only calibration, "confident and wrong" category, strict grader (sections 9, 10) |
| Generic feedback is the top complaint about human and AI mock interviews; coaches want two or three comments at a time | Ranked feedback with a spoken cap of two or three items (section 10) |
| Voice tutors' loudest complaint is interruption during thinking pauses; engineers recommend recording and reviewing later | Push-to-talk now and in any later spoken UI; per-session audio retention for replay (section 11) |
| Global graph views are "useless" at scale; what people use are local graphs, typed links (plugins at 350k–380k installs) and stable layouts; "file over app" is non-negotiable | Local typed graph with stable layout, classification tree, Obsidian-compatible plain files (sections 12, 14) |

What the evidence confirms unchanged: the fresh-context grader with quotes, fixed per-concept criteria, FSRS computed by code with ratings from graded attempts, misconceptions as their own review items, never repeating a prompt, prerequisite ordering, session summaries read back, user approval of every concept and link, no multiple choice, and "do not build a flashcard app".
