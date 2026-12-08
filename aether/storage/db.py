import json
import os
import sqlite3
from contextlib import contextmanager
from datetime import date
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
DB_PATH = Path(os.getenv("AETHER_DB_PATH", str(ROOT / "aether/memory/memory.db")))

LEGACY_SCHEMA = (
    """CREATE TABLE IF NOT EXISTS episodes (
        id INTEGER PRIMARY KEY,
        content TEXT NOT NULL,
        source TEXT,
        created_at TEXT DEFAULT CURRENT_TIMESTAMP
    )""",
    """CREATE TABLE IF NOT EXISTS reflections (
        id INTEGER PRIMARY KEY,
        content TEXT NOT NULL,
        outcome TEXT,
        created_at TEXT DEFAULT CURRENT_TIMESTAMP
    )""",
    """CREATE TABLE IF NOT EXISTS issue_conversations (
        id INTEGER PRIMARY KEY,
        issue_number INTEGER,
        role TEXT,
        content TEXT,
        created_at TEXT DEFAULT CURRENT_TIMESTAMP
    )""",
    """CREATE TABLE IF NOT EXISTS evolution_log (
        id INTEGER PRIMARY KEY,
        target TEXT,
        hypothesis TEXT,
        status TEXT,
        details TEXT,
        created_at TEXT DEFAULT CURRENT_TIMESTAMP
    )""",
    """CREATE TABLE IF NOT EXISTS budget (
        day TEXT PRIMARY KEY,
        calls INTEGER DEFAULT 0,
        tokens INTEGER DEFAULT 0
    )""",
)

GROUNDING_SCHEMA_V1 = (
    """CREATE TABLE IF NOT EXISTS measurement_runs (
        run_id TEXT PRIMARY KEY,
        trigger TEXT,
        repo_sha TEXT,
        started_at TEXT,
        finished_at TEXT,
        planned_json TEXT,
        status TEXT
    )""",
    """CREATE TABLE IF NOT EXISTS observations (
        id TEXT PRIMARY KEY,
        run_id TEXT REFERENCES measurement_runs(run_id),
        profile TEXT,
        command TEXT,
        args_json TEXT,
        target TEXT,
        target_hash TEXT,
        repo_sha TEXT,
        reverse_version TEXT,
        host_json TEXT,
        started_at TEXT,
        duration_ms INTEGER,
        status TEXT,
        exit_code INTEGER,
        payload_digest TEXT,
        summary_json TEXT,
        coverage_json TEXT,
        limitations_json TEXT,
        artifact_ref TEXT
    )""",
    """CREATE TABLE IF NOT EXISTS metric_samples (
        id INTEGER PRIMARY KEY,
        observation_id TEXT REFERENCES observations(id),
        metric_id TEXT,
        value REAL,
        unit TEXT,
        run_index INTEGER,
        arm TEXT CHECK (arm IN ('baseline', 'candidate', 'single'))
    )""",
    """CREATE TABLE IF NOT EXISTS baselines (
        metric_id TEXT NOT NULL,
        repo_sha TEXT NOT NULL,
        host_class TEXT NOT NULL,
        n INTEGER NOT NULL,
        median REAL,
        mad REAL,
        ci_low REAL,
        ci_high REAL,
        noisy INTEGER NOT NULL DEFAULT 0 CHECK (noisy IN (0, 1)),
        created_at TEXT,
        PRIMARY KEY (metric_id, repo_sha, host_class)
    )""",
    """CREATE TABLE IF NOT EXISTS evidence (
        id TEXT PRIMARY KEY,
        observation_id TEXT REFERENCES observations(id),
        class TEXT CHECK (class IN ('E0', 'E1', 'E2', 'E3', 'E4')),
        method TEXT,
        input_hash TEXT,
        quality REAL,
        session_id TEXT,
        created_at TEXT
    )""",
    """CREATE TABLE IF NOT EXISTS contradictions (
        id INTEGER PRIMARY KEY,
        edge_key TEXT,
        existing_json TEXT,
        proposed_json TEXT,
        status TEXT DEFAULT 'open',
        opened_at TEXT,
        resolved_at TEXT,
        resolution TEXT
    )""",
    """CREATE TABLE IF NOT EXISTS measure_queue (
        id INTEGER PRIMARY KEY,
        node_id TEXT,
        reason TEXT,
        priority REAL,
        status TEXT DEFAULT 'queued',
        enqueued_at TEXT,
        started_at TEXT,
        finished_at TEXT
    )""",
    "CREATE INDEX IF NOT EXISTS idx_observations_run_id ON observations(run_id)",
    "CREATE INDEX IF NOT EXISTS idx_observations_profile_status ON observations(profile, status)",
    "CREATE INDEX IF NOT EXISTS idx_metric_samples_metric ON metric_samples(metric_id, observation_id)",
    "CREATE INDEX IF NOT EXISTS idx_evidence_observation ON evidence(observation_id)",
    "CREATE INDEX IF NOT EXISTS idx_measure_queue_status_priority ON measure_queue(status, priority DESC)",
)


def _migrate(db):
    """Apply idempotent SQLite migrations without replacing existing Aether data."""
    db.execute("BEGIN IMMEDIATE")
    try:
        db.execute(
            """CREATE TABLE IF NOT EXISTS schema_version (
                id INTEGER PRIMARY KEY CHECK (id = 1),
                version INTEGER NOT NULL,
                applied_at TEXT DEFAULT CURRENT_TIMESTAMP
            )"""
        )
        db.execute(
            "INSERT OR IGNORE INTO schema_version(id, version) VALUES (1, 0)"
        )
        for statement in LEGACY_SCHEMA:
            db.execute(statement)

        row = db.execute(
            "SELECT version FROM schema_version WHERE id = 1"
        ).fetchone()
        version = int(row["version"]) if row else 0
        if version < 1:
            for statement in GROUNDING_SCHEMA_V1:
                db.execute(statement)
            db.execute(
                """UPDATE schema_version
                   SET version = 1, applied_at = CURRENT_TIMESTAMP
                   WHERE id = 1"""
            )
        db.commit()
    except Exception:
        db.rollback()
        raise


@contextmanager
def connect():
    DB_PATH.parent.mkdir(parents=True, exist_ok=True)
    db = sqlite3.connect(DB_PATH, timeout=15)
    db.row_factory = sqlite3.Row
    try:
        db.execute("PRAGMA foreign_keys=ON")
        db.execute("PRAGMA journal_mode=WAL")
        _migrate(db)
        yield db
        db.commit()
    except Exception:
        db.rollback()
        raise
    finally:
        db.close()


def remember(content, source="internal"):
    with connect() as db:
        db.execute(
            "INSERT INTO episodes(content, source) VALUES(?, ?)",
            (content, source),
        )


def reflect(content, outcome="observed"):
    with connect() as db:
        db.execute(
            "INSERT INTO reflections(content, outcome) VALUES(?, ?)",
            (content, outcome),
        )


def recall(query, limit=10):
    terms = [term for term in query.split() if len(term) > 2][:8]
    if not terms:
        return []
    where = " OR ".join("content LIKE ?" for _ in terms)
    with connect() as db:
        rows = db.execute(
            f"SELECT content, source, created_at FROM episodes WHERE {where} ORDER BY id DESC LIMIT ?",
            [f"%{term}%" for term in terms] + [max(1, min(int(limit), 50))],
        ).fetchall()
    return [dict(row) for row in rows]


def recent_reflections(limit=20):
    with connect() as db:
        rows = db.execute(
            "SELECT content, outcome, created_at FROM reflections ORDER BY id DESC LIMIT ?",
            (max(1, min(int(limit), 50)),),
        ).fetchall()
    return [dict(row) for row in rows]


def budget_snapshot():
    with connect() as db:
        row = db.execute(
            "SELECT calls, tokens FROM budget WHERE day=?",
            (date.today().isoformat(),),
        ).fetchone()
    return dict(row) if row else {"calls": 0, "tokens": 0}


def reserve_api_call(max_calls, max_tokens):
    today = date.today().isoformat()
    with connect() as db:
        row = db.execute(
            "SELECT calls, tokens FROM budget WHERE day=?",
            (today,),
        ).fetchone()
        calls, tokens = (row["calls"], row["tokens"]) if row else (0, 0)
        if calls >= max_calls or tokens >= max_tokens:
            return False
        db.execute(
            """INSERT INTO budget(day, calls, tokens) VALUES(?, ?, 0)
               ON CONFLICT(day) DO UPDATE SET calls=excluded.calls""",
            (today, calls + 1),
        )
        return True


def record_tokens(tokens):
    with connect() as db:
        db.execute(
            "UPDATE budget SET tokens=tokens+? WHERE day=?",
            (max(0, int(tokens)), date.today().isoformat()),
        )


def checkpoint():
    if not DB_PATH.exists():
        return
    db = sqlite3.connect(DB_PATH, timeout=15)
    try:
        db.execute("PRAGMA wal_checkpoint(TRUNCATE)")
    finally:
        db.close()


def record_api_call():
    with connect() as db:
        db.execute(
            """INSERT INTO budget(day, calls, tokens) VALUES(?, 1, 0)
               ON CONFLICT(day) DO UPDATE SET calls=calls+1""",
            (date.today().isoformat(),),
        )


def recent_episodes(limit=20):
    with connect() as db:
        rows = db.execute(
            "SELECT content, source, created_at FROM episodes ORDER BY id DESC LIMIT ?",
            (max(1, min(int(limit), 50)),),
        ).fetchall()
    return [dict(row) for row in rows]


def read_measurement_ledger(limit=20):
    """Return bounded, sanitized observation rows using a read-only SQLite connection."""
    bounded_limit = max(1, min(int(limit), 100))
    if not DB_PATH.exists():
        return []
    uri = DB_PATH.resolve().as_uri() + "?mode=ro"
    connection = sqlite3.connect(uri, uri=True, timeout=5)
    connection.row_factory = sqlite3.Row

    def decode(value, fallback):
        try:
            parsed = json.loads(value) if value is not None else fallback
            return parsed if isinstance(parsed, type(fallback)) else fallback
        except (TypeError, ValueError):
            return fallback

    try:
        exists = connection.execute(
            "SELECT 1 FROM sqlite_master WHERE type='table' AND name='observations'"
        ).fetchone()
        if not exists:
            return []
        rows = connection.execute(
            """SELECT id, run_id, profile, target, target_hash, repo_sha,
                      reverse_version, host_json, started_at, duration_ms, status,
                      exit_code, payload_digest, summary_json, coverage_json, limitations_json
               FROM observations ORDER BY started_at DESC, rowid DESC LIMIT ?""",
            (bounded_limit,),
        ).fetchall()
        return [
            {
                "id": row["id"],
                "run_id": row["run_id"],
                "profile": row["profile"],
                "target": row["target"],
                "target_hash": row["target_hash"],
                "repo_sha": row["repo_sha"],
                "reverse_version": row["reverse_version"],
                "host": decode(row["host_json"], {}),
                "started_at": row["started_at"],
                "duration_ms": row["duration_ms"],
                "status": row["status"],
                "exit_code": row["exit_code"],
                "payload_digest": row["payload_digest"],
                "summary": decode(row["summary_json"], {}),
                "coverage": decode(row["coverage_json"], {}),
                "limitations": decode(row["limitations_json"], []),
            }
            for row in rows
        ]
    finally:
        connection.close()
