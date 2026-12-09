"""TRACE T1 leave-one-evidence-out Critic gate; shadow-only and non-authoritative."""
from aether.core.evidence import evidence_for_edge
from aether.core.trace_uncertainty import actionable, evaluate_claim_uncertainty


def evaluate_critic_trace_gate(evidence_ids, stakes="S2", metric_preregistered=False):
    """Report PSI and leave-one-source-out robustness without changing Critic decisions."""
    ids = sorted({item for item in evidence_ids if isinstance(item, str)})
    try:
        evidence = evidence_for_edge(ids)
        uncertainty = evaluate_claim_uncertainty(evidence)
        baseline = float(uncertainty["family"]["nominal"])
        leave_one_out = []
        for item in evidence:
            reduced = [candidate for candidate in evidence if candidate.get("id") != item.get("id")]
            report = evaluate_claim_uncertainty(reduced)
            delta = abs(baseline - float(report["family"]["nominal"]))
            leave_one_out.append({
                "excluded_evidence_id": item.get("id"),
                "nominal_delta": delta,
                "undetermined_without_source": report["undetermined"],
            })
        max_delta = max((item["nominal_delta"] for item in leave_one_out), default=1.0)
        robustness = max(0.0, min(1.0, 1.0 - max_delta))
        claim = {
            "psi": uncertainty["psi"],
            "undetermined": uncertainty["undetermined"],
            "confidence": baseline,
            "robustness": robustness,
            "metric_preregistered": metric_preregistered is True,
        }
        allowed = actionable(claim, stakes)
        if not evidence:
            reason = "no_evidence"
        elif uncertainty["undetermined"]:
            reason = "prior_sensitivity_undetermined"
        elif not allowed:
            reason = "stake_or_leave_one_out_gate"
        else:
            reason = "shadow_gate_passed"
        return {
            "status": "shadow",
            "stakes": stakes,
            "actionable": allowed,
            "reason": reason,
            "uncertainty": uncertainty,
            "robustness": robustness,
            "leave_one_out": leave_one_out,
            "evidence_count": len(evidence),
            "runtime_blocking": False,
            "evolution_authority": False,
        }
    except (TypeError, ValueError, OSError, RuntimeError):
        return {
            "status": "undetermined",
            "stakes": stakes,
            "actionable": False,
            "reason": "trace_evidence_unavailable_or_invalid",
            "runtime_blocking": False,
            "evolution_authority": False,
        }
