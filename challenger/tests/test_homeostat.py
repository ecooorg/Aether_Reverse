"""The values of the Homeostat react to planted events: a standstill and a run of surprises."""

from __future__ import annotations

import random
from importlib import import_module
from pathlib import Path

# the version under test is the folder this file lies in, champion or challenger
Homeostat = import_module(f"{Path(__file__).parents[1].name}.homeostat").Homeostat


def lived(rates, seed=1):
    """One family, 30 first tries a session, forecast 0.05; ``rates`` is the true success rate."""
    home, rng, seen = Homeostat(None), random.Random(seed), []
    for rate in rates:
        home.watch([("f01", 0.05, rng.random() < rate) for _ in range(30)])
        felt = home.feel(0.5)
        seen.append((home.progress("f01"), felt))
    return home, seen


def test_nothing_new_makes_it_bored_and_shows_no_progress():
    _, seen = lived([0.05] * 30)
    assert sum(progress > 0 for progress, _ in seen) <= 5
    assert seen[-1][1]["boredom"] > 0.6


def test_a_run_of_surprises_shows_as_progress_and_drives_boredom_away():
    _, seen = lived([0.05] * 15 + [0.3] * 6)
    before, after = seen[14][1], seen[-1][1]
    assert max(progress for progress, _ in seen[15:]) > 0.03
    assert after["boredom"] < before["boredom"]
    assert after["curiosity"]["f01"] == 1.0
    assert after["tension"] > before["tension"]  # the forecasts are wrong now


def test_few_tries_show_nothing_and_memory_survives(tmp_path):
    home = Homeostat(None)
    home.watch([("f02", 0.05, True)] * 10)
    assert home.progress("f02") == 0.0
    home.feel(1.0)
    home.save(tmp_path)
    again = Homeostat(tmp_path)
    assert again.families == home.families and again.history == home.history


def test_curiosity_prefers_the_family_that_makes_progress():
    home = Homeostat(None)
    rng = random.Random(1)
    for rate in [0.05] * 15 + [0.3] * 3:
        home.watch(
            [("f01", 0.05, rng.random() < rate) for _ in range(30)]
            + [("f02", 0.05, k == 0) for k in range(20)]
        )
        home.feel(0.5)
    interest = home.interest({"f01", "f02", "f03"})
    assert interest["f01"] == 1.0 > interest["f02"]
    assert interest["f03"] == (interest["f01"] + interest["f02"]) / 2  # never tried: the average
    assert Homeostat(None).interest({"f01"}) == {}
