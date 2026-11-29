"""Ties the server's life to the browser window.

The pages run in the browser, so the server cannot see the window close directly. The page
gives it these signals:

1. Heartbeats: the page posts one every few seconds; each pushes the deadline `idle_timeout`
   seconds ahead.
2. Goodbye: on unload the page posts a goodbye, which pulls the deadline in to `goodbye_grace`
   seconds (a reload or another open tab checks in within that time).
3. Quit ends it now.

On start the deadline is `startup_grace` seconds ahead so the browser has time to open. When the
deadline passes, the server stops and the process exits, unless work is in flight: a session turn
being graded or a research job. Closing the tab never cuts that off; the app stops when it ends.
Quit stops it regardless.
"""

from __future__ import annotations

import threading
import time
from collections.abc import Callable


class Lifetime:
    def __init__(
        self,
        *,
        idle_timeout: float = 90.0,
        goodbye_grace: float = 3.0,
        startup_grace: float = 60.0,
        clock: Callable[[], float] = time.monotonic,
    ) -> None:
        if idle_timeout <= 0 or goodbye_grace < 0 or startup_grace < 0:
            raise ValueError("timeouts must be positive")
        self.idle_timeout = idle_timeout
        self.goodbye_grace = goodbye_grace
        self.startup_grace = startup_grace
        self._clock = clock
        self._lock = threading.Lock()
        self._deadline = clock() + startup_grace
        self._quit_requested = False
        self._busy_checks: list[Callable[[], bool]] = []

    def add_busy_check(self, check: Callable[[], bool]) -> None:
        """`check()` is true while something must finish before the app may stop by itself."""
        self._busy_checks.append(check)

    def busy(self) -> bool:
        for check in self._busy_checks:
            try:
                if check():
                    return True
            except Exception:  # noqa: BLE001 - a broken check never keeps the app alive
                continue
        return False

    def heartbeat(self) -> None:
        with self._lock:
            if not self._quit_requested:
                self._deadline = self._clock() + self.idle_timeout

    def goodbye(self) -> None:
        with self._lock:
            self._deadline = min(self._deadline, self._clock() + self.goodbye_grace)

    def quit(self) -> None:
        with self._lock:
            self._quit_requested = True
            self._deadline = self._clock()

    @property
    def quit_requested(self) -> bool:
        return self._quit_requested

    def seconds_left(self) -> float:
        with self._lock:
            return self._deadline - self._clock()

    def expired(self) -> bool:
        with self._lock:
            if self._quit_requested:
                return True
            if self._deadline > self._clock():
                return False
        return not self.busy()
