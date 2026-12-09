from aether.core import trace_critic


def test_trace_critic_reports_undetermined_without_evidence(monkeypatch):
    monkeypatch.setattr(trace_critic, "evidence_for_edge", lambda _ids: [])
    report = trace_critic.evaluate_critic_trace_gate([], stakes="S2")
    assert report["actionable"] is False
    assert report["reason"] == "no_evidence"
    assert report["uncertainty"]["undetermined"] is True
    assert report["runtime_blocking"] is False
    assert report["evolution_authority"] is False


def test_trace_critic_leave_one_out_is_explicit_and_read_only(monkeypatch):
    evidence = [
        {"id": "ev-a", "class": "E1", "origin": "DERIVED",
         "method": "indexer@2", "input_hash": "sha256:" + "a" * 64, "quality": 0.8},
        {"id": "ev-b", "class": "E2", "origin": "ANCHORED",
         "method": "reverse@1", "input_hash": "sha256:" + "b" * 64, "quality": 0.7},
    ]
    monkeypatch.setattr(trace_critic, "evidence_for_edge", lambda _ids: evidence)
    report = trace_critic.evaluate_critic_trace_gate(["ev-b", "ev-a"], stakes="S2")
    assert report["evidence_count"] == 2
    assert {item["excluded_evidence_id"] for item in report["leave_one_out"]} == {"ev-a", "ev-b"}
    assert 0 <= report["robustness"] <= 1
    assert report["actionable"] is False
    assert report["reason"] in {"prior_sensitivity_undetermined", "stake_or_leave_one_out_gate"}
    assert report["runtime_blocking"] is False


def test_trace_critic_invalid_stakes_fail_closed(monkeypatch):
    monkeypatch.setattr(trace_critic, "evidence_for_edge", lambda _ids: [])
    report = trace_critic.evaluate_critic_trace_gate([], stakes="S9")
    assert report["actionable"] is False
    assert report["status"] == "undetermined"
