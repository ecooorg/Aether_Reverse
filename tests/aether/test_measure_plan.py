import json
import sys
from datetime import datetime, timedelta, timezone

from aether.core import planner
from aether.storage import db as db_module


def _graph(nodes=None):
    now = datetime.now(timezone.utc)
    nodes = nodes or [
        {
            "id": "module:src/a.ts", "type": "module", "name": "a.ts",
            "path": "src/a.ts", "origin": "structural", "status": "active",
            "sti": 0.5, "confidence": 0.2,
            "last_verified": (now - timedelta(days=90)).isoformat(),
        },
        {
            "id": "module:src/b.ts", "type": "module", "name": "b.ts",
            "path": "src/b.ts", "origin": "structural", "status": "active",
            "sti": 0.1, "confidence": 0.9, "last_verified": now.isoformat(),
        },
    ]
    return {
        "schema_version": 2,
        "nodes": nodes,
        "hyperedges": [
            {
                "sources": ["module:src/a.ts"],
                "relation": "depends_on",
                "targets": ["module:src/b.ts"],
                "origin": "structural",
                "status": "active",
            }
        ],
    }


def _isolate(monkeypatch, tmp_path):
    monkeypatch.setattr(db_module, "DB_PATH", tmp_path / "memory.db")
    monkeypatch.setattr(planner, "load_graph", _graph)
    monkeypatch.setattr(planner, "_repo_sha", lambda: "a" * 40)


def test_plan_uses_priority_formula_and_deterministic_order(tmp_path, monkeypatch):
    _isolate(monkeypatch, tmp_path)
    plan = planner.build_plan(budget_runs=2, budget_seconds=1200)
    assert plan["selected"][0]["node_id"] == "module:src/a.ts"
    assert plan["selected"][0]["priority"] > plan["selected"][1]["priority"]
    assert plan["score_weights"] == planner.WEIGHTS


def test_plan_respects_run_budget_and_skips_already_queued(tmp_path, monkeypatch):
    _isolate(monkeypatch, tmp_path)
    with db_module.connect() as db:
        db.execute(
            "INSERT INTO measure_queue(node_id,reason,priority,status,enqueued_at) VALUES(?,?,?,?,?)",
            ("module:src/a.ts", "existing", 1.0, "queued", datetime.now(timezone.utc).isoformat()),
        )
    plan = planner.build_plan(budget_runs=1, budget_seconds=1200)
    assert len(plan["selected"]) == 1
    assert plan["selected"][0]["node_id"] == "module:src/b.ts"


def test_plan_dry_run_does_not_persist_or_execute(tmp_path, monkeypatch):
    _isolate(monkeypatch, tmp_path)
    monkeypatch.setattr(planner, "run_profile", lambda *args, **kwargs: (_ for _ in ()).throw(AssertionError("must not execute")))
    plan = planner.plan_measurements(dry_run=True)
    assert plan["status"] == "dry_run"
    with db_module.connect() as db:
        assert db.execute("SELECT COUNT(*) FROM measurement_runs").fetchone()[0] == 0
        assert db.execute("SELECT COUNT(*) FROM measure_queue").fetchone()[0] == 0


def test_plan_persists_queue_and_executes_only_read_only_profile(tmp_path, monkeypatch):
    _isolate(monkeypatch, tmp_path)
    calls = []
    def fake_run_profile(profile, target=None):
        calls.append((profile, target))
        return {"status": "completed", "observation": {"id": "obs-" + target.replace("/", "-")}}
    monkeypatch.setattr(planner, "run_profile", fake_run_profile)
    plan = planner.plan_measurements(budget_runs=2, budget_seconds=1200)
    assert plan["status"] == "completed"
    assert calls == [("source_inventory", "src/a.ts"), ("source_inventory", "src/b.ts")]
    with db_module.connect() as db:
        run = db.execute(
            "SELECT status,planned_json FROM measurement_runs WHERE run_id=?",
            (plan["plan_id"],),
        ).fetchone()
        assert run["status"] == "completed"
        saved = json.loads(run["planned_json"])
        assert saved["summary"]["completed_runs"] == 2
        assert db.execute(
            "SELECT COUNT(*) FROM measure_queue WHERE status='completed'"
        ).fetchone()[0] == 2


def test_plan_rejects_invalid_budgets():
    import pytest
    with pytest.raises(ValueError):
        planner.build_plan(budget_runs=0)
    with pytest.raises(ValueError):
        planner.build_plan(budget_seconds=0)


def test_measure_plan_cli_dry_run(monkeypatch, capsys):
    from aether import main as aether_main
    monkeypatch.setattr(
        sys, "argv",
        ["aether", "--mode", "measure", "--plan", "--dry-run"],
    )
    monkeypatch.setattr(
        aether_main, "plan_measurements",
        lambda **kwargs: {"status": "dry_run", "selected": []},
    )
    assert aether_main.main() == 0
    assert json.loads(capsys.readouterr().out)["status"] == "dry_run"
