"""Weighing: turns what was seen into a chance and learns the weights from what came of it."""

from __future__ import annotations

import math
import random
from collections.abc import Sequence

from world.pack.load import SHOWN
from world.session.halves import View

from .rehearsal import Seen

RATE, ROUNDS, PULL = 0.15, 3, 0.002
START = -2.5  # solving is rare until experience says otherwise


def bits(terms: Sequence[int]) -> float:
    """Roughly how much the shown terms tell: the size of the terms or of their differences."""
    rows = [list(terms)]
    for _ in range(2):
        rows.append([b - a for a, b in zip(rows[-1], rows[-1][1:], strict=False)])
    sizes = [sum(math.log2(1 + abs(x)) for x in row) + 4 * k for k, row in enumerate(rows)]
    return min(sizes)


def signs(view: View, seen: Seen, tried: int, right: int) -> list[float]:
    known = bits(view.terms[:SHOWN])
    found = seen.price is not None
    short = (2.5 * seen.price - known) / 30 if found else 0.0
    success = math.log((right + 1) / (tried - right + 15))
    return [
        1.0,
        float(found),
        max(-2.0, min(2.0, short)),
        float(found and seen.second is not None),
        min(known, 200.0) / 50,
        len(set(view.terms[:SHOWN])) / SHOWN,
        seen.reach / SHOWN,
        success / 3,
        float(found) * min(known, 200.0) / 50,
    ]


class Weighing:
    """Logistic weights with a step size of their own for every sign."""

    def __init__(self, stored: dict, count: int = 9) -> None:
        self._weights: list[float] = stored.get("weights", [START] + [0.0] * (count - 1))
        self._speeds: list[float] = stored.get("speeds", [0.0] * count)

    def chance(self, sign: Sequence[float]) -> float:
        total = sum(w * s for w, s in zip(self._weights, sign, strict=True))
        return 1 / (1 + math.exp(-max(-12.0, min(12.0, total))))

    def learn(self, lessons: Sequence[tuple[list[float], bool]], rng: random.Random) -> None:
        for _ in range(ROUNDS):
            for sign, right in rng.sample(list(lessons), len(lessons)):
                error = right - self.chance(sign)
                for k, value in enumerate(sign):
                    pull = error * value - PULL * (self._weights[k] if k else 0.0)
                    self._speeds[k] += pull * pull
                    self._weights[k] += RATE * pull / math.sqrt(self._speeds[k] + 1.0)

    def state(self) -> dict[str, list[float]]:
        return {
            "weights": [round(w, 6) for w in self._weights],
            "speeds": [round(s, 6) for s in self._speeds],
        }
