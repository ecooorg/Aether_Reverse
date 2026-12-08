from aether.bridge.accelerated_acceptance import _same_code_analysis, _same_code_arms
from aether.core.metrics import analyze_metric


def test_same_code_control_uses_trailing_twenty_samples_as_ten_plus_ten():
    values = [114.0] + [64.0] * 30
    baseline, candidate = _same_code_arms(values)
    assert baseline == [64.0] * 10
    assert candidate == [64.0] * 10


def test_same_code_control_requires_twenty_real_samples():
    assert _same_code_arms([64.0] * 19) is None

def test_control_min_runs_does_not_lower_live_candidate_requirement():
    metric = {
        "id": "M-04",
        "kind": "perf",
        "direction": "lower",
        "noise_threshold": 0.10,
        "max_cv": 0.10,
        "min_runs": 21,
        "control_min_runs": 10,
    }
    assert _same_code_analysis(metric, [100.0] * 10, [100.0] * 10)["status"] == "stable"
    assert analyze_metric(metric, [100.0] * 10, [100.0] * 10)["status"] == "insufficient_data"
