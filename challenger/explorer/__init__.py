"""The Explorer: chooses what to study and says beforehand how likely the Solver is to solve it.

Before it speaks it rehearses: it tries the goal itself with a small budget and with its picture of
the Solver, which it learns only from the answers on the board. Then it weighs what it saw: whether
something fitted, how short that was for what it explains, and how the family went so far.

In phase 1 goals are drawn at random; choosing by progress comes with the homeostat (phase 3).
"""

from __future__ import annotations

import json
import random
from collections.abc import Sequence
from pathlib import Path

from world.session.halves import Goal, View
from world.session.tools import Tools

from .rehearsal import Rehearsal
from .weighing import Weighing, signs


class Explorer:
    def __init__(
        self, memory: Path | None, seed: int, without: frozenset[str] = frozenset()
    ) -> None:
        self._picture = "picture" not in without
        self._rng = random.Random(f"explorer:{seed}")
        stored = {}
        for name in ("forecasts", "families", "other_half", "attempted"):
            path = None if memory is None else memory / f"{name}.json"
            stored[name] = {}
            if path is not None and path.is_file():
                stored[name] = json.loads(path.read_text(encoding="utf-8"))
        self._weighing = Weighing(stored["forecasts"])
        self._rehearsal = Rehearsal(stored["other_half"].get("moves", {}) if self._picture else {})
        self._families: dict[str, list[int]] = stored["families"].get("results", {})
        self._attempted: dict[str, int] = stored["attempted"].get("times", {})
        self._solved: set[str] = set(stored["attempted"].get("solved", []))
        self._signs: dict[str, list[float]] = {}

    def explore(self, views: Sequence[View], count: int, tools: Tools) -> list[Goal]:
        """Goals at random among the sequences tried least often and not solved yet."""
        open_views = [view for view in views if view.id not in self._solved]
        self._rng.shuffle(open_views)
        open_views.sort(key=lambda view: self._attempted.get(view.id, 0))
        chosen = open_views[:count]
        chances = self.forecast(chosen, tools)
        return [Goal(v.id, p, "random") for v, p in zip(chosen, chances, strict=True)]

    def forecast(self, views: Sequence[View], tools: Tools) -> list[float]:
        seen = self._rehearsal.look(views, tools)
        for view in views:
            tried, right = self._families.get(view.family, [0, 0])
            self._signs[view.id] = signs(view, seen[view.id], tried, right)
        return [self._weighing.chance(self._signs[view.id]) for view in views]

    def learn(self, results) -> None:
        lessons = []
        for result in results:
            name, right = result.view.id, result.verdict == "match"
            if right:
                self._solved.add(name)
                if self._picture:
                    self._rehearsal.watch(result.answer.program)
            if result.goal is None:
                continue
            self._attempted[name] = self._attempted.get(name, 0) + 1
            entry = self._families.setdefault(result.view.family, [0, 0])
            entry[0] += 1
            entry[1] += right
            if name in self._signs:
                lessons.append((self._signs[name], right))
        self._weighing.learn(lessons, self._rng)

    def save(self, folder: Path) -> None:
        files = {
            "forecasts": self._weighing.state(),
            "families": {"results": self._families},
            "other_half": {"moves": self._rehearsal.state()},
            "attempted": {"times": self._attempted, "solved": sorted(self._solved)},
        }
        for name, content in files.items():
            text = json.dumps(content, sort_keys=True, separators=(",", ":"))
            (folder / f"{name}.json").write_text(text, encoding="utf-8")
