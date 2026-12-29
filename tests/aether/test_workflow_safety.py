from repo_role import production_workflow_only
import json
import re

import yaml
from pathlib import Path


ROOT = Path(__file__).resolve().parents[2]


RETIRED = (
    "aether_accelerated_acceptance", "aether_api_deploy", "aether_arena_patch", "aether_diagnostics",
    "aether_dispatch_probe", "aether_grounding_probe", "aether_lab_submit", "aether_measure", "aether_pages",
    "aether_pulse", "aether_remote_dispatch_test", "aether_rollback", "aether_rollback_drill",
    "aether_rollback_guard_test", "aether_selfheal", "aether_sign_iterations", "aether_six_hourly_digest",
    "aether_sleep", "twin-apply", "twin-sync", "twin-round", "twin-promote", "twin-pair-sync", "outside-ideas",
    "strategic-injection-intake",
)


@production_workflow_only
def test_retired_processes_are_archived_and_the_health_check_is_paused():
    """Owner decision 2026-12-25: only the active program runs; old workflows live in the private archive."""
    for name in RETIRED:
        assert not (ROOT / f".github/workflows/{name}.yml").exists(), name
    health = yaml.safe_load((ROOT / ".github/workflows/health-check.yml").read_text(encoding="utf-8"))
    assert set(health[True]) == {"workflow_dispatch"}

def test_g5_activation_keeps_its_owner_authorization_guard():
    activation = (ROOT / "aether/core/g5_activation.py").read_text(encoding="utf-8")
    assert "owner_authorization_ref" in activation
    assert "_OWNER_REF_RE" in activation

@production_workflow_only
def test_preflight_is_the_aether_ci_python_and_repository_gate():
    workflow = (ROOT / ".github/workflows/aether_ci.yml").read_text(encoding="utf-8")
    script = (ROOT / "scripts/preflight.sh").read_text(encoding="utf-8")
    assert "pip install -r aether/requirements-dev.txt" in workflow
    assert "bash scripts/preflight.sh" in workflow
    for command in ("pytest -q tests/aether tests/reverse", "ruff check", "node tests/check-structure.mjs", "node tests/readiness-dashboard.mjs", "npm run format:check", "npm run size:check"):
        assert command in script



@production_workflow_only
def test_candidate_sandbox_excludes_private_state_and_host_dependencies():
    runner = (ROOT / "aether/core/evolution.py").read_text(encoding="utf-8")
    workflow = (ROOT / ".github/workflows/aether_ci.yml").read_text(encoding="utf-8")
    assert "all(name not in os.environ" in workflow
    assert "GEMINI_API_KEY_9" in workflow
    assert "node_modules" in runner
    assert "name.startswith('.env')" in runner
    assert "Path(src).as_posix() == '/input/aether'" in runner
    assert "{'memory','state'}" in runner
    assert "shutil.copytree('/input','/workspace'" in runner



def test_queue_points_to_the_one_source_and_keeps_no_second_list():
    queue = (ROOT / "NEXT.md").read_text(encoding="utf-8")
    assert "AETHER_PROGRESS.json" in queue
    assert not re.findall(r"^\s*- \[.\]", queue, flags=re.MULTILINE)
    assert "evolution_enabled: false" in queue
    assert "test_evolution_enabled: false" in queue


def test_documents_point_at_the_authoritative_next_queue():
    for path in ["AGENTS.md", "docs/INDEX.md"]:
        content = (ROOT / path).read_text(encoding="utf-8")
        assert "NEXT.md" in content, f"{path} must point to the authoritative queue"


def test_g5_iteration_report_carries_the_exact_source_sha():
    sleep_engine = (ROOT / "aether/core/sleep_engine.py").read_text(encoding="utf-8")
    assert '"repo_sha": os.getenv("GITHUB_SHA", "").strip().lower()' in sleep_engine



@production_workflow_only
def test_readiness_dashboard_harness_is_in_preflight_and_ci_syntax_checks():
    preflight = (ROOT / "scripts/preflight.sh").read_text(encoding="utf-8")
    workflow = (ROOT / ".github/workflows/aether_ci.yml").read_text(encoding="utf-8")
    assert "node tests/readiness-dashboard.mjs" in preflight
    assert "node --check aether-ui/readiness.js" in workflow



def test_readiness_dashboard_does_not_grant_promotion_authority():
    readiness = (ROOT / "aether-ui/readiness.html").read_text(encoding="utf-8").lower()
    assert "owner requirements and permissions are communicated only through ai chat" in readiness
    assert "diagnostic only" in readiness
    assert "does not authorize execution, promotion or configuration changes" in readiness
    assert "promotion" in readiness
    queue = (ROOT / "NEXT.md").read_text(encoding="utf-8")
    assert "G6-05" not in queue


def test_g5_g6_g7_iteration_outcomes_are_in_telemetry_allowlist():
    database = (ROOT / "aether/storage/db.py").read_text(encoding="utf-8")
    for outcome in (
        "g5_codelet_shadow_iteration_report",
        "g6_grounding_iteration_report",
        "g7_storage_iteration_report",
    ):
        assert outcome in database



def test_self_evolution_gates_stay_closed():
    settings = yaml.safe_load((ROOT / "aether/config/settings.yaml").read_text(encoding="utf-8"))
    assert settings["security"]["evolution_enabled"] is False
    assert settings["security"]["test_evolution_enabled"] is False
    autonomy = json.loads((ROOT / "aether/state/autonomy.json").read_text(encoding="utf-8"))
    assert autonomy["level"] == "A2"
    assert autonomy["elg6"]["evolution_authority"] is False
    assert autonomy["published"] == []
    signer = (ROOT / "aether/scripts/sign_iteration_artifact.py").read_text(encoding="utf-8")
    assert "iteration-evidence.json" in signer


def test_evolution_sandbox_runs_build_and_test_suites_in_one_container():
    source = (ROOT / "aether/core/evolution.py").read_text(encoding="utf-8")
    assert "def _validate_sandbox_tree(workspace):" in source
    assert '["npm", "run", "build"]' in source
    assert '["npm", "test"]' in source
    assert '["python", "-m", "pytest", "-q", "tests/aether", "tests/reverse"]' in source
    assert "baseline_validation=_baseline_validation_with_cache(baseline_root,head,test_mode)" in source
    assert "candidate_validation=_validate_sandbox_tree(worktree)" in source


@production_workflow_only
def test_gemini_workflows_inject_primary_and_all_nine_fallback_secrets():
    smoke = (ROOT / ".github/workflows/aether_gemini_smoke.yml").read_text(encoding="utf-8")
    for suffix in ("", "_1", "_2", "_3", "_4", "_5", "_6", "_7", "_8", "_9"):
        name = f"GEMINI_API_KEY{suffix}"
        assert f"{name}: ${{{{ secrets.{name} }}}}" in smoke

def test_workflows_do_not_pin_reviewed_node20_action_releases():
    """WF-02: these pinned releases declared `using: node20` and were forced onto Node 24 by the runner."""
    node20_pins = (
        "actions/setup-python@a26af69be951a213d495a4c3e4e4022e16d87065",
        "actions/upload-artifact@ea165f8d65b6e75b540449e92b4886f43607fa02",
    )
    for workflow in sorted((ROOT / ".github/workflows").glob("*.yml")):
        text = workflow.read_text(encoding="utf-8")
        for pin in node20_pins:
            assert pin not in text, f"{workflow.name} still pins {pin}"
        for line in text.splitlines():
            if "uses: actions/setup-python@" in line or "uses: actions/upload-artifact@" in line:
                reference = line.split("@", 1)[1].split()[0]
                assert len(reference) == 40 and all(char in "0123456789abcdef" for char in reference), line


def test_only_the_models_available_to_the_owner_keys_are_configured():
    """Owner statement (2026-12-11): the keys can use only these two models."""
    available = {"gemini-3.5-flash-lite", "gemini-3.1-flash-lite"}
    settings = yaml.safe_load((ROOT / "aether/config/settings.yaml").read_text(encoding="utf-8"))
    assert {settings["runtime"]["fast_model"], settings["runtime"]["deep_model"]} <= available
    assert settings["security"]["evolution_enabled"] is False
    assert settings["security"]["critic_min_score"] == 0.70
    for workflow in (ROOT / ".github/workflows").glob("*.yml"):
        for line in workflow.read_text(encoding="utf-8").splitlines():
            if "MODEL_CASCADE_" not in line or ":" not in line:
                continue
            names = set(re.findall(r"gemini-[0-9][\w.\-]*", line))
            assert names <= available, (workflow.name, line.strip())


def test_retired_controlled_self_evolution_workflow_stays_absent_and_disabled():
    workflow = ROOT / ".github/workflows/aether_test_evolution.yml"
    settings = yaml.safe_load((ROOT / "aether/config/settings.yaml").read_text(encoding="utf-8"))
    autonomy = json.loads((ROOT / "aether/state/autonomy.json").read_text(encoding="utf-8"))
    assert not workflow.exists()
    assert settings["security"]["evolution_enabled"] is False
    assert settings["security"]["test_evolution_enabled"] is False
    assert autonomy["level"] == "A2"
    assert autonomy["elg6"]["evolution_authority"] is False
    assert autonomy["published"] == []
