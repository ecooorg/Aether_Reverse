"""What this half claims about the agent, in numbers that the world can refute (step 04.5).

Written ahead: no session calls it yet. It holds only claims that can be wrong (section 5 of
AUTONOMY_AND_SELF.md in ecooorg/Aether): expected success and expected steps for each family.
Every session some claims meet reality and are corrected by their own errors. It never holds
praise, descriptions or free text.
"""

from __future__ import annotations

import json
import random
from collections.abc import Sequence
from pathlib import Path

RATE = 20  # a claim moves by one part in this many at least, so old experience fades
STEPS_UNKNOWN = 0.0


class SelfModel:
    def __init__(self, memory: Path | None) -> None:
        kept = memory / "self.json" if memory is not None else None
        stored = json.loads(kept.read_text(encoding="utf-8")) if kept and kept.is_file() else {}
        # family -> {"tries": n, "success": expected, "steps": expected}
        self.families: dict[str, dict] = stored.get("families", {})
        self.champion: str = stored.get("champion", "")

    def claim(self, family: str, forecast: float) -> tuple[float, float]:
        """Expected success and steps; the forecast of the Explorer where nothing is known."""
        row = self.families.get(family)
        if row is None:
            return forecast, STEPS_UNKNOWN
        weight = min(row["tries"], RATE) / RATE
        return weight * row["success"] + (1 - weight) * forecast, row["steps"]

    def meet(self, records: Sequence[tuple[str, bool, int]]) -> float:
        """Corrects the claims by (family, solved, steps); returns the mean squared error before."""
        error = 0.0
        for family, solved, steps in records:
            row = self.families.setdefault(family, {"tries": 0, "success": 0.5, "steps": steps})
            error += (row["success"] - solved) ** 2
            row["tries"] += 1
            share = 1 / min(row["tries"], RATE)
            row["success"] += share * (solved - row["success"])
            row["steps"] += share * (steps - row["steps"])
        return error / len(records) if records else 0.0

    def weakest(self, count: int, least: int = 5) -> list[str]:
        """Where a change should look first (step 05.5): families tried often and solved seldom."""
        tried = [(row["success"], -row["tries"], name) for name, row in self.families.items()
                 if row["tries"] >= least]
        return [name for _, _, name in sorted(tried)[:count]]

    def anywhere(self, count: int, seed: int, least: int = 5) -> list[str]:
        """The control of ``weakest``: the same number of places drawn at random."""
        tried = sorted(name for name, row in self.families.items() if row["tries"] >= least)
        return random.Random(f"places:{seed}").sample(tried, min(count, len(tried)))

    def changed(self, champion: str) -> None:
        """A new champion keeps the claims and trusts them less until reality has met them again."""
        if champion != self.champion:
            for row in self.families.values():
                row["tries"] = min(row["tries"], RATE // 4)
            self.champion = champion

    def save(self, folder: Path) -> None:
        state = {"champion": self.champion, "families": self.families}
        text = json.dumps(state, sort_keys=True, separators=(",", ":"))
        (folder / "self.json").write_text(text, encoding="utf-8")
