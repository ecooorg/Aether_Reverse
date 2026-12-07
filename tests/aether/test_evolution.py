import pytest
from aether.config_loader import load_settings
from aether.core.evolution import _patch_paths,run_evolution
from aether.core.git_sync import commit_evolution,validate_changed_paths
from aether.storage.schemas import ConsciousHypothesis


def test_evolution_is_disabled_by_default():
    hypothesis=ConsciousHypothesis(target_component="src/analysis-x.ts",intervention="reduce work",
                                   expected_effect="latency",risk_factors=[])
    result=run_evolution(hypothesis,{"approved":True})
    assert result["status"]=="disabled_by_default"
    assert load_settings()["security"]["evolution_enabled"] is False


def test_candidate_patch_cannot_target_protected_paths():
    settings=load_settings()
    result=validate_changed_paths([".github/workflows/aether_ci.yml"],settings)
    assert not result["approved"]


def test_candidate_patch_is_limited_to_allowlisted_reverse_files():
    settings=load_settings()
    assert validate_changed_paths(["src/analysis-sample.ts"],settings)["approved"]
    assert not validate_changed_paths(["src/cli-main.ts"],settings)["approved"]


def test_patch_parser_rejects_cross_file_and_path_traversal():
    with pytest.raises(ValueError):
        _patch_paths("--- a/src/analysis-a.ts\n+++ b/src/analysis-b.ts\n")
    with pytest.raises(ValueError):
        _patch_paths("--- a/src/analysis-a.ts\n+++ b/../aether/core/loop.py\n")


def test_git_commit_is_blocked_when_evolution_disabled():
    settings=load_settings()
    with pytest.raises(RuntimeError):
        commit_evolution("/not/a/worktree",["src/analysis-x.ts"],"test","deadbeef",settings)
