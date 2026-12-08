import pytest
from pydantic import ValidationError

from aether.storage.schemas import Evidence, Observation, Profile


def observation_payload():
    return {
        "id": "obs_0123456789abcdef",
        "run_id": "run_2026-12-08T03:00:00Z_0123456",
        "profile": "source_inventory",
        "command": "source",
        "args": ["tests/aether/corpus/mini-project"],
        "target": "tests/aether/corpus/mini-project",
        "target_hash": "sha256:" + "a" * 64,
        "repo_sha": "a" * 40,
        "reverse_version": "2.0.63",
        "host": {
            "os": "linux",
            "arch": "x64",
            "node": "22.23.5",
            "host_class": "gh-ubuntu-latest",
            "cpus": 4,
        },
        "started_at": "2026-12-08T03:00:12Z",
        "duration_ms": 412,
        "status": "completed",
        "exit_code": 0,
        "payload_digest": "sha256:" + "b" * 64,
        "summary": {"files": 12, "imports": 31},
        "coverage": {"files_seen": 12, "files_skipped": 0},
        "limitations": ["textual imports only"],
        "artifact_ref": "actions-artifact://1234/grounding",
    }


def test_observation_round_trips_and_rejects_invalid_ranges():
    observation = Observation.model_validate(observation_payload())
    restored = Observation.model_validate_json(observation.model_dump_json())

    assert restored == observation
    assert restored.host.host_class == "gh-ubuntu-latest"
    assert restored.summary["files"] == 12

    invalid = observation_payload()
    invalid["duration_ms"] = -1
    with pytest.raises(ValidationError):
        Observation.model_validate(invalid)

    invalid = observation_payload()
    invalid["repo_sha"] = "not-a-commit"
    with pytest.raises(ValidationError):
        Observation.model_validate(invalid)


def test_evidence_round_trips_with_explicit_class_alias_and_quality_bounds():
    payload = {
        "id": "ev_0123456789abcdef",
        "observation_id": "obs_0123456789abcdef",
        "class": "E2",
        "method": "reverse-profile@1",
        "input_hash": "sha256:" + "c" * 64,
        "quality": 0.75,
        "session_id": "session-1",
        "created_at": "2026-12-08T03:01:00Z",
    }
    evidence = Evidence.model_validate(payload)
    restored = Evidence.model_validate_json(evidence.model_dump_json(by_alias=True))

    assert restored == evidence
    assert restored.evidence_class == "E2"
    assert restored.model_dump(by_alias=True)["class"] == "E2"

    invalid = dict(payload, quality=1.01)
    with pytest.raises(ValidationError):
        Evidence.model_validate(invalid)

    invalid = dict(payload, **{"class": "E9"})
    with pytest.raises(ValidationError):
        Evidence.model_validate(invalid)


def test_profile_is_a_bounded_static_allowlist_entry():
    profile = Profile.model_validate({
        "name": "bench_cli",
        "command": "benchmark",
        "fixed_args": ["--command", "node"],
        "mode": "controlled-exec",
        "target_scope": "corpus",
        "expected_schema": "benchmark.result.v1",
        "timeout_seconds": 30,
        "max_output_bytes": 1_048_576,
        "schema_version": 1,
        "description": "Run a fixed benchmark script from the corpus.",
    })
    assert Profile.model_validate_json(profile.model_dump_json()) == profile

    invalid = profile.model_dump()
    invalid["timeout_seconds"] = 121
    with pytest.raises(ValidationError):
        Profile.model_validate(invalid)

    invalid = profile.model_dump()
    invalid["mode"] = "arbitrary-command"
    with pytest.raises(ValidationError):
        Profile.model_validate(invalid)
