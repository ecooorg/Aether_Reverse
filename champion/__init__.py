"""Reverse: what is worth studying, and is it true?

One version of this half of Aether. Contract: UNITED_AGENT_ARCHITECTURE.md in ecooorg/Aether. Runs
only inside a session of Aether_Lab, which provides the package ``world``.
"""

from __future__ import annotations

from pathlib import Path

from world.session.halves import Notes

from .explorer import Explorer
from .standin import Half as Plain

__all__ = ["Half"]

SHARES = {"explorer": 0.05, "solver": 0.95, "critic": 0.0, "dreamer": 0.0}


class Half:
    """The chains of this half.

    ``without`` names what is switched off for a comparison: ``explorer`` puts the plain stand-in in
    its place, ``picture`` keeps the rehearsal from learning how the Solver works.
    """

    SWITCHES = ("picture",)

    def __init__(
        self, memory: Path | None, seed: int, without: frozenset[str] = frozenset()
    ) -> None:
        plain = "explorer" in without
        self._shares = Plain(None, seed).shares() if plain else dict(SHARES)
        self._explorer = Plain(memory, seed, without) if plain else Explorer(memory, seed, without)

    def shares(self) -> dict[str, float]:
        return dict(self._shares)

    def explore(self, views, count, tools):
        return self._explorer.explore(views, count, tools)

    def forecast(self, views, tools) -> list[float]:
        return self._explorer.forecast(views, tools)

    def criticise(self, answers, views, tools) -> list:
        return []

    def learn(self, results) -> None:
        self._explorer.learn(results)

    def feel(self, energy: float) -> Notes:
        return Notes()

    def save(self, folder: Path) -> None:
        self._explorer.save(folder)
