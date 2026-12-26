"""Rehearsal: a quick try of a goal, as the Solver would do it, with a small budget."""

from __future__ import annotations

from collections import Counter
from collections.abc import Sequence
from dataclasses import dataclass

from world.language import Program, engine, size, write
from world.pack.load import SHOWN
from world.session.halves import View
from world.session.tools import Tools

TABLE_SHARE = 0.25
MOST_PROGRAMS = 200_000
SMALL = 3
TERMS: tuple[Program, ...] = (
    ("a", 1),
    ("a", 2),
    ("add", ("a", 1), ("a", 2)),
    ("sub", ("a", 1), ("a", 2)),
    ("mul", 2, ("a", 1)),
    ("mul", "n", ("a", 1)),
)
UNDONE = {"add": "minus", "sub": "plus", "mul": "over", "div": "times"}
STRENGTH = 30.0


@dataclass(frozen=True)
class Seen:
    price: int | None  # size of the shortest program that fitted, or None
    second: int | None
    reach: int  # how many first terms some short program has in common


class Rehearsal:
    """``watched`` counts the moves that can be read from confirmed answers of the Solver."""

    def __init__(self, watched: dict[str, int]) -> None:
        self._watched = Counter(watched)

    def watch(self, program: Program) -> None:
        """Reads the outermost move of an answer: a small part added, multiplied and so on."""
        while (
            isinstance(program, tuple)
            and program[0] == "if"
            and program[-1]
            in (
                ("first", 0),
                ("first", 1),
            )
        ):
            program = program[2]
        if isinstance(program, tuple) and program[0] in UNDONE and size(program[2]) <= SMALL:
            self._watched[f"{UNDONE[program[0]]} {write(program[2])}"] += 1

    def _plans(self, table: engine.Table) -> tuple[list[Program], list[engine.Plan], list[int]]:
        operands: list[Program] = []
        for entry in range(table.count):
            if table.cost(entry) > SMALL:
                break
            if table.program(entry) != 0:
                operands.append(table.program(entry))
        operands += TERMS
        prices = [size(p) + 1 for p in operands]
        texts = [write(p) for p in operands]
        belief = {
            (kind, k): self._watched[f"{kind} {texts[k]}"] + STRENGTH * 2.0 ** -prices[k]
            for k in range(len(operands))
            for kind in engine.MOVES
        }
        singles = sorted(belief, key=lambda m: (-belief[m], m[1], m[0]))
        best = singles[:40]
        pairs = sorted(
            ((a, b) for a in best for b in best), key=lambda p: (-belief[p[0]] * belief[p[1]], p)
        )
        return operands, [(move,) for move in singles] + pairs, prices

    def look(self, views: Sequence[View], tools: Tools) -> dict[str, Seen]:
        if not views:
            return {}
        starts = [view.terms[:SHOWN] for view in views]
        budget = int(tools.limit * TABLE_SHARE)
        with tools.table(starts, budget=budget, most=MOST_PROGRAMS, per_sequence=2) as table:
            operands, plans, prices = self._plans(table)
            finds, _ = tools.simplify(table, starts, operands, plans, prices=prices, keep=2)
            seen = {}
            for k, view in enumerate(views):
                sizes = [table.cost(entry) for entry in table.hits[k]]
                sizes += [find.price + 3 * find.first for find in finds[k]]
                sizes = [*sorted(sizes), None, None]
                seen[view.id] = Seen(sizes[0], sizes[1], table.reach[k])
        return seen

    def state(self) -> dict[str, int]:
        return dict(sorted(self._watched.items()))
