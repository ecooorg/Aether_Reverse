"""Read-only, bounded storage and growth telemetry for G7.

The snapshot contains sizes and aggregate counts only. It never exports stored
conversation, episode, evidence or graph content.
"""
import json
import os
import sqlite3
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
DEFAULT_DB = ROOT / "aether/memory/memory.db"
DEFAULT_GRAPH = Path(os.getenv("AETHER_GRAPH_PATH", str(ROOT / "aether/memory/knowledge_graph.json")))
MAX_GRAPH_BYTES = 4 * 1024 * 1024
COUNT_TABLES = (
    "episodes", "reflections", "observations", "evidence",
    "contradictions", "measure_queue", "goal_records",
)


def _file_bytes(path):
    try:
        return max(0, Path(path).stat().st_size)
    except OSError:
        return 0


def _database_counts(path):
    path = Path(path)
    if not path.is_file():
        return {"status": "unavailable", "tables": {}, "page_count": 0, "page_size": 0}
    uri = path.resolve().as_uri() + "?mode=ro"
    connection = sqlite3.connect(uri, uri=True, timeout=5)
    try:
        existing = {
            row[0] for row in connection.execute(
                "SELECT name FROM sqlite_master WHERE type='table'"
            ).fetchall()
        }
        counts = {}
        for table in COUNT_TABLES:
            if table in existing:
                # Table identifiers come only from the fixed allowlist above.
                counts[table] = int(connection.execute(
                    f'SELECT COUNT(*) FROM "{table}"'
                ).fetchone()[0])
        page_count = int(connection.execute("PRAGMA page_count").fetchone()[0])
        page_size = int(connection.execute("PRAGMA page_size").fetchone()[0])
        return {
            "status": "available",
            "tables": counts,
            "page_count": page_count,
            "page_size": page_size,
        }
    except sqlite3.Error:
        return {"status": "partial", "tables": {}, "page_count": 0, "page_size": 0}
    finally:
        connection.close()


def _graph_counts(path):
    path = Path(path)
    size = _file_bytes(path)
    if not path.is_file():
        return {"status": "unavailable", "bytes": 0, "nodes": 0, "hyperedges": 0}
    if size > MAX_GRAPH_BYTES:
        return {"status": "too_large", "bytes": size, "nodes": 0, "hyperedges": 0}
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
        if not isinstance(data, dict):
            raise ValueError("graph root must be an object")
        nodes = data.get("nodes", [])
        edges = data.get("hyperedges", [])
        if not isinstance(nodes, list) or not isinstance(edges, list):
            raise ValueError("graph collections must be arrays")
        return {
            "status": "available",
            "bytes": size,
            "nodes": len(nodes),
            "hyperedges": len(edges),
        }
    except (OSError, UnicodeError, json.JSONDecodeError, ValueError):
        return {"status": "partial", "bytes": size, "nodes": 0, "hyperedges": 0}


def collect_storage_snapshot(db_path=None, graph_path=None, repo_sha=None, now=None):
    """Return a privacy-preserving read-only snapshot suitable for G7 trend reports."""
    db_path = Path(db_path or os.getenv("AETHER_DB_PATH", str(DEFAULT_DB)))
    graph_path = Path(graph_path or DEFAULT_GRAPH)
    db_main = _file_bytes(db_path)
    db_wal = _file_bytes(str(db_path) + "-wal")
    db_shm = _file_bytes(str(db_path) + "-shm")
    database = _database_counts(db_path)
    graph = _graph_counts(graph_path)
    timestamp = now or datetime.now(timezone.utc)
    if timestamp.tzinfo is None:
        timestamp = timestamp.replace(tzinfo=timezone.utc)
    return {
        "schema": "aether_storage_snapshot@1",
        "created_at": timestamp.astimezone(timezone.utc).isoformat(),
        "repo_sha": str(repo_sha or os.getenv("GITHUB_SHA", ""))[:40],
        "mode": "read_only",
        "database": {
            **database,
            "main_bytes": db_main,
            "wal_bytes": db_wal,
            "shm_bytes": db_shm,
            "total_bytes": db_main + db_wal + db_shm,
        },
        "graph": graph,
        "privacy": "aggregate_counts_and_file_sizes_only",
    }
