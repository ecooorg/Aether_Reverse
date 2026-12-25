"""A world that answers: the agent chooses an input, the world returns what a hidden rule makes of it.

Two things are measured. Which way of making questions finds the rules with the fewest of them, and whether an
agent that decides where to spend a shared number of questions solves more rules than one that splits it evenly.
"""

from __future__ import annotations

import itertools
import math
import random
import statistics
import sys
from collections import Counter
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "lifebench"))
from life import PRIMITIVES, run

RULES = [p for n in (1, 2, 3) for p in itertools.product(PRIMITIVES, repeat=n)]
MYSTERIES = 12
WAYS = ("random", "random kind", "learned kind", "argue")

KINDS = {
    "any": lambda r: [r.randint(-6, 9) for _ in range(r.randint(5, 8))],
    "short": lambda r: [r.randint(-6, 9) for _ in range(r.randint(1, 3))],
    "long": lambda r: [r.randint(-20, 20) for _ in range(r.randint(9, 12))],
    "negative": lambda r: [r.randint(-9, -1) for _ in range(r.randint(4, 7))],
    "rising": lambda r: sorted(r.sample(range(-5, 15), r.randint(4, 7))),
    "repeats": lambda r: [r.choice((-2, 0, 3)) for _ in range(r.randint(5, 8))],
}


class Mystery:
    """What the agent knows about one hidden rule: the rules still possible."""

    def __init__(self, hidden: tuple, order: list) -> None:
        self.hidden = hidden
        self.possible = order

    def ask(self, question: list) -> float:
        """Returns the bits gained: how far the answer narrowed the possible rules."""
        answer = run(self.hidden, question)
        before = len(self.possible)
        self.possible = [p for p in self.possible if run(p, question) == answer]
        return math.log2(before / len(self.possible))

    def sure(self, probes: list) -> bool:
        first = self.possible[0]
        return all(run(p, x) == run(first, x) for x in probes for p in self.possible[1:40])

    def solved(self, unseen: list) -> bool:
        guess = self.possible[0]  # the shortest rule that fits every answer
        return all(run(guess, x) == run(self.hidden, x) for x in unseen)


class Asker:
    def __init__(self, way: str, rng: random.Random) -> None:
        self.way = way
        self.rng = rng
        self.gains: dict[str, list] = {kind: [4.0] for kind in KINDS}  # optimistic: every kind is tried

    def question(self, mystery: Mystery) -> tuple[str, list]:
        if self.way == "random":
            return "any", KINDS["any"](self.rng)
        if self.way == "random kind":
            kind = self.rng.choice(list(KINDS))
            return kind, KINDS[kind](self.rng)
        if self.way == "learned kind":
            if self.rng.random() < 0.15:
                kind = self.rng.choice(list(KINDS))
            else:
                kind = max(KINDS, key=lambda k: statistics.fmean(self.gains[k]))
            return kind, KINDS[kind](self.rng)
        # argue: of many inputs, ask the one on which the rules still possible disagree most evenly
        rules = mystery.possible
        if len(rules) > 120:
            rules = self.rng.sample(rules, 120)

        def disagreement(question: list) -> float:
            answers = Counter(tuple(run(p, question)) for p in rules)
            return -sum(n / len(rules) * math.log2(n / len(rules)) for n in answers.values())

        made = [KINDS[kind](self.rng) for kind in KINDS for _ in range(5)]
        return "made", max(made, key=disagreement)

    def ask(self, mystery: Mystery) -> None:
        kind, question = self.question(mystery)
        gain = mystery.ask(question)
        if kind in self.gains:
            self.gains[kind].append(gain)


def world(seed: int) -> tuple[list, list, list]:
    rng = random.Random(seed)
    order = sorted(RULES, key=lambda p: (len(p), rng.random()))
    hidden = [rng.choice(RULES) for _ in range(MYSTERIES)]
    unseen = [kind(rng) for kind in KINDS.values() for _ in range(5)]
    return order, hidden, unseen


def even(seed: int, way: str, each: int) -> float:
    """Every mystery gets the same number of questions."""
    order, hidden, unseen = world(seed)
    asker = Asker(way, random.Random(seed + 1))
    solved = 0
    for rule in hidden:
        mystery = Mystery(rule, order)
        for _ in range(each):
            asker.ask(mystery)
        solved += mystery.solved(unseen)
    return solved / MYSTERIES


def shared(seed: int, way: str, total: int, choose: str) -> float:
    """One purse of questions. The agent stops where it is sure and picks where to ask next."""
    order, hidden, unseen = world(seed)
    rng = random.Random(seed + 2)
    asker = Asker(way, random.Random(seed + 1))
    probes = [KINDS[kind](rng) for kind in KINDS for _ in range(2)]
    mysteries = [Mystery(rule, order) for rule in hidden]
    open_ = list(mysteries)
    turn = 0
    for _ in range(total):
        if not open_:
            break
        if choose == "nearest":  # the one with the fewest rules left is the closest to an answer
            mystery = min(open_, key=lambda m: len(m.possible))
        else:  # in turn
            mystery = open_[turn % len(open_)]
            turn += 1
        asker.ask(mystery)
        if mystery.sure(probes):
            open_.remove(mystery)
    return sum(m.solved(unseen) for m in mysteries) / MYSTERIES


def split(seed: int, way: str, total: int) -> float:
    """The same purse dealt out in advance: each rule gets its share whether it needs it or not."""
    order, hidden, unseen = world(seed)
    asker = Asker(way, random.Random(seed + 1))
    mysteries = [Mystery(rule, order) for rule in hidden]
    for i in range(total):
        asker.ask(mysteries[i % MYSTERIES])
    return sum(m.solved(unseen) for m in mysteries) / MYSTERIES


def report(title: str, scores: dict[str, list], against: str) -> None:
    print(title)
    for name, values in scores.items():
        line = f"  {name:22} {statistics.fmean(values):.3f}"
        if name != against:
            gaps = [a - b for a, b in zip(values, scores[against])]
            line += f"   against {against}: {statistics.fmean(gaps):+.3f} +- {2 * statistics.stdev(gaps) / len(gaps) ** 0.5:.3f}"
        print(line, flush=True)


def main(first: int, count: int) -> None:
    seeds = range(first, first + count)
    for each in (1, 2, 3):
        report(f"{each} question(s) per rule", {way: [even(s, way, each) for s in seeds] for way in WAYS}, "random")
    for total in (18, 24):
        scores = {
            "split evenly": [split(s, "argue", total) for s in seeds],
            "stop when sure": [shared(s, "argue", total, "turn") for s in seeds],
            "stop and pick nearest": [shared(s, "argue", total, "nearest") for s in seeds],
        }
        report(f"{total} questions shared by {MYSTERIES} rules", scores, "split evenly")


if __name__ == "__main__":
    main(int(sys.argv[1]), int(sys.argv[2]))
