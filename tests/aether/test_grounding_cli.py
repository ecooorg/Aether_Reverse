import json
import sqlite3
import sys

from aether import main as aether_main
from aether.storage import db as storage_db


def test_measure_mode_dry_run_does_not_execute_or_write(monkeypatch, capsys):
    monkeypatch.setattr(
        sys,
        "argv",
        ["aether", "--mode", "measure", "--profile", "health", "--dry-run"],
    )
    monkeypatch.setattr(
        aether_main,
        "run_profile",
        lambda *args, **kwargs: (_ for _ in ()).throw(AssertionError("must not execute")),
    )

    assert aether_main.main() == 0
    result = json.loads(capsys.readouterr().out)
    assert result["status"] == "dry_run"
    assert result["executed"] is False
    assert result["profile"]["name"] == "health"


def test_measure_mode_runs_only_the_selected_fixed_profile(monkeypatch, capsys):
    captured = {}
    monkeypatch.setattr(sys, "argv", ["aether", "--mode", "measure", "--profile", "health"])

    def fake_run(profile, target=None):
        captured["profile"] = profile
        captured["target"] = target
        return {"status": "completed", "observation": {"id": "obs-test"}, "errors": []}

    monkeypatch.setattr(aether_main, "run_profile", fake_run)
    assert aether_main.main() == 0
    assert captured["profile"] == "health"
    assert json.loads(capsys.readouterr().out)["observation"]["id"] == "obs-test"


def test_measure_mode_rejects_missing_and_unknown_profiles(monkeypatch, capsys):
    monkeypatch.setattr(sys, "argv", ["aether", "--mode", "measure"])
    assert aether_main.main() == 2
    assert json.loads(capsys.readouterr().out)["errors"] == ["profile_required"]

    monkeypatch.setattr(sys, "argv", ["aether", "--mode", "measure", "--profile", "shell"])
    assert aether_main.main() == 2
    assert json.loads(capsys.readouterr().out)["errors"] == ["unknown_profile"]


def test_ledger_mode_is_a_read_only_bounded_report(monkeypatch, capsys):
    captured = {}
    monkeypatch.setattr(sys, "argv", ["aether", "--mode", "ledger", "--limit", "7"])

    def fake_ledger(limit):
        captured["limit"] = limit
        return [{"id": "obs-1", "status": "completed"}]

    monkeypatch.setattr(aether_main, "read_measurement_ledger", fake_ledger)
    assert aether_main.main() == 0
    result = json.loads(capsys.readouterr().out)
    assert captured["limit"] == 7
    assert result["count"] == 1
    assert result["observations"][0]["id"] == "obs-1"


def test_read_measurement_ledger_uses_read_only_connection_and_clamps_limit(tmp_path, monkeypatch):
    database = tmp_path / "ledger.db"
    legacy = sqlite3.connect(database)
    legacy.execute(
        """CREATE TABLE observations (
            id TEXT, run_id TEXT, profile TEXT, target TEXT, target_hash TEXT,
            repo_sha TEXT, reverse_version TEXT, host_json TEXT, started_at TEXT,
            duration_ms INTEGER, status TEXT, exit_code INTEGER, payload_digest TEXT,
            summary_json TEXT, coverage_json TEXT, limitations_json TEXT
        )"""
    )
    legacy.executemany(
        "INSERT INTO observations VALUES(?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?)",
        [
            ("obs-1", "run-1", "health", None, None, "a" * 40, "2.0.72", "{}", "2026-12-08T00:00:00+00:00", 5, "completed", 0, "sha256:" + "1" * 64, "{}", "{}", "[]"),
            ("obs-2", "run-2", "analyzers", None, None, "b" * 40, "2.0.72", "{}", "2026-12-08T00:00:01+00:00", 6, "completed", 0, "sha256:" + "2" * 64, "{}", "{}", "[]"),
        ],
    )
    legacy.commit()
    legacy.close()
    monkeypatch.setattr(storage_db, "DB_PATH", database)

    rows = storage_db.read_measurement_ledger(0)
    assert len(rows) == 1
    assert rows[0]["id"] == "obs-2"
    assert rows[0]["host"] == {}
    assert rows[0]["summary"] == {}
    assert rows[0]["limitations"] == []
    with sqlite3.connect(database) as check:
        tables = {row[0] for row in check.execute("SELECT name FROM sqlite_master WHERE type='table'")}
    assert "schema_version" not in tables


def test_read_measurement_ledger_returns_empty_for_missing_database(tmp_path, monkeypatch):
    monkeypatch.setattr(storage_db, "DB_PATH", tmp_path / "missing.db")
    assert storage_db.read_measurement_ledger(20) == []

 
def test_ledger_report_clamps_limit_and_returns_read_only_contract(monkeypatch):
    captured = {}
    def fake_ledger(limit):
        captured["limit"] = limit
        return [{"id": "obs-1"}]
    monkeypatch.setattr(aether_main, "read_measurement_ledger", fake_ledger)
    result = aether_main.ledger_report(500)
    assert captured["limit"] == 100
    assert result["status"] == "completed"
    assert result["limit"] == 100
    assert result["count"] == 1
    assert result["observations"][0]["id"] == "obs-1"


def test_measure_mode_passes_explicit_repository_target(monkeypatch, capsys):
    captured = {}
    monkeypatch.setattr(sys, "argv", ["aether", "--mode", "measure", "--profile", "source_inventory", "--target", "tests/aether/corpus"])
    def fake_run(profile, target=None):
        captured.update(profile=profile, target=target)
        return {"status": "completed", "observation": {"id": "obs-corpus"}}
    monkeypatch.setattr(aether_main, "run_profile", fake_run)
    assert aether_main.main() == 0
    assert captured == {"profile": "source_inventory", "target": "tests/aether/corpus"}
    assert json.loads(capsys.readouterr().out)["observation"]["id"] == "obs-corpus"


def test_controlled_measurement_profile_routes_only_to_fixed_sandbox_suite(monkeypatch, capsys):
    captured = {}
    monkeypatch.setattr(sys, "argv", ["aether", "--mode", "measure", "--profile", "bench_cli"])
    def fake_suite():
        captured["called"] = True
        return {"status": "completed", "run_id": "run-controlled"}
    monkeypatch.setattr(aether_main, "run_controlled_suite", fake_suite)
    monkeypatch.setattr(aether_main, "run_profile", lambda *args, **kwargs: (_ for _ in ()).throw(
        AssertionError("controlled profile must not use read-only subprocess bridge")))
    assert aether_main.main() == 0
    assert captured["called"]
    assert json.loads(capsys.readouterr().out)["run_id"] == "run-controlled"


def test_controlled_measurement_profile_rejects_user_target(monkeypatch, capsys):
    monkeypatch.setattr(sys, "argv", ["aether", "--mode", "measure", "--profile", "bench_cli",
                                      "--target", "arbitrary/path"])
    monkeypatch.setattr(aether_main, "run_controlled_suite", lambda: (_ for _ in ()).throw(
        AssertionError("user target must be rejected before sandbox")))
    assert aether_main.main() == 2
    assert json.loads(capsys.readouterr().out)["errors"] == ["controlled_profile_target_not_allowed"]
