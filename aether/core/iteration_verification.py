"""Evidence-driven verification iteration contracts for Aether launch gates."""
from __future__ import annotations

import json
import math
import re
from dataclasses import dataclass
from pathlib import Path

SCHEMA = "aether-iteration-manifest@1"
SHA1_RE = re.compile(r"^[0-9a-f]{40}$")
SHA256_RE = re.compile(r"^[0-9a-f]{64}$")

G3_SCENARIOS = (
    "graph_invariant_replay",
    "structural_evidence_coverage",
    "confidence_drift_detection",
    "contradiction_detection",
    "stale_node_handling",
    "independent_graph_rebuild",
    "same_sha_reproducibility",
)
G5_SCENARIOS = (
    "shadow_selection_determinism",
    "selection_authority_isolation",
    "owner_priority_safety",
    "shadow_overhead_bound",
    "capacity_and_overlap",
    "drive_comparison_replay",
    "pipeline_failure_refusal",
    "shadow_runtime_safety",
)
T2_03_SCENARIOS = (
    "valid_candidate", "missing_preregistration", "altered_intent",
    "changed_base_sha", "missing_evidence", "incorrect_metric", "critic_rejection",
)
T2_04_SCENARIOS = ("probation_cycle_1", "probation_cycle_2", "probation_cycle_3")
G7_SCENARIOS = (
    "logical_time_retention_expiry",
    "real_storage_reopen",
    "process_restart_recovery",
    "crash_and_wal_recovery",
    "backup_restore",
    "corruption_detection",
    "evidence_tamper_detection",
    "storage_growth_bound",
    "same_sha_replay_reproducibility",
)
REAL_TIME_SCENARIOS = {
    "real_storage_reopen",
    "process_restart_recovery",
    "crash_and_wal_recovery",
    "backup_restore",
}


@dataclass
class LogicalClock:
    """Deterministic monotonic clock for accelerated, explicitly simulated scenarios."""

    elapsed_seconds: float = 0.0

    def monotonic(self):
        return self.elapsed_seconds

    def advance(self, seconds):
        if (
            isinstance(seconds, bool)
            or not isinstance(seconds, (int, float))
            or not math.isfinite(float(seconds))
            or seconds < 0
        ):
            raise ValueError("logical_clock_advance_must_be_finite_non_negative")
        self.elapsed_seconds += float(seconds)
        return self.elapsed_seconds

    def sleep(self, seconds):
        """Advance virtual time without blocking the test process."""
        return self.advance(seconds)


def evaluate_iteration_manifest(manifest, gate, required_scenarios, owner_required=False):
    """Count only unique, passed, independently reviewed and integrity-verified iterations."""
    required = tuple(required_scenarios)
    records = manifest.get("iterations", []) if isinstance(manifest, dict) else []
    valid_by_scenario = {}
    seen_iteration_ids = set()
    seen_run_ids = set()
    invalid_records = 0
    if not isinstance(records, list):
        records = []
        invalid_records = 1

    for record in records:
        if not isinstance(record, dict):
            invalid_records += 1
            continue
        iteration_id = record.get("iteration_id")
        scenario = record.get("scenario_id")
        run_id = record.get("run_id")
        evidence_ids = record.get("evidence_ids")
        critic = record.get("critic")
        integrity = record.get("integrity")
        valid = (
            isinstance(iteration_id, str)
            and bool(iteration_id)
            and iteration_id not in seen_iteration_ids
            and isinstance(run_id, str)
            and bool(run_id)
            and run_id not in seen_run_ids
            and scenario in required
            and record.get("status") == "passed"
            and isinstance(record.get("base_sha"), str)
            and SHA1_RE.fullmatch(record["base_sha"]) is not None
            and isinstance(evidence_ids, list)
            and bool(evidence_ids)
            and all(isinstance(item, str) and item for item in evidence_ids)
            and len(set(evidence_ids)) == len(evidence_ids)
            and isinstance(record.get("evidence_sha256"), str)
            and SHA256_RE.fullmatch(record["evidence_sha256"]) is not None
            and isinstance(critic, dict)
            and critic.get("status") == "passed"
            and critic.get("independent") is True
            and isinstance(critic.get("critic_id"), str)
            and bool(critic["critic_id"])
            and critic.get("run_id") == run_id
            and critic.get("base_sha") == record.get("base_sha")
            and critic.get("evidence_sha256") == record.get("evidence_sha256")
            and isinstance(integrity, dict)
            and integrity.get("verified") is True
            and integrity.get("algorithm") in {"ed25519", "hmac-sha256"}
            and isinstance(integrity.get("signer_fingerprint"), str)
            and bool(integrity["signer_fingerprint"])
            and isinstance(integrity.get("signature_ref"), str)
            and bool(integrity["signature_ref"])
            and integrity.get("signed_evidence_sha256") == record.get("evidence_sha256")
            and isinstance(integrity.get("verification_run_id"), str)
            and bool(integrity["verification_run_id"])
            and isinstance(integrity.get("trusted_anchor_ref"), str)
            and bool(integrity["trusted_anchor_ref"])
        )
        if scenario in REAL_TIME_SCENARIOS:
            valid = valid and record.get("time_model") == "real"
        if scenario == "logical_time_retention_expiry":
            valid = valid and record.get("time_model") == "logical"
        if not valid:
            invalid_records += 1
            continue
        seen_iteration_ids.add(iteration_id)
        seen_run_ids.add(run_id)
        valid_by_scenario.setdefault(scenario, record)

    missing = [scenario for scenario in required if scenario not in valid_by_scenario]
    owner_ok = (
        not owner_required
        or (
            isinstance(manifest, dict)
            and manifest.get("owner_verified") is True
            and isinstance(manifest.get("run_ref"), str)
            and bool(manifest["run_ref"])
        )
    )
    schema_ok = (
        isinstance(manifest, dict)
        and manifest.get("schema") == SCHEMA
        and manifest.get("gate") == gate
    )
    remaining = len(missing)
    tasks_remaining = int(not owner_ok) + int(not schema_ok) + int(invalid_records > 0)
    passed = schema_ok and owner_ok and not missing and invalid_records == 0
    return {
        "status": "passed" if passed else "pending",
        "gate": gate,
        "iterations_required": len(required),
        "iterations_completed": len(valid_by_scenario),
        "iterations_remaining": remaining,
        "tasks_remaining": tasks_remaining,
        "missing_scenarios": missing,
        "next_iterations": [
            {
                "scenario_id": scenario,
                "time_model": "real" if scenario in REAL_TIME_SCENARIOS else "logical",
            }
            for scenario in missing
        ],
        "invalid_records": invalid_records,
        "owner_verified": owner_ok,
        "manifest_valid": schema_ok,
        "run_ref": manifest.get("run_ref") if isinstance(manifest, dict) else None,
        "evidence_basis": "unique scenario coverage + independent Critic + signed evidence",
    }


def load_iteration_manifest(repo_root, gate, required_scenarios, owner_required=False):
    """Load one repository-local acceptance manifest; missing files fail closed."""
    path = Path(repo_root) / "aether" / "state" / f"{gate}_iteration_acceptance.json"
    try:
        manifest = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, ValueError):
        manifest = {}
    return evaluate_iteration_manifest(manifest, gate, required_scenarios, owner_required)
