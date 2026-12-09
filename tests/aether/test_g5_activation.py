import json
from datetime import datetime, timezone

from aether.core.g5_activation import apply_g5_activation


def _settings(path, mode="shadow", authorized=True):
    path.write_text(
        "grounding:\n"
        "  enabled: true\n"
        "  mode: shadow\n"
        f"  codelets: {mode}\n"
        f"  codelets_owner_authorized: {'true' if authorized else 'false'}\n",
        encoding="utf-8",
    )


def _eligible():
    return {
        "eligible": True,
        "comparison_count": 7,
        "comparison_span_hours": 48.2,
        "selected_nights": ["2026-12-07", "2026-12-08", "2026-12-09"],
        "selected_night_run_ids": ["night-a", "night-b", "night-c"],
        "max_shadow_overhead_ms": 4200.0,
        "owner_priority_violations": 0,
        "seven_day_monitor": {"complete": False, "blocking": False},
    }


def test_g5_activation_requires_owner_authorization_and_full_soak(tmp_path):
    settings = tmp_path / "settings.yaml"
    journal = tmp_path / "state" / "g5_codelet_activation.json"
    _settings(settings, authorized=False)

    result = apply_g5_activation(settings, journal, _eligible(), "run-1")

    assert result["action"] == "unauthorized"
    assert result["changed"] is False
    assert "codelets: shadow" in settings.read_text()
    assert not journal.exists()


def test_g5_activation_waits_until_soak_is_eligible(tmp_path):
    settings = tmp_path / "settings.yaml"
    journal = tmp_path / "state" / "g5_codelet_activation.json"
    _settings(settings)

    result = apply_g5_activation(settings, journal, {"eligible": False}, "run-2")

    assert result["action"] == "wait"
    assert result["changed"] is False
    assert "codelets: shadow" in settings.read_text()


def test_g5_activation_records_separate_transition_and_legacy_rollback(tmp_path):
    settings = tmp_path / "settings.yaml"
    journal = tmp_path / "state" / "g5_codelet_activation.json"
    _settings(settings)
    now = datetime(2026, 12, 9, tzinfo=timezone.utc)

    activated = apply_g5_activation(settings, journal, _eligible(), "night-c", now=now)
    assert activated == {
        "action": "activate", "from": "shadow", "to": "active",
        "changed": True, "authorized": True, "eligible": True,
    }
    assert "codelets: active" in settings.read_text()
    record = json.loads(journal.read_text())
    assert record["events"][0]["rollback_mode"] == "legacy"
    assert record["events"][0]["soak"]["selected_night_run_ids"] == [
        "night-a", "night-b", "night-c"
    ]

    rolled_back = apply_g5_activation(settings, journal, {"eligible": False}, "failed-night")
    assert rolled_back["action"] == "rollback"
    assert "codelets: legacy" in settings.read_text()
    record = json.loads(journal.read_text())
    assert [event["action"] for event in record["events"]] == ["activate", "rollback"]
