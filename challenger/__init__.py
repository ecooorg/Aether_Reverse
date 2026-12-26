"""Reverse: what is worth studying, and is it true?

One version of this half of Aether. Contract: UNITED_AGENT_ARCHITECTURE.md in ecooorg/Aether. Runs
only inside a session of Aether_Lab, which provides the package ``world``.
"""

from __future__ import annotations

from pathlib import Path

from world.session.halves import Notes

from .critic import Critic
from .explorer import Explorer
from .homeostat import Homeostat
from .standin import Half as Plain

__all__ = ["Half"]

SHARES = {"explorer": 0.05, "solver": 0.95, "critic": 0.0, "dreamer": 0.0}


class Half:
    """The chains of this half.

    ``without`` names what is switched off for a comparison: ``explorer`` puts the plain stand-in in
    its place, ``critic`` leaves every answer undoubted, ``picture`` keeps the rehearsal from
    learning how the Solver works.
    """

    SWITCHES = ("picture", "curiosity")

    def __init__(
        self, memory: Path | None, seed: int, without: frozenset[str] = frozenset()
    ) -> None:
        plain = "explorer" in without
        self._without = without
        self._shares = Plain(None, seed).shares() if plain else dict(SHARES)
        self._explorer = Plain(memory, seed, without) if plain else Explorer(memory, seed, without)
        self._critic = None if "critic" in without else Critic(memory, seed)
        self._home = None if "homeostat" in without or plain else Homeostat(memory)
        self._forecasts: dict[str, float] = {}

    def shares(self) -> dict[str, float]:
        return dict(self._shares)

    def explore(self, views, count, tools):
        if self._home is None or "curiosity" in self._without:
            goals = self._explorer.explore(views, count, tools)
        else:
            interest = self._home.interest({view.family for view in views})
            goals = self._explorer.explore(views, count, tools, interest)
        self._forecasts = {goal.id: goal.forecast for goal in goals}
        return goals

    def forecast(self, views, tools) -> list[float]:
        chances = self._explorer.forecast(views, tools)
        self._forecasts = {view.id: p for view, p in zip(views, chances, strict=True)}
        return chances

    def foretell_doubt(self) -> dict[str, float]:
        if self._critic is None or not isinstance(self._explorer, Explorer):
            return {}
        return self._explorer.foretell_doubt()

    def criticise(self, answers, views, tools) -> list:
        if self._critic is None:
            return []
        return self._critic.criticise(answers, views, self._forecasts)

    def learn(self, results) -> None:
        if self._home is not None:  # first tries only, so before the Explorer records them
            self._home.watch([
                (r.view.family, r.goal.forecast, r.verdict == "match")
                for r in results
                if r.goal is not None and not self._explorer.tried(r.view.id)
            ])
        self._explorer.learn(results)
        if self._critic is not None:
            self._critic.learn(results)

    def feel(self, energy: float) -> Notes:
        notes = Notes()
        if self._home is not None:  # shown on the board; nothing is decided by it yet
            notes.messages.append(("homeostat", "drive", self._home.feel(energy), "own"))
        return notes

    def save(self, folder: Path) -> None:
        self._explorer.save(folder)
        if self._critic is not None:
            self._critic.save(folder)
        if self._home is not None:
            self._home.save(folder)
