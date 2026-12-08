from aether.bridge.accelerated_acceptance import _same_code_arms


def test_same_code_control_uses_trailing_two_seven_sample_arms():
    values = [114.0] + [64.0] * 20
    baseline, candidate = _same_code_arms(values)
    assert baseline == [64.0] * 7
    assert candidate == [64.0] * 7


def test_same_code_control_requires_fourteen_real_samples():
    assert _same_code_arms([64.0] * 13) is None
