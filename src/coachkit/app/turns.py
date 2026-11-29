"""Session turns run in the background, one at a time.

A turn (an answer, a start, a skip) can take seconds on a hosted model and minutes on a local
one, so the request that starts it returns at once and the page polls for progress. While a turn
runs, the session state carries a `busy` marker with what it is doing and since when.

A turn is all or nothing. Before it starts, the state is copied; the runner moves that copy
forward (`Session.checkpoint`) whenever something is safely on record. If the turn then fails,
the state goes back to the last checkpoint, an attempt file the failed turn wrote after it is
removed, and the learner's text is handed back as a draft, so a retry never records an answer
twice. The same copy on disk (`inbox/talk-session.undo.json`) undoes a turn the app died in.
"""

from __future__ import annotations

import copy
import json
import logging
import os
import threading
from collections.abc import Callable
from datetime import UTC, datetime
from pathlib import Path

from .. import attemptfile, modes, records, runner, scheduler
from ..grade import GradeError
from ..paths import Paths
from ..providers import ProviderError
from ..score import ScoreError

log = logging.getLogger("coachkit.app.turns")

UNDO_FILE = "talk-session.undo.json"
KNOWN = (
    ProviderError,
    runner.RunnerError,
    modes.ChallengeError,
    GradeError,
    ScoreError,
    attemptfile.AttemptError,
    scheduler.ScheduleError,
)
TRANSIENT = ("busy", "notice", "draft")


def _clean(state: dict) -> dict:
    snap = copy.deepcopy(state)
    for key in TRANSIENT:
        snap.pop(key, None)
    return snap


def default_wait() -> float:
    """How long the request that starts a turn waits for it before answering: a fast turn (no
    model call) then shows its result at once. Tests set COACH_TURN_WAIT high to be exact."""
    try:
        return float(os.environ.get("COACH_TURN_WAIT", "0.7"))
    except ValueError:
        return 0.7


class Turns:
    def __init__(self, paths: Paths) -> None:
        self.paths = paths
        self._lock = threading.Lock()
        self._thread: threading.Thread | None = None
        self._last_id = ""

    @property
    def undo_file(self) -> Path:
        return self.paths.inbox / UNDO_FILE

    def busy(self) -> bool:
        thread = self._thread
        return thread is not None and thread.is_alive()

    def wait(self, timeout: float | None = None) -> bool:
        """Wait for the running turn; True when none is running any more."""
        thread = self._thread
        if thread is not None:
            thread.join(timeout)
        return not self.busy()

    def submit(
        self,
        session: runner.Session,
        call: Callable[[runner.Session], object],
        *,
        draft: str = "",
        turn_id: str = "",
    ) -> str:
        """Start `call(session)` in the background. Returns "started", "busy" (a turn is already
        running) or "duplicate" (this turn id was already accepted: a retried request)."""
        with self._lock:
            if turn_id and turn_id == self._last_id:
                return "duplicate"
            if self.busy():
                return "busy"
            before = _clean(session.state)
            self._write_undo(before)
            for key in ("notice", "draft"):
                session.state.pop(key, None)
            session.state["busy"] = {
                "since": datetime.now(UTC).replace(microsecond=0).isoformat(),
                "what": "Starting",
                "draft": draft,
            }
            session.save()
            self._last_id = turn_id
            self._thread = threading.Thread(
                target=self._run,
                args=(session, call, before, draft),
                name="coach-turn",
                daemon=True,
            )
            self._thread.start()
        return "started"

    def _write_undo(self, snap: dict) -> None:
        self.paths.inbox.mkdir(exist_ok=True)
        self.undo_file.write_text(json.dumps(snap, ensure_ascii=False) + "\n", encoding="utf-8")

    def _run(self, session: runner.Session, call, before: dict, draft: str) -> None:
        box = {"snap": before}

        def checkpoint(state: dict) -> None:
            box["snap"] = _clean(state)
            self._write_undo(box["snap"])

        session.on_checkpoint = checkpoint
        try:
            call(session)
        except Exception as e:  # noqa: BLE001 - any failure undoes the turn and is shown
            if not isinstance(e, KNOWN):
                log.exception("a session turn failed")
            failed = session.state
            session.state = box["snap"]
            self._drop_orphan(failed, session.state)
            session.state["notice"] = _notice(e, session.state, draft)
            if draft and session.state.get("step") != "advance":
                session.state["draft"] = draft
        finally:
            session.on_checkpoint = None
            session.state.pop("busy", None)
            try:
                session.save()
            finally:
                self.undo_file.unlink(missing_ok=True)

    def _drop_orphan(self, failed: dict, restored: dict) -> None:
        """An attempt file written by the failed turn after the point we go back to."""
        made = (failed.get("current") or {}).get("attempt")
        kept = (restored.get("current") or {}).get("attempt")
        recorded = {d.get("attempt") for d in restored.get("done") or []}
        if made and made != kept and made not in recorded:
            (self.paths.root / made).unlink(missing_ok=True)

    def recover(self, session: runner.Session) -> bool:
        """The state says a turn is running but none is (the app stopped in the middle): go back
        to the last safe point. True when something was recovered."""
        busy = session.state.get("busy")
        if not isinstance(busy, dict) or self.busy():
            return False
        failed = session.state
        snap = records.load_json(self.undo_file)
        if isinstance(snap, dict):
            session.state = snap
            self._drop_orphan(failed, session.state)
        else:
            session.state.pop("busy", None)
        draft = str(busy.get("draft") or "")
        resumable = session.state.get("step") == "advance"
        session.state["notice"] = "The app stopped during the last turn. " + (
            "What was graded is kept; press Continue."
            if resumable
            else "Nothing from it was recorded"
            + ("; your text is back in the box." if draft else ".")
        )
        if draft and not resumable:
            session.state["draft"] = draft
        session.state.pop("busy", None)
        session.save()
        self.undo_file.unlink(missing_ok=True)
        return True


def _notice(error: Exception, state: dict, draft: str) -> str:
    what = str(error) if isinstance(error, KNOWN) else f"{type(error).__name__}: {error}"
    what = what.rstrip() if what.rstrip().endswith((".", "!", "?")) else what.rstrip() + "."
    if state.get("step") == "advance":
        return (
            f"The next step could not be prepared: {what} What was graded is kept; press Continue."
        )
    if state.get("step") in (None, "idle", "done"):
        return f"That could not be started: {what}"
    tail = " Your text is back in the box; send it again." if draft else " Try again."
    return f"The coach could not finish that turn: {what} Nothing from it was recorded." + tail
