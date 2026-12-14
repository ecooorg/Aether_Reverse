#!/usr/bin/env python3
"""Aether_Reverse adapter for the shared Aether_Lab proving ground (lab plan phase L3).

Reverse's mechanism for lab tasks: its own Gemini layer (aether.llm.gemini_client, model cascade and per-pulse
budgets) plus outcome feedback: the prompt carries the lab's verdicts on Reverse's earlier candidates for the same
task, so the generator learns from the judge. Candidates are written as ``lab-submission@1`` files to the
``lab-submissions`` branch of this repository; the lab pulls them read-only. No secret leaves this repository and
nothing here executes candidate code.
"""

from __future__ import annotations

import argparse
import ast
import hashlib
import json
import random
import time
import urllib.request
from datetime import UTC, datetime
from pathlib import Path
from typing import Any, Callable

LAB_RAW = "https://raw.githubusercontent.com/ecooorg/Aether_Lab/lab-ledger/"
PROJECT = "aether_reverse"
FEEDBACK_RECORDS = 4
SATURATION = 12


def fetch(name: str) -> bytes | None:
    try:
        with urllib.request.urlopen(LAB_RAW + name, timeout=60) as response:  # noqa: S310 - fixed https host
            return response.read()
    except OSError:
        return None


def own_records(records: list[dict[str, Any]], task_id: str) -> list[dict[str, Any]]:
    return [r for r in records if r["project"]["id"] == PROJECT and r["task"]["id"] == task_id
            and r["verdict"] in ("accepted", "rejected", "failed")]


def choose_task(tasks: dict[str, Any], records: list[dict[str, Any]], rng: random.Random) -> str | None:
    """Fewest own attempts first; a task where Reverse's last SATURATION attempts found nothing new is skipped."""
    open_tasks = []
    for task_id in sorted(tasks):
        mine = own_records(records, task_id)
        recent = mine[-SATURATION:]
        if len(recent) >= SATURATION and not any(r["novel"] for r in recent):
            continue
        open_tasks.append((len(mine), rng.random(), task_id))
    return min(open_tasks)[2] if open_tasks else None


def build_prompt(task_id: str, task: dict[str, Any], records: list[dict[str, Any]], known: list[str]) -> str:
    methods = ", ".join(f"{o}.{a}" for o, a in task["methods"]) or "none"
    if task.get("kind") == "solve":  # correctness task: rules and examples instead of a baseline to speed up
        examples = "; ".join(f"{e['input']} -> {e['output']}" for e in task.get("examples", [])[:3])
        parts = ["You are Aether, a self-improving software system. Solve one problem for a shared proving ground.",
                 f"Task: {task['description']} Write exactly one Python function {task['function']}(values) that is "
                 f"correct on every input. {task['rules']} Examples: {examples}. Return only the Python source.",
                 "Signature:\n" + task["baseline"]]
    else:
        parts = [
            "You are Aether, a self-improving software system. Improve one function for a shared proving ground.",
            f"Task: {task['description']} Write exactly one Python function {task['function']}(values) with exactly the same "
            f"results as the baseline but faster. Allowed identifiers: {', '.join(task['names'])}. Allowed calls: "
            f"{', '.join(task['calls'])} and the methods {methods}. Allowed syntax: {task['syntax']}. No imports, no "
            "helpers, no other names, no comprehensions, no lambda, no arithmetic, no comparisons other than `not in`. "
            "Return only the Python source.",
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


def forecast(records: list[dict[str, Any]], task_id: str) -> float:
    """Reverse's own acceptance forecast for the lab's self-model probe: Laplace rate of its judged records here."""
    judged = [r for r in own_records(records, task_id) if r["verdict"] in ("accepted", "rejected")]
    return round((1 + sum(r["verdict"] == "accepted" for r in judged)) / (2 + len(judged)), 4)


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
    for index in range(count):
        task_id = choose_task(tasks, records, rng)
        if task_id is None:
            print("every task is saturated for Reverse; idle")
            break
        accepted = sorted({r["candidate"]["sha256"] for r in records if r["task"]["id"] == task_id and r["verdict"] == "accepted"})
        known = [s.decode() for s in (fetcher(f"candidates/{task_id}/{d}.py") for d in accepted[:4]) if s]
        calls_before, tokens_before = usage()
        started = time.monotonic()
        source = clean(generate(build_prompt(task_id, tasks[task_id], records, known)))
        calls_after, tokens_after = usage()
        cost = {"requests": calls_after - calls_before, "tokens": tokens_after - tokens_before,
                "seconds": round(time.monotonic() - started, 2)}
        try:
            ast.parse(source)
        except SyntaxError:
            print(f"{task_id}: syntax error in the model answer; not submitted")
            continue
        digest = hashlib.sha256(source.encode()).hexdigest()
        if digest in accepted:
            print(f"{task_id}: known solution; not submitted")
            continue
        document = {"schema": "lab-submission@1", "project": PROJECT, "project_sha": project_sha, "task": task_id,
                    "source": source, "prediction": {"p_accept": forecast(records, task_id)},
                    "generator": {"kind": "model", "name": "aether-reverse-feedback", "cost": cost,
                                  "feedback_records": len(own_records(records, task_id)[-FEEDBACK_RECORDS:])}}
        name = f"{now.strftime('%Y%m%dT%H%M%SZ')}-{index:02d}-{digest[:12]}.json"
        (out / name).write_text(json.dumps(document, indent=2) + "\n", encoding="utf-8")
        written.append(document)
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
