import json

from aether.storage.db import connect, reflect, checkpoint, recent_episodes, recent_reflections
from aether.skills.repo_inspector import inspect_repository
from aether.core.hypergraph import load_graph, spreading_activation
from aether.core.evidence import evaluate_graph, evidence_for_edge, check_graph_invariants
from aether.llm.gemini_client import generate, has_api_key, reset_pulse_budget
from aether.config_loader import load_settings
from aether.core.memory import load_core_memory


def _g3_shadow_report():
    graph = load_graph()
    evaluated = evaluate_graph(graph)
    evidence_lookup = {
        edge.get("id"): evidence_for_edge(edge.get("evidence_ids", []))
        for edge in evaluated["graph"].get("hyperedges", [])
    }
    invariants = check_graph_invariants(evaluated["graph"], evidence_lookup)
    seeds = [
        node["id"] for node in evaluated["graph"].get("nodes", [])
        if node.get("type") == "module" and node.get("status") == "active"
    ][:5]
    activation = spreading_activation(seeds, persist=False) if seeds else []
    previous_confidence = {
        edge.get("id"): float(edge.get("confidence", 0))
        for edge in graph.get("hyperedges", []) if edge.get("id")
    }
    confidence_deltas = [
        {"edge_id": item.get("edge_id"),
         "previous": previous_confidence[item["edge_id"]],
         "proposed": float(item.get("confidence", 0)),
         "delta": abs(float(item.get("confidence", 0)) - previous_confidence[item["edge_id"]])}
        for item in evaluated.get("edges", [])
        if item.get("edge_id") in previous_confidence
    ]
    unexplained_discrepancies = [item for item in confidence_deltas if item["delta"] > 0.2]
    structural_nodes = [
        node for node in graph.get("nodes", [])
        if node.get("origin") == "structural"
    ]
    return {
        "mode": "shadow",
        "nodes": len(graph.get("nodes", [])),
        "hyperedges": len(graph.get("hyperedges", [])),
        "structural_nodes": len(structural_nodes),
        "e1_backed_structural_nodes": sum(bool(node.get("evidence_ids")) for node in structural_nodes),
        "evidence_backed_edges": sum(bool(e.get("evidence_ids")) for e in graph.get("hyperedges", [])),
        "evaluated_edges": len(evaluated.get("edges", [])),
        "confidence_discrepancies": len(unexplained_discrepancies),
        "max_confidence_delta": max((item["delta"] for item in confidence_deltas), default=0.0),
        "coherence": evaluated.get("coherence"),
        "invariants": invariants,
        "activation_count": len(activation),
        "activation_seeds": seeds,
    }


def sleep_cycle(dry_run=False, experiment=False):
    reset_pulse_budget()
    with connect() as db:
        episodes = db.execute("SELECT COUNT(*) n FROM episodes").fetchone()["n"]
        reflections = db.execute("SELECT COUNT(*) n FROM reflections").fetchone()["n"]
        if not dry_run:
            db.execute("PRAGMA optimize")
    inspection = inspect_repository() if not dry_run else {
        "indexed": 0, "total": 0, "coverage": 0.0, "hyperedges": 0,
        "changed": False, "indexer": None,
    }
    reflection_text = None
    reflection_status = "skipped"
    nightly_experiment = None
    shadow_report = None
    if not dry_run:
        shadow_report = _g3_shadow_report()
        reflect(
            "G3 shadow report: " + json.dumps(shadow_report, sort_keys=True, ensure_ascii=False),
            "g3_shadow_report",
        )
        reflect(
            f"Sleep consolidation indexed {inspection['total']} Reverse source files "
            f"using {inspection.get('indexer')}; graph changed={inspection.get('changed')}.",
            "consolidated",
        )
        if has_api_key():
            context = {"episodes": recent_episodes(15), "reflections": recent_reflections(10),
                       "g3_shadow": shadow_report}
            prompt = (
                "Consolidate these Aether memories. Identify durable patterns, unresolved questions and "
                "one next research focus. Do not invent measurements or claim source changes. "
                "The G3 report is shadow-only and must not activate evolution.\\n" + str(context)
            )
            try:
                reflection_text = generate(prompt, deep=True)
                if reflection_text:
                    reflect(reflection_text, "sleep_reflection")
                    reflection_status = "completed"
            except Exception as exc:
                reflection_status = "unavailable: " + str(exc)[:200]
        settings = load_settings()
        if settings["security"].get("evolution_enabled", False):
            focus = load_core_memory().get("active_focus", [])
            goal = focus[0] if focus else "Find one low-risk improvement in the allowlisted Reverse analysis modules."
            from aether.core.experiment import propose_hypothesis
            nightly_experiment = propose_hypothesis(goal, reset_budget=False)
        checkpoint()
    return {
        "status": "dry_run" if dry_run else "completed",
        "episodes": episodes,
        "reflections": reflections,
        "inspection": inspection,
        "g3_shadow": shadow_report,
        "activation": spreading_activation([]) if dry_run else [],
        "sleep_reflection": reflection_text,
        "reflection_status": reflection_status,
        "nightly_experiment": nightly_experiment,
        "experiment_status": "disabled_by_default" if experiment else "not_requested",
        "note": "G3 graph evaluation remains shadow-only; source evolution is disabled by default.",
    }
