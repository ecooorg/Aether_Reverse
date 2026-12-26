"""The Explorer: chooses what to study and says beforehand how likely the Solver is to solve it.

Before it speaks it rehearses: it tries the goal itself with a small budget and with its picture of
the Solver, which it learns only from the answers on the board. Then it weighs what it saw: whether
something fitted, how short that was for what it explains, and how the family went so far.

Among sequences tried equally often it draws more from families in which it makes progress (the
curiosity of the Homeostat); one goal in ten stays blind to that.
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

KINDS = ("first", "again")
AT_RANDOM = 0.1  # share of goals chosen without regard to curiosity
FLOOR = 0.1  # weight of a family without any progress, beside 1 for the most curious one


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
        # a sequence that was tried in vain is another matter than a new one
        self._weighing = {kind: Weighing(stored["forecasts"].get(kind, {})) for kind in KINDS}
        self._doubts = Weighing(stored["forecasts"].get("doubts", {}))
        self._rehearsal = Rehearsal(stored["other_half"].get("moves", {}) if self._picture else {})
        self._families: dict[str, list[int]] = stored["families"].get("results", {})
        self._attempted: dict[str, int] = stored["attempted"].get("times", {})
        self._solved: set[str] = set(stored["attempted"].get("solved", []))
        self._signs: dict[str, list[float]] = {}
        self._last: dict[str, list[float]] = {}  # those of the latest forecast

    def explore(
        self,
        views: Sequence[View],
        count: int,
        tools: Tools,
        interest: dict[str, float] | None = None,
    ) -> list[Goal]:
        """Goals among the sequences tried least often and not solved yet, curious ones first."""
        open_views = [view for view in views if view.id not in self._solved]
        self._rng.shuffle(open_views)
        reasons = {}
        if interest:
            blind = open_views[: int(count * AT_RANDOM)]
            # weighted drawing without repeats: the largest of u^(1/weight) come first
            keys = {
                v.id: self._rng.random() ** (1 / (FLOOR + interest.get(v.family, 0.0)))
                for v in open_views
            }
            keys.update({view.id: 2.0 for view in blind})
            open_views.sort(key=lambda view: -keys[view.id])
            unblind = {view.id for view in blind}
            reasons = {
                view.id: "progress"
                for view in open_views
                if view.id not in unblind and interest.get(view.family, 0.0) > 0
            }
        open_views.sort(key=lambda view: self._attempted.get(view.id, 0))
        chosen = open_views[:count]
        chances = self.forecast(chosen, tools)
        return [
            Goal(v.id, p, reasons.get(v.id, "random")) for v, p in zip(chosen, chances, strict=True)
        ]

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
