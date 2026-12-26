"""Curiosity: Reverse invents its own tasks for Genesis, without a language model.

A task is a hidden chain of simple list steps that ends in a number. New tasks grow out of earlier
ones that proved interesting, so there is no fixed list of tasks. Before each task Reverse says how
likely Genesis is to solve it. A task earns most when it is neither certain nor hopeless: tasks at
the edge of Genesis' ability become the stepping stones for the next ones.

To forecast, Reverse puts itself in Genesis' place: it tries the task with fewer tries and with the
habits it has seen in Genesis' answers, then learns how much its own success says about Genesis'.

Known ideas used here: an archive of stepping stones (open-ended search), a proposer rewarded for
tasks of middle difficulty (self-play), attention to what is changing (learning progress).
The steps themselves were chosen by hand.
"""
from __future__ import annotations

import itertools
import math
import random
from collections.abc import Callable
from typing import Any

from rehearsal import Habits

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
MOST_STEPS = 10
SHOWN, HIDDEN = 5, 10
SIGNS = 6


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
        self.other = Habits(STEPS, ENDS, 1000)  # its picture of Genesis
        self.weights = [0.0] * SIGNS
        self.speeds = [0.0] * SIGNS
        self.rows: dict[Recipe, tuple[list[Any], list[Any]]] = {}
        self.signs: dict[Recipe, list[float]] = {}

    # ---- forecasting -------------------------------------------------------------------------
    def _look(self, recipe: Recipe) -> list[float]:
        """What Reverse can tell about a task: how unusual, how long, and its own rehearsal."""
        rows = [(v, run(recipe, v)) for v in inputs(self.rng, SHOWN + HIDDEN)]
        shown, hidden = self.rows[recipe] = rows[:SHOWN], rows[SHOWN:]
        answer = self.other.solve(shown)
        right = self.other.right(answer, hidden)
        way = itertools.pairwise(("", *recipe[:-1]))
        unusual = sum(1 - math.log(self.other.likely(a, b)) for a, b in way)
        results = [out for _, out in shown]
        return [
            1.0,
            (unusual - 12) / 6,
            (len(recipe) - 4) / 2,
            len(set(results)) / SHOWN - 0.6,
            float(right),
            float(answer is not None and not right),
        ]

    def chance(self, recipe: Recipe) -> float:
        """How likely Genesis is to solve it."""
        signs = self.signs[recipe] = self._look(recipe)
        total = sum(w * s for w, s in zip(self.weights, signs, strict=True))
        return 1 / (1 + math.exp(-max(-30.0, min(30.0, total))))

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
        # no step and no two steps in a row may be idle, or the task is easier than it looks
        return all(
            behaviour(recipe[:i] + recipe[i + n :]) != seen
            for n in (1, 2)
            for i in range(len(recipe) - n)
        )

    def invent(self) -> tuple[Recipe, float]:
        """The most interesting of a few new tasks, and the forecast for it."""
        options: list[Recipe] = []
        for _ in range(400):
            fresh = not self.grow or len(self.stones) < 5 or self.rng.random() < 0.1
            recipe = self._fresh() if fresh else self._child()
            if self._new(recipe):
                options.append(recipe)
            if len(options) == (3 if self.grow else 1):
                break
        if not options:
            raise RuntimeError("no new task found")
        chances = {recipe: self.chance(recipe) for recipe in options}
        best = max(options, key=lambda r: self.interest(chances[r]))
        self.known.add(behaviour(best))
        return best, chances[best]

    @staticmethod
    def interest(chance: float) -> float:
        return 4 * chance * (1 - chance)

    def task(self, recipe: Recipe) -> tuple[list[Any], list[Any]]:
        """The shown and the hidden examples of a task that was just invented."""
        made = self.rows[recipe]
        self.rows.clear()
        return made

    # ---- learning ----------------------------------------------------------------------------
    def learn(self, recipe: Recipe, forecast: float, solved: bool, answer: Recipe | None) -> float:
        """Remember the result and Genesis' answer; returns the surprise."""
        surprise = abs(float(solved) - forecast)
        for i, sign in enumerate(self.signs[recipe]):
            pull = (float(solved) - forecast) * sign
            self.speeds[i] += pull * pull
            self.weights[i] += 0.3 * pull / math.sqrt(self.speeds[i] + 0.5)
        self.signs.clear()
        if answer:
            self.other.remember(answer)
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
            "other": self.other.state(),
            "weights": self.weights,
            "speeds": self.speeds,
        }

    def restore(self, state: dict[str, Any]) -> None:
        self.known = {tuple(b) for b in state["known"]}
        self.stones = {tuple(s): w for s, w in state["stones"]}
        self.other.restore(state["other"])
        self.weights, self.speeds = state["weights"], state["speeds"]
