import json

from aether.core import critic
from aether.storage.schemas import ConsciousHypothesis


SETTINGS = {
    "security": {
        "protected_paths": ["aether/core/", "aether/storage/", ".github/workflows/"],
        "allowed_evolution_paths": ["src/**/analysis-*.ts"],
        "critic_min_score": 0.70,
    }
}


def hypothesis(metric_id="M-03"):
    return ConsciousHypothesis(
        target_component="src/analysis-demo.ts",
        intervention="reduce repeated parsing",
        expected_effect="lower CLI startup latency",
        metric_id=metric_id,
        risk_factors=[],
    )


def install_safe_context(monkeypatch):
    monkeypatch.setattr(critic, "load_metric_registry", lambda: {"M-03": {"min_runs": 7}})
    monkeypatch.setattr(
        critic,
        "_fresh_metric_baseline",
        lambda metric_id: {
            "n": 7,
            "created_at": "2026-12-08 00:00:00",
            "host_class": "gh-linux",
            "evidence_ids": ["ev-baseline"],
        },
    )
    monkeypatch.setattr(
        critic,
        "_graph_context",
        lambda target: {
            "node_present": True,
            "dependent_modules": 0,
            "tested_by_strength": 1.0,
            "regressed_by_count": 0,
            "open_contradictions": 0,
            "graph_risk": 0.0,
            "evidence_ids": ["ev-graph"],
        },
    )
    monkeypatch.setattr(critic, "_record_critic_decision", lambda candidate, result: None)


def test_critic_v2_requires_registered_metric(monkeypatch):
    install_safe_context(monkeypatch)
    result = critic.critic_v2(hypothesis("M-99"), SETTINGS)
    assert result["approved"] is False
    assert result["reason"] == "no_registered_metric"


def test_critic_v2_requires_fresh_non_noisy_baseline(monkeypatch):
    install_safe_context(monkeypatch)
    monkeypatch.setattr(critic, "_fresh_metric_baseline", lambda metric_id: None)
    result = critic.critic_v2(hypothesis(), SETTINGS)
    assert result["approved"] is False
    assert result["reason"] == "no_baseline"


def test_critic_v2_requires_structural_graph_node(monkeypatch):
    install_safe_context(monkeypatch)
    monkeypatch.setattr(
        critic,
        "_graph_context",
        lambda target: {
            "node_present": False,
            "dependent_modules": 0,
            "tested_by_strength": 0.0,
            "regressed_by_count": 0,
            "open_contradictions": 0,
            "graph_risk": 1.0,
            "evidence_ids": [],
        },
    )
    result = critic.critic_v2(hypothesis(), SETTINGS)
    assert result["approved"] is False
    assert result["reason"] == "no_graph_node"


def test_critic_v2_graph_risk_reduces_score(monkeypatch):
    install_safe_context(monkeypatch)
    low_risk = critic.critic_v2(hypothesis(), SETTINGS)["approval_score"]
    monkeypatch.setattr(
        critic,
        "_graph_context",
        lambda target: {
            "node_present": True,
            "dependent_modules": 10,
            "tested_by_strength": 0.0,
            "regressed_by_count": 2,
            "open_contradictions": 2,
            "graph_risk": 1.0,
            "evidence_ids": [],
        },
    )
    high_risk = critic.critic_v2(hypothesis(), SETTINGS)["approval_score"]
    assert high_risk < low_risk


def test_critic_v2_matches_prior_failures_by_structured_keys_only(monkeypatch):
    install_safe_context(monkeypatch)
    unstructured = [{"content": "failed before on src/analysis-demo.ts with M-03"}]
    assert critic.critic_v2(hypothesis(), SETTINGS, unstructured)["approved"] is True

    structured = [{
        "content": json.dumps({
            "target_component": "src/analysis-demo.ts",
            "metric_id": "M-03",
            "outcome": "regression",
        })
    }]
    result = critic.critic_v2(hypothesis(), SETTINGS, structured)
    assert result["approved"] is False
    assert result["reason"] == "matching_prior_failure"


def test_critic_v2_returns_evidence_refs_and_logs_components(monkeypatch):
    install_safe_context(monkeypatch)
    captured = {}
    monkeypatch.setattr(
        critic,
        "_record_critic_decision",
        lambda candidate, result: captured.update(result),
    )
    result = critic.critic_v2(hypothesis(), SETTINGS)
    assert result["approved"] is True
    assert result["evidence_refs"] == ["ev-baseline", "ev-graph"]
    assert set(result["components"]) == {
        "path_safety", "fresh_baseline", "graph_safety", "prior_outcomes"
    }
    assert captured["components"] == result["components"]
