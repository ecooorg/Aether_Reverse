"""The Critic learns from verdicts and refuted programs which answers to doubt."""

import json
import random
from pathlib import Path

import pytest
from world.language import read, size
from world.session.halves import Answer, Goal, Result, View, load

HERE = Path(__file__).resolve().parents[1]
SHORT, LONG = read("(add n n)"), read("(add (mul n (mod n 2)) (add 1 (mul 2 (sub n 2))))")


def case(k, good, asked=None):
    """Good answers are short programs for varied terms, bad ones long programs for poor terms."""
    rng = random.Random(k)
    terms = tuple(rng.randint(0, 900) for _ in range(12)) if good else (0, 1) * 6
    view = View(f"A{k:06d}", "f01", terms, asked or {})
    program = SHORT if good else LONG
    return view, Answer(view.id, program, size(program), rivals=0 if good else 3)


def teach(critic, start=1, count=200):
    pairs = [case(k, k % 4 == 0) for k in range(start, start + count)]
    critic.criticise([a for _, a in pairs], {v.id: v for v, _ in pairs}, {})
    results = [
        Result(v, Goal(v.id, 0.1), a, "match" if int(v.id[1:]) % 4 == 0 else "refuted")
        for v, a in pairs
    ]
    critic.learn(results)


@pytest.fixture
def critic():
    made = load("reverse", HERE, None, 1)._critic
    teach(made)
    return made


def ask(critic, *cases):
    return critic.criticise([a for _, a in cases], {v.id: v for v, _ in cases}, {})


def test_it_doubts_the_right_answers(critic):
    good, bad = ask(critic, case(1000, True), case(1001, False))
    assert good.chance_wrong < 0.3 and bad.chance_wrong > 0.9
    assert bad.doubted and not good.doubted


def test_a_program_that_was_given_up_counts_as_wrong():
    critic = load("reverse", HERE, None, 1)._critic
    view, first = case(4, True)
    ask(critic, (view, first))
    other = Answer(view.id, read("(mul n n)"), 3)
    ask(critic, (view, other))
    critic.learn([Result(view, Goal(view.id, 0.1), other, "match")])
    assert critic._answers == [2, 1]


def test_memory_can_be_read_back(critic, tmp_path):
    critic.save(tmp_path)
    again = critic.__class__(tmp_path, 1)
    cases = [case(k, k % 2 == 0) for k in range(2000, 2010)]
    one, two = (ask(c, *cases) for c in (critic, again))
    assert [d.doubted for d in one] == [d.doubted for d in two]
    assert all(abs(a.chance_wrong - b.chance_wrong) < 1e-4 for a, b in zip(one, two, strict=True))
    assert json.loads((tmp_path / "critic.json").read_text())["answers"] == [200, 150]


def test_without_it_nothing_is_doubted():
    half = load("reverse", HERE, None, 1, ["critic"])
    assert half.criticise([case(1, True)[1]], {}, None) == []
