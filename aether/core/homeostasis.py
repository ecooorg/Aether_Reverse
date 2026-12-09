"""Bounded drive updates from observable system signals."""
from datetime import datetime, timezone
import math

DRIVES = ("curiosity", "coherence", "efficiency", "reverse_mastery")
COMPETENCIES = ("allowlist_mastery",)


def _bounded(value, default=0.5):
    try:
        number = float(value)
    except (TypeError, ValueError):
        return default
    if not math.isfinite(number):
        return default
    return max(0.0, min(1.0, number))


def update_drives(state, idle=False, contradiction=False, tests_passed=None,
                  token_cost=None, indexed_ratio=None, allowlist_ratio=None):
    result = {key: _bounded((state or {}).get(key, .5)) for key in DRIVES}
    # Operational allowlist coverage is separate from Reverse Mastery.
    result["allowlist_mastery"] = _bounded((state or {}).get("allowlist_mastery", 0.0), 0.0)
    if allowlist_ratio is not None:
        result["allowlist_mastery"] = _bounded(allowlist_ratio, result["allowlist_mastery"])
    if idle:
        result["curiosity"] += .08
    if contradiction:
        result["coherence"] -= .15
    if tests_passed is False:
        result["coherence"] -= .2
    elif tests_passed is True:
        result["coherence"] += .03
    if token_cost is not None:
        try:
            cost = max(0.0, float(token_cost))
            if math.isfinite(cost):
                result["efficiency"] = .8 * result["efficiency"] + .2 * (1 - min(1, cost / 12000))
        except (TypeError, ValueError):
            pass
    if indexed_ratio is not None:
        result["reverse_mastery"] = _bounded(indexed_ratio, result["reverse_mastery"])
    for key in DRIVES:
        result[key] = _bounded(result[key])
    result["updated_at"] = datetime.now(timezone.utc).isoformat()
    return result


def derive_drives(observations=None, graph=None, allowlist_ratio=None):
    """Derive bounded shadow drive estimates from explicit measured/structural inputs."""
    observations = [item for item in (observations or []) if isinstance(item, dict)
                    and item.get("provenance", "measured") == "measured"]
    graph = graph if isinstance(graph, dict) else {}
    gaps = [item for item in graph.get("knowledge_gaps", []) if isinstance(item, dict)]
    contradictions = [item for item in graph.get("contradictions", []) if isinstance(item, dict)
                      and item.get("status", "open") == "open" and item.get("origin") != "hypothesis"]
    completed = [item for item in observations if item.get("status") == "completed"]
    failed = [item for item in observations if item.get("status") in {"failed", "timeout", "rejected"}]
    curiosity = len(gaps) / max(1, len(gaps) + len(completed))
    coherence = 1.0 - min(1.0, len(contradictions) / max(1, len(contradictions) + len(completed)))
    efficiency = len(completed) / max(1, len(completed) + len(failed))
    reverse_mastery = _bounded(graph.get("indexed_ratio", 0.0), 0.0)
    return {
        "curiosity": round(_bounded(curiosity), 6),
        "coherence": round(_bounded(coherence), 6),
        "efficiency": round(_bounded(efficiency), 6),
        "reverse_mastery": round(reverse_mastery, 6),
        "allowlist_mastery": _bounded(allowlist_ratio, 0.0) if allowlist_ratio is not None else 0.0,
        "source": "measured_ledger_and_structural_graph",
        "mode": "shadow",
    }
