"""The Critic: says how likely an answer is wrong, before the world does.

It looks for reasons not to believe: a program too long for the little it explains, other programs
that fit as well, no question survived. How much each reason counts it learns from verdicts, and
from programs that a question refuted.
"""

from __future__ import annotations

import json
import math
import random
from collections import Counter
from collections.abc import Mapping, Sequence
from pathlib import Path

from world.language import write
from world.pack.load import SHOWN
from world.session.halves import Answer, Doubt, Result, View

from ..explorer.weighing import Weighing, bits

COUNTED = ("mod", "div", "if", "loop", "prod", "sum", "mul")
# answers met by the way have no forecast, and a survived question changes what the rest means
KINDS = ("by_the_way", "unasked", "asked")
SIGNS = 16 + len(COUNTED)


def variety(terms: Sequence[int]) -> float:
    """How much the terms tell by differing from each other, in bits; long repeats tell little."""
    count, n = Counter(terms), len(terms)
    return -sum(k * math.log2(k / n) for k in count.values())


class Critic:
    def __init__(self, memory: Path | None, seed: int) -> None:
        self._rng = random.Random(f"critic:{seed}")
        stored = {}
        if memory is not None and (memory / "critic.json").is_file():
            stored = json.loads((memory / "critic.json").read_text(encoding="utf-8"))
        weights = stored.get("weighing", {})
        self._weighing = {kind: Weighing(weights.get(kind, {}), SIGNS) for kind in KINDS}
        self._answers: list[int] = stored.get("answers", [0, 0])  # judged so far, and wrong ones
        self._told: dict[str, tuple[float, float]] = {}
        # sequence -> program -> what was seen of it, with its kind
        self._seen: dict[str, dict[str, list[tuple[str, list[float]]]]] = {}

    def criticise(
        self,
        answers: Sequence[Answer],
        views: Mapping[str, View],
        forecasts: Mapping[str, float],
    ) -> list[Doubt]:
        count, wrong = self._answers
        usual, doubts = (wrong + 1) / (count + 2), []
        for answer in answers:
            view, text = views[answer.id], write(answer.program)
            signs = self._signs(answer, text, view, forecasts.get(answer.id, 0.05))
            kind = KINDS[0] if answer.by_the_way else KINDS[1 + bool(view.asked)]
            states = self._seen.setdefault(answer.id, {}).setdefault(text, [])
            if (kind, signs) not in states:
                states.append((kind, signs))
            chance = 1 - self._weighing[kind].chance(signs)
            doubts.append(Doubt(answer.id, chance, doubted=chance > usual))
        return doubts

    def _signs(self, answer: Answer, text: str, view: View, forecast: float) -> list[float]:
        shown = view.terms[:SHOWN]
        if view.id not in self._told:
            self._told[view.id] = min(bits(shown), 150.0), variety(shown)
        told, varied = self._told[view.id]
        least, survived = min(told, varied), len(view.asked)
        words = Counter(text.replace("(", " ").replace(")", " ").split())
        jumps = 0.0
        for place, term in view.asked.items():
            before = view.asked.get(place - 1, shown[-1])
            jumps += math.log2(1 + abs(term - before))
        return [
            1.0,
            float(survived > 0),
            float(survived > 1),
            float(survived > 2),
            told / 30,
            answer.size / 10,
            (2.5 * answer.size - told) / 30,
            least / 10,
            (2.5 * answer.size - least) / 30,
            float(words["a"] > 0),
            len(set(shown)) / SHOWN,
            forecast,
            min(answer.rivals, 8) / 8,
            float(answer.rivals == 0),
            survived * least / 30,
            jumps / 10,
            *(words[name] / 3 for name in COUNTED),
        ]

    def learn(self, results: Sequence[Result]) -> None:
        """A program that was given up had been refuted by a term, so its case is clear as well."""
        final = {
            r.view.id: (write(r.answer.program), r.verdict == "match")
            for r in results
            if r.answer.program is not None and r.verdict is not None
        }
        lessons: dict[str, list] = {kind: [] for kind in KINDS}
        for name, programs in self._seen.items():
            text, right = final.get(name, ("", False))
            for program, states in programs.items():
                for kind, signs in states:
                    lessons[kind].append((signs, right and program == text))
        for kind, weighing in self._weighing.items():
            weighing.learn(lessons[kind], self._rng)
            self._answers[0] += len(lessons[kind])
            self._answers[1] += sum(not right for _, right in lessons[kind])

    def save(self, folder: Path) -> None:
        weights = {kind: weighing.state() for kind, weighing in self._weighing.items()}
        state = {"answers": self._answers, "weighing": weights}
        text = json.dumps(state, sort_keys=True, separators=(",", ":"))
        (folder / "critic.json").write_text(text, encoding="utf-8")
