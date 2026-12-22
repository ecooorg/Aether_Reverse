from __future__ import annotations

from dataclasses import replace
from datetime import UTC, datetime, timedelta

import pytest

from aether.core.model_orchestration import (
    ROLES,
    ModelProfile,
    ModelRegistry,
    ModelRouter,
    ModelRoutingError,
    RoleRuntime,
    TaskRequest,
    make_handoff,
    role_contracts,
    verify_handoff,
)

NOW = datetime(2026, 12, 22, 12, tzinfo=UTC)
SHA = "a" * 64


def model(**changes):
    values = {
        "provider": "gemini",
        "model": "gemini-test",
        "revision": "2026-12-01",
        "tier": 2,
        "task_families": ("research", "analysis", *ROLES),
        "capabilities": ("research", "critique", *ROLES),
        "modalities": ("text",),
        "tools": ("search",),
        "data_classes": ("public", "internal"),
        "context_tokens": 32000,
        "input_limit": 16000,
        "output_limit": 4000,
        "quality": 0.9,
        "reliability": 0.98,
        "latency_ms": 800,
        "cost_per_1k": 0.02,
        "available": True,
        "evaluated_at": NOW - timedelta(days=1),
        "expires_at": NOW + timedelta(days=7),
        "suite_sha256": SHA,
        "evaluator_sha256": "b" * 64,
        "prompt_sha256": "c" * 64,
        "config_sha256": "d" * 64,
        "config_version": "aether-router@1",
        "evidence_ids": ("ev-1",),
    }
    values.update(changes)
    return ModelProfile(**values)


def task(**changes):
    values = {
        "task_id": "task-1",
        "task_sha256": SHA,
        "family": "research",
        "role": "researcher",
        "required_tier": 2,
        "data_class": "internal",
        "capabilities": ("research",),
        "modalities": ("text",),
        "tools": ("search",),
        "input_tokens": 1000,
        "output_tokens": 500,
        "latency_budget_ms": 2000,
        "cost_budget_per_1k": 0.05,
        "quality_floor": 0.8,
        "reliability_floor": 0.95,
    }
    values.update(changes)
    return TaskRequest(**values)


def test_router_selects_best_qualified_revision_and_audits_decision():
    best = model(provider="provider-a", quality=0.95)
    other = model(provider="provider-b", quality=0.85)
    result = ModelRouter(ModelRegistry((best, other))).route(task(), now=NOW)
    assert result.status == "ROUTED"
    assert result.profile_key == best.key
    assert len(result.decision_sha256) == 64


@pytest.mark.parametrize(
    ("change", "reason"),
    [
        ({"tier": 1}, "below_minimum_tier"),
        ({"available": False}, "unavailable"),
        ({"task_families": ("coding",)}, "task_family_not_measured"),
        ({"capabilities": ("coding",)}, "capability_missing"),
        ({"data_classes": ("public",)}, "data_policy_mismatch"),
        ({"tools": ()}, "tool_policy_mismatch"),
        ({"quality": 0.4}, "quality_below_floor"),
        ({"reliability": 0.4}, "reliability_below_floor"),
        ({"expires_at": NOW}, "stale_or_future_measurement"),
    ],
)
def test_router_blocks_unqualified_or_downgraded_profiles(change, reason):
    result = ModelRouter(ModelRegistry((model(**change),))).route(task(), now=NOW)
    assert result.status == "BLOCKED_MODEL_CAPABILITY"
    assert result.profile_key is None
    assert result.rejection_reasons[0][1] == reason


def test_model_profile_requires_measurement_provenance():
    with pytest.raises(ModelRoutingError, match="SHA-256"):
        ModelRegistry((model(suite_sha256="unverified"),))


def test_role_contracts_are_distinct_and_complete():
    contracts = role_contracts()
    assert len(contracts) == 7
    assert {item.role_id for item in contracts} == set(ROLES)
    assert len({item.authority for item in contracts}) == 7
    assert all(item.input_schema and item.output_schema and item.audit_events for item in contracts)


def test_handoff_integrity_and_receiver_input_binding():
    record = make_handoff(
        "task-1", "researcher", "strategic_architect", SHA, "e" * 64,
        "gemini/model@rev", "rev", NOW, evidence_ids=("ev-1",),
    )
    assert verify_handoff(record, SHA)
    assert not verify_handoff(record, "f" * 64)
    assert not verify_handoff(replace(record, model_revision="tampered"), SHA)


def test_role_runtime_uses_distinct_adapters_and_untrusted_output():
    profile = model(tier=3)
    handlers = {
        role: (lambda contract, selected, payload, role_id=role: {
            "role": role_id, "model": selected.key, "contract": contract.version,
        })
        for role in ROLES
    }
    runtime = RoleRuntime(ModelRouter(ModelRegistry((profile,))), handlers)
    result = runtime.execute(
        "researcher", task(role="researcher", family="research"), {"query": "evidence"}, now=NOW
    )
    assert result.status == "UNTRUSTED_OUTPUT"
    assert result.output and result.output["role"] == "researcher"


def test_role_runtime_rejects_shared_handler_and_low_role_tier():
    def shared(contract, selected, payload):
        return {"ok": True}

    with pytest.raises(ModelRoutingError, match="distinct callables"):
        RoleRuntime(ModelRouter(ModelRegistry()), {role: shared for role in ROLES})

    runtime = RoleRuntime(
        ModelRouter(ModelRegistry((model(tier=1),))),
        {
            role: (lambda contract, selected, payload: {"role": contract.role_id})
            for role in ROLES
        },
    )
    with pytest.raises(ModelRoutingError, match="below role minimum"):
        runtime.execute(
            "strategic_architect",
            task(role="strategic_architect", required_tier=1),
            {"goal": "architecture"},
            now=NOW,
        )
