import sqlite3
import subprocess
from pathlib import Path

import pytest

from aether.core import preregistration


def _payload(record_id="pred-1", created_at="2026-12-09T00:00:00Z", commit="a"):
    return {
        "id": record_id,
        "candidate_hash": "sha256:" + record_id[-1].lower() * 64,
        "target_path": "src/analysis-demo.ts",
        "metric_ids": ["M-03"],
        "direction": "decrease",
        "min_effect": 0.2,
        "noise_floor": 0.05,
        "correctness_metric_ids": ["M-07"],
        "stop_rule": "rollback if correctness regresses",
        "created_at": created_at,
        "commit_sha": commit * 40,
    }


def _validate(payload):
    return preregistration.validate_prediction(
        payload,
        known_metric_ids=["M-03", "M-07"],
        protected_paths=["aether/core/", ".github/workflows/"],
        allowed_paths=["src/analysis-*.ts"],
        patch_started_at="2026-12-09T01:00:00Z",
    )


def test_prediction_hash_chain_detects_mutation_and_broken_parent():
    first = preregistration.build_prediction(_validate(_payload()))
    second = preregistration.build_prediction(
        _validate(_payload("pred-2", "2026-12-09T00:05:00Z", "b")),
        prev_hash=first["hash"],
    )
    assert preregistration.verify_prediction_chain([first, second]) is True
    mutated = dict(second)
    mutated["stop_rule"] = "changed after preregistration"
    assert preregistration.verify_prediction_chain([first, mutated]) is False
    assert preregistration.verify_prediction_chain([second]) is False


def test_prediction_validation_requires_registered_metrics_safe_path_and_pre_patch_time():
    with pytest.raises(ValueError, match="no_registered_metric"):
        _validate({**_payload(), "metric_ids": ["M-UNKNOWN"]})
    with pytest.raises(ValueError, match="protected_target_path"):
        _validate({**_payload(), "target_path": "aether/core/critic.py"})
    with pytest.raises(ValueError, match="target_path_not_allowlisted"):
        _validate({**_payload(), "target_path": "docs/ROADMAP.md"})
    with pytest.raises(ValueError, match="preregistration_after_patch_start"):
        _validate(_payload(created_at="2026-12-09T01:00:00Z"))


def test_prediction_validation_requires_correctness_metrics_and_effect_above_noise():
    with pytest.raises(ValueError, match="correctness_metrics_required"):
        _validate({**_payload(), "correctness_metric_ids": []})
    with pytest.raises(ValueError, match="effect_must_exceed_noise_floor"):
        _validate({**_payload(), "min_effect": 0.05, "noise_floor": 0.05})


def test_prediction_ancestry_uses_read_only_git_merge_base(tmp_path):
    repo = tmp_path / "repo"
    repo.mkdir()
    def git(*args):
        return subprocess.run(
            ["git", "-C", str(repo), *args],
            check=True, capture_output=True, text=True,
        )
    git("init")
    git("config", "user.email", "trace-test@example.invalid")
    git("config", "user.name", "TRACE Test")
    (repo / "tracked.txt").write_text("prediction\n", encoding="utf-8")
    git("add", "tracked.txt")
    git("commit", "-m", "preregister prediction")
    prediction_sha = git("rev-parse", "HEAD").stdout.strip()
    (repo / "tracked.txt").write_text("candidate\n", encoding="utf-8")
    git("commit", "-am", "candidate")
    candidate_sha = git("rev-parse", "HEAD").stdout.strip()
    assert preregistration.is_prediction_commit_ancestor(
        str(repo), prediction_sha, candidate_sha
    ) is True
    assert preregistration.verify_candidate_ancestry(
        str(repo), {"commit_sha": prediction_sha}, candidate_sha
    ) is True

    git("checkout", "--orphan", "independent")
    git("rm", "-rf", ".")
    (repo / "other.txt").write_text("independent root\n", encoding="utf-8")
    git("add", "other.txt")
    git("commit", "-m", "unrelated candidate")
    unrelated_sha = git("rev-parse", "HEAD").stdout.strip()
    assert preregistration.is_prediction_commit_ancestor(
        str(repo), prediction_sha, unrelated_sha
    ) is False


def test_register_prediction_persists_immutable_chained_records(tmp_path, monkeypatch):
    from aether.storage import db

    monkeypatch.setattr(db, "DB_PATH", tmp_path / "prediction-ledger.db")
    first = preregistration.register_prediction(
        _payload(), ["M-03", "M-07"], ["aether/core/"],
        ["src/analysis-*.ts"], "2026-12-09T01:00:00Z",
    )
    second = preregistration.register_prediction(
        _payload("pred-2", "2026-12-09T00:05:00Z", "b"),
        ["M-03", "M-07"], ["aether/core/"],
        ["src/analysis-*.ts"], "2026-12-09T01:00:00Z",
    )
    chain = preregistration.load_prediction_chain()
    assert second["prev_hash"] == first["hash"]
    assert preregistration.verify_prediction_chain(chain) is True
    with db.connect() as connection:
        assert connection.execute("SELECT COUNT(*) FROM predictions").fetchone()[0] == 2
        with pytest.raises(sqlite3.IntegrityError, match="predictions_immutable"):
            connection.execute(
                "UPDATE predictions SET stop_rule='tampered' WHERE id='pred-1'"
            )
