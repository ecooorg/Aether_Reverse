from pathlib import Path


ROOT = Path(__file__).resolve().parents[2]


def test_push_runs_are_non_persistent_for_sleep_and_measurement():
    sleep = (ROOT / ".github/workflows/aether_sleep.yml").read_text(encoding="utf-8")
    measure = (ROOT / ".github/workflows/aether_measure.yml").read_text(encoding="utf-8")

    assert "github.event_name != 'push'" in sleep
    assert "github.event_name != 'push'" in measure
    assert "schedule:" in sleep and "workflow_dispatch:" in sleep
    assert "schedule:" in measure and "workflow_dispatch:" in measure


def test_six_hourly_digest_never_queries_the_private_evolution_repository():
    digest = (ROOT / ".github/workflows/aether_six_hourly_digest.yml").read_text(encoding="utf-8")
    assert "ecooorg/reverse-evolution-test" not in digest
    assert "repos = [" not in digest
    assert "docs/ROADMAP.md" in digest
    assert "pull_request:" in digest
    assert "if: github.event_name != 'pull_request'" in digest
