"""Reverse's idea generator for the twin experiment: forecast, surprise, question.

Before each candidate Reverse states how likely it thinks a gain is. Lab's verdict is compared with
that forecast. The part of the exam that surprised it most, or that it understands least, becomes the
next question, and the question is the idea. No model takes part here; Genesis uses a different
principle (a population of ideas built from parts).

Added by Claude on 2026-12-25 (not Reverse's own work): attention goes to the parts whose scores do
react to changes, and the question names what was refused and why that may have happened.
"""

from __future__ import annotations

from typing import Any

# files that exist only in a twin that kept an injection; the generator may change them as well
KEPT = {"history": "aether/core/experts.py"}
PLACES = {
    "choice": "scripts/lab_submit.py",
    "history": "scripts/lab_submit.py",
    "archives": "aether/core/outcome_predictor.py",
}
ABOUT = {
    "choice": "which task I choose to work on next",
    "history": "how well I forecast whether my own submission will be accepted",
    "archives": "how well I forecast the outcome of an attempt from the history before it",
}


def surfaces() -> list[tuple[str, tuple[str, ...]]]:
    return [(path, ()) for path in dict.fromkeys([*PLACES.values(), *KEPT.values()])]


def reactivity(belief: dict[str, Any]) -> float:
    """Share of judged changes that moved this part's score at all, up or down (Laplace)."""
    return (belief.get("moved", 0) + 1) / (belief.get("judged", 0) + 2)


def place(name: str, belief: dict[str, Any], sources: dict[str, str]) -> str:
    """The part's usual file, taking turns with a kept injected one."""
    other = KEPT.get(name)
    return other if other in sources and belief["tried"] % 2 else PLACES[name]


def diagnosis(belief: dict[str, Any]) -> str:
    """What the last refusals suggest, in the first person."""
    gain = (belief["last"] or {}).get("gain")
    if gain is None:
        return "Nothing was measured, so the change must first run without errors."
    if gain == 0:
        return (
            "No score moved, so the code I changed is probably never reached or never changes a "
            "result: change something that decides an answer."
        )
    if gain < 0:
        return (
            "It did harm, so I broke something that worked: keep the old behavior where the new "
            "one has no clear evidence."
        )
    return "It moved the right way: go further in the same direction."


def _beliefs(ledger: dict[str, Any]) -> dict[str, dict[str, Any]]:
    beliefs = ledger.setdefault("beliefs", {})
    for name in PLACES:
        beliefs.setdefault(name, {"p": 0.5, "tried": 0, "surprise": 0.0, "last": None})
    return beliefs


def question(name: str, belief: dict[str, Any]) -> str:
    last = belief["last"]
    if last is None:
        return (
            f"I have never tested a change of {ABOUT[name]}. What is the weakest assumption in "
            f"{PLACES[name]}, and what change would test it?"
        )
    seen = (
        f"the exam showed {last['gain']:+.4f}"
        if last.get("gain") is not None
        else "no result came out"
    )
    feeling = (
        "I did not expect that" if belief["surprise"] >= 0.5 else "that is close to what I expected"
    )
    score = belief.get("score")
    weak = f" My score there is {score:.4f}." if score is not None else ""
    return (
        f"Last time I changed {ABOUT[name]} ({last['why']}). I put the chance of a gain at "
        f"{last['p']:.2f} and {seen}; {feeling}.{weak} {diagnosis(belief)} What in {PLACES[name]} "
        "explains this, and what different change would test the explanation?"
    )


def propose(ledger: dict[str, Any], sources: dict[str, str]) -> dict[str, Any]:
    number = ledger.get("number", 0) + 1
    beliefs = _beliefs(ledger)
    open_names = [name for name in PLACES if PLACES[name] in sources]
    if not open_names:
        raise ValueError("the twin has none of the places questions are asked about")

    def curiosity(name: str) -> float:
        belief = beliefs[name]
        return (
            belief["p"] * (1 - belief["p"])
            + belief["surprise"] / 2
            + 1 / (1 + belief["tried"])
            + reactivity(belief) / 2
        )

    name = max(open_names, key=curiosity)
    belief = beliefs[name]
    path = place(name, belief, sources)
    belief["tried"] += 1
    ledger["number"] = number
    idea = {
        "id": f"r{number}",
        "path": path,
        "component": name,
        "forecast": round(belief["p"], 3),
        "surprise": round(belief["surprise"], 3),
        "text": question(name, belief),
    }
    ledger["open"] = {"id": idea["id"], "component": name, "p": belief["p"]}
    return idea


def expect(ledger: dict[str, Any], idea: dict[str, Any]) -> None:
    """Forecast an outside idea too, so its verdict teaches the same beliefs."""
    name = idea["component"]
    ledger["open"] = {"id": idea["id"], "component": name, "p": _beliefs(ledger)[name]["p"]}


def learn(ledger: dict[str, Any], feedback: dict[str, Any]) -> None:
    asked = ledger.get("open")
    if not asked or asked["id"] != feedback.get("idea_id"):
        return
    name = asked["component"]
    belief = _beliefs(ledger)[name]
    row = feedback.get("components", {}).get(name, {})
    gain = row.get("gain")
    happened = 1.0 if gain is not None and gain > 0 else 0.0
    belief["surprise"] = abs(happened - asked["p"])
    if gain is not None:
        belief["judged"] = belief.get("judged", 0) + 1
        belief["moved"] = belief.get("moved", 0) + int(gain != 0)
    if row.get("baseline") is not None:
        belief["score"] = row["baseline"]
    # a moving average keeps the belief away from certainty, so it can always be surprised again
    belief["p"] = min(0.95, max(0.05, 0.7 * belief["p"] + 0.3 * happened))
    belief["last"] = {"p": asked["p"], "gain": gain, "why": str(feedback.get("why", "a small change"))[:160]}
    ledger["open"] = None
