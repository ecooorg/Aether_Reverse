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
                "INSERT INTO telemetry_reports(content, outcome, created_at) VALUES(?, ?, ?)",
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
                "INSERT INTO telemetry_reports(content, outcome, created_at) VALUES(?, ?, ?)",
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
                "INSERT INTO telemetry_reports(content, outcome, created_at) VALUES(?, ?, ?)",
                ("G3 shadow report: " + json.dumps(_shadow_report()), "g3_shadow_report", created),
            )
    status = _g3_soak_status()
    assert status["eligible"] is False
    assert status["consecutive_nights"] is False



def test_g5_codelet_soak_requires_seven_deterministic_comparisons_and_three_nights(tmp_path, monkeypatch):
    from aether.core.sleep_engine import _g5_codelet_soak_status

    monkeypatch.setattr(db_module, "DB_PATH", tmp_path / "memory.db")
    now = datetime.now(timezone.utc)
    with db_module.connect() as db:
        for hours_ago in (48, 40, 32, 24, 16, 8, 0):
            created = (now - timedelta(hours=hours_ago)).isoformat()
            payload = {
                "mode": "shadow",
                "determinism_verified": True,
                "run_id": f"run-{hours_ago}",
                "shadow_overhead_ms": 125.0,
                "selection_authority": "legacy",
            }
            db.execute(
                "INSERT INTO episodes(content, source, created_at) VALUES(?,?,?)",
                ("G5 codelet shadow: " + json.dumps(payload), "g5_codelet_shadow", created),
            )
        for days_ago in (2, 1, 0):
            created = (now - timedelta(days=days_ago)).isoformat()
            payload = {
                "trigger": "schedule",
                "comparison_gate": True,
                "pipeline_success": True,
                "max_shadow_overhead_ms": 125.0,
                "selection_authority": "legacy",
            }
            db.execute(
                "INSERT INTO telemetry_reports(content, outcome, created_at) VALUES(?,?,?)",
                (json.dumps(payload), "g5_codelet_shadow_nightly_report", created),
            )

    status = _g5_codelet_soak_status()
    assert status["comparison_count"] == 7
    assert status["comparison_span_hours"] >= 48
    assert status["comparison_gate"] is True
    assert status["overhead_gate"] is True
    assert status["nightly_reports_valid"] is True
    assert status["consecutive_nights"] is True
    assert status["eligible"] is True


def test_g5_codelet_soak_does_not_count_push_nights(tmp_path, monkeypatch):
    from aether.core.sleep_engine import _g5_codelet_soak_status

    monkeypatch.setattr(db_module, "DB_PATH", tmp_path / "memory.db")
    now = datetime.now(timezone.utc)
    with db_module.connect() as db:
        for days_ago in (2, 1, 0):
            created = (now - timedelta(days=days_ago)).isoformat()
            payload = {"trigger": "push", "comparison_gate": True}
            db.execute(
                "INSERT INTO telemetry_reports(content, outcome, created_at) VALUES(?,?,?)",
                (json.dumps(payload), "g5_codelet_shadow_nightly_report", created),
            )
    status = _g5_codelet_soak_status()
    assert status["scheduled_nights"] == 0
    assert status["eligible"] is False



def test_g6_grounding_report_surfaces_measured_stale_contradictions_and_blind_modules(tmp_path, monkeypatch):
    from aether.core import sleep_engine

    monkeypatch.setattr(db_module, "DB_PATH", tmp_path / "memory.db")
    monkeypatch.setattr(sleep_engine, "load_graph", lambda: {
        "nodes": [
            {"id": "module:blind", "type": "module", "path": "src/blind.ts",
             "origin": "structural", "status": "active", "evidence_ids": []},
            {"id": "module:tested", "type": "module", "path": "src/tested.ts",
             "origin": "structural", "status": "active", "evidence_ids": ["ev-1"]},
            {"id": "idea", "type": "concept", "origin": "hypothesis", "status": "stale",
             "evidence_ids": []},
        ],
        "hyperedges": [
            {"id": "edge", "sources": ["module:tested"], "targets": ["test:x"],
             "relation": "tested_by", "origin": "measured", "status": "active",
             "evidence_ids": ["ev-1"]},
        ],
    })
    monkeypatch.setattr(
        "aether.storage.db.read_measurement_ledger",
        lambda limit: [{"id": "obs-1", "status": "completed"},
                       {"id": "obs-2", "status": "failed"}],
    )
    with db_module.connect() as db:
        db.execute(
            "INSERT INTO contradictions(edge_key,existing_json,proposed_json,status) VALUES(?,?,?,'open')",
            ("edge", "{}", "{}"),
        )
    report = sleep_engine._g6_grounding_report()
    assert report["measured"] == {"observations": 2, "completed": 1, "failed": 1}
    assert report["stale"]["nodes"] == 1
    assert report["open_contradictions"] == 1
    assert report["blind_modules"][0]["id"] == "module:blind"
    assert report["provenance_categories"]["hypothesis"] == 1


def test_g5_soak_requires_seven_deterministic_comparisons_and_three_clean_nights(tmp_path, monkeypatch):
    from aether.core.sleep_engine import _g5_codelet_soak_status

    monkeypatch.setattr(db_module, "DB_PATH", tmp_path / "g5.db")
    now = datetime.now(timezone.utc)
    with db_module.connect() as db:
        for hours_ago in (48, 40, 32, 24, 16, 8, 0):
            created = (now - timedelta(hours=hours_ago)).isoformat()
            payload = {
                "mode": "shadow",
                "determinism_verified": True,
                "run_id": f"legacy-run-{hours_ago}",
                "selection_authority": "legacy",
                "shadow_overhead_ms": 125.0,
            }
            db.execute(
                "INSERT INTO episodes(content,source,created_at) VALUES(?,?,?)",
                ("G5 codelet shadow: " + json.dumps(payload), "g5_codelet_shadow", created),
            )
        for hours_ago in (48, 24, 0):
            created = (now - timedelta(hours=hours_ago)).isoformat()
            payload = {
                "trigger": "schedule",
                "comparison_gate": True,
                "pipeline_success": True,
                "max_shadow_overhead_ms": 125.0,
            }
            db.execute(
                "INSERT INTO telemetry_reports(content, outcome, created_at) VALUES(?,?,?)",
                (json.dumps(payload), "g5_codelet_shadow_nightly_report", created),
            )
    status = _g5_codelet_soak_status()
    assert status["comparison_count"] == 7
    assert status["comparison_span_hours"] >= 48
    assert status["overhead_gate"] is True
    assert status["consecutive_nights"] is True
    assert status["nightly_reports_valid"] is True
    assert status["eligible"] is True


def test_g5_soak_rejects_shadow_overhead_above_five_seconds(tmp_path, monkeypatch):
    from aether.core.sleep_engine import _g5_codelet_soak_status

    monkeypatch.setattr(db_module, "DB_PATH", tmp_path / "g5-overhead.db")
    now = datetime.now(timezone.utc)
    with db_module.connect() as db:
        for hours_ago in (48, 40, 32, 24, 16, 8, 0):
            created = (now - timedelta(hours=hours_ago)).isoformat()
            payload = {
                "mode": "shadow",
                "determinism_verified": True,
                "run_id": f"overhead-run-{hours_ago}",
                "selection_authority": "legacy",
                "shadow_overhead_ms": 5100.0 if hours_ago == 0 else 125.0,
            }
            db.execute(
                "INSERT INTO episodes(content,source,created_at) VALUES(?,?,?)",
                ("G5 codelet shadow: " + json.dumps(payload), "g5_codelet_shadow", created),
            )
    status = _g5_codelet_soak_status()
    assert status["overhead_gate"] is False
    assert status["comparison_gate"] is False
    assert status["eligible"] is False


def test_g5_soak_rejects_nightly_pipeline_failure_even_with_clean_comparisons(tmp_path, monkeypatch):
    from aether.core.sleep_engine import _g5_codelet_soak_status

    monkeypatch.setattr(db_module, "DB_PATH", tmp_path / "g5-pipeline.db")
    now = datetime.now(timezone.utc)
    with db_module.connect() as db:
        for hours_ago in (48, 40, 32, 24, 16, 8, 0):
            created = (now - timedelta(hours=hours_ago)).isoformat()
            payload = {
                "mode": "shadow", "determinism_verified": True,
                "run_id": f"pipeline-run-{hours_ago}",
                "selection_authority": "legacy",
                "shadow_overhead_ms": 100.0,
            }
            db.execute(
                "INSERT INTO episodes(content,source,created_at) VALUES(?,?,?)",
                ("G5 codelet shadow: " + json.dumps(payload), "g5_codelet_shadow", created),
            )
        for hours_ago in (48, 24, 0):
            created = (now - timedelta(hours=hours_ago)).isoformat()
            payload = {
                "trigger": "schedule", "comparison_gate": True,
                "pipeline_success": hours_ago != 24,
                "max_shadow_overhead_ms": 100.0,
            }
            db.execute(
                "INSERT INTO telemetry_reports(content,outcome,created_at) VALUES(?,?,?)",
                (json.dumps(payload), "g5_codelet_shadow_nightly_report", created),
            )
    status = _g5_codelet_soak_status()
    assert status["consecutive_nights"] is True
    assert status["nightly_reports_valid"] is False
    assert status["eligible"] is False


def test_sleep_cycle_includes_read_only_g7_storage_snapshot(tmp_path, monkeypatch):
    from aether.core import sleep_engine

    monkeypatch.setattr(db_module, "DB_PATH", tmp_path / "sleep.db")
    with db_module.connect():
        pass
    snapshot = {
        "schema": "aether_storage_snapshot@1",
        "mode": "read_only",
        "database": {"total_bytes": 1234},
        "graph": {"bytes": 567, "nodes": 12, "hyperedges": 20},
    }
    monkeypatch.setattr(sleep_engine, "_g3_soak_status", lambda: {})
    monkeypatch.setattr(sleep_engine, "_g5_codelet_soak_status", lambda: {})
    monkeypatch.setattr(sleep_engine, "_g6_grounding_report", lambda: {})
    monkeypatch.setattr(sleep_engine, "collect_storage_snapshot", lambda: snapshot)
    monkeypatch.setattr(sleep_engine, "spreading_activation", lambda _seeds: [])
    report = sleep_engine.sleep_cycle(dry_run=True)
    assert report["g7_storage_snapshot"] == snapshot
    assert report["g7_storage_growth"]["status"] == "insufficient_data"
    assert report["g7_storage_growth"]["mode"] == "read_only"


def test_g6_quality_gate_is_report_only_and_does_not_block_runtime(tmp_path, monkeypatch):
    from aether.core import sleep_engine

    monkeypatch.setattr(db_module, "DB_PATH", tmp_path / "quality-gate.db")
    with db_module.connect() as db:
        db.execute(
            "INSERT INTO observations(id,host_json,status,started_at) VALUES(?,?,?,?)",
            ("obs-quality", json.dumps({"host_class": "gh-linux-x64"}), "completed",
             datetime.now(timezone.utc).isoformat()),
        )
    monkeypatch.setattr(sleep_engine, "code_fingerprint", lambda: "a" * 40)
    monkeypatch.setattr(sleep_engine, "evaluate_quality_gate", lambda *_args: {
        "gate": {
            "status": "not_passed",
            "blocking_regressions": ["M-03"],
            "noisy_metrics": ["M-04"],
            "insufficient_metrics": ["M-06"],
            "missing_correctness_metrics": [],
            "evolution_blocking": True,
        }
    })
    report = sleep_engine._g6_quality_gate_report()
    assert report["status"] == "not_passed"
    assert report["blocking_regressions"] == ["M-03"]
    assert report["noisy_metrics"] == ["M-04"]
    assert report["mode"] == "report_only"
    assert report["runtime_blocking"] is False
    assert report["evolution_authority"] is False


def test_g6_quality_gate_reports_undetermined_without_measurements(tmp_path, monkeypatch):
    from aether.core import sleep_engine

    monkeypatch.setattr(db_module, "DB_PATH", tmp_path / "quality-empty.db")
    with db_module.connect():
        pass
    report = sleep_engine._g6_quality_gate_report()
    assert report["status"] == "not_evaluated"
    assert report["runtime_blocking"] is False



def test_g7_reproducibility_waits_for_independent_same_sha_run(tmp_path, monkeypatch):
    from aether.core import sleep_engine

    monkeypatch.setattr(db_module, "DB_PATH", tmp_path / "g7-repro.db")
    monkeypatch.setattr(sleep_engine, "code_fingerprint", lambda: "b" * 40)
    monkeypatch.setattr(sleep_engine, "_g3_shadow_report", lambda: {
        "nodes": 12, "hyperedges": 20, "e1_backed_structural_nodes": 12,
        "evidence_backed_edges": 20, "confidence_discrepancies": 0,
        "invariants": {"valid": True},
    })
    now = datetime.now(timezone.utc)
    monkeypatch.setenv("GITHUB_SHA", "a" * 40)
    monkeypatch.setenv("GITHUB_RUN_ID", "run-g7-1")
    monkeypatch.setenv("AETHER_G7_RUN_STARTED_AT", (now - timedelta(minutes=5)).isoformat())
    observations = [
        {"repo_sha": "a" * 40, "profile": profile, "target": target,
         "started_at": now.isoformat(), "status": "completed",
         "payload_digest": "digest-" + profile + str(target), "limitations": [],
         "host": {"host_class": "gh-linux-x64"}}
        for profile, target in (
            ("health", None),
            ("source_inventory", "tests/aether/corpus"),
            ("source_inventory", "tests/aether/corpus/mini-project"),
            ("dependencies", None),
            ("binary_header", "tests/aether/corpus/generated/sample.elf"),
        )
    ]
    monkeypatch.setattr(db_module, "read_measurement_ledger", lambda _limit: observations)
    first = sleep_engine.g7_reproducibility_report()
    assert first["status"] == "awaiting_independent_run"
    assert first["comparison"]["evolution_authority"] is False
    assert first["runtime_blocking"] is False

    monkeypatch.setenv("GITHUB_RUN_ID", "run-g7-2")
    second = sleep_engine.g7_reproducibility_report()
    assert second["status"] == "reproducible"
    assert second["prior_run_id"] == "run-g7-1"
    assert second["comparison"]["differences"] == []
    assert second["evolution_authority"] is False


def test_g7_reproducibility_rejects_incomplete_measurement_coverage(tmp_path, monkeypatch):
    from aether.core import sleep_engine

    monkeypatch.setattr(db_module, "DB_PATH", tmp_path / "g7-incomplete.db")
    monkeypatch.setattr(sleep_engine, "code_fingerprint", lambda: "b" * 40)
    monkeypatch.setattr(sleep_engine, "_g3_shadow_report", lambda: {
        "nodes": 1, "hyperedges": 0, "e1_backed_structural_nodes": 1,
        "evidence_backed_edges": 0, "confidence_discrepancies": 0,
        "invariants": {"valid": True},
    })
    now = datetime.now(timezone.utc)
    monkeypatch.setenv("GITHUB_SHA", "a" * 40)
    monkeypatch.setenv("GITHUB_RUN_ID", "run-g7-incomplete")
    monkeypatch.setenv("AETHER_G7_RUN_STARTED_AT", (now - timedelta(minutes=5)).isoformat())
    rows = [{
        "repo_sha": "a" * 40, "profile": "health", "target": None,
        "started_at": now.isoformat(), "status": "completed",
        "payload_digest": "digest-health", "limitations": ["partial"],
        "coverage": {"complete": False, "files_skipped": 1},
        "host": {"host_class": "gh-linux-x64"},
    }]
    monkeypatch.setattr(db_module, "read_measurement_ledger", lambda _limit: rows)
    report = sleep_engine.g7_reproducibility_report()
    assert report["status"] == "awaiting_independent_run"
    assert report["run"]["observations"][0]["coverage_complete"] is False


def test_g7_coverage_accepts_documented_profile_limitations_when_coverage_is_complete(tmp_path, monkeypatch):
    from aether.core import sleep_engine

    monkeypatch.setattr(db_module, "DB_PATH", tmp_path / "g7-limits.db")
    monkeypatch.setattr(sleep_engine, "code_fingerprint", lambda: "b" * 40)
    monkeypatch.setattr(sleep_engine, "_g3_shadow_report", lambda: {
        "nodes": 1, "hyperedges": 0, "e1_backed_structural_nodes": 1,
        "evidence_backed_edges": 0, "confidence_discrepancies": 0,
        "invariants": {"valid": True},
    })
    now = datetime.now(timezone.utc)
    monkeypatch.setenv("GITHUB_SHA", "a" * 40)
    monkeypatch.setenv("GITHUB_RUN_ID", "run-g7-limits")
    monkeypatch.setenv("AETHER_G7_RUN_STARTED_AT", (now - timedelta(minutes=5)).isoformat())
    rows = [
        {"repo_sha": "a" * 40, "profile": "health", "target": None,
         "started_at": now.isoformat(), "status": "completed",
         "payload_digest": "digest-health", "limitations": [],
         "coverage": {}, "host": {"host_class": "gh-linux-x64"}},
        {"repo_sha": "a" * 40, "profile": "source_inventory", "target": "tests/aether/corpus",
         "started_at": now.isoformat(), "status": "completed",
         "payload_digest": "digest-source", "limitations": ["textual imports only"],
         "coverage": {"files_seen": 12, "files_skipped": 0},
         "host": {"host_class": "gh-linux-x64"}},
        {"repo_sha": "a" * 40, "profile": "source_inventory", "target": "tests/aether/corpus/mini-project",
         "started_at": now.isoformat(), "status": "completed",
         "payload_digest": "digest-mini", "limitations": ["textual imports only"],
         "coverage": {"files_seen": 4, "files_skipped": 0},
         "host": {"host_class": "gh-linux-x64"}},
        {"repo_sha": "a" * 40, "profile": "dependencies", "target": None,
         "started_at": now.isoformat(), "status": "completed",
         "payload_digest": "digest-deps", "limitations": [],
         "coverage": {"complete": True}, "host": {"host_class": "gh-linux-x64"}},
        {"repo_sha": "a" * 40, "profile": "binary_header",
         "target": "tests/aether/corpus/generated/sample.elf",
         "started_at": now.isoformat(), "status": "completed",
         "payload_digest": "digest-binary", "limitations": [],
         "coverage": {"ratio": 1.0}, "host": {"host_class": "gh-linux-x64"}},
    ]
    monkeypatch.setattr(db_module, "read_measurement_ledger", lambda _limit: rows)
    report = sleep_engine.g7_reproducibility_report()
    assert all(item["coverage_complete"] for item in report["run"]["observations"])


def test_g7_coverage_rejects_partial_ratio_and_skipped_files(tmp_path, monkeypatch):
    from aether.core import sleep_engine

    monkeypatch.setattr(db_module, "DB_PATH", tmp_path / "g7-partial-coverage.db")
    monkeypatch.setattr(sleep_engine, "code_fingerprint", lambda: "b" * 40)
    monkeypatch.setattr(sleep_engine, "_g3_shadow_report", lambda: {
        "nodes": 1, "hyperedges": 0, "e1_backed_structural_nodes": 1,
        "evidence_backed_edges": 0, "confidence_discrepancies": 0,
        "invariants": {"valid": True},
    })
    now = datetime.now(timezone.utc)
    monkeypatch.setenv("GITHUB_SHA", "a" * 40)
    monkeypatch.setenv("GITHUB_RUN_ID", "run-g7-partial")
    monkeypatch.setenv("AETHER_G7_RUN_STARTED_AT", (now - timedelta(minutes=5)).isoformat())
    rows = [
        {"repo_sha": "a" * 40, "profile": profile, "target": target,
         "started_at": now.isoformat(), "status": "completed",
         "payload_digest": "digest-" + profile, "limitations": [],
         "coverage": coverage, "host": {"host_class": "gh-linux-x64"}}
        for profile, target, coverage in (
            ("health", None, {}),
            ("source_inventory", "tests/aether/corpus", {"ratio": 0.8}),
            ("source_inventory", "tests/aether/corpus/mini-project", {"files_skipped": 1}),
            ("dependencies", None, {"complete": True}),
            ("binary_header", "tests/aether/corpus/generated/sample.elf", {"ratio": 1.0}),
        )
    ]
    monkeypatch.setattr(db_module, "read_measurement_ledger", lambda _limit: rows)
    report = sleep_engine.g7_reproducibility_report()
    by_profile = {item["profile"]: item["coverage_complete"] for item in report["run"]["observations"]}
    assert by_profile["source_inventory:tests/aether/corpus"] is False
    assert by_profile["source_inventory:tests/aether/corpus/mini-project"] is False


def test_g7_coverage_completeness_rejects_invalid_ranges_and_malformed_markers():
    from aether.core.sleep_engine import _g7_coverage_complete

    assert _g7_coverage_complete({})
    assert _g7_coverage_complete({"files_seen": 12, "files_skipped": 0})
    assert _g7_coverage_complete({"ratio": 1.0, "complete": True})
    assert not _g7_coverage_complete({"ratio": 1.1})
    assert not _g7_coverage_complete({"ratio": -0.1})
    assert not _g7_coverage_complete({"files_skipped": -1})
    assert not _g7_coverage_complete({"files_skipped": True})
    assert not _g7_coverage_complete({"complete": "true"})
    assert not _g7_coverage_complete({"files_seen": 10, "files_total": 12})
    assert not _g7_coverage_complete({"files_seen": -1, "files_total": 12})



def test_g5_soak_counts_unique_replayed_pulse_runs_and_requires_fresh_three_nights(tmp_path, monkeypatch):
    from aether.core.sleep_engine import _g5_codelet_soak_status

    monkeypatch.setattr(db_module, "DB_PATH", tmp_path / "g5-independent.db")
    now = datetime.now(timezone.utc)
    with db_module.connect() as db:
        for hours_ago in (48, 40, 32, 24, 16, 8, 0):
            created = (now - timedelta(hours=hours_ago)).isoformat()
            payload = {
                "mode": "shadow", "determinism_verified": True,
                "selection_authority": "legacy", "run_id": f"independent-{hours_ago}",
                "shadow_overhead_ms": 125.0, "pulse_duration_ms": 900.0,
                "selection_changed": hours_ago in (0, 8),
                "overlap": 2, "capacity": 3,
                "drive_comparison": {"mean_absolute_delta": 0.25},
            }
            db.execute(
                "INSERT INTO episodes(content,source,created_at) VALUES(?,?,?)",
                ("G5 codelet shadow: " + json.dumps(payload), "g5_codelet_shadow", created),
            )
        # Duplicate persistence from one Actions run is not an independent comparison.
        duplicate = {
            "mode": "shadow", "determinism_verified": True,
            "selection_authority": "legacy", "run_id": "independent-0",
            "shadow_overhead_ms": 125.0, "pulse_duration_ms": 900.0,
            "selection_changed": True, "overlap": 2, "capacity": 3,
            "drive_comparison": {"mean_absolute_delta": 0.25},
        }
        db.execute(
            "INSERT INTO episodes(content,source,created_at) VALUES(?,?,?)",
            ("G5 codelet shadow: " + json.dumps(duplicate), "g5_codelet_shadow", now.isoformat()),
        )
        for days_ago in (2, 1, 0):
            created = (now - timedelta(days=days_ago)).isoformat()
            payload = {
                "trigger": "schedule", "comparison_gate": True,
                "pipeline_success": True, "max_shadow_overhead_ms": 125.0,
            }
            db.execute(
                "INSERT INTO telemetry_reports(content,outcome,created_at) VALUES(?,?,?)",
                (json.dumps(payload), "g5_codelet_shadow_nightly_report", created),
            )
    status = _g5_codelet_soak_status()
    assert status["comparison_count"] == 7
    assert status["independent_run_count"] == 7
    assert status["night_span_hours"] >= 48
    assert status["selection_change_count"] == 2
    assert status["selection_change_rate"] == round(2 / 7, 6)
    assert status["mean_overlap_ratio"] == round(2 / 3, 6)
    assert status["mean_drive_absolute_delta"] == 0.25
    assert status["max_pulse_duration_ms"] == 900.0
    assert status["eligible"] is True


def test_g5_seven_day_monitor_is_reported_without_blocking_three_night_gate(tmp_path, monkeypatch):
    from aether.core.sleep_engine import _g5_codelet_soak_status

    monkeypatch.setattr(db_module, "DB_PATH", tmp_path / "g5-seven-day.db")
    now = datetime.now(timezone.utc)
    with db_module.connect() as db:
        for hours_ago in (48, 40, 32, 24, 16, 8, 0):
            created = (now - timedelta(hours=hours_ago)).isoformat()
            payload = {
                "mode": "shadow", "determinism_verified": True,
                "selection_authority": "legacy", "run_id": f"seven-day-{hours_ago}",
                "shadow_overhead_ms": 125.0,
            }
            db.execute(
                "INSERT INTO episodes(content,source,created_at) VALUES(?,?,?)",
                ("G5 codelet shadow: " + json.dumps(payload), "g5_codelet_shadow", created),
            )
        for days_ago in (2, 1, 0):
            created = (now - timedelta(days=days_ago)).isoformat()
            payload = {
                "trigger": "schedule", "comparison_gate": False,
                "pipeline_success": True, "max_shadow_overhead_ms": 125.0,
            }
            db.execute(
                "INSERT INTO telemetry_reports(content,outcome,created_at) VALUES(?,?,?)",
                (json.dumps(payload), "g5_codelet_shadow_nightly_report", created),
            )
    status = _g5_codelet_soak_status()
    assert status["eligible"] is True
    assert status["seven_day_monitor"]["complete"] is False
    assert status["seven_day_monitor"]["blocking"] is False
    assert status["seven_day_monitor"]["scheduled_nights"] == 3


def test_g5_runtime_gate_monitors_active_codelet_overhead_after_activation(tmp_path, monkeypatch):
    from aether.core.sleep_engine import _g5_codelet_soak_status

    monkeypatch.setattr(db_module, "DB_PATH", tmp_path / "g5-active-overhead.db")
    now = datetime.now(timezone.utc)
    with db_module.connect() as db:
        for hours_ago in (48, 40, 32, 24, 16, 8, 0):
            created = (now - timedelta(hours=hours_ago)).isoformat()
            payload = {
                "mode": "shadow", "selection_authority": "legacy",
                "determinism_verified": True, "run_id": f"shadow-{hours_ago}",
                "shadow_overhead_ms": 120.0,
            }
            db.execute(
                "INSERT INTO episodes(content,source,created_at) VALUES(?,?,?)",
                ("G5 codelet shadow: " + json.dumps(payload), "g5_codelet_shadow", created),
            )
        active_payload = {
            "mode": "active", "selection_authority": "shadow",
            "determinism_verified": True, "run_id": "active-run",
            "shadow_overhead_ms": 6000.0,
        }
        db.execute(
            "INSERT INTO episodes(content,source,created_at) VALUES(?,?,?)",
            ("G5 codelet shadow: " + json.dumps(active_payload), "g5_codelet_shadow", now.isoformat()),
        )
        for days_ago in (2, 1, 0):
            created = (now - timedelta(days=days_ago)).isoformat()
            payload = {
                "trigger": "schedule", "pipeline_success": True,
                "max_shadow_overhead_ms": 120.0,
            }
            db.execute(
                "INSERT INTO telemetry_reports(content,outcome,created_at) VALUES(?,?,?)",
                (json.dumps(payload), "g5_codelet_shadow_nightly_report", created),
            )
    status = _g5_codelet_soak_status()
    assert status["independent_run_count"] == 7
    assert status["runtime_run_count"] == 8
    assert status["max_shadow_overhead_ms"] == 6000.0
    assert status["overhead_gate"] is False
    assert status["eligible"] is False
