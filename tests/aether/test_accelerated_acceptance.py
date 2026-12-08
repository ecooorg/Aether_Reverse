from aether.bridge.accelerated_acceptance import _same_code_arms


def test_same_code_control_uses_trailing_twenty_samples_as_ten_plus_ten():
    values = [114.0] + [64.0] * 30
    baseline, candidate = _same_code_arms(values)
    assert baseline == [64.0] * 10
    assert candidate == [64.0] * 10


def test_same_code_control_requires_twenty_real_samples():
    assert _same_code_arms([64.0] * 19) is None
