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

from ..slots import Slots
from .rehearsal import Rehearsal
from .weighing import Weighing, signs

KINDS = ("first", "again")


class Explorer:
    def __init__(
        self, memory: Path | None, seed: int, without: frozenset[str] = frozenset()
    ) -> None:
        self._picture = "picture" not in without
        self.home, self.slots = None, Slots(None)
        self.projects = None  # step 03.6, set by the Half
        self._rng = random.Random(f"explorer:{seed}")
        stored = {}
        for name in ("forecasts", "families", "other_half", "attempted"):
            path = None if memory is None else memory / f"{name}.json"
            stored[name] = {}
            if path is not None and path.is_file():
                stored[name] = json.loads(path.read_text(encoding="utf-8"))
        # a sequence that was tried in vain is another matter than a new one
        self._weighing = {kind: Weighing(stored["forecasts"].get(kind, {})) for kind in KINDS}
        self._doubts = Weighing(stored["forecasts"].get("doubts", {}))
        self._rehearsal = Rehearsal(stored["other_half"].get("moves", {}) if self._picture else {})
        self._families: dict[str, list[int]] = stored["families"].get("results", {})
        self._attempted: dict[str, int] = stored["attempted"].get("times", {})
        self._solved: set[str] = set(stored["attempted"].get("solved", []))
        self._signs: dict[str, list[float]] = {}
        self._last: dict[str, list[float]] = {}  # those of the latest forecast

    def explore(self, views: Sequence[View], count: int, tools: Tools) -> list[Goal]:
        """Goals in the order of the goal_value formula, at random where it gives the same."""
        open_views = [view for view in views if view.id not in self._solved]
        self._rng.shuffle(open_views)
        open_views.sort(key=self._worth, reverse=True)  # stable: equal values keep the random order
        claimed = [] if self.projects is None else self.projects.claim(open_views, count)
        mine = {view.id for view in claimed}
        rest = [view for view in open_views if view.id not in mine]
        chosen = [*claimed, *rest[: count - len(claimed)]]
        chances = self.forecast(chosen, tools)
        return [Goal(v.id, p, "progress" if v.id in mine else "random")
                for v, p in zip(chosen, chances, strict=True)]

    def _worth(self, view: View) -> int:
        """Forecast is the family's share of first tries solved: cheap, known before choosing."""
        tried, right = self._families.get(view.family, [0, 0])
        home = self.home
        progress = 0.0 if home is None else home.progress(view.family)
        return self.slots.number("goal", {
            "forecast": 1000 * right // tried if tried else 0,
            "progress": int(progress * 1_000_000),
            "attempts": self._attempted.get(view.id, 0),
            "boredom": 0 if home is None else int(home.boredom * 1000),
            "tension": 0 if home is None else int(home.tension * 1000),
        })

    def forecast(self, views: Sequence[View], tools: Tools) -> list[float]:
        seen = self._rehearsal.look(views, tools)
        for view in views:
            tried, right = self._families.get(view.family, [0, 0])
            self._signs[view.id] = signs(view, seen[view.id], tried, right)
        self._last = {view.id: self._signs[view.id] for view in views}
        return [self._weighing[self._kind(view.id)].chance(self._signs[view.id]) for view in views]

    def foretell_doubt(self) -> dict[str, float]:
        """How likely the Critic is to doubt an answer so much that it is withheld."""
        return {name: self._doubts.chance(signs) for name, signs in self._last.items()}

    def _kind(self, name: str) -> str:
        return KINDS[name in self._attempted]

    def tried(self, name: str) -> bool:
        return name in self._attempted

    def learn(self, results) -> None:
        lessons = {kind: [] for kind in KINDS}
        withheld = []
        for result in results:
            name, right = result.view.id, result.verdict == "match"
            if right:
                self._solved.add(name)
                if self._picture:
                    self._rehearsal.watch(result.answer.program)
            if result.goal is None:
                continue
            kind = self._kind(name)
            self._attempted[name] = self._attempted.get(name, 0) + 1
            if kind == KINDS[0]:
                entry = self._families.setdefault(result.view.family, [0, 0])
                entry[0] += 1
                entry[1] += right
            if name in self._signs:
                lessons[kind].append((self._signs[name], right))
                guess = result.answer.program is not None and not result.answer.sure
                withheld.append((self._signs[name], guess))
        for kind, weighing in self._weighing.items():
            weighing.learn(lessons[kind], self._rng)
        self._doubts.learn(withheld, random.Random(len(self._attempted)))

    def save(self, folder: Path) -> None:
        files = {
            "forecasts": {
                **{kind: w.state() for kind, w in self._weighing.items()},
                "doubts": self._doubts.state(),
            },
            "families": {"results": self._families},
            "other_half": {"moves": self._rehearsal.state()},
            "attempted": {"times": self._attempted, "solved": sorted(self._solved)},
        }
        for name, content in files.items():
            text = json.dumps(content, sort_keys=True, separators=(",", ":"))
            (folder / f"{name}.json").write_text(text, encoding="utf-8")
