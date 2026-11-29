"""The session runner: every coaching mode as one state machine, driven from the app.

The tutor and prober are whatever `config/models.yaml` names for those roles: a local model
(Ollama), a hosted one with an API key, or Claude through the user's Claude Code login. The
machine follows coach/session-protocol.md step by step: pick, prerequisite gate, learn (guess,
anchored explanation, classification), confidence, explain, probe, grade (through the grader
adapter, on its own model family), feedback, second attempt, schedule, wrap-up. The same machine
runs the other modes:

  session / one   the due queue (coach queue), bounded by the daily minutes
  learn           one named concept, as a new concept
  quiz            cold questions on chosen concepts (a concept, or the path to it)
  assess          adaptive placement on a subject, no teaching until the end (modes.py)
  challenge       defend, compare, diagnose, decide or hands-on on the user's material

Every record it writes is validated like any other, so the app, the scripts and the files stay
one system. State lives in inbox/talk-session.json, so a session survives a reload or a restart.
"""

from __future__ import annotations

import json
import re
import threading
import time
from datetime import UTC, datetime
from pathlib import Path

import yaml

from . import attemptfile, excerpts, marksfeedback, metrics, modes, queue, records, scheduler
from .calibration import stamp
from .config import load_coach, setting
from .grade import GradeError, attempt_criteria, extract_json, grade_attempt, withdrawn_marks
from .paths import Paths
from .providers import Provider, ProviderError, build_provider
from .score import ScoreError, score_attempt

STATE_FILE = "talk-session.json"
STOP_WORDS = {"stop", "quit", "end"}
SKIP_WORDS = {"skip", "next"}
SHOW_WORDS = {"show me the answer", "show me", "show the answer", "give up"}
REGRADE_WORDS = {"re-grade", "regrade", "grade again"}
NUMBER_WORDS = {"one": 1, "two": 2, "three": 3, "four": 4, "five": 5}
MODES = ("session", "one", "learn", "quiz", "assess", "challenge")
_WS = re.compile(r"\s+")

JSON_ONLY = (
    "\n\nYou are running inside the coach app, not in a chat. Reply with ONE JSON object only, "
    "no prose around it, with exactly the fields the instruction names."
)


class RunnerError(Exception):
    pass


def _now() -> datetime:
    return datetime.now(UTC).replace(microsecond=0)


def _role_text(paths: Paths, name: str) -> str:
    return (paths.coach_dir / name).read_text(encoding="utf-8")


def _section(paths: Paths, ref: str) -> str:
    """'tutor.md' is the whole file, 'tutor.md#' its opening before the first heading,
    'tutor.md#Learn step' one '## ' section with its heading."""
    name, _, heading = ref.partition("#")
    text = _role_text(paths, name)
    if "#" not in ref:
        return text
    parts = re.split(r"(?m)^## ", text)
    if not heading:
        return parts[0].strip()
    for part in parts[1:]:
        if part.startswith(heading):
            return "## " + part.strip()
    return ""


def tutor_provider(paths: Paths) -> Provider:
    """The tutor's provider, or a ProviderError saying why the app cannot run the session."""
    provider = build_provider(paths, "tutor")
    if provider.type == "claude-cli" and not provider.base_url:
        raise ProviderError(
            "the tutor runs on Claude Code, and the claude program was not found on this PC; "
            "install it or set app.claude_command in config/coach.yaml, or pick another model"
        )
    return provider


# --- the model side -------------------------------------------------------------------------------


class Coach:
    """Everything that needs the tutor/prober model, as small single-shot calls that return
    JSON. The system prompt is the coach file for the step; the user message carries the
    concept, its criteria with the matching source excerpts, and the conversation so far.

    On a local model (provider type `ollama`) the prompts are compact: only the sections of the
    coach files the step needs and a shorter concept (the five body paragraphs and the criteria
    text), because a CPU reads a prompt at a few dozen tokens a second."""

    def __init__(self, paths: Paths, provider: Provider):
        self.paths = paths
        self.provider = provider
        self.compact = getattr(provider, "type", "") == "ollama"

    def _ask(
        self,
        files: list[str],
        payload: dict,
        instruction: str,
        temperature: float,
        brief: list[str] | None = None,
    ) -> dict:
        refs = brief if self.compact and brief else files
        system = "\n\n".join(_section(self.paths, r) for r in refs) + JSON_ONLY
        if self.compact:
            dumped = json.dumps(payload, ensure_ascii=False, separators=(",", ":"))
        else:
            dumped = json.dumps(payload, ensure_ascii=False, indent=1)
        user = f"{instruction}\n\nContext:\n{dumped}"
        reply = self.provider.complete(system, user, temperature)
        try:
            return extract_json(reply)
        except GradeError:
            retry = user + "\nYour previous reply was not JSON. Return only the JSON object."
            return extract_json(self.provider.complete(system, retry, temperature))

    def _payload(self, concept: records.Concept) -> dict:
        data = _compact_payload(concept) if self.compact else _concept_payload(concept)
        found = excerpts.for_concept(self.paths, concept, budget=900 if self.compact else 2400)
        if found:
            data["source_excerpts"] = found
        return data

    def explain(self, concept: records.Concept, anchor: records.Concept | None, guess: str) -> str:
        data = self._ask(
            ["tutor.md"],
            {
                "concept": self._payload(concept),
                "anchor": anchor.name if anchor else None,
                "learner_guess": guess,
            },
            "Learn step. Write the anchored explanation (tutor.md 'Learn step', points 2 to 4) "
            "in at most 250 words, at the concept's layer, grounded in the criteria, the body "
            "and the source excerpts. Do not grade the guess. "
            'Fields: {"explanation": "...", "uncertainty_note": "... or null"}',
            0.3,
            brief=["tutor.md#", "tutor.md#Learn step"],
        )
        text = str(data.get("explanation") or "").strip()
        note = data.get("uncertainty_note")
        return text + (f"\n\n(Source note: {note})" if note else "")

    def question(
        self, concept: records.Concept, history: list[str], item_type: str, extra: dict
    ) -> dict:
        """One question for the item. A concept's own sample prompts (written by the researcher
        and already through the quality gate) are used first, one per attempt, so the model is
        asked only for a new angle once they are spent or for link and misconception items."""
        if item_type == "concept" and not extra:
            stored = self.stored_prompt(concept, history)
            if stored:
                return stored
        data = self._ask(
            ["tutor.md", "prompt-taxonomy.md", "question-quality-gate.md"],
            {
                "concept": self._payload(concept),
                "prompt_history": history,
                "item_type": item_type,
                **extra,
            },
            "Explain step. Generate ONE question through the taxonomy and the quality gate, "
            "a new angle from the prompt history, resolving to the concept's criteria. "
            'Fields: {"text": "...", "lens": "scenario|what_if|why_not|...", '
            '"audience": "peer|newcomer|expert|null", "criteria_ids": ["c1", ...], '
            '"gate_passed": true}',
            0.6,
            brief=["tutor.md#Explain step", "question-quality-gate.md"],
        )
        text = _first_text(data, ("text", "question", "prompt"))
        if not text:
            data = self._ask(
                ["tutor.md"],
                {"concept": self._payload(concept), "prompt_history": history},
                "Write ONE concrete question about this concept for the learner to answer out "
                "loud, a different angle from every entry in prompt_history. "
                'Fields: {"text": "the question", "lens": "scenario|what_if|why_not", '
                '"criteria_ids": ["c1", ...]}',
                0.6,
            )
            text = _first_text(data, ("text", "question", "prompt"))
        if not text:
            raise RunnerError("the tutor model returned no question")
        data["text"] = text
        data.setdefault("gate_passed", True)
        return data

    @staticmethod
    def stored_prompt(concept: records.Concept, history: list[str]) -> dict | None:
        """The first sample prompt not yet asked, cycling scenario, what_if, why_not."""
        used = {_WS.sub(" ", h).strip().lower() for h in history}
        for sp in concept.front.get("sample_prompts") or []:
            text = str(sp.get("text") or "").strip() if isinstance(sp, dict) else ""
            if text and _WS.sub(" ", text).strip().lower() not in used:
                return {
                    "text": text,
                    "lens": str(sp.get("lens") or "scenario"),
                    "audience": None,
                    "criteria_ids": [
                        str(c.get("id")) for c in concept.criteria if not c.get("must_not")
                    ],
                    "gate_passed": True,
                    "source": "sample_prompt",
                }
        return None

    def probe(
        self,
        concept: records.Concept | None,
        transcript: list[dict],
        probes_so_far: int,
        *,
        criteria: list[dict] | None = None,
        private: dict | None = None,
        style: str | None = None,
    ) -> dict:
        """One probe, or stop. Challenges pass their inline criteria and the private case
        (Diagnose reveals only the evidence the user's chosen check would show)."""
        payload: dict = {"transcript": transcript, "probes_so_far": probes_so_far}
        if concept is not None:
            payload["concept"] = self._payload(concept)
        if criteria is not None:
            payload["criteria"] = [{k: c.get(k) for k in ("id", "text")} for c in criteria]
        if private:
            payload["private_case"] = private
        rules = ["prober.md#Rules", "prober.md#Stop conditions"]
        if style == "interview":
            rules.append("prober.md#Interview style")
        extra = (
            " If a private_case lists evidence, reveal only the piece the learner's chosen "
            "check would show, inside the probe, never the cause."
            if private and private.get("evidence")
            else ""
        )
        return self._ask(
            ["prober.md"],
            payload,
            "Probe step. Either ask ONE probe (prober.md: one question, never confirm or deny, "
            "never leak, aim at the most fluent claim first, then mechanism, boundary, what-if, "
            "connection, evidence), or stop if the answer and probes already cover the criteria."
            + extra
            + ' Fields: {"probe": "... or null", "stop": false, '
            '"acknowledgement": "Noted.|Go on.|Thanks.|null"}',
            0.5,
            brief=rules,
        )

    def why_probe(
        self, concept: records.Concept | None, transcript: list[dict], criteria=None
    ) -> str:
        """Elaborative interrogation after an answer that already covers the points: one
        'why is this true' question, still without confirming anything."""
        payload: dict = {"transcript": transcript}
        if concept is not None:
            payload["concept"] = self._payload(concept)
        if criteria is not None:
            payload["criteria"] = [{k: c.get(k) for k in ("id", "text")} for c in criteria]
        data = self._ask(
            ["prober.md"],
            payload,
            "Why probe step. The answer already covers the points. Ask ONE elaborative question: "
            "why is the central claim true, or why this rather than the obvious alternative. "
            "Never confirm, deny or praise; never introduce a term the learner has not used. "
            'Fields: {"probe": "..."}',
            0.5,
            brief=["prober.md#Rules"],
        )
        return str(data.get("probe") or "").strip()

    def key_points(self, concept: records.Concept | None, criteria=None) -> str:
        payload: dict = {}
        if concept is not None:
            payload["concept"] = self._payload(concept)
        if criteria is not None:
            payload["criteria"] = [{k: c.get(k) for k in ("id", "text")} for c in criteria]
        data = self._ask(
            ["tutor.md"],
            payload,
            "The learner said 'show me the answer'. Give the key points in your own words, "
            "never the criteria text verbatim, in at most 150 words. "
            'Fields: {"key_points": "..."}',
            0.3,
            brief=["tutor.md#Never", "feedback.md#Assisted attempts"],
        )
        return str(data.get("key_points") or "")

    def feedback(
        self, concept: records.Concept | None, attempt: dict, second: bool = False
    ) -> dict:
        block = attempt.get("second_attempt") if second else attempt
        grading = {k: v for k, v in (block.get("grading") or {}).items() if k != "samples"}
        payload = {
            "concept": self._payload(concept) if concept else None,
            "transcript": block.get("transcript"),
            "grading": grading,
            "scores": block.get("scores"),
            "speech_metrics": attempt.get("speech_metrics"),
            "second_attempt": second,
        }
        if concept is None and attempt.get("criteria"):
            payload["criteria"] = [
                {k: c.get(k) for k in ("id", "text")} for c in attempt["criteria"]
            ]
        data = self._ask(
            ["feedback.md"],
            payload,
            "Feedback step, per feedback.md. Use only the grader's marks and quotes; never invent "
            'a quote. Fields: {"top": ["one sentence", "one sentence", "one sentence"], '
            '"sections": {"missing_or_wrong": [...], "assumptions": [...], '
            '"stronger_answer": [...], "connections": [...], "right": [...], '
            '"communication": [...], "follow_up": "..."}}',
            0.3,
            brief=["feedback.md#Order (fixed)", "feedback.md#Cap", "feedback.md#Wording"],
        )
        top = [str(t) for t in (data.get("top") or [])][:3]
        return {"top": top, "sections": data.get("sections") or {}}

    def map_challenge(
        self, flavor: modes.Flavor, material: str, topic: str, concepts: list[dict]
    ) -> dict:
        """The private mapping: what the user is shown, the opening question, the inline
        criteria, the concepts it is evidence about, and the private case."""
        files = ["tutor.md", "prober.md"]
        brief = ["tutor.md#Never"]
        if flavor.protocol:
            files.append(flavor.protocol.split("#")[0])
            brief.append(flavor.protocol)
        return self._ask(
            files,
            {
                "flavor": flavor.key,
                "topic": topic or None,
                "material": material[:12000] if not self.compact else material[:4000],
                "graph_concepts": concepts,
            },
            f"Challenge step ({flavor.label}). Map the material privately: {flavor.mapping}. "
            "Criteria are what a strong answer contains, in full sentences, each with a slot "
            "(problem, mechanism, limits, connection), axes weights and, when it maps to one, "
            "the slug of a graph concept; at most two must_not entries (the tempting wrong "
            "belief, in quotes). Never reveal the mapping to the learner. "
            'Fields: {"title": "short name", "show_user": "what the learner sees before '
            'answering, or empty", "opening": "the first question", "criteria": [{"id": '
            f'"{flavor.prefix}1", "slot": "...", "text": "...", "axes": {{"accuracy": 1}}, '
            '"must_not": false, "concept": "slug or null"}], "concepts": ["slug"], '
            '"private": {"answer": "...", "evidence": ["..."], "planted": ["..."], '
            '"patterns": ["..."], "commonalities": ["..."], "differences": ["..."]}}',
            0.4,
            brief=brief,
        )

    def summary(self, items: list[dict], notes: list[str]) -> tuple[str, str]:
        data = self._ask(
            ["session-protocol.md"],
            {"items": items, "notes": notes},
            "Wrap-up. Write the narrative session summary in at most 120 words: what was "
            "covered, what to start with next time. No praise. "
            'Fields: {"summary": "...", "next": "one sentence"}',
            0.3,
            brief=["session-protocol.md#Wrap-up"],
        )
        return str(data.get("summary") or ""), str(data.get("next") or "Continue with the queue.")


def _first_text(data: dict, keys: tuple[str, ...]) -> str:
    for k in keys:
        v = data.get(k)
        if isinstance(v, str) and v.strip():
            return v.strip()
    return ""


def _concept_payload(concept: records.Concept) -> dict:
    keys = ("id", "slot", "text", "must_not", "audience_variant", "source_confidence")
    return {
        "slug": concept.slug,
        "name": concept.name,
        "kind": concept.kind,
        "layer": concept.layer,
        "state": concept.state,
        "subjects": concept.subjects,
        "definition": concept.definition,
        "body": concept.body[:3000],
        "criteria": [{k: c.get(k) for k in keys} for c in concept.criteria],
        "sample_prompts": concept.front.get("sample_prompts") or [],
        "requires": concept.links("requires"),
        "neighbour": concept.links("neighbour"),
    }


def _compact_payload(concept: records.Concept) -> dict:
    """The concept for a local model: the five body paragraphs (Notes and Sources dropped) and
    the criteria text; sample prompts, link lists and per-criterion flags left out."""
    body = re.split(r"(?m)^## ", concept.body, maxsplit=1)[0].strip()
    return {
        "name": concept.name,
        "layer": concept.layer,
        "source_confidence": concept.front.get("source_confidence"),
        "body": body[:2000],
        "criteria": [
            {k: c.get(k) for k in ("id", "slot", "text", "must_not") if c.get(k) is not None}
            for c in concept.criteria
        ],
    }


def personal_note(concept: records.Concept) -> str | None:
    """Provenance said aloud when part of a concept rests on the user's own material."""
    personal = [c for c in concept.criteria if c.get("source_confidence") == "personal"]
    if concept.source_confidence == "personal" or personal:
        return (
            f"Part of {concept.name} rests on your own material rather than public sources "
            f"({len(personal)} of its points); it is graded the same way."
        )
    return None


# --- the session machine --------------------------------------------------------------------------


class Session:
    """One coaching session in any mode. `act(action, text)` advances it and returns the state."""

    def __init__(self, paths: Paths, coach: Coach | None = None, grader: Provider | None = None):
        self.paths = paths
        self.cfg = load_coach(paths)
        self._coach = coach
        self._grader = grader
        self.on_checkpoint = None  # set by the app's turn worker: called with the state
        self.state = self._load()

    @property
    def file(self) -> Path:
        return self.paths.inbox / STATE_FILE

    def _load(self) -> dict:
        data = records.load_json(self.file)
        if isinstance(data, dict):
            return data
        return {"step": "idle", "chat": [], "items": [], "done": [], "notes": []}

    def save(self) -> None:
        """Write the state through a temporary file, so a page reading it mid-turn sees the old
        state or the new one, never half of one."""
        self.paths.inbox.mkdir(exist_ok=True)
        text = json.dumps(self.state, indent=2, ensure_ascii=False) + "\n"
        tmp = self.file.with_suffix(f".{threading.get_ident()}.tmp")
        tmp.write_text(text, encoding="utf-8")
        for attempt in range(40):  # Windows refuses the swap while a reader has the file open
            try:
                tmp.replace(self.file)
                return
            except PermissionError:
                time.sleep(0.02 * (attempt + 1))
        tmp.unlink(missing_ok=True)
        self.file.write_text(text, encoding="utf-8")

    def note(self, what: str) -> None:
        """Say what the turn is doing right now (shown beside the elapsed time while it runs).
        Only a live turn, one the app runs in the background, has a `busy` marker to update."""
        busy = self.state.get("busy")
        if isinstance(busy, dict):
            busy["what"] = what
            self.save()

    @property
    def coach(self) -> Coach:
        if self._coach is None:
            self._coach = Coach(self.paths, tutor_provider(self.paths))
        return self._coach

    def say(self, who: str, text: str, kind: str = "") -> None:
        self.state["chat"].append(
            {"who": who, "text": text, "kind": kind, "at": _now().isoformat()}
        )
        if isinstance(self.state.get("busy"), dict):
            self.save()  # a live turn: the page shows each line as it is said

    def _fresh(self, mode: str, items: list[dict], **extra) -> None:
        busy = self.state.get("busy")
        self.state = {
            **({"busy": busy} if isinstance(busy, dict) else {}),
            "mode": mode,
            "step": "pick",
            "started": _now().isoformat(),
            "minutes_cap": extra.pop("minutes_cap", None),
            "chat": [],
            "items": items,
            "done": [],
            "notes": [],
            "recovery": extra.pop("recovery", None),
            **extra,
        }

    def checkpoint(self) -> None:
        """Everything up to here is on record (the attempt, the schedule). If what follows in
        the same turn fails, the session resumes from this point instead of being undone, so
        nothing is graded or scheduled twice."""
        self.save()
        if self.on_checkpoint is not None:
            self.on_checkpoint(self.state)

    def _move_on(self, last: tuple[str, str] | None = None) -> None:
        """The current item is recorded; go to the next one. Preparing it may need the tutor
        model and may fail, so the step is `advance` (resumable) while that happens."""
        if self.state.get("mode") == "assess":
            self.state["assess"]["last"] = list(last) if last else None
        self.state["step"] = "advance"
        self.checkpoint()
        self._advance()

    def _advance(self) -> None:
        if self.state.get("mode") == "assess":
            last = self.state["assess"].get("last")
            self._next_assess((last[0], last[1]) if last else None)
        else:
            self._next_item()

    def _feedback(self, concept: records.Concept | None, attempt: dict, second: bool = False):
        """Feedback for a graded block. `session.feedback`: `model` has the tutor write it from
        the grader's marks; `marks` builds it from the marks by code; `auto` (the default) uses
        the model unless the tutor is a small local one, which is slow at it and, measured, puts
        words in the learner's mouth. A model that fails always falls back to the marks."""
        block = attempt.get("second_attempt") if second else attempt
        criteria = attempt_criteria(attempt, concept)
        mode = str(setting(self.cfg, "session.feedback", "auto"))
        if mode == "model" or (mode == "auto" and not self.coach.compact):
            try:
                self.note(
                    "The tutor is comparing your second attempt with the first"
                    if second
                    else "The tutor is writing feedback from the grader's marks"
                )
                written = self.coach.feedback(concept, attempt, second)
                if written.get("top"):
                    return written
            except (ProviderError, GradeError) as e:
                self.say(
                    "coach",
                    f"The tutor could not write the feedback ({e}); this is the grader's marks "
                    "as they stand.",
                    "note",
                )
        return marksfeedback.build(criteria, block, second)

    # --- starting each mode

    def start(self, minutes: float | None = None, one: bool = False) -> dict:
        """Today's session (or one item) from the due queue."""
        _ = self.coach  # fail early, with a plain message, if the tutor cannot be reached
        q = queue.build_queue(self.paths, minutes=minutes, one=one)
        self._fresh(
            "one" if one else "session",
            q["items"],
            minutes_cap=q["minutes_cap"],
            recovery=q.get("recovery"),
        )
        if q.get("recovery"):
            cleared = q["recovery"]["cleared_by"]
            self.say(
                "coach",
                f"Backlog recovery: cleared by {cleared} at your daily cap; "
                "no new concepts until then.",
            )
        n = len(q["items"])
        self.say(
            "coach", f"{n} item{'' if n == 1 else 's'} today, about {q['minutes']:.0f} minutes."
        )
        self._next_item()
        self.save()
        return self.state

    def _confirmed(self, slug: str) -> records.Concept:
        concept = records.concept_index(records.list_concepts(self.paths)).get(slug)
        if concept is None or concept.problem:
            raise RunnerError(f"no concept '{slug}'")
        if not concept.confirmed:
            raise RunnerError(f"{concept.name} is not approved yet (Inbox > Proposals)")
        return concept

    def start_learn(self, slug: str) -> dict:
        """Learn one named concept now, as a new concept (guess, explanation, classification)."""
        concept = self._confirmed(slug)
        _ = self.coach
        index = records.concept_index(records.list_concepts(self.paths))
        gate = [
            {"slug": index[records.slugify(n)].slug}
            for n in concept.links("requires")
            if records.slugify(n) in index
            and index[records.slugify(n)].state not in ("demonstrated", "retained")
        ]
        item = {
            "key": slug,
            "item_type": "concept",
            "concepts": [slug],
            "new": True,
            "gate": gate,
        }
        self._fresh("learn", [item])
        self.say("coach", f"Learning {concept.name}.")
        self._next_item()
        self.save()
        return self.state

    def start_quiz(self, slugs: list[str], label: str = "") -> dict:
        """Cold questions on the named concepts, in order: 'quiz me on this' and 'quiz me on
        the path to this'."""
        concepts = [self._confirmed(s) for s in slugs]
        if not concepts:
            raise RunnerError("nothing to quiz")
        _ = self.coach
        items = [
            {"key": c.slug, "item_type": "concept", "concepts": [c.slug], "new": False}
            for c in concepts
        ]
        self._fresh("quiz", items)
        self.say("coach", label or f"Quiz: {len(items)} concept{'s' if len(items) > 1 else ''}.")
        self._next_item()
        self.save()
        return self.state

    def start_assess(self, subject: str, style: str = "understanding", limit: int = 6) -> dict:
        """Adaptive placement on a subject: cold answers, no teaching until the end."""
        style = style if style in modes.STYLES else "understanding"
        if not modes.subject_concepts(self.paths, subject):
            raise RunnerError(f"no approved concepts in subject '{subject}'")
        _ = self.coach
        self._fresh(
            "assess",
            [],
            assess={"subject": subject, "style": style, "limit": int(limit), "tested": []},
        )
        self.say(
            "coach",
            f"Assessment of {subject} ({style.replace('_', ' ')}): up to {limit} questions, "
            "every answer cold. No teaching until the end.",
        )
        self._next_assess(None)
        self.save()
        return self.state

    def start_challenge(
        self,
        flavor: str,
        text: str = "",
        files: list[tuple[str, bytes]] | None = None,
        topic: str = "",
    ) -> dict:
        """A challenge on the user's material: the tutor maps it privately, then the user
        answers, three to five probes, the grader marks against the mapped criteria."""
        if flavor not in modes.FLAVORS:
            raise RunnerError(f"unknown challenge '{flavor}'")
        fl = modes.FLAVORS[flavor]
        files = files or []
        decoded = []
        for name, data in files:
            try:
                decoded.append(f"=== {name} ===\n{data.decode('utf-8')}")
            except UnicodeDecodeError:
                decoded.append(f"=== {name} === (binary file, {len(data)} bytes, not shown)")
        pieces = modes.split_material(text) if flavor == "compare" else []
        material = "\n\n".join(([text.strip()] if text.strip() else []) + decoded)
        if flavor == "compare" and len(pieces) + len(files) < 2:
            raise RunnerError("Compare needs two or more files, or pieces separated by ---")
        if not material.strip() and not topic.strip():
            raise RunnerError(f"{fl.label}: {fl.intake}")
        known = {c.slug for c in records.list_concepts(self.paths) if c.confirmed}
        self.note("The tutor is reading your material and working out what to ask")
        mapping = self.coach.map_challenge(
            fl, material, topic, modes.relevant_concepts(self.paths, material + " " + topic)
        )
        criteria = modes.clean_criteria(mapping.get("criteria") or [], fl.prefix, known)
        concepts = [str(s) for s in mapping.get("concepts") or [] if str(s) in known]
        concepts += [
            c["concept"] for c in criteria if c.get("concept") and c["concept"] not in concepts
        ]
        title = str(mapping.get("title") or topic or fl.label).strip()[:80]
        stamp_ = _now().strftime("%Y-%m-%dT%H-%M-%S")
        slug = records.slugify(f"{flavor}-{title}")[:60].strip("-") or flavor
        saved = []
        if text.strip():
            if flavor == "compare" and pieces:
                saved_pieces = [
                    (f"piece-{i}.txt", p.encode("utf-8")) for i, p in enumerate(pieces, 1)
                ]
            else:
                saved_pieces = [("pasted.txt", text.strip().encode("utf-8"))]
        else:
            saved_pieces = []
        saved = modes.save_material(self.paths, f"{stamp_}-{slug}", saved_pieces + list(files))
        private = mapping.get("private") if isinstance(mapping.get("private"), dict) else {}
        is_critique = flavor == "defend" and not material.strip()
        item = {
            "key": slug,
            "item_type": "concept",
            "concepts": concepts,
            "new": False,
            "challenge": {
                "flavor": flavor,
                "mode": "critique" if is_critique else fl.mode,
                "title": title,
                "criteria": criteria,
                "concepts": concepts,
                "private": private,
                "material": saved,
                "show_user": str(mapping.get("show_user") or "").strip(),
                "opening": str(mapping.get("opening") or fl.opening).strip(),
                "probes": fl.probes,
                "topic": topic,
            },
        }
        self._fresh("challenge", [item])
        self.say("coach", f"{fl.label}: {title}.")
        self._next_item()
        self.save()
        return self.state

    # --- acting

    def act(
        self,
        action: str,
        text: str = "",
        words: list[dict] | None = None,
        audio: str | None = None,
    ) -> dict:
        text = (text or "").strip()
        step = self.state.get("step", "idle")
        low = text.lower()
        answering = step in ("explain", "probe")
        skippable = answering or step in ("learn_guess", "learn_classify", "confidence", "second")
        if audio and self.state.get("current"):
            self.state["current"].setdefault("audio", []).append(audio)
        if action == "stop" or low in STOP_WORDS:
            self._wrap_up()
        elif step == "advance":
            self._advance()
        elif step == "second" and (action == "regrade" or low in REGRADE_WORDS):
            self._regrade()
        elif answering and (action == "show" or low in SHOW_WORDS):
            self._show_answer()
        elif step == "second":
            declined = action == "skip" or low in SKIP_WORDS
            self._second("" if declined else text, None if declined else words)
        elif skippable and (action == "skip" or low in SKIP_WORDS):
            self._skip()
        elif step == "learn_guess":
            self._learn_guess(text)
        elif step == "learn_classify":
            self._learn_classify(text)
        elif step == "confidence":
            self._confidence(text)
        elif step in ("explain", "probe"):
            self._answer(text, words)
        elif step == "done":
            self.say("coach", "The session is over. Start a new one when you are ready.")
        else:
            self.say("coach", "Nothing is waiting for an answer right now.")
        self.save()
        return self.state

    # --- steps

    def _current(self) -> dict:
        cur = self.state.get("current")
        if not cur:
            raise RunnerError("no item is open")
        return cur

    def _concept(self) -> records.Concept | None:
        cur = self._current()
        if cur.get("challenge"):
            return None
        index = records.concept_index(records.list_concepts(self.paths))
        slug = cur["slug"]
        if slug not in index:
            raise RunnerError(f"no concept file for {slug}")
        return index[slug]

    def _criteria(self) -> list[dict] | None:
        ch = self._current().get("challenge")
        return ch["criteria"] if ch else None

    def _next_assess(self, last: tuple[str, str] | None) -> None:
        a = self.state["assess"]
        placed = {t["slug"]: t["placement"] for t in a["tested"]}
        if len(a["tested"]) >= a["limit"]:
            self._finish_assess()
            return
        slug = modes.next_assess_concept(self.paths, a["subject"], placed, last)
        if slug is None:
            self._finish_assess()
            return
        self.state["items"] = [
            {"key": slug, "item_type": "concept", "concepts": [slug], "new": False}
        ]
        self._next_item()

    def _next_item(self) -> None:
        if not self.state["items"]:
            if self.state.get("mode") == "assess":
                self._finish_assess()
            else:
                self._wrap_up()
            return
        item = self.state["items"].pop(0)
        challenge = item.get("challenge")
        slug = item["key"] if item["item_type"] == "concept" else item["concepts"][0]
        link = None
        if item["item_type"] == "link":
            link = {"from": item.get("from"), "to": item.get("to"), "type": item.get("link_type")}
        self.state["current"] = {
            "key": item["key"],
            "item_type": item["item_type"],
            "slug": slug,
            "new": bool(item.get("new")),
            "gate": item.get("gate") or [],
            "link": link,
            "probes": 0,
            "attempt": None,
            "opened": _now().isoformat(),
            **({"challenge": challenge} if challenge else {}),
        }
        if challenge:
            self._open_challenge(challenge)
            return
        concept = self._concept()
        assert concept is not None
        if item.get("new"):
            if item.get("gate"):
                names = ", ".join(g["slug"] for g in item["gate"])
                self.say(
                    "coach",
                    f"Prerequisite check first: {names} is not demonstrated yet. We will go "
                    f"straight to {concept.name} today and the gate comes back in the queue.",
                    "note",
                )
            self.say(
                "coach",
                f"New concept: {concept.name}. In thirty seconds: what do you think it is, "
                "and why does it exist?",
                "question",
            )
            self.state["step"] = "learn_guess"
        elif self.state.get("mode") == "assess":
            self._ask_question(concept)
        else:
            label = "Quiz" if self.state.get("mode") == "quiz" else "Review"
            self.say(
                "coach",
                f"{label}: {concept.name}. How well do you know it right now, 1 to 5?",
                "question",
            )
            self.state["step"] = "confidence"

    def _open_challenge(self, ch: dict) -> None:
        cur = self._current()
        cur["transcript"] = []
        if ch.get("show_user"):
            self.say("coach", ch["show_user"], "case")
        cur["prompt"] = {
            "text": ch["opening"],
            "lens": "scenario",
            "gate_passed": True,
            "criteria_ids": [c["id"] for c in ch["criteria"] if not c.get("must_not")],
        }
        self.say("coach", ch["opening"], "question")
        self.state["step"] = "explain"

    def _learn_guess(self, text: str) -> None:
        cur = self._current()
        cur["guess"] = text
        concept = self._concept()
        assert concept is not None
        index = records.concept_index(records.list_concepts(self.paths))
        anchors = []
        for name in concept.links("requires"):
            hit = index.get(records.slugify(name))
            if hit is not None and hit.state in ("demonstrated", "retained"):
                anchors.append(hit)
        self.say("coach", "Noted.", "ack")
        self.note("The tutor is writing the explanation")
        self.say(
            "coach",
            self.coach.explain(concept, anchors[0] if anchors else None, text),
            "explanation",
        )
        note = personal_note(concept)
        if note:
            self.say("coach", note, "note")
        self.say(
            "coach",
            "Now classify it: what kind of thing is it, what is it part of, what does it "
            "depend on, and what does it cause or enable?",
            "question",
        )
        self.state["step"] = "learn_classify"

    def _learn_classify(self, text: str) -> None:
        self._current()["classification"] = text
        self.say("coach", "Noted. How well do you know it now, 1 to 5?", "question")
        self.state["step"] = "confidence"

    def _confidence(self, text: str) -> None:
        m = re.search(r"[1-5]", text)
        rating = int(m.group()) if m else NUMBER_WORDS.get(text.lower().strip(" ."), None)
        if rating is None:
            self.say("coach", "A number from 1 to 5, please.", "question")
            return
        cur = self._current()
        cur["confidence"] = {"rating": rating, "when": "immediate" if cur["new"] else "cold"}
        concept = self._concept()
        assert concept is not None
        self._ask_question(concept)

    def _ask_question(self, concept: records.Concept) -> None:
        cur = self._current()
        history = [
            str((a.data.get("prompt") or {}).get("text", ""))
            for a in records.list_attempts(self.paths, slug=concept.slug)
        ]
        extra = {}
        if cur["item_type"] == "link":
            extra["link"] = cur["link"]
        if cur["item_type"] == "misconception":
            extra["misconception_id"] = cur["key"]
        if not (cur["item_type"] == "concept" and Coach.stored_prompt(concept, history)):
            self.note("The tutor is writing a new question")
        q = self.coach.question(concept, history, cur["item_type"], extra)
        audience = (
            q.get("audience") if q.get("audience") in ("newcomer", "peer", "expert") else None
        )
        valid = {str(c.get("id")) for c in concept.criteria}
        ids = [str(c) for c in q.get("criteria_ids") or [] if str(c) in valid]
        cur["prompt"] = {
            "text": str(q["text"]),
            "lens": str(q.get("lens") or "scenario"),
            "gate_passed": bool(q.get("gate_passed", True)),
            "criteria_ids": ids or [c["id"] for c in concept.criteria if not c.get("must_not")],
        }
        if audience:  # the schema takes newcomer, peer or expert, or no audience at all
            cur["prompt"]["audience"] = audience
        cur["transcript"] = []
        self.say("coach", cur["prompt"]["text"], "question")
        self.state["step"] = "explain"

    def _max_probes(self) -> int:
        cur = self._current()
        if cur.get("challenge"):
            return int(cur["challenge"].get("probes") or 3)
        if self.state.get("mode") == "assess":
            return int(setting(self.cfg, "session.assess_probes", 2))
        return int(setting(self.cfg, "session.probes_default", 3))

    def _answer(self, text: str, words: list[dict] | None) -> None:
        if not text:
            self.say("coach", "Say or type your answer.", "question")
            return
        cur = self._current()
        turn: dict = {"role": "answer", "text": text, "input": "voice" if words else "typed"}
        if words:
            turn["words"] = words
        cur["transcript"].append(turn)
        self.say("you", text, "answer")
        concept = self._concept()
        ch = cur.get("challenge")
        style = (self.state.get("assess") or {}).get("style")
        if cur["probes"] < self._max_probes():
            self.note("The prober is reading your answer")
            p = self.coach.probe(
                concept,
                cur["transcript"],
                cur["probes"],
                criteria=self._criteria(),
                private=ch.get("private") if ch else None,
                style=style,
            )
            probe = str(p.get("probe") or "").strip()
            asked = {
                _WS.sub(" ", t.get("text", "")).strip().lower()
                for t in cur["transcript"]
                if t.get("role") == "probe"
            }
            repeated = _WS.sub(" ", probe).strip().lower() in asked  # a small model repeats itself
            if probe and probe.lower() != "null" and not p.get("stop") and not repeated:
                ack = p.get("acknowledgement")
                shown = (f"{ack} " if ack and ack != "null" else "") + probe
                cur["transcript"].append({"role": "probe", "text": probe})
                cur["probes"] += 1
                self.say("coach", shown, "probe")
                self.state["step"] = "probe"
                return
            if cur["probes"] == 0 and not cur.get("why_asked"):
                self.note("The prober is choosing a follow-up")
                why = self.coach.why_probe(concept, cur["transcript"], self._criteria())
                cur["why_asked"] = True
                if why:
                    cur["transcript"].append({"role": "probe", "text": why})
                    cur["probes"] += 1
                    self.say("coach", f"Go on. {why}", "probe")
                    self.state["step"] = "probe"
                    return
        self._grade_and_feedback()

    def _show_answer(self) -> None:
        cur = self._current()
        cur["assisted"] = "show_me"
        if not cur.get("transcript"):
            cur["transcript"] = [{"role": "answer", "text": "(no answer given)", "input": "typed"}]
        self.note("The tutor is writing the key points")
        cur["transcript"].append(
            {"role": "show_me", "text": self.coach.key_points(self._concept(), self._criteria())}
        )
        self.say("coach", cur["transcript"][-1]["text"], "explanation")
        self.say("coach", "That was assisted; it comes back cold in a few days.", "note")
        self._grade_and_feedback()

    def _skip(self) -> None:
        cur = self._current()
        if not cur.get("challenge"):
            try:
                self.say("coach", scheduler.postpone(self.paths, cur["key"], 1, False)[0], "note")
            except scheduler.ScheduleError:
                self.say("coach", "Skipped.", "note")
        else:
            self.say("coach", "Skipped.", "note")
        self.state["done"].append({"key": cur["key"], "attempt": None, "outcome": "skipped"})
        if self.state.get("mode") == "assess":
            self.state["assess"]["tested"].append(
                {"slug": cur["slug"], "placement": "not_tested", "note": "skipped"}
            )
        self._move_on()

    def _write_attempt(self) -> tuple[Path, dict]:
        cur = self._current()
        when = _now()
        label = self.coach.provider.label
        ch = cur.get("challenge")
        mode = self.state.get("mode")
        if ch:
            attempt_mode = ch["mode"]
        elif mode == "assess":
            attempt_mode = "assess"
        else:
            attempt_mode = "learn" if cur["new"] else "review"
        attempt: dict = {
            "id": f"{when.strftime('%Y-%m-%dT%H-%M-%S')}-{cur['slug']}",
            "timestamp": when.isoformat(),
            "session": f"sessions/{when.date().isoformat()}.md",
            "item_type": cur["item_type"],
            "slug": cur["slug"],
            "mode": attempt_mode,
            "cold": not cur["new"] and not cur.get("assisted"),
            "prompt": cur["prompt"],
            "transcript": cur["transcript"],
            "models": {"tutor": label, "prober": label, "grader": "pending"},
        }
        if cur.get("confidence"):
            attempt["confidence"] = cur["confidence"]
        opened = records.parse_when(cur.get("opened"))
        if opened:
            attempt["duration_seconds"] = round((when - opened).total_seconds())
        if mode == "assess":
            attempt["assess_style"] = self.state["assess"]["style"]
        if ch:
            attempt["criteria"] = ch["criteria"]
            attempt["concepts"] = ch["concepts"]
            attempt["challenge"] = {
                "flavor": ch["flavor"],
                "title": ch["title"],
                "material": ch["material"],
                "shown": ch.get("show_user") or "",
            }
            if ch["mode"] == "critique" and ch["private"].get("planted"):
                attempt["planted"] = [str(p) for p in ch["private"]["planted"]]
            if ch["flavor"] == "defend" and ch["mode"] == "defend":
                attempt["decision_list"] = [c["text"] for c in ch["criteria"] if not c["must_not"]]
            if ch["material"] or ch.get("topic"):
                attempt["work"] = {"kind": "text", "problem": ch.get("topic") or ch["title"]}
                if ch["material"]:
                    attempt["work"]["path"] = ch["material"][0]
        if cur["new"]:
            attempt["assisted_reason"] = "learn_step"
            attempt["guess"] = cur.get("guess", "")
            if cur.get("classification"):
                attempt["classification"] = cur["classification"]
        elif cur.get("assisted"):
            attempt["assisted_reason"] = cur["assisted"]
        if cur["item_type"] == "link":
            attempt["link_id"] = cur["key"]
        if cur["item_type"] == "misconception":
            attempt["misconception_id"] = cur["key"]
        folder = self.paths.attempts / when.date().isoformat()
        folder.mkdir(parents=True, exist_ok=True)
        file = folder / f"{when.strftime('%H-%M-%S')}-{cur['slug']}.json"
        attemptfile.save(self.paths, file, attempt)
        for audio in cur.get("audio") or []:
            try:
                metrics.attach_audio(self.paths, file, attempt, str(self.paths.root / audio))
            except metrics.MetricsError:
                pass
        cur["attempt"] = file.relative_to(self.paths.root).as_posix()
        return file, attempt

    def _grading_progress(self, i: int, n: int) -> None:
        self.note(
            "The grader is marking your answer against the criteria"
            + (f" (pass {i} of {n})" if n > 1 else "")
        )

    def _grade(self, file: Path, attempt: dict, concept: records.Concept | None) -> None:
        grade_attempt(
            self.paths, attempt, concept, provider=self._grader, progress=self._grading_progress
        )
        score_attempt(self.paths, attempt, concept)
        stamp(self.paths, attempt)
        if any(t.get("words") for t in attempt["transcript"]):
            try:
                metrics.metrics_for(self.paths, attempt)
            except metrics.MetricsError:
                pass

    def _grade_and_feedback(self) -> None:
        cur = self._current()
        concept = self._concept()
        assessing = self.state.get("mode") == "assess"
        try:
            file, attempt = self._write_attempt()
            self._grade(file, attempt, concept)
            attemptfile.save(self.paths, file, attempt)  # the grade is on disk before feedback
        except (GradeError, ScoreError, ProviderError, attemptfile.AttemptError) as e:
            kept = (
                "The attempt was kept; re-grade it from its page."
                if cur.get("attempt")
                else "The attempt could not be saved."
            )
            self.say("coach", f"Grading failed: {e}. {kept}", "error")
            self.state["done"].append(
                {"key": cur["key"], "attempt": cur.get("attempt"), "outcome": "ungraded"}
            )
            if assessing:
                self.state["assess"]["tested"].append(
                    {"slug": cur["slug"], "placement": "not_tested", "note": "not graded"}
                )
            self._move_on()
            return
        if assessing:
            self._after_assess_grade(attempt)
            return
        attempt["feedback"] = self._feedback(concept, attempt)
        try:
            attemptfile.save(self.paths, file, attempt)
        except attemptfile.AttemptError as e:
            self.say("coach", f"The feedback could not be saved with the attempt: {e}", "error")
        self._say_grade(attempt)
        for line in attempt["feedback"]["top"]:
            self.say("coach", line, "feedback")
        self.say("coach", "Second attempt? Answer again, or say skip.", "question")
        self.state["step"] = "second"

    def _say_grade(self, attempt: dict) -> None:
        s = attempt["scores"]
        self.say(
            "coach",
            f"Grade: {s['outcome'].replace('_', ' ')} (accuracy {s['accuracy']}, mechanism "
            f"{s['mechanism']}, structure {s['structure']}, transfer {s['transfer']}).",
            "grade",
        )
        if (attempt.get("grading") or {}).get("low_confidence"):
            self.say(
                "coach",
                "The grader's samples disagreed on at least one mark, so this grade is not "
                "certain. Press Re-grade (or say 're-grade') to grade it again.",
                "low_confidence",
            )
            self._current()["low_confidence"] = True
        withdrawn = withdrawn_marks(attempt.get("grading"))
        if withdrawn:
            n = len(withdrawn)
            self.say(
                "coach",
                f"The grader counted {n} point{'s' if n != 1 else ''} ({', '.join(withdrawn)}) as "
                "covered but did not quote your own words for "
                f"{'them' if n != 1 else 'it'}, so the quote rule withdrew "
                f"{'those marks' if n != 1 else 'that mark'}. This grade may be lower than your "
                "answer deserves: press Re-grade, or dispute the point on the attempt's page.",
                "low_confidence",
            )
            self._current()["low_confidence"] = True

    def _regrade(self) -> None:
        cur = self._current()
        if not cur.get("attempt"):
            self.say("coach", "There is no graded attempt to re-grade.", "note")
            return
        from .regrade import regrade_attempt

        file, attempt = attemptfile.load(self.paths, cur["attempt"])
        try:
            regrade_attempt(self.paths, attempt["id"], provider=self._grader)
        except (GradeError, ScoreError, ProviderError) as e:
            self.say("coach", f"Re-grade failed: {e}", "error")
            return
        file, attempt = attemptfile.load(self.paths, cur["attempt"])
        self.say("coach", "Re-graded.", "note")
        self._say_grade(attempt)
        self.say("coach", "Second attempt? Answer again, or say skip.", "question")

    def _after_assess_grade(self, attempt: dict) -> None:
        cur = self._current()
        a = self.state["assess"]
        outcome = (attempt.get("scores") or {}).get("outcome", "fail")
        placement = modes.PLACEMENT.get(outcome, "unknown")
        hits = [h["id"] for h in (attempt.get("grading") or {}).get("must_not_hits") or []]
        a["tested"].append(
            {
                "slug": cur["slug"],
                "placement": placement,
                "attempt_id": attempt["id"],
                "attempt": cur["attempt"],
                "misconceptions": [f"{cur['slug']}-{h}" for h in hits],
            }
        )
        self.state["done"].append(
            {"key": cur["key"], "attempt": cur["attempt"], "outcome": outcome}
        )
        self.say("coach", "Noted.", "ack")
        self._move_on((cur["slug"], placement))

    def _finish_assess(self) -> None:
        a = self.state["assess"]
        lines = []
        for t in a["tested"]:
            if not t.get("attempt"):
                continue
            try:
                _, attempt = attemptfile.load(self.paths, t["attempt"])
                lines += scheduler.update_from_attempt(self.paths, attempt)
            except (scheduler.ScheduleError, attemptfile.AttemptError) as e:
                lines.append(f"{t['slug']}: scheduling failed ({e})")
        started = records.parse_when(self.state.get("started")) or _now()
        report = modes.write_assessment(
            self.paths,
            a["subject"],
            a["style"],
            started,
            a["tested"],
            [m for t in a["tested"] for m in t.get("misconceptions") or []],
        )
        rel = report.relative_to(self.paths.root).as_posix()
        a["report"] = rel
        counts: dict[str, int] = {}
        for t in a["tested"]:
            counts[t["placement"]] = counts.get(t["placement"], 0) + 1
        summary = ", ".join(f"{n} {k.replace('_', ' ')}" for k, n in counts.items()) or "nothing"
        self.say("coach", f"Assessment done: {summary}. Report: {rel}.", "grade")
        for line in lines[:6]:
            self.say("coach", line, "schedule")
        self._wrap_up()

    def _second(self, text: str, words: list[dict] | None) -> None:
        cur = self._current()
        file, attempt = attemptfile.load(self.paths, cur["attempt"])
        concept = self._concept()
        if text:
            turn: dict = {"role": "answer", "text": text, "input": "voice" if words else "typed"}
            if words:
                turn["words"] = words
            attempt["second_attempt"] = {"transcript": [turn]}
            self.say("you", text, "answer")
            try:
                grade_attempt(
                    self.paths,
                    attempt,
                    concept,
                    second=True,
                    provider=self._grader,
                    progress=self._grading_progress,
                )
                score_attempt(self.paths, attempt, concept, second=True)
                attempt["second_attempt"]["feedback"] = self._feedback(concept, attempt, True)
                attemptfile.save(self.paths, file, attempt)
                for line in attempt["second_attempt"]["feedback"]["top"]:
                    self.say("coach", line, "feedback")
            except (GradeError, ScoreError, ProviderError, attemptfile.AttemptError) as e:
                self.say("coach", f"The second attempt could not be graded: {e}.", "error")
        try:
            for line in scheduler.update_from_attempt(self.paths, attempt):
                self.say("coach", line, "schedule")
        except scheduler.ScheduleError as e:
            self.say("coach", f"Scheduling failed: {e}", "error")
        ch = cur.get("challenge")
        if ch and ch["flavor"] == "compare" and len(ch["material"]) >= 2:
            try:
                rec = modes.write_comparison(
                    self.paths, ch["title"], ch["material"], ch, cur["attempt"]
                )
                attempt["comparison"] = rec.relative_to(self.paths.root).as_posix()
                attemptfile.save(self.paths, file, attempt)
                self.say("coach", f"Comparison written to {attempt['comparison']}.", "note")
            except (OSError, attemptfile.AttemptError) as e:
                self.say("coach", f"The comparison record could not be written: {e}", "error")
        outcome = attempt.get("scores", {}).get("outcome") if attempt.get("cold") else "assisted"
        self.state["done"].append(
            {"key": cur["key"], "attempt": cur["attempt"], "outcome": outcome}
        )
        self._move_on()

    def _wrap_up(self) -> None:
        if self.state.get("step") == "done":
            return
        items = [d for d in self.state.get("done", []) if d.get("attempt")]
        try:
            self.note("Writing the session summary")
            summary, nxt = self.coach.summary(items, self.state.get("notes", []))
        except (ProviderError, GradeError, RunnerError):
            summary, nxt = "Session run in the app.", "Continue with the due queue."
        date = _now().date().isoformat()
        started = records.parse_when(self.state.get("started")) or _now()
        minutes = round((_now() - started).total_seconds() / 60, 1)
        allowed = ("fail", "pass_with_gaps", "solid", "complete", "assisted")
        self.paths.sessions.mkdir(exist_ok=True)
        path = self.paths.sessions / f"{date}.md"
        n = 1
        while path.exists():
            n += 1
            path = self.paths.sessions / f"{date}-{n}.md"
        front = {
            "date": path.stem,  # the validator wants the date field to match the file name
            "minutes": minutes,
            "items": [
                {
                    "key": d["key"],
                    "attempt": d["attempt"],
                    "outcome": d["outcome"] if d["outcome"] in allowed else "assisted",
                }
                for d in items
            ],
            "next": nxt,
        }
        text = "---\n" + yaml.safe_dump(front, sort_keys=False, allow_unicode=True) + "---\n\n"
        path.write_text(text + summary + "\n", encoding="utf-8")
        rel = path.relative_to(self.paths.root).as_posix()
        self.say("coach", f"Session written to {rel}. {nxt}", "note")
        self.state["step"] = "done"
        self.state["current"] = None
