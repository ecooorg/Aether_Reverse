"""TRACE T2-02 preregistration and PR-2 ancestry checks; no candidate application."""
import fnmatch
import hashlib
import json
import math
import re
import subprocess
from datetime import datetime
from pathlib import PurePosixPath

from aether.storage.db import connect

ZERO_HASH = "0" * 64
_SHA256 = re.compile(r"^sha256:[0-9a-f]{64}$")
_COMMIT = re.compile(r"^[0-9a-f]{40}$")
_FIELDS = (
    "id", "candidate_hash", "target_path", "metric_ids", "direction",
    "min_effect", "noise_floor", "correctness_metric_ids", "stop_rule",
    "created_at", "commit_sha", "prev_hash",
)


def _parse_time(value, name):
    if not isinstance(value, str):
        raise ValueError("invalid_" + name)
    try:
        parsed = datetime.fromisoformat(value.replace("Z", "+00:00"))
    except ValueError as exc:
        raise ValueError("invalid_" + name) from exc
    if parsed.tzinfo is None:
        raise ValueError("timezone_required_" + name)
    return parsed


def _canonical(record):
    payload = {key: record[key] for key in _FIELDS}
    return json.dumps(payload, sort_keys=True, separators=(",", ":"), ensure_ascii=False)


def validate_prediction(payload, known_metric_ids, protected_paths, allowed_paths, patch_started_at):
    """Validate a prediction before any candidate patch begins."""
    if not isinstance(payload, dict):
        raise ValueError("prediction_must_be_object")
    candidate_hash = payload.get("candidate_hash")
    if not isinstance(candidate_hash, str) or not _SHA256.fullmatch(candidate_hash):
        raise ValueError("invalid_candidate_hash")
    target = payload.get("target_path")
    if not isinstance(target, str) or not target or "\\" in target:
        raise ValueError("invalid_target_path")
    path = PurePosixPath(target)
    if path.is_absolute() or any(part in {"", ".", ".."} for part in path.parts):
        raise ValueError("unsafe_target_path")
    normalized = path.as_posix()
    if not isinstance(protected_paths, (list, tuple)) or not isinstance(allowed_paths, (list, tuple)):
        raise ValueError("path_policy_required")
    if any(
        isinstance(protected, str) and protected
        and (normalized == protected.rstrip("/") or normalized.startswith(protected.rstrip("/") + "/"))
        for protected in protected_paths
    ):
        raise ValueError("protected_target_path")
    if not allowed_paths or not any(
        isinstance(pattern, str) and fnmatch.fnmatchcase(normalized, pattern)
        for pattern in allowed_paths
    ):
        raise ValueError("target_path_not_allowlisted")

    metrics = payload.get("metric_ids")
    correctness = payload.get("correctness_metric_ids")
    if (
        not isinstance(metrics, list) or not metrics
        or any(not isinstance(item, str) or not item for item in metrics)
        or len(set(metrics)) != len(metrics)
    ):
        raise ValueError("registered_metrics_required")
    if (
        not isinstance(correctness, list) or not correctness
        or any(not isinstance(item, str) or not item for item in correctness)
        or len(set(correctness)) != len(correctness)
    ):
        raise ValueError("correctness_metrics_required")
    if not isinstance(known_metric_ids, (list, tuple, set)) or any(
        not isinstance(item, str) for item in known_metric_ids
    ):
        raise ValueError("metric_registry_required")
    known = set(known_metric_ids)
    if any(item not in known for item in metrics + correctness):
        raise ValueError("no_registered_metric")

    direction = payload.get("direction")
    if not isinstance(direction, str) or direction not in {"increase", "decrease", "non_regression"}:
        raise ValueError("invalid_prediction_direction")
    min_effect, noise_floor = payload.get("min_effect"), payload.get("noise_floor")
    for value, name in ((min_effect, "min_effect"), (noise_floor, "noise_floor")):
        if isinstance(value, bool) or not isinstance(value, (int, float)) or not math.isfinite(float(value)):
            raise ValueError("invalid_" + name)
    if min_effect <= noise_floor or min_effect <= 0 or noise_floor < 0:
        raise ValueError("effect_must_exceed_noise_floor")
    stop_rule = payload.get("stop_rule")
    if not isinstance(stop_rule, str) or not stop_rule.strip() or len(stop_rule) > 1024:
        raise ValueError("stop_rule_required")
    created = _parse_time(payload.get("created_at"), "created_at")
    patch_started = _parse_time(patch_started_at, "patch_started_at")
    if created >= patch_started:
        raise ValueError("preregistration_after_patch_start")
    commit_sha = payload.get("commit_sha")
    if not isinstance(commit_sha, str) or not _COMMIT.fullmatch(commit_sha):
        raise ValueError("invalid_prediction_commit_sha")
    record_id = payload.get("id")
    if not isinstance(record_id, str) or not record_id or len(record_id) > 128:
        raise ValueError("invalid_prediction_id")
    return {
        "id": record_id,
        "candidate_hash": candidate_hash,
        "target_path": normalized,
        "metric_ids": sorted(metrics),
        "direction": direction,
        "min_effect": float(min_effect),
        "noise_floor": float(noise_floor),
        "correctness_metric_ids": sorted(correctness),
        "stop_rule": stop_rule.strip(),
        "created_at": created.isoformat(),
        "commit_sha": commit_sha,
    }


def build_prediction(payload, prev_hash=None):
    """Create one immutable hash-chained prediction record."""
    record = {key: payload[key] for key in _FIELDS if key != "prev_hash"}
    record["prev_hash"] = prev_hash or ZERO_HASH
    if not re.fullmatch(r"[0-9a-f]{64}", record["prev_hash"]):
        raise ValueError("invalid_previous_prediction_hash")
    record["hash"] = hashlib.sha256(
        (record["prev_hash"] + _canonical(record)).encode("utf-8")
    ).hexdigest()
    return record


def verify_prediction_chain(records):
    """Verify ordered records, immutable hashes and predecessor links."""
    if not isinstance(records, list):
        raise ValueError("prediction_chain_must_be_list")
    previous = ZERO_HASH
    seen = set()
    for record in records:
        if not isinstance(record, dict):
            return False
        if record.get("id") in seen or record.get("prev_hash") != previous:
            return False
        try:
            expected = hashlib.sha256(
                (previous + _canonical(record)).encode("utf-8")
            ).hexdigest()
        except (KeyError, TypeError, ValueError):
            return False
        if record.get("hash") != expected:
            return False
        seen.add(record.get("id"))
        previous = record["hash"]
    return True


def is_prediction_commit_ancestor(repo_path, prediction_commit_sha, candidate_commit_sha):
    """Read-only implementation of PR-2 using git merge-base --is-ancestor."""
    for value in (prediction_commit_sha, candidate_commit_sha):
        if not isinstance(value, str) or not _COMMIT.fullmatch(value):
            raise ValueError("invalid_commit_sha")
    if not isinstance(repo_path, str) or not repo_path:
        raise ValueError("invalid_repository_path")
    result = subprocess.run(
        ["git", "-C", repo_path, "merge-base", "--is-ancestor",
         prediction_commit_sha, candidate_commit_sha],
        capture_output=True, text=True, timeout=10, check=False,
    )
    if result.returncode == 0:
        return True
    if result.returncode == 1:
        return False
    raise RuntimeError("git_ancestor_check_failed")


def verify_candidate_ancestry(repo_path, prediction_record, candidate_commit_sha):
    if not isinstance(prediction_record, dict):
        return False
    return is_prediction_commit_ancestor(
        repo_path, prediction_record.get("commit_sha"), candidate_commit_sha
    )


def load_prediction_chain():
    """Read the immutable prediction ledger in chronological order."""
    with connect() as db:
        rows = db.execute(
            "SELECT * FROM predictions ORDER BY created_at ASC, id ASC"
        ).fetchall()
    records = []
    for row in rows:
        records.append({
            "id": row["id"],
            "candidate_hash": row["candidate_hash"],
            "target_path": row["target_path"],
            "metric_ids": json.loads(row["metric_ids_json"] or "[]"),
            "direction": row["direction"],
            "min_effect": row["min_effect"],
            "noise_floor": row["noise_floor"],
            "correctness_metric_ids": json.loads(row["correctness_ids_json"] or "[]"),
            "stop_rule": row["stop_rule"],
            "created_at": row["created_at"],
            "commit_sha": row["commit_sha"],
            "prev_hash": row["prev_hash"] or ZERO_HASH,
            "hash": row["hash"],
        })
    return records


def register_prediction(payload, known_metric_ids, protected_paths, allowed_paths, patch_started_at):
    """Persist a pre-patch prediction; this does not stage or apply any candidate."""
    validated = validate_prediction(
        payload, known_metric_ids, protected_paths, allowed_paths, patch_started_at
    )
    with connect() as db:
        # A no-op write lock serializes hash-chain appenders without nested BEGINs.
        db.execute("UPDATE autonomy_state SET level=level WHERE id=1")
        previous = db.execute(
            "SELECT hash,created_at FROM predictions ORDER BY created_at DESC, id DESC LIMIT 1"
        ).fetchone()
        if previous and validated["created_at"] <= previous["created_at"]:
            raise ValueError("prediction_timestamp_not_monotonic")
        record = build_prediction(validated, previous["hash"] if previous else ZERO_HASH)
        db.execute(
            """INSERT INTO predictions(
                id,candidate_hash,target_path,metric_ids_json,direction,min_effect,
                noise_floor,correctness_ids_json,stop_rule,created_at,commit_sha,prev_hash,hash
            ) VALUES(?,?,?,?,?,?,?,?,?,?,?,?,?)""",
            (
                record["id"], record["candidate_hash"], record["target_path"],
                json.dumps(record["metric_ids"], separators=(",", ":")),
                record["direction"], record["min_effect"], record["noise_floor"],
                json.dumps(record["correctness_metric_ids"], separators=(",", ":")),
                record["stop_rule"], record["created_at"], record["commit_sha"],
                record["prev_hash"], record["hash"],
            ),
        )
    return record
