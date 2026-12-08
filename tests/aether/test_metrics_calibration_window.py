import json

from aether.core.metrics import calibrate_metric_baseline
from aether.storage import db


def test_baseline_calibration_uses_latest_predeclared_window(tmp_path, monkeypatch):
    monkeypatch.setattr(db, "DB_PATH", tmp_path / "memory.db")
    code_id = "a" * 40
    host = "gh-linux-x64-test"
    with db.connect() as connection:
        for index in range(14):
            observation_id = f"obs-{index}"
            connection.execute(
                "INSERT INTO measurement_runs(run_id,status) VALUES(?, 'completed')",
                (f"run-{index}",),
            )
            connection.execute(
                """INSERT INTO observations(
                    id,run_id,status,host_json,summary_json,started_at
                ) VALUES(?,?,'completed',?,?,?)""",
                (
                    observation_id, f"run-{index}",
                    json.dumps({"host_class": host}),
                    json.dumps({"code_fingerprint": code_id}),
                    f"2026-12-08T00:{index:02d}:00+00:00",
                ),
            )
            # First seven samples are intentionally noisy; the latest seven
            # are a stable, separately ordered calibration window.
            value = [50, 500, 80, 600, 100, 700, 120][index] if index < 7 else [
                100, 101, 99, 100, 101, 99, 100
            ][index - 7]
            connection.execute(
                """INSERT INTO metric_samples(
                    observation_id,metric_id,value,unit,run_index,arm
                ) VALUES(?, 'M-01', ?, 'ms', 0, 'single')""",
                (observation_id, float(value)),
            )

    result = calibrate_metric_baseline("M-01", code_id, host)
    assert result["status"] == "calibrated"
    assert result["n"] == 7
    assert result["median"] == 100
