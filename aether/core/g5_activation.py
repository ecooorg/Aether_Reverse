"""Owner-authorized, evidence-gated G5 codelet mode transitions."""
from __future__ import annotations

import json
import re
from datetime import datetime, timezone
from pathlib import Path


def apply_g5_activation(settings_path, journal_path, soak_status, run_id, now=None):
    """Activate only after the measured soak; fall back to legacy if its live gate fails."""
    settings_path = Path(settings_path)
    journal_path = Path(journal_path)
    text = settings_path.read_text(encoding="utf-8")
    mode_match = re.search(r"(?m)^  codelets:\s*(shadow|active|legacy)\s*$", text)
    authorization = re.search(r"(?m)^  codelets_owner_authorized:\s*(true|false)\s*$", text)
    if mode_match is None or authorization is None:
        raise ValueError("g5_codelet_settings_missing_or_invalid")

    current_mode = mode_match.group(1)
    authorized = authorization.group(1) == "true"
    eligible = isinstance(soak_status, dict) and soak_status.get("eligible") is True
    if current_mode == "active":
        action = "keep_active" if eligible else "rollback"
        target_mode = "active" if eligible else "legacy"
    elif authorized and eligible:
        action, target_mode = "activate", "active"
    elif not authorized:
        action, target_mode = "unauthorized", current_mode
    else:
        action, target_mode = "wait", current_mode

    changed = target_mode != current_mode
    if changed:
        updated = text[:mode_match.start(1)] + target_mode + text[mode_match.end(1):]
        settings_path.write_text(updated, encoding="utf-8")
        try:
            journal = json.loads(journal_path.read_text(encoding="utf-8"))
            if not isinstance(journal, dict):
                journal = {"events": []}
        except (OSError, ValueError):
            journal = {"events": []}
        events = journal.get("events")
        if not isinstance(events, list):
            events = []
        timestamp = now or datetime.now(timezone.utc)
        if timestamp.tzinfo is None:
            timestamp = timestamp.replace(tzinfo=timezone.utc)
        events.append({
            "action": action,
            "from": current_mode,
            "to": target_mode,
            "run_id": str(run_id),
            "created_at": timestamp.astimezone(timezone.utc).isoformat(),
            "soak": {
                "comparison_count": soak_status.get("comparison_count", 0),
                "comparison_span_hours": soak_status.get("comparison_span_hours", 0),
                "selected_nights": soak_status.get("selected_nights", []),
                "selected_night_run_ids": soak_status.get("selected_night_run_ids", []),
                "max_shadow_overhead_ms": soak_status.get("max_shadow_overhead_ms"),
                "owner_priority_violations": soak_status.get("owner_priority_violations", 0),
                "seven_day_monitor": soak_status.get("seven_day_monitor", {}),
            },
            "rollback_mode": "legacy",
            "runtime_owner_priority_guard": True,
        })
        journal["events"] = events[-20:]
        journal_path.parent.mkdir(parents=True, exist_ok=True)
        journal_path.write_text(
            json.dumps(journal, ensure_ascii=False, indent=2, sort_keys=True) + "\n",
            encoding="utf-8",
        )
    return {
        "action": action,
        "from": current_mode,
        "to": target_mode,
        "changed": changed,
        "authorized": authorized,
        "eligible": eligible,
    }
