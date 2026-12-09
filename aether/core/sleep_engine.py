import json
import math
import os
from pathlib import Path
from datetime import datetime, timedelta, timezone

from aether.storage.db import connect, reflect, checkpoint, recent_episodes, recent_reflections, recent_telemetry, compact_measurement_ledger, compact_telemetry_reports
from aether.skills.repo_inspector import inspect_repository
from aether.core.hypergraph import load_graph, spreading_activation
from aether.core.telemetry import collect_storage_snapshot, summarize_storage_growth
from aether.bridge.measurement import code_fingerprint
from aether.core.metrics import evaluate_quality_gate
from aether.core.evidence import evaluate_graph, evidence_for_edge, check_graph_invariants
from aether.llm.gemini_client import generate, has_api_key, reset_pulse_budget
from aether.config_loader import load_settings
from aether.core.g5_activation import load_g5_activation_state
from aether.core.memory import load_core_memory


def _g3_shadow_report():
    graph = load_graph()
    evaluated = evaluate_graph(graph)
    evidence_lookup = {
        edge.get("id"): evidence_for_edge(edge.get("evidence_ids", []))
        for edge in evaluated["graph"].get("hyperedges", [])
    }
    invariants = check_graph_invariants(evaluated["graph"], evidence_lookup)
    seeds = [
        node["id"] for node in evaluated["graph"].get("nodes", [])
        if node.get("type") == "module" and node.get("status") == "active"
    ][:5]
    activation = spreading_activation(seeds, persist=False) if seeds else []
    previous_confidence = {
        edge.get("id"): float(edge.get("confidence", 0))
        for edge in graph.get("hyperedges", []) if edge.get("id")
    }
    confidence_deltas = [
        {"edge_id": item.get("edge_id"),
         "previous": previous_confidence[item["edge_id"]],
         "proposed": float(item.get("confidence", 0)),
         "delta": abs(float(item.get("confidence", 0)) - previous_confidence[item["edge_id"]])}
        for item in evaluated.get("edges", [])
        if item.get("edge_id") in previous_confidence
    ]
    unexplained_discrepancies = [item for item in confidence_deltas if item["delta"] > 0.2]
    structural_nodes = [
        node for node in graph.get("nodes", [])
        if node.get("origin") == "structural"
    ]
    return {
        "mode": "shadow",
        "nodes": len(graph.get("nodes", [])),
        "hyperedges": len(graph.get("hyperedges", [])),
        "structural_nodes": len(structural_nodes),
        "e1_backed_structural_nodes": sum(bool(node.get("evidence_ids")) for node in structural_nodes),
        "evidence_backed_edges": sum(bool(e.get("evidence_ids")) for e in graph.get("hyperedges", [])),
        "evaluated_edges": len(evaluated.get("edges", [])),
        "confidence_discrepancies": len(unexplained_discrepancies),
        "max_confidence_delta": max((item["delta"] for item in confidence_deltas), default=0.0),
        "coherence": evaluated.get("coherence"),
        "invariants": invariants,
        "activation_count": len(activation),
        "activation_seeds": seeds,
    }



def _g3_soak_status():
    """Read only scheduled-night reports; push-triggered runs never count as soak."""
    rows = recent_telemetry("g3_shadow_report", 30)

    by_night = {}
    for row in rows:
        content = row["content"] or ""
        prefix = "G3 shadow report: "
        if not content.startswith(prefix):
            continue
        try:
            report = json.loads(content[len(prefix):])
            created = datetime.fromisoformat(str(row["created_at"]).replace("Z", "+00:00"))
        except (TypeError, ValueError, json.JSONDecodeError):
            continue
        if created.tzinfo is None:
            created = created.replace(tzinfo=timezone.utc)
        else:
            created = created.astimezone(timezone.utc)
        if report.get("trigger") != "schedule":
            continue
        invariants = report.get("invariants") or {}
        valid = (
            invariants.get("valid") is True
            and report.get("confidence_discrepancies", 999) == 0
            and report.get("structural_nodes", 0) > 0
            and report.get("e1_backed_structural_nodes") == report.get("structural_nodes")
        )
        night = created.date().isoformat()
        if night not in by_night:
            by_night[night] = {
                "created_at": created,
                "valid": valid,
            }

    selected = sorted(by_night.values(), key=lambda item: item["created_at"])[-3:]
    span_hours = (
        (selected[-1]["created_at"] - selected[0]["created_at"]).total_seconds() / 3600
        if len(selected) >= 2 else 0.0
    )
    selected_dates = [item["created_at"].date() for item in selected]
    consecutive_nights = (
        len(selected_dates) == 3
        and (selected_dates[1] - selected_dates[0]).days == 1
        and (selected_dates[2] - selected_dates[1]).days == 1
    )
    eligible = (
        consecutive_nights
        and span_hours >= 48.0
        and all(item["valid"] for item in selected)
    )
    return {
        "eligible": eligible,
        "required_hours": 48,
        "required_nightly_reports": 3,
        "distinct_nights": len(by_night),
        "selected_nights": [
            item["created_at"].date().isoformat() for item in selected
        ],
        "span_hours": round(span_hours, 2),
        "consecutive_nights": consecutive_nights,
        "all_reports_valid": bool(selected) and all(item["valid"] for item in selected),
        "long_term_seven_day_monitoring": "continues_non_blocking",
    }



def _g5_codelet_soak_status():
    """Evaluate independent G5 shadow runs, consecutive scheduled nights and the rolling monitor."""
    with connect() as db:
        comparison_rows = db.execute(
            """SELECT content,created_at FROM episodes
               WHERE source='g5_codelet_shadow'
               ORDER BY id DESC LIMIT 500"""
        ).fetchall()
        nightly_rows = recent_telemetry("g5_codelet_shadow_nightly_report", 100)

    by_run = {}
    latest_drive_comparison = None
    owner_priority_violations = 0
    owner_priority_checks = 0
    for row in comparison_rows:
        try:
            prefix = "G5 codelet shadow: "
            content = row["content"] or ""
            if not content.startswith(prefix):
                continue
            payload = json.loads(content[len(prefix):])
            run_id = payload.get("run_id")
            if (
                not isinstance(run_id, str) or not run_id
                or payload.get("mode") not in {"shadow", "active"}
                or payload.get("selection_authority") not in {"legacy", "shadow"}
            ):
                continue
            created = datetime.fromisoformat(str(row["created_at"]).replace("Z", "+00:00"))
            if created.tzinfo is None:
                created = created.replace(tzinfo=timezone.utc)
            created = created.astimezone(timezone.utc)
            overhead = payload.get("shadow_overhead_ms")
            if (
                isinstance(overhead, bool) or not isinstance(overhead, (int, float))
                or not math.isfinite(float(overhead)) or overhead < 0
            ):
                overhead = None
            owner_check = payload.get("owner_message") is True
            if owner_check:
                owner_priority_checks += 1
                if payload.get("owner_priority_safe") is not True:
                    owner_priority_violations += 1
            overlap = payload.get("overlap")
            capacity = payload.get("capacity")
            drive_comparison = payload.get("drive_comparison")
            drive_delta = (
                drive_comparison.get("mean_absolute_delta")
                if isinstance(drive_comparison, dict) else None
            )
            pulse_duration = payload.get("pulse_duration_ms")
            record = {
                "created_at": created,
                "mode": payload.get("mode"),
                "selection_authority": payload.get("selection_authority"),
                "determinism_verified": payload.get("determinism_verified") is True,
                "shadow_overhead_ms": float(overhead) if overhead is not None else None,
                "pulse_duration_ms": (
                    float(pulse_duration)
                    if isinstance(pulse_duration, (int, float))
                    and not isinstance(pulse_duration, bool)
                    and math.isfinite(float(pulse_duration))
                    and pulse_duration >= 0 else None
                ),
                "selection_changed": payload.get("selection_changed") is True,
                "overlap_ratio": (
                    max(0.0, min(1.0, float(overlap) / float(capacity)))
                    if isinstance(overlap, (int, float)) and not isinstance(overlap, bool)
                    and isinstance(capacity, (int, float)) and not isinstance(capacity, bool)
                    and capacity > 0 else None
                ),
                "drive_mean_absolute_delta": (
                    float(drive_delta)
                    if isinstance(drive_delta, (int, float))
                    and not isinstance(drive_delta, bool)
                    and math.isfinite(float(drive_delta))
                    and drive_delta >= 0 else None
                ),
            }
            existing = by_run.get(run_id)
            if existing is None or created > existing["created_at"]:
                by_run[run_id] = record
            if latest_drive_comparison is None and isinstance(payload.get("drive_comparison"), dict):
                latest_drive_comparison = payload["drive_comparison"]
        except (TypeError, ValueError, json.JSONDecodeError):
            continue

    run_records = sorted(by_run.values(), key=lambda item: item["created_at"])
    shadow_run_records = [
        item for item in run_records
        if item["mode"] == "shadow" and item["selection_authority"] == "legacy"
    ]
    comparisons = [
        item["created_at"] for item in shadow_run_records
        if item["determinism_verified"]
    ]
    span_hours = (
        (comparisons[-1] - comparisons[0]).total_seconds() / 3600
        if len(comparisons) >= 2 else 0.0
    )
    overhead_samples = [
        item["shadow_overhead_ms"] for item in run_records
        if item["shadow_overhead_ms"] is not None
    ]
    determinism_failures = sum(not item["determinism_verified"] for item in run_records)
    pulse_samples = [item["pulse_duration_ms"] for item in run_records if item["pulse_duration_ms"] is not None]
    overlap_samples = [item["overlap_ratio"] for item in run_records if item["overlap_ratio"] is not None]
    drive_delta_samples = [
        item["drive_mean_absolute_delta"] for item in run_records
        if item["drive_mean_absolute_delta"] is not None
    ]
    selection_change_count = sum(item["selection_changed"] for item in run_records)
    overhead_gate = (
        len(run_records) >= 7
        and len(overhead_samples) == len(run_records)
        and max(overhead_samples, default=math.inf) <= 5000
    )
    comparison_gate = (
        len(shadow_run_records) >= 7
        and len(comparisons) == len(shadow_run_records)
        and span_hours >= 48.0
        and overhead_gate
        and determinism_failures == 0
        and owner_priority_violations == 0
    )
    by_night = {}
    now = datetime.now(timezone.utc)
    for row in nightly_rows:
        try:
            payload = json.loads(row["content"] or "{}")
            created = datetime.fromisoformat(str(row["created_at"]).replace("Z", "+00:00"))
            if created.tzinfo is None:
                created = created.replace(tzinfo=timezone.utc)
            created = created.astimezone(timezone.utc)
            if payload.get("trigger") != "schedule":
                continue
            night = created.date().isoformat()
            valid = (
                payload.get("pipeline_success") is True
                and isinstance(payload.get("max_shadow_overhead_ms"), (int, float))
                and not isinstance(payload.get("max_shadow_overhead_ms"), bool)
                and math.isfinite(float(payload.get("max_shadow_overhead_ms")))
                and 0 <= payload.get("max_shadow_overhead_ms") <= 5000
            )
            current = by_night.get(night)
            if current is None or created > current["created_at"]:
                by_night[night] = {
                    "created_at": created,
                    "valid": valid,
                    "run_id": str(payload.get("run_id", "")),
                    "pipeline_failure_runs_7d": [
                        str(item) for item in payload.get("pipeline_failure_runs_7d", [])
                        if isinstance(item, str) and item
                    ],
                }
        except (TypeError, ValueError, json.JSONDecodeError):
            continue

    selected = sorted(by_night.values(), key=lambda item: item["created_at"])[-3:]
    dates = [item["created_at"].date() for item in selected]
    consecutive = (
        len(dates) == 3
        and (dates[1] - dates[0]).days == 1
        and (dates[2] - dates[1]).days == 1
    )
    night_span_hours = (
        (selected[-1]["created_at"] - selected[0]["created_at"]).total_seconds() / 3600
        if len(selected) == 3 else 0.0
    )
    latest_night_age_hours = (
        max(0.0, (now - selected[-1]["created_at"]).total_seconds() / 3600)
        if selected else None
    )
    recent_cutoff = now - timedelta(days=7)
    recent_nights = [
        item for item in by_night.values()
        if item["created_at"] >= recent_cutoff
    ]
    seven_day_failures = sum(not item["valid"] for item in recent_nights)
    pipeline_failure_ids = sorted({
        run_id for item in recent_nights for run_id in item["pipeline_failure_runs_7d"]
    })
    seven_day_monitor = {
        "window_days": 7,
        "scheduled_nights": len(recent_nights),
        "valid_nights": len(recent_nights) - seven_day_failures,
        "failed_nights": seven_day_failures,
        "pipeline_failure_count": len(pipeline_failure_ids),
        "pipeline_failure_runs": pipeline_failure_ids,
        "complete": len(recent_nights) >= 7 and seven_day_failures == 0 and not pipeline_failure_ids,
        "blocking": False,
    }
    nightly_reports_valid = len(selected) == 3 and all(item["valid"] for item in selected)
    night_gate = (
        consecutive and night_span_hours >= 48.0
        and latest_night_age_hours is not None and latest_night_age_hours <= 36.0
        and nightly_reports_valid
    )
    return {
        "mode": "shadow",
        "comparison_count": len(comparisons),
        "independent_run_count": len(shadow_run_records),
        "runtime_run_count": len(run_records),
        "determinism_failures": determinism_failures,
        "owner_priority_checks": owner_priority_checks,
        "comparison_run_ids": [
            run_id for run_id, item in sorted(by_run.items(), key=lambda pair: pair[1]["created_at"])
            if item["mode"] == "shadow" and item["selection_authority"] == "legacy"
        ],
        "comparison_span_hours": round(span_hours, 2),
        "comparison_gate": comparison_gate,
        "overhead_sample_count": len(overhead_samples),
        "overhead_gate": overhead_gate,
        "max_pulse_duration_ms": round(max(pulse_samples), 3) if pulse_samples else None,
        "selection_change_count": selection_change_count,
        "selection_change_rate": round(selection_change_count / len(run_records), 6) if run_records else None,
        "mean_overlap_ratio": round(sum(overlap_samples) / len(overlap_samples), 6) if overlap_samples else None,
        "mean_drive_absolute_delta": round(sum(drive_delta_samples) / len(drive_delta_samples), 6) if drive_delta_samples else None,
        "max_shadow_overhead_ms": round(max(overhead_samples), 3) if overhead_samples else None,
        "owner_priority_violations": owner_priority_violations,
        "latest_drive_comparison": latest_drive_comparison,
        "scheduled_nights": len(by_night),
        "selected_nights": [item["created_at"].date().isoformat() for item in selected],
        "selected_night_run_ids": [item["run_id"] for item in selected],
        "night_span_hours": round(night_span_hours, 2),
        "latest_night_age_hours": round(latest_night_age_hours, 2) if latest_night_age_hours is not None else None,
        "consecutive_nights": consecutive,
        "nightly_reports_valid": nightly_reports_valid,
        "seven_day_monitor": seven_day_monitor,
        "eligible": comparison_gate and night_gate,
        "selection_authority": "legacy",
    }


def _g6_quality_gate_report():
    """Display the §7.2 quality gate without blocking runtime behavior."""
    try:
        with connect() as db:
            row = db.execute(
                "SELECT host_json FROM observations WHERE status='completed' "
                "ORDER BY started_at DESC LIMIT 1"
            ).fetchone()
        if not row:
            return {"status": "not_evaluated", "reason": "no_completed_observation",
                    "mode": "report_only", "runtime_blocking": False}
        try:
            host_class = json.loads(row["host_json"] or "{}").get("host_class")
        except (TypeError, ValueError):
            host_class = None
        if not host_class:
            return {"status": "not_evaluated", "reason": "host_class_unavailable",
                    "mode": "report_only", "runtime_blocking": False}
        fingerprint = code_fingerprint()
        result = evaluate_quality_gate(fingerprint, host_class)
        gate = result.get("gate") or {}
        return {
            "status": gate.get("status", "undetermined"),
            "blocking_regressions": gate.get("blocking_regressions", []),
            "noisy_metrics": gate.get("noisy_metrics", []),
            "insufficient_metrics": gate.get("insufficient_metrics", []),
            "missing_correctness_metrics": gate.get("missing_correctness_metrics", []),
            "host_class": host_class,
            "code_fingerprint": fingerprint,
            "mode": "report_only",
            "runtime_blocking": False,
            "evolution_authority": False,
        }
    except Exception as exc:
        return {
            "status": "unavailable",
            "reason": type(exc).__name__,
            "mode": "report_only",
            "runtime_blocking": False,
            "evolution_authority": False,
        }


def _g6_grounding_report():
    """Compact owner-facing snapshot: measured facts, stale areas and blind modules."""
    from aether.storage.db import read_measurement_ledger

    graph = load_graph()
    nodes = graph.get("nodes", [])
    edges = graph.get("hyperedges", [])
    modules = [node for node in nodes if node.get("type") == "module"]
    tested = {
        source for edge in edges
        if edge.get("relation") == "tested_by"
        and edge.get("status", "active") == "active"
        and edge.get("evidence_ids")
        for source in edge.get("sources", [])
    }
    observations = read_measurement_ledger(100)
    with connect() as db:
        contradictions = db.execute(
            "SELECT COUNT(*) AS n FROM contradictions WHERE status='open'"
        ).fetchone()["n"]
    blind = sorted(
        modules,
        key=lambda node: (
            node.get("id") in tested,
            bool(node.get("evidence_ids")),
            str(node.get("id", "")),
        ),
    )[:5]
    return {
        "measured": {
            "observations": len(observations),
            "completed": sum(item.get("status") == "completed" for item in observations),
            "failed": sum(item.get("status") in {"failed", "timeout", "rejected"} for item in observations),
        },
        "stale": {
            "nodes": sum(node.get("status") == "stale" for node in nodes),
            "edges": sum(edge.get("status") == "stale" for edge in edges),
        },
        "open_contradictions": int(contradictions),
        "blind_modules": [
            {"id": node.get("id"), "path": node.get("path"),
             "tested": node.get("id") in tested,
             "evidence_count": len(node.get("evidence_ids", []))}
            for node in blind
        ],
        "provenance_categories": {
            "measured": sum(node.get("origin") == "measured" for node in nodes),
            "derived": sum(node.get("origin") == "structural" for node in nodes),
            "hypothesis": sum(node.get("origin") == "hypothesis" for node in nodes),
        },
        "mode": "read_only",
        "quality_gate": _g6_quality_gate_report(),
    }



def _g7_coverage_complete(coverage):
    """Validate completeness markers; descriptive limitations do not imply missing coverage."""
    if not isinstance(coverage, dict):
        return False
    if "complete" in coverage and coverage["complete"] is not True:
        return False
    for key in ("ratio", "fraction", "coverage_ratio"):
        if key in coverage:
            value = coverage[key]
            if (
                isinstance(value, bool) or not isinstance(value, (int, float))
                or not math.isfinite(float(value)) or not 0.0 <= float(value) <= 1.0
                or float(value) < 1.0
            ):
                return False
    if "files_skipped" in coverage:
        skipped = coverage["files_skipped"]
        if isinstance(skipped, bool) or not isinstance(skipped, int) or skipped != 0:
            return False
    if "files_seen" in coverage and "files_total" in coverage:
        seen, total = coverage["files_seen"], coverage["files_total"]
        if (
            isinstance(seen, bool) or not isinstance(seen, int) or seen < 0
            or isinstance(total, bool) or not isinstance(total, int) or total < 0
            or seen != total
        ):
            return False
    return True


def g7_reproducibility_report():
    """Persist a privacy-safe run envelope and compare it with an independent same-SHA run."""
    from aether.core.reproducibility import compare_reproducibility_runs
    from aether.storage.db import read_measurement_ledger

    repo_sha = os.getenv("GITHUB_SHA", "").strip().lower()
    run_id = str(os.getenv("AETHER_G7_RUN_ID") or os.getenv("GITHUB_RUN_ID", "")).strip()
    fingerprint = code_fingerprint()
    if len(repo_sha) != 40 or not run_id:
        return {
            "status": "undetermined",
            "reason": "repository_sha_or_run_id_unavailable",
            "evolution_authority": False,
            "runtime_blocking": False,
        }

    try:
        window_raw = os.getenv("AETHER_G7_RUN_STARTED_AT", "")
        window_start = datetime.fromisoformat(window_raw.replace("Z", "+00:00")) if window_raw else (
            datetime.now(timezone.utc) - timedelta(minutes=30)
        )
        if window_start.tzinfo is None:
            window_start = window_start.replace(tzinfo=timezone.utc)
        rows = read_measurement_ledger(100)
        current_rows = []
        for row in rows:
            if str(row.get("repo_sha", "")).lower() != repo_sha:
                continue
            try:
                started = datetime.fromisoformat(str(row.get("started_at", "")).replace("Z", "+00:00"))
                if started.tzinfo is None:
                    started = started.replace(tzinfo=timezone.utc)
            except (TypeError, ValueError):
                continue
            if started < window_start:
                continue
            current_rows.append((started, row))

        latest = {}
        for started, row in current_rows:
            profile = str(row.get("profile") or "")
            target = str(row.get("target") or "")
            key = profile + (":" + target if target else "")
            if not profile:
                continue
            if key not in latest or started > latest[key][0]:
                latest[key] = (started, row)
        selected = [latest[key][1] for key in sorted(latest)]
        hosts = {
            str((row.get("host") or {}).get("host_class") or "")
            for row in selected
        }
        host_class = next(iter(hosts)) if len(hosts) == 1 else ""
        shadow = _g3_shadow_report()
        invariants = shadow.get("invariants") or {}
        required_profiles = {
            "health",
            "source_inventory:tests/aether/corpus",
            "source_inventory:tests/aether/corpus/mini-project",
            "dependencies",
            "binary_header:tests/aether/corpus/generated/sample.elf",
        }
        present_profiles = {
            str(row.get("profile") or "") + (
                ":" + str(row.get("target")) if row.get("target") else ""
            )
            for row in selected
        }
        measurement_set_complete = present_profiles == required_profiles
        run = {
            "run_id": run_id,
            "repo_sha": repo_sha,
            "code_fingerprint": fingerprint,
            "host_class": host_class,
            "graph": {
                "nodes": int(shadow.get("nodes", 0)),
                "hyperedges": int(shadow.get("hyperedges", 0)),
                "e1_backed_nodes": int(shadow.get("e1_backed_structural_nodes", 0)),
                "e1_backed_edges": int(shadow.get("evidence_backed_edges", 0)),
                "invariants_valid": invariants.get("valid") is True,
                "confidence_discrepancies": int(shadow.get("confidence_discrepancies", 0)),
            },
            "observations": [
                {
                    "profile": str(row.get("profile") or "") + (
                        ":" + str(row.get("target")) if row.get("target") else ""
                    ),
                    "status": str(row.get("status") or ""),
                    "payload_digest": str(row.get("payload_digest") or ""),
                    "coverage_complete": (
                        row.get("status") == "completed"
                        and bool(row.get("payload_digest"))
                        and _g7_coverage_complete(row.get("coverage") or {})
                        and measurement_set_complete
                    ),
                }
                for row in selected
            ],
        }

        previous = None
        history = recent_telemetry("g7_reproducibility_run", 50)
        for item in history:
            try:
                saved = json.loads(item["content"] or "{}")
                candidate = saved.get("run") if isinstance(saved, dict) else None
            except (TypeError, ValueError):
                continue
            if not isinstance(candidate, dict):
                continue
            if all(candidate.get(key) == run.get(key) for key in (
                "repo_sha", "code_fingerprint", "host_class"
            )) and candidate.get("run_id") != run_id:
                previous = candidate
                break

        if previous is None:
            comparison = {
                "status": "undetermined",
                "reason": "independent_same_sha_run_not_yet_available",
                "errors": {"first": ["prior_same_identity_run_missing"], "second": []},
                "differences": [],
                "timings_compared": False,
                "evolution_authority": False,
            }
            status = "awaiting_independent_run"
        else:
            comparison = compare_reproducibility_runs(previous, run)
            status = comparison.get("status", "undetermined")

        report = {
            "status": status,
            "run_id": run_id,
            "prior_run_id": previous.get("run_id") if previous else None,
            "comparison": comparison,
            "run": run,
            "mode": "read_only",
            "runtime_blocking": False,
            "evolution_authority": False,
        }
        reflect(json.dumps(report, sort_keys=True, separators=(",", ":")), "g7_reproducibility_run")
        return report
    except Exception as exc:
        return {
            "status": "undetermined",
            "reason": type(exc).__name__,
            "mode": "read_only",
            "runtime_blocking": False,
            "evolution_authority": False,
        }

def sleep_cycle(dry_run=False, experiment=False):
    reset_pulse_budget()
    settings = load_settings()
    root = Path(__file__).resolve().parents[2]
    activation_state = load_g5_activation_state(
        root / "aether/config/settings.yaml",
        root / "aether/state/g5_codelet_activation.json",
    )
    codelet_mode = activation_state["mode"]
    with connect() as db:
        episodes = db.execute("SELECT COUNT(*) n FROM episodes").fetchone()["n"]
        reflections = db.execute("SELECT COUNT(*) n FROM reflections").fetchone()["n"]
        if not dry_run:
            db.execute("PRAGMA optimize")
    inspection = inspect_repository() if not dry_run else {
        "indexed": 0, "total": 0, "coverage": 0.0, "hyperedges": 0,
        "changed": False, "indexer": None,
    }
    reflection_text = None
    reflection_status = "skipped"
    nightly_experiment = None
    shadow_report = None
    g7_storage_snapshot = None
    if not dry_run:
        shadow_report = _g3_shadow_report()
        shadow_report['trigger'] = os.getenv('GITHUB_EVENT_NAME', 'manual')
        reflect(
            "G3 shadow report: " + json.dumps(shadow_report, sort_keys=True, ensure_ascii=False),
            "g3_shadow_report",
        )
        # Persist shadow diagnostics before the canonical consolidation record so
        # existing consumers still observe "consolidated" as the latest outcome.
        g5_soak_status = _g5_codelet_soak_status()
        g6_report = _g6_grounding_report()
        trigger = os.getenv("GITHUB_EVENT_NAME", "manual")
        nightly_payload = {
            "trigger": trigger,
            "comparison_count": g5_soak_status["comparison_count"],
            "independent_run_count": g5_soak_status.get("independent_run_count", 0),
            "comparison_span_hours": g5_soak_status["comparison_span_hours"],
            "comparison_gate": g5_soak_status["comparison_gate"],
            "determinism_failures": g5_soak_status.get("determinism_failures", 0),
            "selection_change_count": g5_soak_status.get("selection_change_count", 0),
            "selection_change_rate": g5_soak_status.get("selection_change_rate"),
            "mean_overlap_ratio": g5_soak_status.get("mean_overlap_ratio"),
            "mean_drive_absolute_delta": g5_soak_status.get("mean_drive_absolute_delta"),
            "max_pulse_duration_ms": g5_soak_status.get("max_pulse_duration_ms"),
            "owner_priority_violations": g5_soak_status.get("owner_priority_violations", 0),
            "pipeline_success": False,
            "run_id": os.getenv("GITHUB_RUN_ID", ""),
            "codelet_mode": codelet_mode,
            "max_shadow_overhead_ms": g5_soak_status.get("max_shadow_overhead_ms"),
            "selection_authority": (
                "shadow" if codelet_mode == "active" and activation_state["authorized"] and g5_soak_status.get("eligible") is True
                else "legacy"
            ),
        }
        reflect(json.dumps(nightly_payload, sort_keys=True), "g5_codelet_shadow_nightly_report")
        reflect(json.dumps(g6_report, sort_keys=True), "g6_grounding_nightly_report")
        reflect(
            f"Sleep consolidation indexed {inspection['total']} Reverse source files "
            f"using {inspection.get('indexer')}; graph changed={inspection.get('changed')}.",
            "consolidated",
        )
        if has_api_key():
            context = {"episodes": recent_episodes(15), "reflections": recent_reflections(10),
                       "g3_shadow": shadow_report}
            prompt = (
                "Consolidate these Aether memories. Identify durable patterns, unresolved questions and "
                "one next research focus. Do not invent measurements or claim source changes. "
                "The G3 report is shadow-only and must not activate evolution.\\n" + str(context)
            )
            try:
                reflection_text = generate(prompt, deep=True)
                if reflection_text:
                    reflect(reflection_text, "sleep_reflection")
                    reflection_status = "completed"
            except Exception as exc:
                reflection_status = "unavailable: " + str(exc)[:200]
        if settings["security"].get("evolution_enabled", False):
            focus = load_core_memory().get("active_focus", [])
            goal = focus[0] if focus else "Find one low-risk improvement in the allowlisted Reverse analysis modules."
            from aether.core.experiment import propose_hypothesis
            nightly_experiment = propose_hypothesis(goal, reset_budget=False)
        ledger_compaction = compact_measurement_ledger(
            retention_days=1, max_db_bytes=8 * 1024 * 1024
        )
        telemetry_compaction = compact_telemetry_reports(retain_per_outcome=10)
        ledger_compaction["telemetry"] = telemetry_compaction
        checkpoint()
        g7_storage_snapshot = collect_storage_snapshot()
        reflect(json.dumps(g7_storage_snapshot, sort_keys=True), "g7_storage_nightly_report")
        checkpoint()
    else:
        ledger_compaction = {"status": "skipped", "reason": "dry_run"}
    soak_status = _g3_soak_status()
    g5_soak_status = _g5_codelet_soak_status()
    g6_report = _g6_grounding_report()
    if g7_storage_snapshot is None:
        g7_storage_snapshot = collect_storage_snapshot()
    storage_history = []
    if not dry_run:
        for item in recent_telemetry("g7_storage_nightly_report", limit=100):
            try:
                snapshot = json.loads(item["content"])
            except (TypeError, ValueError):
                continue
            if isinstance(snapshot, dict):
                storage_history.append(snapshot)
    g7_storage_growth = summarize_storage_growth(storage_history)
    return {
        "status": "dry_run" if dry_run else "completed",
        "g3_soak": soak_status,
        "g5_codelet_soak": g5_soak_status,
        "codelet_mode": codelet_mode,
        "codelet_selection_authority": (
            "shadow" if codelet_mode == "active" and g5_soak_status.get("eligible") is True
            else "legacy"
        ),
        "g6_grounding_report": g6_report,
        "g7_storage_snapshot": g7_storage_snapshot,
        "g7_storage_growth": g7_storage_growth,
        "ledger_compaction": ledger_compaction,
        "episodes": episodes,
        "reflections": reflections,
        "inspection": inspection,
        "g3_shadow": shadow_report,
        "activation": spreading_activation([]) if dry_run else [],
        "sleep_reflection": reflection_text,
        "reflection_status": reflection_status,
        "nightly_experiment": nightly_experiment,
        "experiment_status": "disabled_by_default" if experiment else "not_requested",
        "note": "G3 graph evaluation remains shadow-only; source evolution is disabled by default.",
    }
