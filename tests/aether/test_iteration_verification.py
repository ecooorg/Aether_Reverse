import copy

from aether.core.iteration_verification import (
    G3_SCENARIOS,
    G5_SCENARIOS,
    G7_SCENARIOS,
    LogicalClock,
    evaluate_iteration_manifest,
)


def _record(scenario, index):
    real = scenario in {
        "real_storage_reopen",
        "process_restart_recovery",
        "crash_and_wal_recovery",
        "backup_restore",
    }
    digest = "b" * 64
    run_id = f"run-{index}"
    base_sha = "a" * 40
    return {
        "iteration_id": f"iteration-{index}",
        "scenario_id": scenario,
        "run_id": run_id,
        "status": "passed",
        "base_sha": base_sha,
        "evidence_ids": [f"evidence-{index}"],
        "evidence_sha256": digest,
        "time_model": "real" if real else "logical",
        "critic": {
            "status": "passed",
            "independent": True,
            "critic_id": "critic-v1",
            "run_id": run_id,
            "base_sha": base_sha,
            "evidence_sha256": digest,
        },
        "integrity": {
            "verified": True,
            "algorithm": "ed25519",
            "signer_fingerprint": "key-fingerprint",
            "signature_ref": f"signature-{index}",
            "signed_evidence_sha256": digest,
            "verification_run_id": f"verify-{index}",
            "trusted_anchor_ref": "local-trust-anchor-v1",
        },
    }


def _manifest(gate, scenarios):
    return {
        "schema": "aether-iteration-manifest@1",
        "gate": gate,
        "iterations": [_record(scenario, index) for index, scenario in enumerate(scenarios)],
        "owner_verified": True,
        "run_ref": "https://github.com/ecooorg/reverse/actions/runs/1",
    }


def test_g3_and_g5_require_unique_scenario_iterations():
    for gate, scenarios in (("g3", G3_SCENARIOS), ("g5", G5_SCENARIOS)):
        result = evaluate_iteration_manifest(_manifest(gate, scenarios), gate, scenarios)
        assert result["status"] == "passed"
        assert result["iterations_completed"] == len(scenarios)
        assert result["iterations_remaining"] == 0


def test_g7_requires_logical_and_real_time_evidence_classes():
    result = evaluate_iteration_manifest(
        _manifest("g7", G7_SCENARIOS), "g7", G7_SCENARIOS, True
    )
    assert result["status"] == "passed"
    altered = copy.deepcopy(_manifest("g7", G7_SCENARIOS))
    next(
        item for item in altered["iterations"]
        if item["scenario_id"] == "backup_restore"
    )["time_model"] = "logical"
    result = evaluate_iteration_manifest(altered, "g7", G7_SCENARIOS, True)
    assert result["status"] == "pending"
    assert "backup_restore" in result["missing_scenarios"]


def test_iteration_gate_rejects_duplicate_ids_unreviewed_and_unsigned_evidence():
    manifest = _manifest("g3", G3_SCENARIOS)
    manifest["iterations"][1]["iteration_id"] = manifest["iterations"][0]["iteration_id"]
    manifest["iterations"][2]["critic"]["independent"] = False
    manifest["iterations"][3]["integrity"]["verified"] = False
    result = evaluate_iteration_manifest(manifest, "g3", G3_SCENARIOS)
    assert result["status"] == "pending"
    assert result["invalid_records"] == 3
    assert result["iterations_remaining"] == 3
    assert result["tasks_remaining"] == 1


def test_missing_manifest_fails_closed_and_counts_missing_owner_record():
    result = evaluate_iteration_manifest({}, "g7", G7_SCENARIOS, True)
    assert result["status"] == "pending"
    assert result["iterations_completed"] == 0
    assert result["iterations_remaining"] == len(G7_SCENARIOS)
    assert result["tasks_remaining"] == 2


def test_gate_and_schema_binding_are_required():
    result = evaluate_iteration_manifest(
        _manifest("g3", G3_SCENARIOS), "g5", G5_SCENARIOS
    )
    assert result["status"] == "pending"
    assert result["manifest_valid"] is False


def test_logical_clock_advances_without_wall_clock_sleep():
    clock = LogicalClock()
    assert clock.monotonic() == 0.0
    assert clock.sleep(30 * 24 * 60 * 60) == 2_592_000.0
    assert clock.monotonic() == 2_592_000.0


def test_logical_clock_rejects_invalid_advances():
    clock = LogicalClock()
    for value in (-1, float("nan"), float("inf"), True, "10"):
        try:
            clock.advance(value)
        except ValueError:
            pass
        else:
            raise AssertionError("invalid logical time advance was accepted")
    assert clock.monotonic() == 0.0


def test_iteration_gate_binds_critic_and_trusted_signature_to_same_evidence():
    manifest = _manifest("g3", G3_SCENARIOS)
    manifest["iterations"][0]["critic"]["evidence_sha256"] = "c" * 64
    manifest["iterations"][1]["integrity"]["signed_evidence_sha256"] = "c" * 64
    manifest["iterations"][2]["run_id"] = manifest["iterations"][0]["run_id"]
    result = evaluate_iteration_manifest(manifest, "g3", G3_SCENARIOS)
    assert result["status"] == "pending"
    assert result["invalid_records"] == 3
