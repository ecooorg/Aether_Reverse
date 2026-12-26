"""The Homeostat: values computed from measured events after every session.

Progress of a family is a fast minus a slow fading average of surprise (result minus the forecast
made before solving) over first tries. It counts only above its standard error. Boredom grows while
no family makes progress, tension while forecasts miss by more than chance explains.

Chosen on planted events (step 03.2) against two windows of 100 attempts: a third of the false
alarms in a standstill, and a jump in success is still found within five sessions.
"""

from __future__ import annotations

import json
import math
from collections.abc import Sequence
from pathlib import Path

FAST, SLOW = 0.7, 0.95
FIRST = 50  # first tries before a family can show progress
SCALE = 0.05  # progress at which boredom is gone; a first setting
KEPT = 200  # sessions of values that stay


class Homeostat:
    def __init__(self, memory: Path | None) -> None:
        stored = {}
        if memory is not None and (memory / "drives.json").is_file():
            stored = json.loads((memory / "drives.json").read_text(encoding="utf-8"))
        # family -> {"tries": n, "fast": [count, sum, squares], "slow": [count, sum, squares]}
        self.families: dict[str, dict] = stored.get("families", {})
        self.boredom: float = stored.get("boredom", 0.0)
        self.tension: float = stored.get("tension", 0.0)
        self.history: list[dict] = stored.get("history", [])
        self._misses: list[float] = []

    def watch(self, attempts: Sequence[tuple[str, float, bool]]) -> None:
        """One session of first tries: family, forecast, whether the world confirmed the answer."""
        by_family: dict[str, list[float]] = {}
        for family, forecast, right in attempts:
            by_family.setdefault(family, []).append(right - forecast)
            self._misses.append((forecast - right) ** 2 - forecast * (1 - forecast))
        for row in self.families.values():
            for name, keep in (("fast", FAST), ("slow", SLOW)):
                row[name] = [keep * value for value in row[name]]
        for family, surprises in by_family.items():
            row = self.families.setdefault(
                family, {"tries": 0, "fast": [0.0] * 3, "slow": [0.0] * 3}
            )
            row["tries"] += len(surprises)
            add = (len(surprises), sum(surprises), sum(x * x for x in surprises))
            for name in ("fast", "slow"):
                row[name] = [value + more for value, more in zip(row[name], add, strict=True)]

    def progress(self, family: str) -> float:
        row = self.families.get(family)
        if row is None or row["tries"] < FIRST or row["fast"][0] <= 0:
            return 0.0
        (near, near_sum, _), (far, far_sum, far_squares) = row["fast"], row["slow"]
        difference = near_sum / near - far_sum / far
        spread = max(far_squares / far - (far_sum / far) ** 2, 1e-9)
        error = math.sqrt(spread * max(0.0, 1 / near - 1 / far))
        return difference if difference > error else 0.0

    def interest(self, families: set[str]) -> dict[str, float]:
        """Curiosity of every family for next session; one with too few tries gets the average."""
        known = {
            family: self.progress(family)
            for family in families
            if family in self.families and self.families[family]["tries"] >= FIRST
        }
        best = max(known.values(), default=0.0)
        if best <= 0:  # nothing makes progress: no family is more interesting than another
            return {}
        curiosity = {family: value / best for family, value in known.items()}
        average = sum(curiosity.values()) / len(curiosity)
        return {family: curiosity.get(family, average) for family in families}

    def feel(self, energy: float) -> dict:
        """Settles the values at the end of a session."""
        found = {family: self.progress(family) for family in self.families}
        best = max(found.values(), default=0.0)
        self.boredom = _clip(0.8 * self.boredom + 0.2 * (1 - best / SCALE))
        if self._misses:
            self.tension = _clip(
                0.8 * self.tension + 0.2 * sum(self._misses) / len(self._misses) / 0.1
            )
        self._misses = []
        curiosity = {
            family: round(_clip(value / best), 4) if best else 0.0
            for family, value in sorted(found.items())
        }
        energy = _clip(energy)
        values = {
            "boredom": round(self.boredom, 4),
            "tension": round(self.tension, 4),
            "energy": round(energy, 4),
        }
        self.history = [*self.history, {**values, "progress": round(best, 5)}][-KEPT:]
        return {
            **values,
            "curiosity": curiosity,
            "from": "surprise of first tries, fast against slow average",
        }

    def save(self, folder: Path) -> None:
        state = {
            "families": self.families,
            "boredom": self.boredom,
            "tension": self.tension,
            "history": self.history,
        }
        text = json.dumps(state, sort_keys=True, separators=(",", ":"))
        (folder / "drives.json").write_text(text, encoding="utf-8")


def _clip(value: float) -> float:
    return max(0.0, min(1.0, value))
