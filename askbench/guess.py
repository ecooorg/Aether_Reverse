"""The same answering world without the list of all rules.

The agent holds only a few guesses of its own. It makes them by changing and combining steps, throws away the
ones an answer refuted, and asks about the input on which the guesses it still holds disagree most.
"""

from __future__ import annotations

import math
import random
import sys
from collections import Counter

from ask import KINDS, PRIMITIVES, RULES, report, run, world

STEPS = list(PRIMITIVES)
HELD = 12  # guesses kept at once
TRIES = 300  # new candidates it may try after each answer
WAYS = ("random ordinary", "random kind", "argue")


class Thinker:
    def __init__(self, rng: random.Random) -> None:
        self.rng = rng
        self.seen: list[tuple[list, list]] = []
        self.guesses: list[tuple] = []
        self.invent()

    def fits(self, rule: tuple) -> int:
        return sum(run(rule, q) == a for q, a in self.seen)

    def variant(self, rule: tuple) -> tuple:
        steps = list(rule)
        place = self.rng.randrange(len(steps))
        move = self.rng.choice(("swap", "add", "drop", "turn", "new"))
        if move == "swap":
            steps[place] = self.rng.choice(STEPS)
        elif move == "add" and len(steps) < 3:
            steps.insert(place, self.rng.choice(STEPS))
        elif move == "drop" and len(steps) > 1:
            del steps[place]
        elif move == "turn":
            self.rng.shuffle(steps)
        else:
            steps = [self.rng.choice(STEPS) for _ in range(self.rng.randint(1, 3))]
        return tuple(steps)

    def fresh(self) -> tuple:
        return tuple(self.rng.choice(STEPS) for _ in range(self.rng.randint(1, 3)))

    def invent(self) -> None:
        """Keep what still fits; grow new guesses from the ones that came closest."""
        kept = [g for g in self.guesses if self.fits(g) == len(self.seen)]
        near = sorted(self.guesses, key=self.fits, reverse=True)[:4]
        for _ in range(TRIES):
            if len(kept) >= HELD:
                break
            if near and self.rng.random() < 0.7:
                rule = self.variant(self.rng.choice(near + kept))
            else:
                rule = self.fresh()
            if rule not in kept and self.fits(rule) == len(self.seen):
                kept.append(rule)
        self.guesses = kept or near

    def question(self, way: str) -> list:
        if way == "random ordinary":
            return KINDS["any"](self.rng)
        if way == "random kind" or len(self.guesses) < 2:
            return KINDS[self.rng.choice(list(KINDS))](self.rng)

        def disagreement(question: list) -> float:
            answers = Counter(tuple(run(g, question)) for g in self.guesses)
            return -sum(n / len(self.guesses) * math.log2(n / len(self.guesses)) for n in answers.values())

        return max((KINDS[kind](self.rng) for kind in KINDS for _ in range(5)), key=disagreement)


def play(seed: int, way: str, questions: int) -> float:
    _, hidden, unseen = world(seed)
    rng = random.Random(seed + 1)
    solved = 0
    for rule in hidden:
        agent = Thinker(rng)
        for _ in range(questions):
            question = agent.question(way)
            agent.seen.append((question, run(rule, question)))
            agent.invent()
        guess = min((g for g in agent.guesses if agent.fits(g) == len(agent.seen)), key=len, default=None)
        solved += guess is not None and all(run(guess, x) == run(rule, x) for x in unseen)
    return solved / len(hidden)


def main(first: int, count: int) -> None:
    seeds = range(first, first + count)
    print(f"{len(PRIMITIVES)} steps, {len(RULES)} possible rules, {HELD} guesses held, {TRIES} tries per answer")
    for questions in (2, 4, 6):
        report(f"{questions} questions per rule",
               {way: [play(s, way, questions) for s in seeds] for way in WAYS}, "random ordinary")


def effort(first: int, count: int) -> None:
    """Does a better question start to matter again when the agent may invent more?"""
    global TRIES
    seeds = range(first, first + count)
    for TRIES in (300, 3000, 10000):
        report(f"4 questions per rule, {TRIES} tries per answer",
               {way: [play(s, way, 4) for s in seeds] for way in ("random ordinary", "argue")}, "random ordinary")


if __name__ == "__main__":
    (effort if sys.argv[3:] == ["effort"] else main)(int(sys.argv[1]), int(sys.argv[2]))
