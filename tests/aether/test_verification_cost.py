from aether.core.verification_cost import summarize_verification_cycles


def test_t0_07_cost_report_uses_only_observed_complete_cycles():
    rows = [
        {
            "status": "applied",
            "created_at": "2026-12-09T00:00:00Z",
            "pushed_sha": "a" * 40,
            "verdict_json": (
                '{"commit":"' + "a" * 40 + '","verification_cycle":'
                '{"full_verification_cycle_seconds":300,'
                '"full_verification_cycle_wall_minutes":5.0},'
                '"remote_checks":{"checks":{'
                '"A":{"run_id":1},"B":{"run_id":2},"C":{"run_id":3},"D":{"run_id":4}}}}'
            ),
        },
        {
            "status": "proposed",
            "created_at": "2026-12-09T00:01:00Z",
            "pushed_sha": None,
            "verdict_json": '{"verification_cycle":{"full_verification_cycle_seconds":0}}',
        },
    ]
    report = summarize_verification_cycles(rows)
    assert report["status"] == "measured"
    assert report["sample_count"] == 1
    assert report["median_wall_minutes"] == 5.0
    assert report["verification_runs_per_week"] is None
    assert report["evolution_authority"] is False


def test_t0_07_does_not_substitute_synthetic_probe_or_remote_lower_bound():
    report = summarize_verification_cycles([])
    assert report["status"] == "pending_observation"
    assert report["sample_count"] == 0
    assert report["p95_wall_minutes"] is None
    assert report["verification_runs_per_week"] is None
    assert report["limitations"]
