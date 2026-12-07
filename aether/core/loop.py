import json
from pathlib import Path
from aether.core.attention import generate_codelets
from aether.core.homeostasis import update_drives
from aether.core.memory import load_core_memory
from aether.storage.db import remember
from aether.bridge.reverse_adapter import run_reverse
from aether.config_loader import load_settings

ROOT=Path(__file__).resolve().parents[2]
DRIVES_PATH=ROOT/"aether/state/homeostasis.json"


def pulse(stimulus="",owner_message=False,dry_run=False):
    drives=json.loads(DRIVES_PATH.read_text(encoding="utf-8"))
    reverse=run_reverse("doctor")
    settings=load_settings()
    winners=generate_codelets(stimulus,owner_message,drives,reverse)
    updated=update_drives(drives,idle=not bool(stimulus),tests_passed=reverse.get("status")=="completed")
    result={"status":"dry_run" if dry_run else "completed","core_memory":load_core_memory(),
            "global_workspace":[x.model_dump() for x in winners[:settings["runtime"]["global_workspace_capacity"]]],
            "reverse":reverse,"homeostasis":updated}
    if not dry_run:
        DRIVES_PATH.write_text(json.dumps(updated,indent=2)+"\n",encoding="utf-8")
        remember(stimulus or "idle pulse","pulse")
    return result
