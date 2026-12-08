import json

from aether.config_loader import load_settings
from aether.core.critic import critic_v2, mental_simulation
from aether.core.memory import load_core_memory
from aether.core.metrics import load_metric_registry
from aether.llm.gemini_client import generate, has_api_key, reset_pulse_budget
from aether.storage.db import recent_reflections
from aether.storage.schemas import ConsciousHypothesis


def propose_hypothesis(goal, dry_run=False):
    if not goal.strip():
        return {"status": "missing_goal", "note": "Use /experiment followed by a concrete research goal."}
    if dry_run:
        return {"status": "dry_run", "note": "No model call or source change was made."}
    if not has_api_key():
        return {"status": "unavailable", "note": "Configure GEMINI_API_KEY_8 or GEMINI_API_KEY_9 to propose a ConsciousHypothesis."}

    settings = load_settings()
    reset_pulse_budget()
    metric_ids = sorted(load_metric_registry())
    schema = {
        "type": "OBJECT",
        "properties": {
            "target_component": {"type": "STRING"},
            "intervention": {"type": "STRING"},
            "expected_effect": {"type": "STRING"},
            "metric_id": {"type": "STRING", "enum": metric_ids},
            "risk_factors": {"type": "ARRAY", "items": {"type": "STRING"}},
        },
        "required": ["target_component", "intervention", "expected_effect", "metric_id", "risk_factors"],
    }
    prompt = (
        "You are Aether's experiment planner. Return one low-dimensional, falsifiable hypothesis. "
        "Choose exactly one registered metric_id and explain the expected effect in terms of that metric. "
        "Choose only a single source file matching the explicit allowed evolution paths. "
        "Never target Aether, tests, docs, package metadata or GitHub workflows. "
        "Do not claim that the proposed change was applied.\n"
        f"Registered metric IDs: {json.dumps(metric_ids)}\n"
        f"Owner goal: {goal}\n"
        f"CoreMemory: {json.dumps(load_core_memory(), ensure_ascii=False)}\n"
        f"Prior reflections: {json.dumps(recent_reflections(10), ensure_ascii=False)}\n"
        f"Allowed paths: {json.dumps(settings['security']['allowed_evolution_paths'])}"
    )
    try:
        raw = generate(prompt, deep=True, response_schema=schema)
        hypothesis = ConsciousHypothesis.model_validate(json.loads(raw))
        reflections = recent_reflections(20)
        legacy_critic = mental_simulation(hypothesis, settings, reflections)
        critic_shadow = critic_v2(hypothesis, settings, reflections)
        critic_mode = settings.get("grounding", {}).get("critic_mode", "shadow")
        if critic_mode not in {"shadow", "active"}:
            critic_mode = "shadow"
        active_critic = critic_shadow if critic_mode == "active" else legacy_critic

        if (
            settings["security"].get("evolution_enabled", False)
            and critic_mode == "active"
            and critic_shadow.get("approved", False)
        ):
            from aether.core.evolution import run_evolution
            return run_evolution(hypothesis, critic_shadow)

        return {
            "status": "proposal_only",
            "hypothesis": hypothesis.model_dump(),
            "critic": active_critic,
            "critic_v2_shadow": critic_shadow,
            "critic_mode": critic_mode,
            "evolution_enabled": bool(settings["security"].get("evolution_enabled", False)),
            "note": "No source file was changed. Critic v2 remains shadow-only until G6 acceptance; isolated worktree tests, measured candidate comparison and verified rollback are still required.",
        }
    except Exception as exc:
        return {
            "status": "unavailable",
            "reason": str(exc)[:300],
            "note": "No source file was changed.",
        }
