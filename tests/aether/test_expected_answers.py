"""Task choice counts the answers already on their way, and the forecast follows recent verdicts."""

import importlib.util
import random
from pathlib import Path

from aether.core.initiative import expect_answers

SPEC = importlib.util.spec_from_file_location("lab_submit_expect", Path(__file__).parents[2] / "scripts/lab_submit.py")
lab = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(lab)

TASKS = {f"fam{n}_l0": {"kind": "solve", "description": f"Family {n}.", "digest": str(n)} for n in range(4)}


def record(task, verdict, number=0):
    return {"id": f"r{number}", "project": {"id": lab.PROJECT}, "task": {"id": task}, "verdict": verdict, "novel": False,
            "reasons": [], "candidate": {"sha256": str(number)}, "created_at": "2026-12-24T00:00:00Z"}


def test_waiting_and_accepted_answers_lower_the_value_of_another_one():
    signal = {"id": "lab:a", "knowledge_gap": 1.0, "information_gain": 1.0, "novelty": 1.0, "actionability": 1.0}
    fresh, waiting, solved = (expect_answers([signal], sent, done, {"a": 0.5})[0]
                              for sent, done in (({}, {}), ({"a": 1}, {}), ({}, {"a": 1})))
    assert fresh["actionability"] == 0.5 and waiting["actionability"] == 0.25 and solved["actionability"] == 0.1
    assert waiting["novelty"] == 0.5 and solved["novelty"] == 1.0


def test_one_run_spreads_over_the_unsolved_tasks():
    records, picks = [], []
    for step in range(4):
        picks.append(lab.choose_task(TASKS, records, random.Random(step)))
        records.append(lab.pending(picks[-1], str(step)))
    assert sorted(picks) == sorted(TASKS)


def test_the_forecast_follows_recent_verdicts():
    old_bad = [record("fam0_l0", "rejected", n) for n in range(100)]
    now_good = [record("fam0_l0", "accepted", 100 + n) for n in range(30)]
    assert lab.forecast(old_bad + now_good, "fam0_l0", TASKS) > 0.35 > 30 / 130 > lab.forecast(old_bad, "fam0_l0", TASKS)
    assert lab.forecast([], "fam0_l0", TASKS) == 0.5
