import json
from datetime import datetime, timedelta, timezone

from aether.core.sleep_engine import _g3_soak_status
from aether.storage import db as db_module


def _shadow_report(trigger="schedule", valid=True):
    return {
        "trigger": trigger,
        "invariants": {"valid": valid},
        "confidence_discrepancies": 0,
        "structural_nodes": 10,
        "e1_backed_structural_nodes": 10,
    }


def test_g3_soak_requires_three_scheduled_nights_spanning_48_hours(tmp_path, monkeypatch):
    monkeypatch.setattr(db_module, "DB_PATH", tmp_path / "memory.db")
    now = datetime.now(timezone.utc)
    with db_module.connect() as db:
        for hours_ago in (48, 24, 0):
            created = (now - timedelta(hours=hours_ago)).isoformat()
            db.execute(
                "INSERT INTO reflections(content, outcome, created_at) VALUES(?, ?, ?)",
                ("G3 shadow report: " + json.dumps(_shadow_report()), "g3_shadow_report", created),
            )
    status = _g3_soak_status()
    assert status["eligible"] is True
    assert status["distinct_nights"] == 3
    assert status["span_hours"] >= 48
    assert status["consecutive_nights"] is True


def test_g3_soak_ignores_push_runs(tmp_path, monkeypatch):
    monkeypatch.setattr(db_module, "DB_PATH", tmp_path / "memory.db")
    now = datetime.now(timezone.utc)
    with db_module.connect() as db:
        for hours_ago in (48, 24, 0):
            report = _shadow_report(trigger="push", valid=True)
            created = (now - timedelta(hours=hours_ago)).isoformat()
            db.execute(
                "INSERT INTO reflections(content, outcome, created_at) VALUES(?, ?, ?)",
                ("G3 shadow report: " + json.dumps(report), "g3_shadow_report", created),
            )
    status = _g3_soak_status()
    assert status["eligible"] is False
    assert status["distinct_nights"] == 0

def test_g3_soak_rejects_missing_nightly_report(tmp_path, monkeypatch):
    monkeypatch.setattr(db_module, "DB_PATH", tmp_path / "memory.db")
    now = datetime.now(timezone.utc)
    with db_module.connect() as db:
        for hours_ago in (72, 24, 0):
            created = (now - timedelta(hours=hours_ago)).isoformat()
            db.execute(
                "INSERT INTO reflections(content, outcome, created_at) VALUES(?, ?, ?)",
                ("G3 shadow report: " + json.dumps(_shadow_report()), "g3_shadow_report", created),
            )
    status = _g3_soak_status()
    assert status["eligible"] is False
    assert status["consecutive_nights"] is False
