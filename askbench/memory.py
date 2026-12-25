"""Does remembering pieces of its own answers help the agent invent the next guess?

The agent meets mysteries one after another. After each it takes the pairs of neighbouring steps from the rule it
came to believe (it is never told whether that was right) and builds some of its new guesses around the pairs it
has seen more than once. Run: python3 memory.py FIRST_SEED WORLDS
"""

from __future__ import annotations

import random
import sys
from collections import Counter

from ask import report, run
from guess import STEPS, Thinker

MYSTERIES = 30
QUESTIONS = 4
PIECES = 6  # pairs it builds with
FROM_MEMORY = 0.5  # share of new guesses built around a remembered pair
ARMS = ("no memory", "random pieces", "own pieces", "given the true pieces")


def random_pair(rng: random.Random) -> tuple:
    return (rng.choice(STEPS), rng.choice(STEPS))


class Rememberer(Thinker):
    def __init__(self, rng: random.Random, pieces: list) -> None:
        self.pieces = pieces
        super().__init__(rng)

    def fresh(self) -> tuple:
        if not self.pieces or self.rng.random() >= FROM_MEMORY:
            return super().fresh()
        rule = self.rng.choice(self.pieces)
        extra = (self.rng.choice(STEPS),)
        return self.rng.choice((rule, rule + extra, extra + rule))


def world(seed: int, shared: bool) -> tuple[list, list]:
    """With shared pieces, most hidden rules are built around one of four pairs the agent is not told."""
    rng = random.Random(seed)
    motifs = [random_pair(rng) for _ in range(4)]
    hidden = []
    for _ in range(MYSTERIES):
        if shared and rng.random() < 0.8:
            rule, extra = rng.choice(motifs), (rng.choice(STEPS),)
            hidden.append(rng.choice((rule, rule + extra, extra + rule)))
        else:
            hidden.append(tuple(rng.choice(STEPS) for _ in range(rng.randint(1, 3))))
    return motifs, hidden


def play(seed: int, shared: bool, arm: str) -> list[bool]:
    motifs, hidden = world(seed, shared)
    rng = random.Random(seed + 1)
    checks = random.Random(seed + 2)
    unseen = [[checks.randint(-9, 9) for _ in range(checks.randint(1, 10))] for _ in range(30)]
    random_pieces = [random_pair(random.Random(seed + 3 + i)) for i in range(PIECES)]
    remembered: Counter = Counter()
    solved = []
    for rule in hidden:
        if arm == "own pieces":
            pieces = [pair for pair, n in remembered.most_common(PIECES) if n > 1]
        else:
            pieces = {"no memory": [], "random pieces": random_pieces, "given the true pieces": motifs}[arm]
        agent = Rememberer(rng, pieces)
        for _ in range(QUESTIONS):
            question = agent.question("argue")
            agent.seen.append((question, run(rule, question)))
            agent.invent()
        belief = min((g for g in agent.guesses if agent.fits(g) == len(agent.seen)), key=len, default=None)
        if belief is not None:
            remembered.update(zip(belief, belief[1:]))
        solved.append(belief is not None and all(run(belief, x) == run(rule, x) for x in unseen))
    return solved


def main(first: int, count: int) -> None:
    seeds = range(first, first + count)
    for shared in (True, False):
        results = {arm: [play(s, shared, arm) for s in seeds] for arm in ARMS}
        for title, part in (("all", slice(None)), ("first ten", slice(0, 10)), ("last ten", slice(-10, None))):
            report(f"rules {'share' if shared else 'do not share'} pieces, {title} mysteries",
                   {arm: [sum(r[part]) / len(r[part]) for r in rows] for arm, rows in results.items()}, "no memory")


if __name__ == "__main__":
    main(int(sys.argv[1]), int(sys.argv[2]))
