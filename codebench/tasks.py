"""Small code-improvement tasks. Every task has a slow or faulty source and a reference solution.

The variants were written after rewrite.py was committed, without changing its rules.
"""

from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True)
class Task:
    kind: str
    name: str
    function: str
    source: str
    reference: str


def _renamed(task: Task, name: str, words: dict[str, str]) -> Task:
    source, reference, function = task.source, task.reference, task.function
    for old, new in words.items():
        source, reference = source.replace(old, new), reference.replace(old, new)
        function = function.replace(old, new)
    return Task(task.kind, name, function, source, reference)


COMMON = Task(
    "membership",
    "example",
    "common",
    """
def common(list_a, list_b):
    result = []
    for item in list_a:
        if item in list_b and item not in result:
            result.append(item)
    return result
""",
    """
def common(list_a, list_b):
    other, seen, result = set(list_b), set(), []
    for item in list_a:
        if item in other and item not in seen:
            seen.add(item)
            result.append(item)
    return result
""",
)

MEMBERSHIP = [
    COMMON,
    _renamed(COMMON, "renamed", {"list_a": "wanted", "list_b": "stock", "result": "found", "item": "code"}),
    Task(
        "membership",
        "continue",
        "common",
        """
def common(list_a, list_b):
    result = []
    for item in list_a:
        if item not in list_b:
            continue
        if item not in result:
            result.append(item)
    return result
""",
        COMMON.reference,
    ),
    Task(
        "membership",
        "local list",
        "common",
        """
def common(list_a, list_b):
    allowed = [x for x in list_b]
    result = []
    for item in list_a:
        if item in allowed and item not in result:
            result.append(item)
    return result
""",
        COMMON.reference,
    ),
]

DISCOUNT = Task(
    "cleanup",
    "example",
    "discount",
    """
import os
import sys

def discount(user_type, amount, holiday):
    unused_flag = True
    value = 0.0
    if amount > 0:
        if user_type == "VIP":
            if amount > 1000:
                if holiday == True:
                    value = 0.25
                else:
                    value = 0.20
            else:
                value = 0.15
        else:
            if user_type == "REGULAR":
                if amount > 1000:
                    value = 0.10
                else:
                    value = 0.05
            else:
                value = 0.0
    else:
        return 0.0
    return value
""",
    """
def discount(user_type, amount, holiday):
    if amount <= 0:
        return 0.0
    if user_type == "VIP":
        if amount <= 1000:
            return 0.15
        return 0.25 if holiday else 0.20
    if user_type == "REGULAR":
        return 0.10 if amount > 1000 else 0.05
    return 0.0
""",
)

CLEANUP = [
    DISCOUNT,
    _renamed(DISCOUNT, "renamed", {"user_type": "role", "amount": "total", "holiday": "festive", "value": "rate"}),
    Task(
        "cleanup",
        "from-import",
        "discount",
        DISCOUNT.source.replace("import os\nimport sys", "from os import path\nimport sys"),
        DISCOUNT.reference,
    ),
    Task(
        "cleanup",
        "unused list",
        "discount",
        DISCOUNT.source.replace("unused_flag = True", "unused_rows = []"),
        DISCOUNT.reference,
    ),
]

LOOKUP = Task(
    "security",
    "example",
    "find_user",
    """
import sqlite3
import subprocess

API_SECRET_KEY = "sk-test-0000000000000000"

def find_user(db, username):
    cursor = db.cursor()
    query = f"SELECT id FROM users WHERE username = '{username}'"
    cursor.execute(query)
    return cursor.fetchall()

def ping(host):
    return subprocess.check_output(f"ping -c 1 {host}", shell=True).decode()
""",
    """
import os
import sqlite3
import subprocess

API_SECRET_KEY = os.environ.get("API_SECRET_KEY")

def find_user(db, username):
    cursor = db.cursor()
    cursor.execute("SELECT id FROM users WHERE username = ?", (username,))
    return cursor.fetchall()

def ping(host):
    return subprocess.check_output(["ping", "-c", "1", host], shell=False).decode()
""",
)
_QUERY = '''f"SELECT id FROM users WHERE username = '{username}'"'''

SECURITY = [
    LOOKUP,
    _renamed(LOOKUP, "renamed", {"API_SECRET_KEY": "BILLING_TOKEN", "cursor = ": "cur = ", "cursor.": "cur.", "query": "sql"}),
    Task(
        "security",
        "concatenation",
        "find_user",
        LOOKUP.source.replace(_QUERY, '''"SELECT id FROM users WHERE username = '" + username + "'"'''),
        LOOKUP.reference,
    ),
    Task(
        "security",
        "format()",
        "find_user",
        LOOKUP.source.replace(_QUERY, """"SELECT id FROM users WHERE username = '{}'".format(username)"""),
        LOOKUP.reference,
    ),
]

LOG = Task(
    "resources",
    "example",
    "count",
    """
def count(filepath, keyword):
    f = open(filepath, encoding="utf-8")
    hits = 0
    for line in f:
        if keyword == "CRASH":
            raise ValueError("simulated")
        if keyword in line:
            hits += 1
    f.close()
    return hits
""",
    """
def count(filepath, keyword):
    hits = 0
    with open(filepath, encoding="utf-8") as f:
        for line in f:
            if keyword == "CRASH":
                raise ValueError("simulated")
            if keyword in line:
                hits += 1
    return hits
""",
)

RESOURCES = [
    LOG,
    _renamed(
        LOG,
        "renamed",
        {
            "filepath": "path",
            "keyword": "needle",
            "hits": "total",
            "f = open": "log = open",
            "in f:": "in log:",
            "as f:": "as log:",
            "f.close": "log.close",
        },
    ),
    Task(
        "resources",
        "return in loop",
        "count",
        LOG.source.replace("            hits += 1\n", "            hits += 1\n        if hits > 1000:\n            return hits\n"),
        LOG.reference,
    ),
    Task(
        "resources",
        "Path.open",
        "count",
        "from pathlib import Path\n" + LOG.source.replace('open(filepath, encoding="utf-8")', 'Path(filepath).open(encoding="utf-8")'),
        LOG.reference,
    ),
]

DISTANCE = Task(
    "vectorize",
    "example",
    "distances",
    """
import math

def distances(a, b):
    out = []
    for i in range(len(a)):
        total = 0.0
        for j in range(len(a[i])):
            diff = a[i][j] - b[i][j]
            total += diff * diff
        out.append(math.sqrt(total))
    return out
""",
    """
import numpy as np

def distances(a, b):
    return np.linalg.norm(np.asarray(a, dtype=np.float64) - np.asarray(b, dtype=np.float64), axis=1).tolist()
""",
)

VECTORIZE = [
    DISTANCE,
    _renamed(
        DISTANCE,
        "renamed",
        {
            "(a, b)": "(left, right)",
            "len(a)": "len(left)",
            "len(a[i])": "len(left[i])",
            "a[i][j] - b[i][j]": "left[i][j] - right[i][j]",
            "asarray(a,": "asarray(left,",
            "asarray(b,": "asarray(right,",
        },
    ),
    Task(
        "vectorize",
        "power of two",
        "distances",
        DISTANCE.source.replace("diff * diff", "diff ** 2"),
        DISTANCE.reference,
    ),
    Task(
        "vectorize",
        "zip and sum",
        "distances",
        """
import math

def distances(a, b):
    out = []
    for p, q in zip(a, b):
        out.append(math.sqrt(sum((x - y) * (x - y) for x, y in zip(p, q))))
    return out
""",
        DISTANCE.reference,
    ),
]

# kinds the rules were never written for
NO_RULE = [
    Task(
        "no rule: repeated work",
        "maximum inside a loop",
        "scale",
        """
def scale(values):
    out = []
    for v in values:
        out.append(v / max(values))
    return out
""",
        """
def scale(values):
    top = max(values) if values else 0
    return [v / top for v in values]
""",
    ),
    Task(
        "no rule: repeated work",
        "recursion without memory",
        "ways",
        """
def ways(n):
    if n < 2:
        return 1
    return ways(n - 1) + ways(n - 2)
""",
        """
def ways(n):
    a, b = 1, 1
    for _ in range(n - 1):
        a, b = b, a + b
    return b
""",
    ),
]

TASKS = MEMBERSHIP + CLEANUP + SECURITY + RESOURCES + VECTORIZE + NO_RULE
