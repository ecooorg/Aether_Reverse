"""Run the rewrite rules over every task: check the reference and the original, then measure each result.

Runs only the code in this folder. Needs numpy, ruff and bandit.
"""

from __future__ import annotations

import ast
import gc
import json
import os
import sqlite3
import subprocess
import sys
import tempfile
import time
from pathlib import Path
from unittest import mock

from rewrite import improve
from tasks import TASKS, Task


def load(task: Task, source: str):
    space: dict = {}
    exec(compile(source, task.name, "exec"), space)  # noqa: S102 - our own code, see the module docstring
    return space[task.function]


def users() -> sqlite3.Connection:
    db = sqlite3.connect(":memory:")
    db.execute("CREATE TABLE users (id INTEGER, username TEXT)")
    db.executemany("INSERT INTO users VALUES (?, ?)", [(1, "ann"), (2, "bob")])
    return db


def log_file() -> str:
    path = Path(tempfile.gettempdir()) / "codebench.log"
    path.write_text("ok\nERROR one\nERROR two\n", encoding="utf-8")
    return str(path)


POINTS = ([[float(j % 7) for j in range(64)] for _ in range(4000)], [[float(j % 5) for j in range(64)] for _ in range(4000)])


def correct(task: Task, source: str) -> bool:
    try:
        made = load(task, source)
        want = load(task, task.reference)
        if task.kind == "membership":
            cases = [([1, 2, 2, 3, 4], [2, 4, 4, 6]), ([], [1]), ([1, 2], []), ([5, 5, 1], [1, 5])]
            return all(made(a, b) == want(a, b) for a, b in cases)
        if task.kind == "cleanup":
            return all(
                made(u, m, h) == want(u, m, h) for u in ("VIP", "REGULAR", "GUEST") for m in (-1, 0, 500, 1000, 1500) for h in (True, False)
            )
        if task.kind == "security":
            ok = all(made(users(), name) == want(users(), name) for name in ("ann", "bob", "nobody"))
            with mock.patch("subprocess.check_output", return_value=b"pong"):
                return ok and load_named(source, "ping")("host") == "pong"
        if task.kind == "resources":
            return made(log_file(), "ERROR") == 2 and made(log_file(), "none") == 0
        if task.kind == "vectorize":
            a, b = POINTS[0][:20], POINTS[1][:20]
            return all(abs(x - y) < 1e-9 for x, y in zip(made(a, b), want(a, b), strict=True))
        if task.function == "scale":
            return made([1, 2, 4]) == [0.25, 0.5, 1.0] and made([]) == []
        return [made(n) for n in range(1, 12)] == [want(n) for n in range(1, 12)]
    except Exception:
        return False


def load_named(source: str, name: str):
    space: dict = {}
    exec(compile(source, name, "exec"), space)  # noqa: S102
    return space[name]


def seconds(call) -> float:
    best = float("inf")
    for _ in range(3):
        started = time.perf_counter()
        call()
        best = min(best, time.perf_counter() - started)
    return best


def findings(source: str, tool: str) -> int:
    with tempfile.TemporaryDirectory() as folder:
        path = Path(folder) / "solution.py"
        path.write_text(source, encoding="utf-8")
        if tool == "ruff":
            command = ["ruff", "check", "--isolated", "--output-format", "json", str(path)]
            return len(json.loads(subprocess.run(command, capture_output=True, text=True).stdout or "[]"))
        command = ["bandit", "-q", "-f", "json", str(path)]
        found = json.loads(subprocess.run(command, capture_output=True, text=True).stdout)["results"]
        return sum(row["test_id"] in {"B105", "B602", "B605", "B608"} for row in found)


def depth(source: str) -> int:
    def walk(node: ast.AST) -> int:
        inner = max((walk(child) for child in ast.iter_child_nodes(node)), default=0)
        return inner + isinstance(node, ast.If | ast.For)

    return walk(ast.parse(source))


def cost(task: Task, source: str) -> float:
    """The number to bring down."""
    if task.kind == "cleanup":
        return findings(source, "ruff") * 100 + depth(source)
    if task.kind == "security":
        return findings(source, "bandit")
    made = load(task, source)
    if task.kind == "resources":
        gc.collect()  # files left open by an earlier task must not be counted here
        path, kept, before = log_file(), [], len(os.listdir("/proc/self/fd"))
        for _ in range(30):
            try:
                made(path, "CRASH")
            except ValueError as error:
                kept.append(error)  # a kept traceback keeps an unclosed file open
        return len(os.listdir("/proc/self/fd")) - before
    if task.kind == "membership":
        a, b = list(range(4000)), list(range(2000, 6000))
        return seconds(lambda: made(a, b))
    if task.kind == "vectorize":
        return seconds(lambda: made(*POINTS))
    if task.function == "scale":
        data = list(range(1, 3000))
        return seconds(lambda: made(data))
    return seconds(lambda: made(22))


# how far the number must fall to count as improved
def improved(task: Task, before: float, after: float) -> bool:
    if task.kind == "cleanup":
        return after < 100 and after < before
    if task.kind in ("security", "resources"):
        return after == 0 and before > 0
    return after * (2 if task.kind == "vectorize" else 5) <= before


def main() -> int:
    rows, unfair = [], []
    for task in TASKS:
        base = cost(task, task.source)
        if not (correct(task, task.source) and correct(task, task.reference) and improved(task, base, cost(task, task.reference))):
            unfair.append(f"{task.kind}/{task.name}")
            continue

        def check(made: str, task: Task = task, base: float = base) -> bool:
            limit = base * 1.3 if task.kind not in ("cleanup", "security", "resources") else base
            return correct(task, made) and cost(task, made) <= limit

        made, kept, refused = improve(task.source, check)
        after = cost(task, made)
        state = "improved" if improved(task, base, after) else "partly" if after < base and kept else "unchanged"
        rows.append((task.kind, task.name, state, kept, refused))
    for kind, name, state, kept, refused in rows:
        print(f"{kind:24} {name:26} {state:10} kept={','.join(kept) or '-'} refused={','.join(refused) or '-'}")
    total = {state: sum(row[2] == state for row in rows) for state in ("improved", "partly", "unchanged")}
    print(total, "broke before the check:", sum(bool(row[4]) for row in rows), "unfair tasks:", unfair)
    return 0


if __name__ == "__main__":
    sys.dont_write_bytecode = True
    raise SystemExit(main())
