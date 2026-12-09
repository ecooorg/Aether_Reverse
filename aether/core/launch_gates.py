"""Read-only, fail-closed GROUND/TRACE launch-gate aggregator."""
from __future__ import annotations

import json
from datetime import datetime, timezone
from pathlib import Path

from aether.config_loader import load_settings
from aether.core.metrics import load_metric_registry
from aether.core.trace_preregistration import verify_prediction_chain
from aether.core.trace_uncertainty import evaluate_trace_cycle_gate
from aether.storage.db import connect

ROOT = Path(__file__).resolve().parents[2]


def _item(status, reason, evidence=None, manual=False):
    return {
        "status": status,
        "reason": reason,
        "evidence": evidence or {},
        "manual_acceptance_required": manual,
    }


def evaluate_launch_gates(repo_root=None):
    """Evaluate available acceptance evidence without changing modes or granting authority."""
    root = Path(repo_root or ROOT).resolve()
    settings = load_settings()
    gates = {
        "GROUND-G0": _item("documented", "baseline safety contracts are tracked in the stage roadmap"),
        "GROUND-G1": _item("documented", "read-only measurement and ledger acceptance is tracked in the stage roadmap"),
        "GROUND-G2": _item("documented", "graph schema and structural indexing acceptance is tracked in the stage roadmap"),
    }
    try:
        from aether.core.sleep_engine import (
            _g3_soak_status,
            _g5_codelet_soak_status,
            _g6_quality_gate_report,
        )
        g3 = _g3_soak_status()
        gates["GROUND-G3"] = _item(
            "passed" if g3.get("eligible") is True else "pending",
            "three consecutive valid scheduled nights spanning at least 48 hours" if g3.get("eligible") is True
            else "G3 scheduled-night soak is incomplete or invalid",
            g3,
        )
        g5 = _g5_codelet_soak_status()
        gates["GROUND-G5"] = _item(
            "passed" if g5.get("eligible") is True else "pending",
            "independent shadow comparison and scheduled-night criteria" if g5.get("eligible") is True
            else "G5 shadow comparison or calendar soak is incomplete",
            g5,
        )
        quality = _g6_quality_gate_report()
        registry = load_metric_registry()
        required = sorted(registry)
        with connect() as db:
            baseline_rows = db.execute(
                """SELECT metric_id,n,noisy,created_at FROM baselines
                   WHERE created_at >= datetime('now','-14 days')
                   ORDER BY created_at DESC"""
            ).fetchall()
        latest = {}
        for row in baseline_rows:
            latest.setdefault(row["metric_id"], dict(row))
        missing = [
            metric_id for metric_id in required
            if metric_id not in latest
            or int(latest[metric_id].get("n") or 0) < int(registry[metric_id].get("min_runs", 1))
            or int(latest[metric_id].get("noisy") or 0) != 0
        ]
        g4_passed = not missing and quality.get("status") in {"passed", "pass", "completed"}
        gates["GROUND-G4"] = _item(
            "passed" if g4_passed else "pending",
            "fresh calibrated baselines and quality gate" if g4_passed
            else "one or more metric baselines or quality-gate evidence are missing",
            {"quality_gate": quality, "missing_or_noisy_metrics": missing},
        )
    except Exception as exc:
        gates["GROUND-G3/G4/G5"] = _item("undetermined", type(exc).__name__)

    # Manual acceptance is never inferred from a CI run or a static page load.
    pwa_path = root / "aether" / "state" / "g6_pwa_acceptance.json"
    pwa = {}
    try:
        pwa = json.loads(pwa_path.read_text(encoding="utf-8"))
    except (OSError, ValueError):
        pwa = {}
    pwa_passed = (
        isinstance(pwa, dict)
        and pwa.get("manual_acceptance") is True
        and pwa.get("owner_verified") is True
        and isinstance(pwa.get("run_ref"), str)
        and bool(pwa.get("run_ref"))
    )
    gates["GROUND-G6-PWA"] = _item(
        "passed" if pwa_passed else "pending",
        "owner-recorded manual PWA acceptance" if pwa_passed else "manual owner PWA acceptance record is absent",
        {"record_present": bool(pwa), "run_ref": pwa.get("run_ref") if isinstance(pwa, dict) else None},
        manual=True,
    )

    try:
        with connect() as db:
            rows = db.execute(
                """SELECT created_at,content FROM telemetry_reports
                   WHERE outcome='g7_storage_nightly_report'
                   ORDER BY created_at DESC LIMIT 100"""
            ).fetchall()
        nights = set()
        valid_snapshots = 0
        for row in rows:
            try:
                snapshot = json.loads(row["content"] or "{}")
                created = datetime.fromisoformat(str(row["created_at"]).replace("Z", "+00:00"))
                if created.tzinfo is None:
                    created = created.replace(tzinfo=timezone.utc)
                database = snapshot.get("database") if isinstance(snapshot, dict) else None
                graph = snapshot.get("graph") if isinstance(snapshot, dict) else None
                if (
                    isinstance(snapshot, dict)
                    and snapshot.get("schema") == "aether_storage_snapshot@1"
                    and isinstance(database, dict) and database.get("status") == "available"
                    and isinstance(graph, dict) and graph.get("status") == "available"
                ):
                    nights.add(created.date().isoformat())
                    valid_snapshots += 1
            except (TypeError, ValueError):
                continue
        retention_path = root / "aether" / "state" / "g7_retention_acceptance.json"
        retention = {}
        try:
            retention = json.loads(retention_path.read_text(encoding="utf-8"))
        except (OSError, ValueError):
            retention = {}
        retention_verified = (
            isinstance(retention, dict)
            and retention.get("retention_soak_passed") is True
            and retention.get("owner_verified") is True
            and isinstance(retention.get("run_ref"), str)
            and bool(retention.get("run_ref"))
            and int(retention.get("distinct_nights", 0)) >= 14
        )
        g7_passed = len(nights) >= 14 and retention_verified
        gates["GROUND-G7-RETENTION"] = _item(
            "passed" if g7_passed else "pending",
            "14-night storage snapshots and separately verified retention report"
            if g7_passed else "14-night retention/size soak and owner-verified result are required",
            {"distinct_nights": len(nights), "valid_snapshots": valid_snapshots,
             "selected_nights": sorted(nights)[-14:],
             "retention_record_present": bool(retention),
             "retention_run_ref": retention.get("run_ref") if isinstance(retention, dict) else None},
            manual=True,
        )
    except Exception as exc:
        gates["GROUND-G7-RETENTION"] = _item("undetermined", type(exc).__name__)

    try:
        chain = verify_prediction_chain()
    except Exception:
        chain = {"verified": False, "reason": "prediction_chain_unavailable"}
    for phase in ("TRACE-T0-01", "TRACE-T0-02", "TRACE-T0-03", "TRACE-T0-04"):
        gates[phase] = _item("documented", "historical T0 acceptance is recorded in the stage roadmap")
    gates["TRACE-T2-01/02"] = _item(
        "passed" if chain.get("verified") is True else "pending",
        "immutable preregistration and Safety Ledger chain verifies" if chain.get("verified") is True
        else "prediction chain missing or invalid",
        chain,
    )
    gates["TRACE-T2-03"] = _item(
        "pending",
        "requires exact candidate SHA, registered intent, evidence IDs, S3 PSI and independent Critic result",
        {"pipeline_integration": "implemented_fail_closed", "candidate_trials": "not_yet_recorded"},
    )

    try:
        with connect() as db:
            trace_rows = db.execute(
                """SELECT content FROM telemetry_reports
                   WHERE outcome='trace_cycle_readiness' ORDER BY created_at DESC LIMIT 100"""
            ).fetchall()
    except Exception:
        trace_rows = []
    cycle_reports = []
    for row in trace_rows:
        try:
            value = json.loads(row["content"] or "{}")
            if isinstance(value, dict):
                cycle_reports.append(value)
        except (TypeError, ValueError):
            continue
    try:
        trace_t1 = evaluate_trace_cycle_gate(cycle_reports)
    except (TypeError, ValueError):
        trace_t1 = {"status": "undetermined", "cycle_gate_passed": False}
    gates["TRACE-T1"] = _item(
        "passed" if trace_t1.get("cycle_gate_passed") is True else "pending",
        "seven unique complete cycles with zero PV violations and GROUND agreement"
        if trace_t1.get("cycle_gate_passed") is True else "TRACE T1 cycle evidence is incomplete",
        trace_t1,
    )
    gates["TRACE-T0-05"] = _item(
        "documented", "seeded-history enumeration probe has a prior exact-SHA measurement; it is not a full candidate-cycle measurement",
        {"historical_run": "48351150085"},
    )
    try:
        from aether.core.verification_cost import verification_cycle_cost_report
        cost_report = verification_cycle_cost_report()
    except Exception:
        cost_report = {"status": "undetermined", "sample_count": 0}
    gates["TRACE-T0-07"] = _item(
        "passed" if cost_report.get("status") == "measured" else "pending",
        "at least one complete candidate verification cycle has been measured"
        if cost_report.get("status") == "measured"
        else "full candidate-cycle cost requires an observed end-to-end candidate cycle",
        cost_report,
    )
    gates["TRACE-T1-calendar"] = _item(
        "pending", "seven-day calendar soak and owner acceptance are not inferred from development-cycle tests"
    )
    gates["TRACE-T0-08"] = _item("not_started", "full verification-cost budget decision remains open")
    gates["TRACE-T0-09"] = _item("not_started", "verification-run cadence and owner budget remain open")
    gates["TRACE-T2-04+"] = _item("not_started", "remaining T2 safety-envelope tasks are not accepted")
    gates["TRACE-T3"] = _item("not_started", "Evolution Launch Gates phase acceptance is not complete")
    gates["TRACE-T4"] = _item(
        "not_started", "T4-01/T4-03 are preparatory components only; retrodiction benchmarks and full /why acceptance remain open"
    )
    for phase in ("TRACE-T5", "TRACE-T6", "TRACE-T7", "TRACE-T8"):
        gates[phase] = _item("not_started", "phase-specific acceptance harness or calendar evidence not yet registered")

    evolution_enabled = settings.get("security", {}).get("evolution_enabled") is True
    passed = [key for key, value in gates.items() if value["status"] == "passed"]
    pending = [key for key, value in gates.items() if value["status"] != "passed"]
    return {
        "schema": "aether-launch-readiness@1",
        "generated_at": datetime.now(timezone.utc).isoformat(),
        "overall": "blocked" if pending or not evolution_enabled else "ready_for_owner_decision",
        "launch_gates_passed": len(passed),
        "launch_gates_total": len(gates),
        "pending_gates": pending,
        "gates": gates,
        "evolution_enabled": evolution_enabled,
        "evolution_authority": False,
        "candidate_execution_authorized": False,
        "note": "This report is diagnostic only. It never changes configuration, autonomy level or launch authority.",
    }
