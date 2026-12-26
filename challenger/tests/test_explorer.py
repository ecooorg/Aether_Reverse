"""The Explorer learns to foretell success and keeps its picture of the Solver."""

import json
import random
from dataclasses import replace
from pathlib import Path

import pytest
from world.baseline import genesis as other
from world.compare.exam import exam
from world.language import read
from world.pack.load import Entry
from world.session.halves import Answer, Goal, Result, View, load
from world.session.run import session
from world.session.tools import Meter, Tools

HERE = Path(__file__).resolve().parents[1]


def entries(count=400, seed=4):
    """Half of the sequences follow short rules, the other half none."""
    rng = random.Random(seed)
    made = []
    for k in range(1, count + 1):
        if k % 2:
            a, b = rng.randint(1, 9), rng.randint(-9, 9)
            terms = tuple(a * n * n + b * n for n in range(30))
        else:
            terms = tuple(rng.randint(-99, 99) for _ in range(30))
        made.append(Entry(f"A{k:06d}", "practice", f"f0{k % 3 + 1}", terms))
    return made


@pytest.fixture
def taught(tmp_path):
    mine = load("reverse", HERE, None, 1)
    plain = load("genesis", Path(other.__file__).parent, None, 1)
    settings = {"number": 1, "budget": 40_000_000, "questions": 0}
    done = session(plain, mine, entries(), goals=200, **settings)
    mine.save(tmp_path)
    return done, tmp_path


def test_forecasts_become_better_than_the_average(taught):
    """Measured as in an exam: on sequences nobody has seen, all of them, solvable or not."""
    _, memory = taught
    unseen = [replace(entry, id=f"A9{entry.id[2:]}") for entry in entries(300, seed=77)]
    skill = {}
    for kind, known in (("empty", None), ("taught", memory)):
        mine = load("reverse", HERE, known, 2)
        plain = load("genesis", Path(other.__file__).parent, None, 1)
        sat = exam(plain, mine, unseen, budget=40_000_000, questions=0)
        assert sat["reference_error"] > 0.15
        skill[kind] = 1 - sat["forecast_error"] / sat["reference_error"]
    assert skill["taught"] > max(0, skill["empty"])


def test_goals_are_new_ones_first(taught):
    first, memory = taught
    mine = load("reverse", HERE, memory, 2)
    plain = load("genesis", Path(other.__file__).parent, None, 1)
    done = session(plain, mine, entries(), number=2, budget=4_000_000, goals=100, questions=0)
    old = {r.goal.id for r in first.results if r.goal}
    solved = {r.view.id for r in first.results if r.verdict == "match"}
    chosen = {r.goal.id for r in done.results if r.goal}
    assert len(chosen) == 100 and not chosen & solved and len(chosen & old) < 50


def test_the_picture_of_the_solver_comes_from_its_answers():
    mine = load("reverse", HERE, None, 1)
    rehearsal = mine._explorer._rehearsal
    rehearsal.watch(read("(if n (add (sum n) (a 1)) (first 0))"))
    rehearsal.watch(read("(mul (sum n) 2)"))
    rehearsal.watch(read("(add n (sum (sum (sum n))))"))
    assert rehearsal.state() == {"minus (a 1)": 1, "over 2": 1}


def test_memory_can_be_read_back(taught, tmp_path):
    _, memory = taught
    copy = tmp_path / "copy"
    copy.mkdir()
    load("reverse", HERE, memory, 3).save(copy)
    for path in memory.glob("*.json"):
        assert json.loads((copy / path.name).read_text()) == json.loads(path.read_text())


def test_without_a_picture_nothing_is_learned_about_the_solver(tmp_path):
    mine = load("reverse", HERE, None, 1, ["picture"])
    plain = load("genesis", Path(other.__file__).parent, None, 1)
    session(plain, mine, entries(), number=1, budget=40_000_000, goals=200, questions=0)
    mine.save(tmp_path)
    assert json.loads((tmp_path / "other_half.json").read_text()) == {"moves": {}}


def test_failing_again_does_not_spoil_forecasts_about_new_sequences():
    mine = load("reverse", HERE, None, 1)
    views = [View(f"A{k}", "f01", tuple(range(k, k + 12))) for k in range(1, 61)]
    results = [Result(v, Goal(v.id, 0.5), Answer(v.id, "n"), "match") for v in views]

    def forecast(some):
        return mine.forecast(some, Tools(Meter(10**9), "explorer", 10**8))

    unseen = View("A99", "f01", tuple(range(99, 111)))
    forecast(views)
    mine.learn(results[:30])
    trusted = forecast([unseen])[0]
    failed = [replace(result, verdict="refuted") for result in results[30:]]
    mine.learn(failed)  # their first try
    before = forecast([unseen])[0]
    for _ in range(20):
        forecast(views[30:])
        mine.learn(failed)
    assert before < trusted
    assert forecast([unseen]) == [before]
    assert forecast(views[30:31])[0] < 0.1


def test_it_learns_to_foretell_doubt():
    """Long rests of doubt follow the signs of a sequence, so they can be learned."""
    mine = load("reverse", HERE, None, 1)
    views = [View(f"A{k}", "f01", tuple(range(k, k + 12)) if k % 2 else (0, 1) * 6)
             for k in range(1, 201)]
    mine.forecast(views, Tools(Meter(10**9), "explorer", 10**8))
    assert set(mine.foretell_doubt()) == {view.id for view in views}
    for _ in range(3):
        mine.learn([
            Result(v, Goal(v.id, 0.5), Answer(v.id, "n", sure=bool(int(v.id[1:]) % 2)), "refuted")
            for v in views
        ])
    mine.forecast(views, Tools(Meter(10**9), "explorer", 10**8))
    told = mine.foretell_doubt()
    assert told["A2"] > told["A3"] + 0.1
