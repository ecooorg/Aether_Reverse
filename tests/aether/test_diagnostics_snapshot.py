from __future__ import annotations
import json, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "scripts"))
from aether_diagnostics import summarize_genesis, summarize_lab, summarize_reverse

def test_reverse_separates_validation_failures_and_rollbacks() -> None:
    trial = {"attempt_count": 4, "status": "proposal_only", "global_evolution_enabled": False,
             "test_evolution_enabled": True, "attempt_history": [
                 {"status": "test_validated", "candidate_sha": "a" * 40}, {"status": "failed"},
                 {"status": "rolled_back"}, {"status": "test_validated", "candidate_sha": "a" * 40}]}
    result = summarize_reverse(trial, "evolution_enabled: false\ntest_evolution_enabled: false\n")
    assert (result["attempts"], result["validated"], result["failed"], result["rolled_back"]) == (4, 2, 1, 1)
    assert result["unique_candidates"] == 1
    assert result["warnings"] == ["Test-evolution flag differs between settings and trial state."]

def test_genesis_marks_a_long_window_without_improvements_as_stagnation() -> None:
    rows = [{"generation": index, "solved": 10, "total_correct": 400, "improvements": [],
             "at": f"2026-12-21T00:{index % 60:02d}:00Z"} for index in range(1, 101)]
    result = summarize_genesis(rows)
    assert result["generation"] == 100 and result["stagnation"] is True
    assert result["improvement_generations_window"] == 0 and result["solved"] == 10 and result["total_correct"] == 400

def test_lab_summary_uses_private_ledger_and_checks_head_and_record_count(tmp_path: Path) -> None:
    ledger = tmp_path / "lab" / "lab-ledger"; ledger.mkdir(parents=True)
    (ledger / "status.json").write_text(json.dumps({"schema": "lab-status@1", "generated_at": "2026-12-21T12:00:00Z",
        "lab_version": "0.14.6", "records": 2, "head": "event-2",
        "totals": {"aether_reverse": {"attempts": 5, "accepted": 2, "novel": 1, "failed": 0}}}))
    (ledger / "evidence.jsonl").write_text(
        json.dumps({"id": "event-1", "created_at": "2026-12-21T11:00:00Z", "project": {"id": "aether_reverse"}, "verdict": "accepted", "novel": True}) + "\n" +
        json.dumps({"id": "event-2", "created_at": "2026-12-21T11:30:00Z", "project": {"id": "aether_reverse"}, "verdict": "rejected", "novel": False}) + "\n")
    result = summarize_lab(tmp_path)
    assert result["available"] is True and result["head_matches_last_record"] is True and result["record_count_matches"] is True
    assert result["recent_verdicts"] == {"accepted": 1, "rejected": 1}
    assert result["recent_by_project"]["aether_reverse"]["accepted"] == 1
