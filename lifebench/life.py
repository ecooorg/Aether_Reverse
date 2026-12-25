"""A trial of a life without tasks: does an agent that picks its own occupations solve hidden tasks better?

The world is small programs over integer lists. It has recurring motifs the agent is not told about. The agent
solves a few easy tasks, then spends a budget of actions with no task, then meets harder hidden tasks.
"""

from __future__ import annotations

import random
import statistics
import sys
from collections import Counter

PRIMITIVES = {
    "reverse": lambda v: v[::-1],
    "sort": sorted,
    "double": lambda v: [2 * x for x in v],
    "inc": lambda v: [x + 1 for x in v],
    "dec": lambda v: [x - 1 for x in v],
    "square": lambda v: [min(x * x, 999) for x in v],
    "negate": lambda v: [-x for x in v],
    "tail": lambda v: v[1:],
    "half": lambda v: v[: (len(v) + 1) // 2],
    "sums": lambda v: [sum(v[: i + 1]) for i in range(len(v))],
    "steps": lambda v: [b - a for a, b in zip(v, v[1:])],
    "evens": lambda v: [x for x in v if x % 2 == 0],
    "positive": lambda v: [x for x in v if x > 0],
    "rotate": lambda v: v[1:] + v[:1],
}
SEARCH_BUDGET = 1500  # programs tried per task
LIFE_ACTIONS = 40
MAX_BLOCKS = 10
URGES = ("repeat", "boundary", "dispute")


def run(program: tuple, values: list) -> list:
    for name in program:
        values = PRIMITIVES[name](values)
    return values


def inputs(rng: random.Random, count: int) -> list:
    return [[rng.randint(-6, 9) for _ in range(rng.randint(5, 8))] for _ in range(count)]


class Agent:
    def __init__(self) -> None:
        self.blocks: list[tuple] = []
        self.weight: Counter = Counter()
        self.experience: list[tuple] = []  # programs it understands, as primitive steps

    def library(self) -> list[tuple]:
        items = self.blocks + [(name,) for name in PRIMITIVES]
        return sorted(items, key=lambda item: -self.weight[item])

    def search(self, examples: list, budget: int = SEARCH_BUDGET) -> tuple | None:
        """Best-first by use: cheapest sum of item ranks, shorter programs first."""
        library = self.library()
        queue: list[list] = [[((), [x for x, _ in examples])]]
        tried = 0
        costs = [1 if self.weight[item] else 2 for item in library]
        level = 0
        while level < len(queue) and level <= 12:
            for program, outputs in queue[level]:
                for item, cost in zip(library, costs):
                    made = [run(item, values) for values in outputs]
                    tried += 1
                    longer = program + item
                    if all(m == y for m, (_, y) in zip(made, examples)):
                        return longer
                    if tried >= budget:
                        return None
                    while len(queue) <= level + cost:
                        queue.append([])
                    queue[level + cost].append((longer, made))
            level += 1
        return None

    def learn(self, program: tuple) -> None:
        self.experience.append(program)
        rest = program
        while rest:  # credit the longest block that starts here, else the single step
            item = max((b for b in self.blocks if rest[: len(b)] == b), key=len, default=rest[:1])
            self.weight[item] += 1
            rest = rest[len(item) :]

    def length(self) -> int:
        """Description length of what it knows: steps needed to write the experience, plus the blocks."""
        total = sum(len(block) for block in self.blocks)
        for program in self.experience:
            rest = program
            while rest:
                item = max((b for b in self.blocks if rest[: len(b)] == b), key=len, default=rest[:1])
                total += 1
                rest = rest[len(item) :]
        return total

    # the three urges; each returns how much it shortened or widened what the agent knows

    def repeat(self, rng: random.Random) -> float:
        pieces = Counter(p[i : i + n] for p in self.experience for n in (2, 3) for i in range(len(p) - n + 1))
        options = [(piece, count) for piece, count in pieces.items() if count >= 3 and piece not in self.blocks]
        if not options or len(self.blocks) >= MAX_BLOCKS:
            return 0.0
        before = self.length()
        piece = max(options, key=lambda o: ((len(o[0]) - 1) * o[1] - len(o[0]), o[0]))[0]
        self.blocks.append(piece)
        gain = before - self.length()
        if gain <= 0:
            self.blocks.pop()
            return 0.0
        self.weight[piece] = sum(1 for p in self.experience for i in range(len(p)) if p[i : i + len(piece)] == piece)
        return float(gain)

    def boundary(self, rng: random.Random) -> float:
        """Change something it understands and see whether it can find the result from examples."""
        if not self.experience:
            return 0.0
        base = list(rng.choice(self.experience))
        extra = rng.choice(self.library())
        at = rng.randrange(len(base) + 1)
        goal = tuple(base[:at]) + extra + tuple(base[at:])
        probes = inputs(rng, 4)
        outputs = [run(goal, x) for x in probes]
        if len(goal) > 8 or all(not y for y in outputs) or any(run(k, probes[0]) == outputs[0] for k in self.experience):
            return 0.0
        found = self.search(list(zip(probes, outputs)), SEARCH_BUDGET // 2)
        if found is None:
            return 0.0
        self.learn(found)
        return 1.0

    def dispute(self, rng: random.Random) -> float:
        """Two things it knows agree on a familiar input and differ on a new one: keep the question as a new program."""
        if len(self.experience) < 2:
            return 0.0
        first, second = rng.sample(self.experience, 2)
        a = sorted(rng.sample(range(1, 7), 3))  # a familiar, tame input
        b = inputs(rng, 1)[0]
        if run(first, a) != run(second, a) or run(first, b) == run(second, b):
            return 0.0
        joined = first + second[-1:]
        if len(joined) > 8 or joined in self.experience:
            return 0.0
        self.learn(joined)
        return 1.0


def world(rng: random.Random) -> list[tuple]:
    names = list(PRIMITIVES)
    return [tuple(rng.sample(names, rng.choice((2, 2, 3)))) for _ in range(5)]


def task(rng: random.Random, motifs: list, hard: bool) -> tuple:
    names = list(PRIMITIVES)
    while True:
        parts = [rng.choice(motifs)] + ([rng.choice(motifs)] if hard else [])
        parts.append((rng.choice(names),))
        rng.shuffle(parts)
        program = tuple(step for part in parts for step in part)
        if any(run(program, x) for x in inputs(rng, 4)):
            return program


def live(agent: Agent, mode: str, rng: random.Random) -> Counter:
    done: Counter = Counter()
    if mode == "none":
        return done
    if mode == "compress once":
        while agent.repeat(rng):
            done["repeat"] += 1
        return done
    recent = {urge: [1.0] for urge in URGES}  # optimistic: each urge is tried early
    for _ in range(LIFE_ACTIONS):
        if mode == "chosen" and rng.random() > 0.15:
            urge = max(URGES, key=lambda u: statistics.fmean(recent[u][-5:]))
        else:
            urge = rng.choice(URGES)
        gain = getattr(agent, urge)(rng)
        recent[urge].append(gain)
        done[urge] += 1
    return done


def one_world(seed: int, modes: tuple) -> dict:
    rng = random.Random(seed)
    motifs = world(rng)
    school = [task(rng, motifs, False) for _ in range(25)]
    exam = [task(rng, motifs, True) for _ in range(40)]
    sheets = [(program, inputs(rng, 4), inputs(rng, 6)) for program in exam]
    lessons = [(program, inputs(rng, 4)) for program in school]
    scores = {}
    for mode in modes:
        agent = Agent()
        for program, shown in lessons:
            found = agent.search([(x, run(program, x)) for x in shown])
            if found is not None:
                agent.learn(found)
        live(agent, mode, random.Random(seed + 1))
        right = 0
        for program, shown, unseen in sheets:
            found = agent.search([(x, run(program, x)) for x in shown])
            right += found is not None and all(run(found, x) == run(program, x) for x in unseen)
        scores[mode] = right / len(sheets)
    return scores


MODES = ("none", "compress once", "random", "chosen")


def main(first: int, count: int) -> None:
    rows = [one_world(seed, MODES) for seed in range(first, first + count)]
    for mode in MODES:
        print(f"{mode:14} solved {statistics.fmean(r[mode] for r in rows):.3f} of the hidden tasks")
    for a, b in (("chosen", "random"), ("chosen", "compress once"), ("random", "compress once"), ("compress once", "none")):
        gaps = [r[a] - r[b] for r in rows]
        error = statistics.stdev(gaps) / len(gaps) ** 0.5
        better, worse = sum(g > 0 for g in gaps), sum(g < 0 for g in gaps)
        print(f"{a} - {b}: {statistics.fmean(gaps):+.3f} +- {2 * error:.3f}; better in {better}, worse in {worse} of {len(gaps)} worlds")


if __name__ == "__main__":
    main(int(sys.argv[1]), int(sys.argv[2]))
