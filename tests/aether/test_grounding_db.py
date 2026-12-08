import sqlite3

import pytest

from aether.storage import db as storage_db


def test_grounding_schema_migrates_existing_database_without_losing_legacy_rows(
    tmp_path, monkeypatch
):
    database = tmp_path / "existing-memory.db"
    legacy = sqlite3.connect(database)
    legacy.execute(
        "CREATE TABLE episodes (id INTEGER PRIMARY KEY, content TEXT NOT NULL, "
        "source TEXT, created_at TEXT DEFAULT CURRENT_TIMESTAMP)"
    )
    legacy.execute(
        "INSERT INTO episodes(content, source) VALUES(?, ?)",
        ("preserve this memory", "legacy-test"),
    )
    legacy.execute(
        "CREATE TABLE reflections (id INTEGER PRIMARY KEY, content TEXT NOT NULL, "
        "outcome TEXT, created_at TEXT DEFAULT CURRENT_TIMESTAMP)"
    )
    legacy.commit()
    legacy.close()
    monkeypatch.setattr(storage_db, "DB_PATH", database)

    with storage_db.connect() as connection:
        version = connection.execute(
            "SELECT version FROM schema_version WHERE id = 1"
        ).fetchone()["version"]
        memory = connection.execute(
            "SELECT content, source FROM episodes WHERE id = 1"
        ).fetchone()
        tables = {
            row["name"]
            for row in connection.execute(
                "SELECT name FROM sqlite_master WHERE type = 'table'"
            )
        }

    assert version == 1
    assert tuple(memory) == ("preserve this memory", "legacy-test")
    assert {
        "episodes",
        "reflections",
        "issue_conversations",
        "evolution_log",
        "budget",
        "schema_version",
        "measurement_runs",
        "observations",
        "metric_samples",
        "baselines",
        "evidence",
        "contradictions",
        "measure_queue",
    } <= tables


def test_grounding_migration_is_idempotent(tmp_path, monkeypatch):
    monkeypatch.setattr(storage_db, "DB_PATH", tmp_path / "memory.db")

    for _ in range(3):
        with storage_db.connect() as connection:
            versions = connection.execute(
                "SELECT version FROM schema_version WHERE id = 1"
            ).fetchall()
            connection.execute(
                "INSERT OR IGNORE INTO measurement_runs(run_id, status) "
                "VALUES('run-idempotent', 'planned')"
            )

    assert len(versions) == 1
    assert versions[0]["version"] == 1
    with storage_db.connect() as connection:
        assert connection.execute(
            "SELECT COUNT(*) AS n FROM measurement_runs WHERE run_id = ?",
            ("run-idempotent",),
        ).fetchone()["n"] == 1


def test_grounding_foreign_keys_reject_orphan_observations(tmp_path, monkeypatch):
    monkeypatch.setattr(storage_db, "DB_PATH", tmp_path / "memory.db")

    with storage_db.connect() as connection:
        with pytest.raises(sqlite3.IntegrityError):
            connection.execute(
                "INSERT INTO observations(id, run_id, status) VALUES(?, ?, ?)",
                ("orphan-observation", "missing-run", "completed"),
            )
