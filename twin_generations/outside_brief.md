# Ideas wanted for the reverse twin

A copy of an agent is improved one small change at a time. Each change is judged by an exam on tasks nobody sees. Propose up to 3 different ideas that could raise a score, in plain words, no code. One paragraph per idea, starting with the exam part and a colon, for example `choice: try ...`.

## Exam parts and the files an idea may change
- choice: scripts/lab_submit.py
- history: scripts/lab_submit.py
- archives: aether/core/outcome_predictor.py

## Latest scores (original and copy) and recent attempts
```json
{
 "weakest": "choice",
 "latest": {
  "archives": {
   "verdict": "same",
   "gain": 0,
   "baseline": -0.3686,
   "candidate": -0.3686
  },
  "choice": {
   "verdict": "same",
   "gain": 0,
   "baseline": 0.2567,
   "candidate": 0.2567
  },
  "history": {
   "verdict": "same",
   "gain": 0,
   "baseline": -0.1022,
   "candidate": -0.1022
  }
 },
 "recent": [
  {
   "outcome": "rejected",
   "part": "archives",
   "idea": "I have never tested a change of how well I forecast the outcome of an attempt from the history before it. What is the weakest assumption in aether/core/outcome_predictor.py, and what change would test"
  },
  {
   "outcome": "rejected",
   "part": "history",
   "idea": "I have never tested a change of how well I forecast whether my own submission will be accepted. What is the weakest assumption in scripts/lab_submit.py, and what change would test it?"
  },
  {
   "outcome": "no_candidate",
   "part": "choice",
   "idea": "I have never tested a change of which task I choose to work on next. What is the weakest assumption in scripts/lab_submit.py, and what change would test it?"
  }
 ]
}
```

## Code

FILE scripts/lab_submit.py
#!/usr/bin/env python3
"""Aether_Reverse adapter for the shared Aether_Lab proving ground (lab plan phases L3 and L6).

Reverse brings its own cognitive mechanisms to the lab (4.85):
- goal choice with Reverse's outcome predictor (``aether.core.outcome_predictor.predict``: Beta-style shrinkage from task
  to family to global), ranking open tasks by expected novelty plus an exploration bonus;
- its self-model forecast: the predictor's ``p_validated`` is sent as the acceptance forecast;
- recall by analogy: half of the time the prompt shows Reverse's own accepted answers to similar tasks, the other
  half is the control;
- generation with its own Gemini layer (model cascade, per-pulse budgets) and Reflexion-style lessons: the judge's
  verdicts on Reverse's earlier candidates for the task are in the prompt;
- an independent critic pass (the strong cascade) that checks the candidate against the rules and examples and may
  return one corrected version before submission;
- its own memory of what it sent and the lab's published static rules, both checked before a submission is spent.

Candidates are written as ``lab-submission@1`` files to the ``lab-submissions`` artifact of its workflow run; the lab pulls them read-only. No secret leaves this repository and
nothing here executes candidate code.
"""

from __future__ import annotations

import argparse
import ast
import hashlib
import json
import math
import os
import random
import re
import time
from collections import Counter
from datetime import UTC, datetime
from pathlib import Path
from typing import Any, Callable

from aether.core.questions import family

PROJECT = "aether_reverse"
FEEDBACK_RECORDS = 4
SATURATION = 12
PARK_HOURS = 24
EXPLORATION = 0.3
RECALLED = 2
FORECAST_HALF_LIFE = 40
FORECAST_PRIOR = 2.0
WAITING_LIMIT = 3  # unjudged submissions per task; more would be written without having seen any verdict
WIDE_CHOICE = 1 / 6  # share of choices over all open tasks; the others go to tasks Reverse has not solved


def fetch(name: str) -> bytes | None:
    """Read one task/feedback file from the explicitly mounted private Aether-data store.

    Missing configuration, missing files and path escapes fail closed. No public URL fallback exists.
    """
    root = os.environ.get("AETHER_LAB_LEDGER_DIR", "").strip()
    if not root:
        return None
    try:
        base = Path(root).resolve()
        candidate = (base / name).resolve()
        candidate.relative_to(base)
        return candidate.read_bytes() if candidate.is_file() else None
    except (OSError, RuntimeError, ValueError, TypeError):
        return None


def own_records(records: list[dict[str, Any]], task_id: str) -> list[dict[str, Any]]:
    return [r for r in records if r["project"]["id"] == PROJECT and r["task"]["id"] == task_id
            and r["verdict"] in ("accepted", "rejected", "failed")]


def sent_waiting(queue: Path, records: list[dict[str, Any]]) -> list[dict[str, Any]]:
    """Submissions the lab has not judged yet, as ``pending`` records. ``queue`` holds the artifacts of the newest runs,
    the same ones the lab still pulls; verdicts can be a day behind, and 148 of 819 submissions repeated an earlier
    one because only judged work was visible."""
    judged = {(r["task"]["id"], r["candidate"]["sha256"]) for r in records if r["project"]["id"] == PROJECT}
    waiting = {}
    for path in sorted(queue.rglob("*.json")) if queue.is_dir() else []:
        try:
            document = json.loads(path.read_text(encoding="utf-8"))
            key = (str(document["task"]), hashlib.sha256(document["source"].encode()).hexdigest())
        except (OSError, ValueError, KeyError, TypeError, AttributeError):
            continue
        if key not in judged:
            waiting[key] = pending(*key)
    return list(waiting.values())


def pending(task_id: str, digest: str) -> dict[str, Any]:
    return {"project": {"id": PROJECT}, "task": {"id": task_id}, "verdict": "pending", "novel": False, "reasons": [],
            "candidate": {"sha256": digest}}


def policy_problem(source: str, task: dict[str, Any]) -> str | None:
    """The lab's static rules (its published allowlists), checked before a submission is spent. Parses, never runs.

    A task without published allowlists gets only the structural checks."""
    try:
        tree = ast.parse(source)
    except (SyntaxError, ValueError):
        return "syntax error"
    body = [n for n in tree.body if not (isinstance(n, ast.Expr) and isinstance(n.value, ast.Constant)
                                         and isinstance(n.value.value, str))]
    if len(body) != 1 or not isinstance(body[0], ast.FunctionDef) or body[0].name != task["function"]:
        return f"the source must contain exactly one function {task['function']}(values)"
    if len(body[0].args.args) != 1 or body[0].decorator_list:
        return "the function must take exactly one parameter and have no decorators"
    policy = task.get("policy")
    if not policy:
        return None
    nodes = set(policy["nodes"])
    outside = sorted({type(n).__name__ for n in ast.walk(tree)} - nodes)
    if outside:
        return "syntax that is not allowed: " + ", ".join(outside[:5])
    solve, calls = task.get("kind") == "solve", set(task["calls"])
    methods = {tuple(m) for m in task["methods"]}
    assigned = {body[0].args.args[0].arg} | {n.id for n in ast.walk(tree)
                                             if isinstance(n, ast.Name) and isinstance(n.ctx, ast.Store)}
    names = assigned | calls if solve else set(task["names"])
    for node in ast.walk(tree):
        if solve and isinstance(node, ast.Constant) and (
                not (node.value is None or type(node.value) in (int, bool, str))
                or type(node.value) is int and abs(node.value) > 10**6):
            return "only None, booleans and integers up to 1000000 are allowed as constants"
        if isinstance(node, ast.Name) and (node.id not in names or solve and node.id.startswith("_")):
            return f"name {node.id} is not allowed"
        if isinstance(node, ast.Attribute):
            owner = node.value.id if isinstance(node.value, ast.Name) else None
            if owner is None or (node.attr not in policy["attributes"] if solve else (owner, node.attr) not in methods):
                return f"method .{node.attr} is not allowed here"
        if isinstance(node, ast.Call):
            if isinstance(node.func, ast.Name) and node.func.id not in calls:
                return f"call of {node.func.id} is not allowed"
            if not isinstance(node.func, ast.Name | ast.Attribute) or solve and node.keywords:
                return "only plain calls of the listed builtins and methods, without keyword arguments, are allowed"
    return None


def history(records: list[dict[str, Any]], tasks: dict[str, Any]) -> list[dict[str, Any]]:
    """Reverse's judged lab records in the outcome predictor's attempt format (novel candidate = fitness 1)."""
    rows = []
    for r in records:
        if r["project"]["id"] != PROJECT or r["verdict"] not in ("accepted", "rejected", "failed"):
            continue
        task_id = r["task"]["id"]
        rows.append({"status": "test_validated" if r["verdict"] == "accepted" else "rolled_back",
                     "features": {"target": family(task_id, tasks.get(task_id, {})), "metric_id": task_id,
                                  "ops": None, "fitness": 1.0 if r["novel"] else 0.0}})
    return rows


def _predict(rows: list[dict[str, Any]], tasks: dict[str, Any], task_id: str) -> dict[str, Any]:
    from aether.core.outcome_predictor import predict

    return predict(rows, family(task_id, tasks.get(task_id, {})), task_id)


LAST_CHOICE: dict[str, Any] = {}


def _parked(newest: dict[str, Any], now: datetime) -> bool:
    """A saturated task rests for PARK_HOURS after its newest attempt, then gets another try (2026-12-20: before
    that it stayed skipped forever, so Reverse would sooner or later idle with every task saturated). A record with
    no readable time counts as recent."""
    try:
        stamp = datetime.fromisoformat(str(newest["created_at"]).replace("Z", "+00:00"))
    except (KeyError, ValueError):
        return True
    return (now - stamp).total_seconds() < PARK_HOURS * 3600


def _open_tasks(tasks: dict[str, Any], records: list[dict[str, Any]], skip: frozenset[str],
                now: datetime | None = None) -> dict[str, Any]:
    """Offered tasks minus skipped ones and those parked: the last SATURATION attempts found nothing new and the
    newest is less than PARK_HOURS old."""
    now = now or datetime.now(UTC)
    kept = {}
    waiting = Counter(r["task"]["id"] for r in records if r["project"]["id"] == PROJECT and r["verdict"] == "pending")
    for task_id in sorted(tasks):
        if task_id in skip or waiting[task_id] >= WAITING_LIMIT:
            continue
        recent = own_records(records, task_id)[-SATURATION:]
        if len(recent) >= SATURATION and not any(r["novel"] for r in recent) and _parked(recent[-1], now):
            continue
        kept[task_id] = tasks[task_id]
    return kept


def choose_task(tasks: dict[str, Any], records: list[dict[str, Any]], rng: random.Random,
                skip: frozenset[str] = frozenset()) -> str | None:
    """4.105 live initiative: motivation@1 (aether/core/initiative.py) with the owner goal "lab novelty" picks the
    task. Until 4.104 the outcome predictor plus an exploration bonus did; that path remains the fallback when no
    signal is eligible. The report of the last choice is kept in ``LAST_CHOICE`` for the submission."""
    from aether.core import initiative

    now = datetime.now(UTC)
    open_tasks = _open_tasks(tasks, records, skip, now)
    pool = "all"
    if rng.random() >= WIDE_CHOICE:  # 639 attempts on tasks already solved had found 10 novel answers (2026-12-24)
        solved = {r["task"]["id"] for r in records if r["project"]["id"] == PROJECT and r["verdict"] == "accepted"}
        unsolved = {k: v for k, v in open_tasks.items() if k not in solved}
        if unsolved:
            open_tasks, pool = unsolved, "unsolved"
    LAST_CHOICE.clear()
    if not open_tasks:
        return None
    rows = history(records, tasks)
    counts = {verdict: Counter(r["task"]["id"] for r in records if r["project"]["id"] == PROJECT
                               and r["verdict"] == verdict) for verdict in ("pending", "accepted")}
    signals = initiative.satiate(initiative.lab_task_signals(
        open_tasks, records, PROJECT, now, relevance=initiative.goal_relevance("owner-lab-novelty")),
        initiative.history_rows())
    report = initiative.choose(initiative.expect_answers(
        signals, counts["pending"], counts["accepted"],
        {task_id: float(_predict(rows, tasks, task_id)["p_validated"]) for task_id in open_tasks}), now=now)
    winner = report.get("winner")
    if isinstance(winner, str) and winner.startswith("lab:") and winner[4:] in open_tasks:
        LAST_CHOICE.update({**report, "pool": pool})
        return winner[4:]
    scored = []
    for task_id in open_tasks:
        mine = own_records(records, task_id)
        expected = float(_predict(rows, tasks, task_id)["expected_fitness"])
        bonus = EXPLORATION * math.sqrt(math.log(len(rows) + 2) / (len(mine) + 1))
        scored.append((expected + bonus, rng.random(), task_id))
    LAST_CHOICE.update({"mode": "fallback", "selection": "outcome_predictor", "pool": pool,
                        "reasons": report.get("rejected_reasons")})
    return max(scored)[2]


def inquiry(tasks: dict[str, Any], records: list[dict[str, Any]], rng: random.Random,
            skip: frozenset[str] = frozenset()) -> list[tuple[str, dict[str, Any]]]:
    """A probe for one of the newest open questions plus its control (aether/core/questions.py); may be empty.

    The question is drawn, not always the newest, so one whose answer cannot be submitted does not block the rest.
    """
    from aether.core import questions

    open_tasks = _open_tasks(tasks, records, skip)
    waiting = [q for q in questions.questions(records, tasks) if q["status"] == "open"][:10]
    rng.shuffle(waiting)
    for question in waiting:
        probe = questions.probe_task(question, open_tasks, records)
        others = questions.control_tasks(probe, open_tasks, records) if probe else []
        if not others:
            continue
        mark = {"mode": "live", "selection": "question@1"}
        return [(probe, {**mark, "arm": "question", "question": question["id"]}),
                (rng.choice(others), {**mark, "arm": "control"})]
    return []


def _words(task: dict[str, Any]) -> set[str]:
    return set(re.findall(r"[a-z]+", str(task.get("description") or "").lower()))


def similar_solved(task_id: str, tasks: dict[str, Any], records: list[dict[str, Any]]) -> list[tuple[str, str]]:
    """(task, sha256) of Reverse's own newest accepted answer for the solved tasks whose descriptions share the most
    words with this one; other tasks only, nothing from other projects."""
    mine = _words(tasks[task_id])
    newest = {r["task"]["id"]: r["candidate"]["sha256"] for r in records
              if r["project"]["id"] == PROJECT and r["verdict"] == "accepted" and r["task"]["id"] != task_id
              and r["task"]["id"] in tasks and tasks[r["task"]["id"]].get("kind") == tasks[task_id].get("kind")}
    scored = []
    for other, digest in newest.items():
        theirs = _words(tasks[other])
        overlap = len(mine & theirs) / len(mine | theirs) if mine | theirs else 0.0
        if overlap > 0:
            scored.append((-overlap, other, digest))
    return [(other, digest) for _, other, digest in sorted(scored)[:RECALLED]]


def recall(task_id: str, tasks: dict[str, Any], records: list[dict[str, Any]], rng: random.Random,
           fetcher: Callable[[str], bytes | None]) -> tuple[str, dict[str, Any]]:
    """Analogy from Reverse's own experience, with a control arm: a coin decides whether the recalled answers are
    shown, so their effect on the judge's verdicts can be measured. Returns (prompt part, mark); both are empty when
    there is nothing to recall."""
    found = []
    for other, digest in similar_solved(task_id, tasks, records):
        raw = fetcher(f"candidates/{other}/{digest}.py")
        if raw:
            found.append((other, raw.decode()))
    if not found:
        return "", {}
    if rng.random() < 0.5:
        return "", {"arm": "control", "tasks": [other for other, _ in found]}
    shown = "\n".join(f"Task: {tasks[other]['description']}\n{source}" for other, source in found)
    text = ("Your own accepted solutions to related tasks. Reuse an idea only where it fits; this task differs:\n" + shown)
    return text, {"arm": "recall", "tasks": [other for other, _ in found]}


PROPERTY_TEXT = {
    "permutation": "the result must not depend on the order of the values",
    "duplication": "the result must be the same if every value appears twice (values + values)",
    "reversal": "the result must be the same for the reversed list",
}


def properties_text(task: dict[str, Any]) -> str:
    """The lab's declared metamorphic properties (tasks.json, lab 0.11.0); the lab rejects a candidate that breaks one."""
    rules = [PROPERTY_TEXT[p] for p in task.get("properties") or [] if p in PROPERTY_TEXT]
    return f" The judge also checks that {'; '.join(rules)}." if rules else ""


def build_prompt(task_id: str, task: dict[str, Any], records: list[dict[str, Any]], known: list[str]) -> str:
    methods = ", ".join(f"{o}.{a}" for o, a in task["methods"]) or "none"
    if task.get("kind") == "solve":  # correctness task: rules and examples instead of a baseline to speed up
        examples = "; ".join(f"{e['input']} -> {e['output']}" for e in task.get("examples", [])[:3])
        parts = ["You are Aether, a self-improving software system. Solve one problem for a shared proving ground.",
                 f"Task: {task['description']} Write exactly one Python function {task['function']}(values) that is "
                 f"correct on every input. {task['rules']} Examples: {examples}.{properties_text(task)} "
                 "Return only the Python source.",
                 "Signature:\n" + task["baseline"]]
    else:
        parts = [
            "You are Aether, a self-improving software system. Improve one function for a shared proving ground.",
            f"Task: {task['description']} Write exactly one Python function {task['function']}(values) with exactly the same "
            f"results as the baseline but faster. Allowed identifiers: {', '.join(task['names'])}. Allowed calls: "
            f"{', '.join(task['calls'])} and the methods {methods}. Allowed syntax: {task['syntax']}. No imports, no "
            "helpers, no other names, no comprehensions, no lambda, no arithmetic, no comparisons other than `not in`."
            f"{properties_text(task)} Return only the Python source.",
            "Baseline:\n" + task["baseline"],
        ]
    feedback = own_records(records, task_id)[-FEEDBACK_RECORDS:]
    if feedback:
        lines = [f"- {r['verdict']}{' (new)' if r['novel'] else ''}: {'; '.join(r['reasons'][:2]) or 'no reasons'}"
                 for r in feedback]
        parts.append("The judge's verdicts on your previous candidates for this task (learn from them):\n" + "\n".join(lines))
    if known:
        parts.append(f"{len(known)} implementations are already accepted; these earn nothing again:\n" + "\n".join(known[:4]))
    return "\n\n".join(parts)


def clean(text: str) -> str:
    text = text.strip()
    if text.startswith("```"):
        lines = text.splitlines()[1:]
        if lines and lines[-1].strip().startswith("```"):
            lines = lines[:-1]
        text = "\n".join(lines).strip()
    return text + "\n"


def forecast(records: list[dict[str, Any]], task_id: str, tasks: dict[str, Any] | None = None) -> float:
    """Acceptance forecast sent to the lab: Reverse's acceptance rate on this task, shrunk to its family and to all
    tasks, where a verdict counts half after ``FORECAST_HALF_LIFE`` newer ones. The generator, its prompt and the
    rules change, so old verdicts describe another agent: on 855 real records this cut the squared error of the
    later half from 0.144 to 0.122 with the half-life chosen on the earlier half."""
    tasks = tasks or {}
    judged = [r for r in records if r["project"]["id"] == PROJECT and r["verdict"] in ("accepted", "rejected", "failed")]
    here = family(task_id, tasks.get(task_id, {}))
    sums = {"all": [1.0, 2.0], "family": [0.0, 0.0], "task": [0.0, 0.0]}  # weighted accepted, weighted all
    for age, r in enumerate(reversed(judged)):
        weight, hit = 0.5 ** (age / FORECAST_HALF_LIFE), r["verdict"] == "accepted"
        other = r["task"]["id"]
        for name, belongs in (("all", True), ("family", family(other, tasks.get(other, {})) == here),
                              ("task", other == task_id)):
            if belongs:
                sums[name][0] += weight * hit
                sums[name][1] += weight
    p = sums["all"][0] / sums["all"][1]
    for name in ("family", "task"):
        p = (sums[name][0] + FORECAST_PRIOR * p) / (sums[name][1] + FORECAST_PRIOR)
    return round(p, 4)


def critique(source: str, task: dict[str, Any], generate: Callable[..., str]) -> tuple[str, bool]:
    """Independent critic pass on the strong cascade: PASS keeps the candidate, a full function replaces it."""
    examples = "; ".join(f"{e['input']} -> {e['output']}" for e in task.get("examples", [])[:3])
    prompt = ("You are Aether's independent critic. Check this candidate strictly against the task, the rules and the "
              f"examples. Task: {task['description']} Rules: {task.get('rules') or task.get('syntax')} "
              f"Examples: {examples or 'none (must match the baseline exactly)'}.{properties_text(task)}\n"
              f"Candidate:\n{source}\n"
              "If it is correct and follows every rule, answer exactly PASS. Otherwise answer only the corrected complete "
              "Python function.")
    answer = generate(prompt, deep=True).strip()
    if answer.upper().startswith("PASS") or "def " not in answer:
        return source, False
    return clean(answer), True


def improve(source: str, task: dict[str, Any], generate: Callable[..., str]) -> tuple[str, dict[str, Any]]:
    """Critic pass plus the lab's static rules. A critic revision that breaks a rule the original kept is dropped (half
    of the critic's rejected revisions had only added a dict); a source that still breaks one gets a single repair."""
    before = policy_problem(source, task)
    revision, revised = critique(source, task, generate)
    marks: dict[str, Any] = {"critic_revised": revised}
    if revised and policy_problem(revision, task) and not before:
        marks = {"critic_revised": False, "critic_refused": True}
    else:
        source = revision
    problem = policy_problem(source, task)
    if problem:
        marks["repaired"] = True
        source = clean(generate(f"This function breaks a rule of the task: {problem}.\nTask: {task['description']} "
                                f"Rules: {task.get('rules') or task.get('syntax')}\nFunction:\n{source}\n"
                                "Rewrite it so that it keeps every rule and stays correct. Answer only the complete "
                                "Python function."))
    return source, marks


def run(out: Path, project_sha: str, count: int, generate: Callable[[str], str], now: datetime,
        fetcher: Callable[[str], bytes | None] = fetch,
        usage: Callable[[], tuple[int, int]] = lambda: (0, 0), queue: Path | None = None) -> list[dict[str, Any]]:
    raw_tasks = fetcher("tasks.json")
    if raw_tasks is None:
        print("lab tasks.json not published yet")
        return []
    tasks = json.loads(raw_tasks)["tasks"]
    raw_ledger = fetcher("evidence.jsonl") or b""
    records = [json.loads(line) for line in raw_ledger.decode().splitlines() if line.strip()]
    if queue is not None:
        waiting = sent_waiting(queue, records)
        print(f"{len(waiting)} earlier submissions still wait for a verdict")
        records += waiting
    rng = random.Random(now.strftime("%Y%m%d%H"))
    written = []
    out.mkdir(parents=True, exist_ok=True)
    lost: set[str] = set()  # tasks whose answer this run was known or broken: try other tasks
    planned = inquiry(tasks, records, rng)[:count]
    for index in range(2 * count):  # a slot lost to a known or broken answer is retried on another task
        if len(written) >= count:
            break
        if planned:
            task_id, choice = planned.pop(0)
        else:
            task_id = choose_task(tasks, records, rng, frozenset(lost))
            choice = dict(LAST_CHOICE)
        if task_id is None:
            print("every task is saturated for Reverse; idle")
            break
        accepted = sorted({r["candidate"]["sha256"] for r in records if r["task"]["id"] == task_id and r["verdict"] == "accepted"})
        known = [s.decode() for s in (fetcher(f"candidates/{task_id}/{d}.py") for d in accepted[:4]) if s]
        calls_before, tokens_before = usage()
        started = time.monotonic()
        prompt = build_prompt(task_id, tasks[task_id], records, known)
        recalled, recall_mark = recall(task_id, tasks, records, rng, fetcher)
        source = clean(generate(f"{prompt}\n\n{recalled}" if recalled else prompt))
        source, marks = improve(source, tasks[task_id], generate)
        calls_after, tokens_after = usage()
        cost = {"requests": calls_after - calls_before, "tokens": tokens_after - tokens_before,
                "seconds": round(time.monotonic() - started, 2)}
        digest = hashlib.sha256(source.encode()).hexdigest()
        earlier = {r["candidate"]["sha256"] for r in records if r["project"]["id"] == PROJECT and r["task"]["id"] == task_id}
        problem = policy_problem(source, tasks[task_id])
        if problem or digest in accepted or digest in earlier:
            print(f"{task_id}: {problem or 'known or already sent solution'}; not submitted")
            lost.add(task_id)  # another task gets the slot
            continue
        document = {"schema": "lab-submission@1", "project": PROJECT, "project_sha": project_sha, "task": task_id,
                    "source": source, "prediction": {"p_accept": forecast(records, task_id, tasks)},
                    "generator": {"kind": "model", "name": "aether-reverse-cognitive", "cost": cost,
                                  **({"recall": recall_mark} if recall_mark else {}),
                                  **marks,
                                  "selection": {key: choice.get(key) for key in ("mode", "selection", "score", "pool", "question", "arm")
                                                if choice.get(key) is not None},
                                  "feedback_records": len(own_records(records, task_id)[-FEEDBACK_RECORDS:])}}
        name = f"{now.strftime('%Y%m%dT%H%M%SZ')}-{index:02d}-{digest[:12]}.json"
        (out / name).write_text(json.dumps(document, indent=2) + "\n", encoding="utf-8")
        written.append(document)
        records.append(pending(task_id, digest))  # spread this run over tasks
    return written


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--out", type=Path, required=True)
    parser.add_argument("--project-sha", required=True)
    parser.add_argument("--count", type=int, default=3)
    parser.add_argument("--queue", type=Path, default=None, help="submissions of the newest runs, judged or not")
    args = parser.parse_args(argv)
    from aether.llm import gemini_client

    def usage() -> tuple[int, int]:
        return int(gemini_client._CALLS_THIS_PULSE), int(gemini_client._TOKENS_THIS_PULSE)

    written = run(args.out, args.project_sha, max(1, min(args.count, 6)), gemini_client.generate, datetime.now(UTC),
                  usage=usage, queue=args.queue)
    print(f"{len(written)} submissions written")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

END FILE

FILE aether/core/outcome_predictor.py
"""B5/CG-08: shadow outcome predictor for (metric, target) pairs, learned from the attempt archive.

Each archived test-lane attempt carries compact ``features`` (target, metric, exact-ops and wall-time E4 status and
effects, fitness). ``predict`` shrinks per-pair statistics toward per-target and global ones (Beta-style, prior
strength ``PRIOR_STRENGTH``), so a pair with few attempts is judged mostly by its target and by the global rate.
``shadow_report`` ranks the admitted pairs and says whether the model would have chosen differently from the
hypothesis; it is recorded in the attempt details only. It changes no selection, gate or threshold, uses no
randomness and no new dependency, and it is not evidence.
"""
import json
from pathlib import Path

from aether.core.evolution_fitness import candidate_fitness

ROOT = Path(__file__).resolve().parents[2]
STATE = ROOT / "aether" / "state" / "test_evolution_trial.json"
PRIOR_STRENGTH = 2.0
MIN_SCORED = 20
MODE = "shadow"
SELECTION_MIN_TARGETS = 3
SELECTION_TOP_K = 2


def attempt_features(record):
    """Compact features of one archived attempt record (the state file's top-level record), or None."""
    if not isinstance(record, dict):
        return None
    result = record.get("result") if isinstance(record.get("result"), dict) else {}
    details = result.get("details") if isinstance(result.get("details"), dict) else {}
    shadow = details.get("e4_shadow") if isinstance(details.get("e4_shadow"), dict) else {}
    target = record.get("target") or details.get("target")
    if not target:
        return None
    ops = shadow.get("ops") if isinstance(shadow.get("ops"), dict) else {}
    ops_m = ops.get("measurements") if isinstance(ops.get("measurements"), dict) else {}
    wall = shadow.get("measurements") if isinstance(shadow.get("measurements"), dict) else {}
    return {
        "target": str(target), "metric_id": shadow.get("metric_id"),
        "ops": ops.get("status"), "ops_effect": ops_m.get("effect"),
        "e4": shadow.get("status"), "e4_effect": wall.get("effect"),
        "fitness": candidate_fitness(details)["score"],
        "lineage": bool((record.get("lineage") or {}).get("advanced")) if isinstance(record.get("lineage"), dict) else False,
    }


def load_history(path=STATE):
    """Archived attempts with features, including the latest record that is not in ``attempt_history`` yet."""
    try:
        record = json.loads(Path(path).read_text(encoding="utf-8"))
    except (OSError, ValueError):
        return []
    if not isinstance(record, dict):
        return []
    history = [item for item in record.get("attempt_history", []) if isinstance(item, dict)]
    known = {(item.get("attempt_count"), item.get("workflow_run_id")) for item in history}
    if (record.get("attempt_count"), record.get("workflow_run_id")) not in known:
        history.append({"attempt_count": record.get("attempt_count"), "status": record.get("status"),
                        "workflow_run_id": record.get("workflow_run_id"), "features": attempt_features(record)})
    return history


def _shrunk(successes, total, parent):
    return (successes + PRIOR_STRENGTH * parent) / (total + PRIOR_STRENGTH)


def predict(history, target, metric_id):
    """Smoothed estimates for one pair: P(test_validated), P(exact-ops E4) and expected fitness."""
    history = [item for item in history if isinstance(item, dict)]
    validated = lambda item: 1.0 if item.get("status") == "test_validated" else 0.0
    rows = [item for item in history if isinstance(item.get("features"), dict)]
    total = len(history)
    global_validated = (sum(validated(item) for item in history) + 1.0) / (total + 2.0)
    by_target = [item for item in rows if item["features"].get("target") == target]
    by_pair = [item for item in by_target if item["features"].get("metric_id") == metric_id]
    result = {"pair_n": len(by_pair), "target_n": len(by_target), "history_n": total}
    for name, getter, prior in (
        ("p_validated", validated, global_validated),
        ("p_ops_e4", lambda item: 1.0 if item["features"].get("ops") == "e4_produced" else 0.0, 0.05),
        ("expected_fitness", lambda item: float(item["features"].get("fitness") or 0.0), 0.2),
    ):
        level_target = _shrunk(sum(getter(item) for item in by_target), len(by_target), prior)
        level_pair = _shrunk(sum(getter(item) for item in by_pair), len(by_pair), level_target)
        result[name] = round(level_pair, 4)
    result["basis"] = "pair" if by_pair else "target" if by_target else "global"
    return result


EXPLORATION = 0.25


def rank_pairs(history, pairs):
    """Pairs (``{metric: [targets]}``) ordered by expected fitness plus an exploration bonus, then name.

    4.105: fitness alone kept choosing the best-known pair, so one target took 177 of 183 attempts while every
    other target stayed unmeasured. The bonus ``EXPLORATION / sqrt(1 + target_n)`` gives a rarely tried target a
    fair chance; with growing history it fades and fitness decides again. Ties: exact-ops odds, validation odds."""
    scored = []
    for metric_id, targets in sorted((pairs or {}).items()):
        for target in sorted(targets):
            row = {"metric_id": metric_id, "target": target, **predict(history, target, metric_id)}
            row["exploration_bonus"] = round(EXPLORATION / (1.0 + row["target_n"]) ** 0.5, 4)
            row["score"] = round(row["expected_fitness"] + row["exploration_bonus"], 4)
            scored.append(row)
    scored.sort(key=lambda row: (-row["score"], -row["p_ops_e4"], -row["p_validated"],
                                 row["metric_id"], row["target"]))
    return scored


def walk_forward(history):
    """EV-11: score the predictor on the archive itself, each attempt predicted from the attempts before it.

    Compares the Brier score of ``p_validated`` with the previous global validation rate and the mean absolute
    error of ``expected_fitness`` with the previous mean fitness. Only attempts with features are scored. The
    result is data for a human decision on enabling the predictor; ``better_than_base`` needs at least
    ``MIN_SCORED`` scored attempts and both errors below the baseline.
    """
    history = [item for item in history if isinstance(item, dict)]
    model_brier = base_brier = model_mae = base_mae = 0.0
    scored = 0
    for index, item in enumerate(history):
        features = item.get("features")
        if not isinstance(features, dict) or index == 0:
            continue
        before = history[:index]
        actual = 1.0 if item.get("status") == "test_validated" else 0.0
        base_rate = (sum(1 for row in before if row.get("status") == "test_validated") + 1.0) / (len(before) + 2.0)
        prediction = predict(before, features.get("target"), features.get("metric_id"))
        fits = [float(row["features"].get("fitness") or 0.0) for row in before if isinstance(row.get("features"), dict)]
        base_fit = sum(fits) / len(fits) if fits else 0.2
        fitness = float(features.get("fitness") or 0.0)
        model_brier += (prediction["p_validated"] - actual) ** 2
        base_brier += (base_rate - actual) ** 2
        model_mae += abs(prediction["expected_fitness"] - fitness)
        base_mae += abs(base_fit - fitness)
        scored += 1
    if not scored:
        return {"scored": 0, "better_than_base": False}
    return {"scored": scored, "brier_model": round(model_brier / scored, 4), "brier_base": round(base_brier / scored, 4),
            "fitness_mae_model": round(model_mae / scored, 4), "fitness_mae_base": round(base_mae / scored, 4),
            "better_than_base": scored >= MIN_SCORED and model_brier < base_brier and model_mae < base_mae}


def shadow_report(history, pairs, metric_id, target):
    """Shadow comparison of the hypothesis' pair with the predictor's ranking; never changes the choice."""
    ranking = rank_pairs(history, pairs)
    chosen = next((index for index, row in enumerate(ranking)
                   if row["metric_id"] == metric_id and row["target"] == target), None)
    top = ranking[0] if ranking else None
    return {"mode": MODE, "evolution_authority": False, "history_n": len(history), "pair_count": len(ranking),
            "calibration": walk_forward(history),
            "chosen_rank": chosen, "top": top,
            "would_change_choice": bool(top and chosen is not None and chosen != 0
                                        and (top["metric_id"], top["target"]) != (metric_id, target)),
            "chosen": ranking[chosen] if chosen is not None else None}


def select_pairs(history, pairs, top_k=SELECTION_TOP_K):
    """EV-11 test-lane selection: keep only the ``top_k`` best-ranked pairs, and only when the calibration gate holds.

    The gate is the one the owner agreed on: at least ``MIN_SCORED`` scored attempts, ``better_than_base``, and the
    scored history covers at least ``SELECTION_MIN_TARGETS`` targets. The result is a subset of ``pairs``; it never
    adds a pair, loosens a gate or touches production (the caller applies it in the test lane only). Returns
    ``(pairs, info)``; when the gate does not hold, ``pairs`` is returned unchanged and ``info['applied']`` is False.
    """
    history = [item for item in history if isinstance(item, dict)]
    calibration = walk_forward(history)
    targets = {item["features"].get("target") for item in history
               if isinstance(item.get("features"), dict) and item["features"].get("target")}
    info = {"mode": "test_lane_selection", "applied": False, "calibration": calibration, "targets_seen": len(targets),
            "evolution_authority": False}
    if not calibration.get("better_than_base") or len(targets) < SELECTION_MIN_TARGETS:
        info["reason"] = "calibration_gate_not_met"
        return pairs, info
    ranking = rank_pairs(history, pairs)[:max(1, int(top_k))]
    if not ranking:
        info["reason"] = "no_ranked_pair"
        return pairs, info
    chosen = {}
    for row in ranking:
        chosen.setdefault(row["metric_id"], []).append(row["target"])
    info.update({"applied": True, "kept": [{"metric_id": row["metric_id"], "target": row["target"],
                                            "expected_fitness": row["expected_fitness"]} for row in ranking],
                 "offered_before": sum(len(items) for items in (pairs or {}).values())})
    return {metric: sorted(items) for metric, items in sorted(chosen.items())}, info

END FILE
