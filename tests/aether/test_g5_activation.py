import json
from datetime import datetime, timezone

from aether.core.g5_activation import apply_g5_activation, load_g5_activation_state


OWNER_REF = "https://github.com/ecooorg/reverse/issues/55#issuecomment-123456789"


def _settings(path, mode="shadow"):
    path.write_text(
        "grounding:\\n"
        "  enabled: true\\n"
        "  mode: shadow\\n"
        f"  codelets: {mode}\\n",
        encoding="utf-8",
    )


def _state(path, mode="shadow", owner_ref=OWNER_REF):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps({
        "mode": mode, "owner_authorization_ref": owner_ref, "events": [],
    }), encoding="utf-8")


def _eligible():
    return {
        "eligible": True, "comparison_count": 7, "comparison_span_hours": 48.2,
        "selected_nights": ["2026-12-07", "2026-12-08", "2026-12-09"],
        "selected_night_run_ids": ["night-a", "night-b", "night-c"],
        "max_shadow_overhead_ms": 4200.0, "owner_priority_violations": 0,
        "seven_day_monitor": {"complete": False, "blocking": False},
    }


def test_g5_activation_requires_verifiable_owner_comment_reference(tmp_path):
    settings = tmp_path / "settings.yaml"
    journal = tmp_path / "state" / "g5_codelet_activation.json"
    _settings(settings)
    original = settings.read_text()
    _state(journal, owner_ref=None)

    result = apply_g5_activation(settings, journal, _eligible(), "run-1")

    assert result["action"] == "unauthorized"
    assert result["changed"] is False
    assert settings.read_text() == original
    assert json.loads(journal.read_text())["mode"] == "shadow"


def test_g5_activation_waits_until_soak_is_eligible(tmp_path):
    settings = tmp_path / "settings.yaml"
    journal = tmp_path / "state" / "g5_codelet_activation.json"
    _settings(settings)
    _state(journal)

    result = apply_g5_activation(settings, journal, {"eligible": False}, "run-2")

    assert result["action"] == "wait"
    assert result["changed"] is False
    assert json.loads(journal.read_text())["mode"] == "shadow"


def test_g5_activation_records_transition_and_legacy_rollback_only_in_state(tmp_path):
    settings = tmp_path / "settings.yaml"
    journal = tmp_path / "state" / "g5_codelet_activation.json"
    _settings(settings)
    _state(journal)
    original_settings = settings.read_text()
    now = datetime(2026, 12, 9, tzinfo=timezone.utc)

    activated = apply_g5_activation(settings, journal, _eligible(), "night-c", now=now)
    assert activated["action"] == "activate"
    assert activated["from"] == "shadow" and activated["to"] == "active"
    assert activated["changed"] and activated["authorized"]
    assert settings.read_text() == original_settings
    record = json.loads(journal.read_text())
    assert record["mode"] == "active"
    assert record["events"][0]["owner_authorization_ref"] == OWNER_REF
    assert record["events"][0]["rollback_mode"] == "legacy"
    assert record["events"][0]["soak"]["selected_night_run_ids"] == [
        "night-a", "night-b", "night-c"
    ]

    rolled_back = apply_g5_activation(settings, journal, {"eligible": False}, "failed-night")
    assert rolled_back["action"] == "rollback"
    assert json.loads(journal.read_text())["mode"] == "legacy"
    assert settings.read_text() == original_settings
    assert [event["action"] for event in json.loads(journal.read_text())["events"]] == [
        "activate", "rollback"
    ]


def test_g5_runtime_reads_state_mode_and_fails_closed_on_invalid_owner_ref(tmp_path):
    settings = tmp_path / "settings.yaml"
    journal = tmp_path / "state.json"
    _settings(settings, mode="shadow")
    _state(journal, mode="active", owner_ref="not-a-github-comment")
    state = load_g5_activation_state(settings, journal)
    assert state["mode"] == "active"
    assert state["authorized"] is False
    assert state["owner_authorization_ref"] is None
