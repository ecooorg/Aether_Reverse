"""Accelerated G3/G4 acceptance; explicitly does not waive calendar soak gates."""
import argparse
import json
import os
import subprocess
import sys
from pathlib import Path

from aether.bridge.measurement import code_fingerprint
from aether.core.metrics import (
    analyze_metric, calibrate_metric_baseline, load_metric_registry,
)
from aether.storage.db import connect
from aether.skills.repo_inspector import inspect_repository
from aether.core.sleep_engine import _g3_shadow_report


ROOT = Path(__file__).resolve().parents[2]
RUNS = 7


def g3_once():
    indexed = inspect_repository()
    shadow = _g3_shadow_report()
    invariants = shadow.get("invariants") or {}
    complete = (
        shadow.get("structural_nodes", 0) > 0
        and shadow.get("e1_backed_structural_nodes") == shadow.get("structural_nodes")
        and invariants.get("valid") is True
        and shadow.get("confidence_discrepancies", 0) == 0
    )
    report = {
        "status": "passed" if complete else "failed",
        "indexer": indexed.get("indexer"),
        "index_changed": indexed.get("changed"),
        "indexed_nodes": indexed.get("indexed"),
        "graph": shadow,
        "independent_process": True,
    }
    print(json.dumps(report, sort_keys=True))
    return 0 if complete else 2


def _run_profile(name, target=None):
    from aether.bridge.measurement import run_profile
    result = run_profile(name, target=target)
    if result.get("status") != "completed":
        raise RuntimeError(f"{name} failed: {result.get('errors')}")
    return result


def _run_controlled(seeded=False):
    from aether.bridge.controlled import run_controlled_suite
    if seeded:
        os.environ["AETHER_SEEDED_REGRESSION"] = "true"
    else:
        os.environ.pop("AETHER_SEEDED_REGRESSION", None)
    result = run_controlled_suite()
    if result.get("status") != "completed":
        raise RuntimeError(f"controlled suite failed: {result.get('errors')}")
    return result


def _run_test_metric():
    from aether.bridge.ci_metrics import record_ci_metric
    started = __import__("time").monotonic()
    completed = subprocess.run(["npm", "test"], cwd=ROOT, check=False)
    duration_ms = int((__import__("time").monotonic() - started) * 1000)
    result = record_ci_metric("M-02", duration_ms, completed.returncode, ROOT)
    if completed.returncode != 0:
        raise RuntimeError("npm test failed during M-02 repetition")
    return result


def _samples(metric_id, code_id, host_class):
    with connect() as db:
        rows = db.execute(
            """SELECT ms.value FROM metric_samples ms
               JOIN observations o ON o.id=ms.observation_id
               WHERE ms.metric_id=? AND ms.arm='single' AND o.status='completed'
                 AND json_extract(o.host_json,'$.host_class')=?
                 AND json_extract(o.summary_json,'$.code_fingerprint')=?
               ORDER BY o.started_at, o.rowid, ms.run_index""",
            (metric_id, host_class, code_id),
        ).fetchall()
    return [float(row["value"]) for row in rows]


def g4_accelerated():
    from aether.bridge.measurement import _host
    from aether.bridge.controlled import run_controlled_suite
    from aether.core.metrics import summarize_samples

    code_id = code_fingerprint(ROOT)
    # M-03 gets 14 independent full controlled-suite observations so a 7+7
    # no-change negative control can be evaluated without fabricating samples.
    controlled_runs = []
    for index in range(14):
        result = _run_controlled()
        controlled_runs.append({
            "run": index + 1,
            "run_id": result.get("run_id"),
            "host_class": result.get("host_class"),
            "benchmark": result.get("benchmark"),
            "quality_gate": (result.get("quality_gate") or {}).get("status"),
        })
    # Seven independent runs for each remaining read-only profile.
    profiles = {
        "M-04": ("binary_header", "tests/aether/corpus/generated/sample.elf"),
        "M-05": ("source_inventory", "tests/aether/corpus"),
        "M-06": ("dependencies", None),
    }
    profile_results = {}
    for metric_id, (profile, target) in profiles.items():
        profile_results[metric_id] = []
        for _ in range(RUNS):
            result = _run_profile(profile, target)
            profile_results[metric_id].append(result["observation"]["id"])
    # Seven complete test-suite measurements on this runner.
    test_observations = [_run_test_metric()["id"] for _ in range(RUNS)]

    # The source-inventory profile above also creates M-08 digest consistency
    # samples after the first run; M-01/M-03/M-07 come from controlled suite.
    host_class = controlled_runs[-1]["host_class"]
    metric_host_classes = {"M-01": host_class, "M-03": host_class, "M-07": host_class}
    with connect() as db:
        row = db.execute(
            """SELECT host_json FROM observations WHERE profile='binary_header'
               AND status='completed' ORDER BY started_at DESC, rowid DESC LIMIT 1"""
        ).fetchone()
    binary_host = json.loads(row["host_json"])["host_class"] if row else None
    with connect() as db:
        row = db.execute(
            """SELECT host_json FROM observations WHERE profile='ci_test'
               AND status='completed' ORDER BY started_at DESC, rowid DESC LIMIT 1"""
        ).fetchone()
    test_host = json.loads(row["host_json"])["host_class"] if row else None
    metric_host_classes.update({
        "M-02": test_host, "M-04": binary_host, "M-05": binary_host,
        "M-06": binary_host, "M-08": binary_host,
    })

    calibration = {}
    for metric_id, host in metric_host_classes.items():
        if not host:
            calibration[metric_id] = {"status": "missing_host"}
            continue
        calibration[metric_id] = calibrate_metric_baseline(metric_id, code_id, host)

    # Negative control: same-code M-03 samples split into disjoint 7+7 arms.
    m03 = _samples("M-03", code_id, host_class)
    registry = load_metric_registry()
    negative = None
    if len(m03) >= 14:
        negative = analyze_metric(registry["M-03"], m03[:7], m03[7:14])

    # Positive control: 20+20 seeded, interleaved slowdown must be detected.
    seeded = _run_controlled(seeded=True)
    seeded_result = seeded.get("seeded_regression") or {}
    seeded_analysis = seeded_result.get("analysis") if isinstance(seeded_result, dict) else None
    if not seeded_analysis:
        # The runner reports measured arms; independently apply the registered detector.
        baseline = seeded_result.get("baseline", []) if isinstance(seeded_result, dict) else []
        candidate = seeded_result.get("candidate", []) if isinstance(seeded_result, dict) else []
        if len(baseline) == 20 and len(candidate) == 20:
            seeded_analysis = analyze_metric(registry["M-03"], baseline, candidate)

    report = {
        "status": "passed",
        "code_fingerprint": code_id,
        "host_classes": metric_host_classes,
        "controlled_repetitions": len(controlled_runs),
        "controlled_runs": controlled_runs,
        "profile_repetitions": {key: len(value) for key, value in profile_results.items()},
        "M-02_repetitions": len(test_observations),
        "calibration": calibration,
        "samples": {key: len(_samples(key, code_id, host))
                    for key, host in metric_host_classes.items() if host},
        "same_code_negative_control": negative,
        "seeded_positive_control": seeded_result,
        "seeded_analysis": seeded_analysis,
        "calendar_soak_waived": False,
    }
    required = {f"M-{index:02d}" for index in range(1, 9)}
    if not required.issubset(report["samples"]):
        raise RuntimeError("one or more G4 metric series are missing")
    if any(report["samples"].get(metric_id, 0) < registry[metric_id]["min_runs"]
           for metric_id in required):
        raise RuntimeError("one or more G4 metrics remain below min_runs")
    if not all(item.get("status") == "calibrated" for item in calibration.values()):
        raise RuntimeError("one or more per-metric baselines are noisy or incomplete")
    if not negative or negative.get("status") != "stable":
        raise RuntimeError("same-code false-positive control was not stable")
    if not seeded_analysis or seeded_analysis.get("status") != "regression":
        raise RuntimeError("seeded regression positive control was not detected")
    print(json.dumps(report, indent=2, sort_keys=True))
    return 0


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--g3-once", action="store_true")
    parser.add_argument("--g4", action="store_true")
    args = parser.parse_args()
    if args.g3_once:
        return g3_once()
    if args.g4:
        return g4_accelerated()
    parser.error("select --g3-once or --g4")


if __name__ == "__main__":
    raise SystemExit(main())
