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
  return one corrected version before submission. Candidates are written as ``lab-submission@1`` files to the
``lab-submissions`` artifact of its workflow run; the lab pulls them read-only. No secret leaves this repository and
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
    for task_id in sorted(tasks):
        if task_id in skip:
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
    LAST_CHOICE.clear()
    if not open_tasks:
        return None
    report = initiative.choose(initiative.satiate(initiative.lab_task_signals(
        open_tasks, records, PROJECT, now, relevance=initiative.goal_relevance("owner-lab-novelty")),
        initiative.history_rows()), now=now)
    winner = report.get("winner")
    if isinstance(winner, str) and winner.startswith("lab:") and winner[4:] in open_tasks:
        LAST_CHOICE.update(report)
        return winner[4:]
    rows = history(records, tasks)
    scored = []
    for task_id in open_tasks:
        mine = own_records(records, task_id)
        expected = float(_predict(rows, tasks, task_id)["expected_fitness"])
        bonus = EXPLORATION * math.sqrt(math.log(len(rows) + 2) / (len(mine) + 1))
        scored.append((expected + bonus, rng.random(), task_id))
    LAST_CHOICE.update({"mode": "fallback", "selection": "outcome_predictor", "reasons": report.get("rejected_reasons")})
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
    """Reverse's self-model forecast for the lab: the outcome predictor's p_validated for this task."""
    tasks = tasks or {}
    return float(_predict(history(records, tasks), tasks, task_id)["p_validated"])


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


def run(out: Path, project_sha: str, count: int, generate: Callable[[str], str], now: datetime,
        fetcher: Callable[[str], bytes | None] = fetch,
        usage: Callable[[], tuple[int, int]] = lambda: (0, 0)) -> list[dict[str, Any]]:
    raw_tasks = fetcher("tasks.json")
    if raw_tasks is None:
        print("lab tasks.json not published yet")
        return []
    tasks = json.loads(raw_tasks)["tasks"]
    raw_ledger = fetcher("evidence.jsonl") or b""
    records = [json.loads(line) for line in raw_ledger.decode().splitlines() if line.strip()]
    rng = random.Random(now.strftime("%Y%m%d%H"))
    written = []
    out.mkdir(parents=True, exist_ok=True)
    written_digests: list[dict[str, str]] = []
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
        source, revised = critique(source, tasks[task_id], generate)
        calls_after, tokens_after = usage()
        cost = {"requests": calls_after - calls_before, "tokens": tokens_after - tokens_before,
                "seconds": round(time.monotonic() - started, 2)}
        digest = hashlib.sha256(source.encode()).hexdigest()
        skipped = {"project": {"id": PROJECT}, "task": {"id": task_id}, "verdict": "pending", "novel": False,
                   "reasons": [], "candidate": {"sha256": digest}}  # steers the next choice to another task
        try:
            ast.parse(source)
        except SyntaxError:
            print(f"{task_id}: syntax error in the model answer; not submitted")
            records.append(skipped)
            lost.add(task_id)
            continue
        if digest in accepted or digest in {d["sha"] for d in written_digests}:
            print(f"{task_id}: known solution; not submitted")
            records.append(skipped)
            lost.add(task_id)
            continue
        document = {"schema": "lab-submission@1", "project": PROJECT, "project_sha": project_sha, "task": task_id,
                    "source": source, "prediction": {"p_accept": forecast(records, task_id, tasks)},
                    "generator": {"kind": "model", "name": "aether-reverse-cognitive", "cost": cost,
                                  **({"recall": recall_mark} if recall_mark else {}),
                                  "critic_revised": revised,
                                  "selection": {key: choice.get(key) for key in ("mode", "selection", "score", "question", "arm")
                                                if choice.get(key) is not None},
                                  "feedback_records": len(own_records(records, task_id)[-FEEDBACK_RECORDS:])}}
        name = f"{now.strftime('%Y%m%dT%H%M%SZ')}-{index:02d}-{digest[:12]}.json"
        (out / name).write_text(json.dumps(document, indent=2) + "\n", encoding="utf-8")
        written.append(document)
        written_digests.append({"sha": digest})
        records.append({"project": {"id": PROJECT}, "task": {"id": task_id}, "verdict": "pending", "novel": False,
                        "reasons": [], "candidate": {"sha256": digest}})  # spread this run over tasks
    return written


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--out", type=Path, required=True)
    parser.add_argument("--project-sha", required=True)
    parser.add_argument("--count", type=int, default=3)
    args = parser.parse_args(argv)
    from aether.llm import gemini_client

    def usage() -> tuple[int, int]:
        return int(gemini_client._CALLS_THIS_PULSE), int(gemini_client._TOKENS_THIS_PULSE)

    written = run(args.out, args.project_sha, max(1, min(args.count, 6)), gemini_client.generate, datetime.now(UTC),
                  usage=usage)
    print(f"{len(written)} submissions written")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
