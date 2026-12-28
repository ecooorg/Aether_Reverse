"""Projects: aims that last several sessions, with a measure and a rule for giving up (step 03.6).

An aim is the forecast skill in one family over the latest first tries: 1 when every forecast is
right, 0 when the forecasts are no better than always naming how often the family was solved. A
project claims goals of its family until the aim is reached or nothing has moved, beyond the error
of the measure, for some sessions. At most three are open; closed ones are kept. Switched off in
the Half until a comparison is won.
"""

from __future__ import annotations

import json
import math
from collections.abc import Callable, Sequence
from pathlib import Path

OPEN = 3
CLAIM = 0.3  # share of the goals that projects may claim together
WINDOW = 200  # latest first tries of a family that the skill is measured on
LEAST = 40  # first tries before a skill means anything
STEP = 0.15  # the target lies this far above the start
HIGH = 0.9  # and no higher than this
PATIENCE = 5  # sessions without a change above the error
KEPT = 200  # closed projects that stay


def skill(tries: Sequence[Sequence[float]]) -> tuple[float, float] | None:
    """Skill of (forecast, solved) pairs and its standard error; None while it means nothing."""
    n = len(tries)
    if n < LEAST:
        return None
    base = sum(right for _, right in tries) / n
    plain = base * (1 - base)  # the error of always naming the average
    if plain <= 0:
        return None
    gains = [(base - right) ** 2 - (forecast - right) ** 2 for forecast, right in tries]
    mean = sum(gains) / n
    spread = sum((gain - mean) ** 2 for gain in gains) / (n - 1)
    return mean / plain, math.sqrt(spread / n) / plain


class Projects:
    def __init__(self, memory: Path | None) -> None:
        kept = memory / "projects.json" if memory is not None else None
        stored = json.loads(kept.read_text(encoding="utf-8")) if kept and kept.is_file() else {}
        self.session: int = stored.get("session", 0)
        self.tries: dict[str, list[list[float]]] = stored.get("tries", {})
        self.open: list[dict] = stored.get("open", [])
        self.closed: list[dict] = stored.get("closed", [])

    def claim(self, views: Sequence, count: int) -> list:
        """Views for the open projects, in the order given: equal parts of the claimed share."""
        if not self.open:
            return []
        part = int(count * CLAIM) // len(self.open)
        chosen = []
        for project in self.open:
            mine = [view for view in views if view.family == project["family"]]
            chosen += mine[:part]
        return chosen

    def watch(self, attempts: Sequence[tuple[str, float, bool]],
              progress: Callable[[str], float] = lambda family: 0.0) -> None:
        """One session of first tries (family, forecast, solved): measure, close, open."""
        self.session += 1
        for family, forecast, right in attempts:
            rows = self.tries.setdefault(family, [])
            rows.append([round(forecast, 4), int(right)])
            del rows[:-WINDOW]
        still = []
        for project in self.open:
            outcome = self._measure(project)
            if outcome is None:
                still.append(project)
            else:
                self.closed.append({**project, "outcome": outcome, "ended": self.session})
        self.open, self.closed = still, self.closed[-KEPT:]
        self._start(progress)

    def _measure(self, project: dict) -> str | None:
        measured = skill(self.tries.get(project["family"], []))
        if measured is not None:
            now, error = measured
            project["now"] = round(now, 4)
            if now >= project["target"]:
                return "reached"
            if abs(now - project["mark"]) > error:
                project["mark"], project["moved"] = round(now, 4), self.session
        if self.session - project["moved"] >= PATIENCE:
            return f"given up: no change above its error for {PATIENCE} sessions"
        return None

    def _start(self, progress: Callable[[str], float]) -> None:
        """New projects where progress shows, else where the forecasts are worst."""
        taken = {project["family"] for project in self.open}
        lately = {row["family"] for row in self.closed if self.session - row["ended"] < PATIENCE}
        ready = []
        for family, rows in sorted(self.tries.items()):
            measured = None if family in taken | lately else skill(rows)
            if measured is not None and measured[0] < HIGH:
                ready.append((-progress(family), measured[0], family))
        for negative, start, family in sorted(ready)[: OPEN - len(self.open)]:
            self.open.append({
                "family": family,
                "reason": "progress" if negative < 0 else "worst forecasts",
                "start": round(start, 4),
                "target": round(min(HIGH, start + STEP), 4),
                "mark": round(start, 4),
                "now": round(start, 4),
                "began": self.session,
                "moved": self.session,
            })

    def save(self, folder: Path) -> None:
        state = {"session": self.session, "tries": self.tries, "open": self.open,
                 "closed": self.closed}
        text = json.dumps(state, sort_keys=True, separators=(",", ":"))
        (folder / "projects.json").write_text(text, encoding="utf-8")
