"""Curiosity: Reverse invents its own tasks for Genesis, without a language model.

A task is a hidden chain of simple list steps that ends in a number. New tasks grow out of earlier
ones that proved interesting, so there is no fixed list of tasks. Before each task Reverse says how
likely Genesis is to solve it. A task earns most when it is neither certain nor hopeless: tasks at
the edge of Genesis' ability become the stepping stones for the next ones.

Known ideas used here: an archive of stepping stones (open-ended search), a proposer rewarded for
tasks of middle difficulty (self-play), attention to what is changing (learning progress).
The steps themselves were chosen by hand.
"""
from __future__ import annotations

import random
from collections.abc import Callable
from typing import Any

List = list[int]
STEPS: dict[str, Callable[[List], List]] = {
    "even": lambda v: [x for x in v if x % 2 == 0],
    "odd": lambda v: [x for x in v if x % 2],
    "thirds": lambda v: [x for x in v if x % 3 == 0],
    "positive": lambda v: [x for x in v if x > 0],
    "negative": lambda v: [x for x in v if x < 0],
    "mod3": lambda v: [x % 3 for x in v],
    "abs": lambda v: [abs(x) for x in v],
    "square": lambda v: [x * x for x in v],
    "negate": lambda v: [-x for x in v],
    "next": lambda v: [x + 1 for x in v],
    "sort": sorted,
    "reverse": lambda v: v[::-1],
    "unique": lambda v: list(dict.fromkeys(v)),
    "tail": lambda v: v[1:],
    "every2": lambda v: v[::2],
    "steps": lambda v: [b - a for a, b in zip(v, v[1:], strict=False)],
    "running": lambda v: [sum(v[: i + 1]) for i in range(len(v))],
    "peaks": lambda v: [max(v[: i + 1]) for i in range(len(v))],
}
ENDS: dict[str, Callable[[List], int]] = {
    "len": len,
    "sum": sum,
    "max": lambda v: max(v, default=0),
    "min": lambda v: min(v, default=0),
    "first": lambda v: v[0] if v else 0,
    "last": lambda v: v[-1] if v else 0,
    "kinds": lambda v: len(set(v)),
}
Recipe = tuple[str, ...]  # steps, then one end
MOST_STEPS = 6
SHOWN, HIDDEN = 5, 10


def run(recipe: Recipe, values: List) -> int:
    for step in recipe[:-1]:
        values = STEPS[step](values)
    return ENDS[recipe[-1]](values)


def inputs(rng: random.Random, count: int) -> list[List]:
    return [[rng.randint(-9, 9) for _ in range(rng.randint(4, 10))] for _ in range(count)]


PROBES = inputs(random.Random(0), 12)


def behaviour(recipe: Recipe) -> tuple[int, ...]:
    return tuple(run(recipe, p) for p in PROBES)


class Curiosity:
    def __init__(self, seed: int = 0, grow: bool = True) -> None:
        self.rng = random.Random(seed)
        self.grow = grow  # False is the control: every task is drawn afresh
        self.known: set[tuple[int, ...]] = set()
        self.stones: dict[Recipe, float] = {}
        self.pairs: dict[tuple[str, str], list[float]] = {}  # recent results, 1 is solved
        self.lengths: dict[int, list[float]] = {}

    # ---- forecasting -------------------------------------------------------------------------
    def chance(self, recipe: Recipe) -> float:
        """How likely Genesis is to solve it, from recent results on the same length and pairs."""
        views = [(self.lengths.get(len(recipe), []), 2.0)]
        views += [(self.pairs.get(p, []), 1.0) for p in zip(recipe, recipe[1:], strict=False)]
        top = sum(w * (sum(rows[-12:]) + 0.5) for rows, w in views)
        return top / sum(w * (len(rows[-12:]) + 1) for rows, w in views)

    # ---- inventing ---------------------------------------------------------------------------
    def _fresh(self) -> Recipe:
        steps = self.rng.choices(list(STEPS), k=self.rng.randint(1, 2 if self.grow else MOST_STEPS))
        return (*steps, self.rng.choice(list(ENDS)))

    def _child(self) -> Recipe:
        stones = list(self.stones)
        worth = [0.02 + self.stones[s] for s in stones]
        a, b = self.rng.choices(stones, worth, k=2)
        steps, end = list(a[:-1]), a[-1]
        move = self.rng.choice(("extend", "join", "swap", "end"))
        if move == "extend":
            steps.insert(self.rng.randint(0, len(steps)), self.rng.choice(list(STEPS)))
        elif move == "join":
            steps += b[:-1]
            end = b[-1]
        elif move == "swap":
            steps[self.rng.randrange(len(steps))] = self.rng.choice(list(STEPS))
        else:
            end = self.rng.choice(list(ENDS))
        return (*steps[:MOST_STEPS], end)

    def _new(self, recipe: Recipe) -> bool:
        seen = behaviour(recipe)
        if len(set(seen)) < 4 or seen in self.known:
            return False
        # no step may be idle, or the task is easier than it looks
        return all(
            behaviour(recipe[:i] + recipe[i + 1 :]) != seen for i in range(len(recipe) - 1)
        )

    def invent(self) -> tuple[Recipe, float]:
        """The most interesting of a few new tasks, and the forecast for it."""
        options: list[Recipe] = []
        for _ in range(400):
            fresh = not self.grow or len(self.stones) < 5 or self.rng.random() < 0.1
            recipe = self._fresh() if fresh else self._child()
            if self._new(recipe):
                options.append(recipe)
            if len(options) == (6 if self.grow else 1):
                break
        if not options:
            raise RuntimeError("no new task found")
        best = max(options, key=lambda r: self.interest(self.chance(r)))
        self.known.add(behaviour(best))
        return best, self.chance(best)

    @staticmethod
    def interest(chance: float) -> float:
        return 4 * chance * (1 - chance)

    def task(self, recipe: Recipe) -> tuple[list[Any], list[Any]]:
        rows = [(v, run(recipe, v)) for v in inputs(self.rng, SHOWN + HIDDEN)]
        return rows[:SHOWN], rows[SHOWN:]

    # ---- learning ----------------------------------------------------------------------------
    def learn(self, recipe: Recipe, forecast: float, solved: bool) -> float:
        """Remember the result; returns the surprise."""
        surprise = abs(float(solved) - forecast)
        self.lengths.setdefault(len(recipe), []).append(float(solved))
        for pair in zip(recipe, recipe[1:], strict=False):
            self.pairs.setdefault(pair, []).append(float(solved))
        # a solved task that was in doubt is the best stone; an unsolved one is kept weakly
        self.stones[recipe] = self.interest(forecast) * (1.0 if solved else 0.3) + 0.5 * surprise
        for stone in self.stones:
            self.stones[stone] *= 0.98
        return surprise

    # ---- memory between sessions -------------------------------------------------------------
    def state(self) -> dict[str, Any]:
        best = sorted(self.stones, key=lambda s: -self.stones[s])[:200]
        return {
            "known": sorted(list(b) for b in self.known),
            "stones": [[list(s), round(self.stones[s], 4)] for s in best],
            "pairs": [[*p, rows[-12:]] for p, rows in sorted(self.pairs.items())],
            "lengths": [[n, rows[-12:]] for n, rows in sorted(self.lengths.items())],
        }

    def restore(self, state: dict[str, Any]) -> None:
        self.known = {tuple(b) for b in state["known"]}
        self.stones = {tuple(s): w for s, w in state["stones"]}
        self.pairs = {(a, b): rows for a, b, rows in state["pairs"]}
        self.lengths = dict(state["lengths"])
