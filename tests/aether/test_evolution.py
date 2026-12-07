import pytest
import subprocess
from aether.config_loader import load_settings
from aether.core.evolution import _patch_paths,run_evolution
from aether.core.git_sync import commit_evolution,rollback_evolution,validate_changed_paths
from aether.storage.schemas import ConsciousHypothesis


def test_evolution_is_disabled_by_default():
    hypothesis=ConsciousHypothesis(target_component="src/analysis-x.ts",intervention="reduce work",
                                   expected_effect="latency",risk_factors=[])
    result=run_evolution(hypothesis,{"approved":True})
    assert result["status"]=="disabled_by_default"
    assert load_settings()["security"]["evolution_enabled"] is False


def test_evolution_rechecks_critic_score_at_commit_boundary(monkeypatch):
    import aether.core.evolution as evolution
    hypothesis=ConsciousHypothesis(target_component="src/analysis-x.ts",intervention="reduce work",
                                   expected_effect="latency",risk_factors=[])
    monkeypatch.setattr(evolution,"load_settings",lambda:{"security":{"evolution_enabled":True,"critic_min_score":0.70}})
    result=evolution.run_evolution(hypothesis,{"approved":True,"approval_score":0.69})
    assert result["status"]=="rejected_critic_score"
    assert result["minimum_score"]==0.70


def test_evolution_rejects_approved_critic_result_without_numeric_score(monkeypatch):
    import aether.core.evolution as evolution
    hypothesis=ConsciousHypothesis(target_component="src/analysis-x.ts",intervention="reduce work",
                                   expected_effect="latency",risk_factors=[])
    monkeypatch.setattr(evolution,"load_settings",lambda:{"security":{"evolution_enabled":True,"critic_min_score":0.70}})
    result=evolution.run_evolution(hypothesis,{"approved":True})
    assert result["status"]=="rejected_critic_score"
    assert result["critic_score"]==0.0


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


def test_patch_parser_rejects_oversized_candidate():
    with pytest.raises(ValueError,match="100 KB"):
        _patch_paths("x" * 100_001)


def test_git_commit_is_blocked_when_evolution_disabled():
    settings=load_settings()
    with pytest.raises(RuntimeError):
        commit_evolution("/not/a/worktree",["src/analysis-x.ts"],"test","deadbeef",settings)


def _git(args,cwd=None):
    return subprocess.run(["git",*args],cwd=cwd,capture_output=True,text=True,check=True).stdout.strip()


def _seed_repo(tmp_path):
    bare=tmp_path/"origin.git"
    repo=tmp_path/"repo"
    _git(["init","--bare",str(bare)])
    _git(["init","-b","main",str(repo)])
    _git(["config","user.name","test"],cwd=repo)
    _git(["config","user.email","test@example.invalid"],cwd=repo)
    source=repo/"src"/"analysis-demo.ts"
    source.parent.mkdir(parents=True)
    source.write_text("export const value = 1;\\n",encoding="utf-8")
    _git(["add","src/analysis-demo.ts"],cwd=repo)
    _git(["commit","-m","seed"],cwd=repo)
    _git(["remote","add","origin",str(bare)],cwd=repo)
    _git(["push","-u","origin","main"],cwd=repo)
    return bare,repo,source,_git(["rev-parse","HEAD"],cwd=repo)


def test_direct_main_evolution_is_fast_forward_and_reversible_locally(tmp_path):
    bare,repo,source,head=_seed_repo(tmp_path)
    worktree=tmp_path/"candidate"
    _git(["worktree","add","--detach",str(worktree),head],cwd=repo)
    candidate=worktree/"src"/"analysis-demo.ts"
    candidate.write_text("export const value = 2;\\n",encoding="utf-8")
    settings={"security":{"evolution_enabled":True,"protected_paths":["aether/core/","aether/llm/","aether/storage/","aether/comms/"],
                          "allowed_evolution_paths":["src/analysis-*.ts"],"max_changed_files":1}}
    commit=commit_evolution(worktree,["src/analysis-demo.ts"],"evo(reverse): test fast-forward",head,settings)
    remote_head=_git(["--git-dir",str(bare),"rev-parse","refs/heads/main"])
    assert remote_head==commit
    result=rollback_evolution(worktree,head)
    assert result["success"]
    assert _git(["rev-parse","HEAD"],cwd=worktree)==head
    _git(["worktree","remove","--force",str(worktree)],cwd=repo)


def test_evolution_refuses_a_moved_remote_main(tmp_path):
    bare,repo,source,head=_seed_repo(tmp_path)
    worktree=tmp_path/"candidate"
    _git(["worktree","add","--detach",str(worktree),head],cwd=repo)
    (worktree/"src"/"analysis-demo.ts").write_text("export const value = 2;\\n",encoding="utf-8")
    source.write_text("export const value = 3;\\n",encoding="utf-8")
    _git(["add","src/analysis-demo.ts"],cwd=repo)
    _git(["commit","-m","concurrent main update"],cwd=repo)
    _git(["push","origin","main"],cwd=repo)
    settings={"security":{"evolution_enabled":True,"protected_paths":["aether/core/"],
                          "allowed_evolution_paths":["src/analysis-*.ts"],"max_changed_files":1}}
    with pytest.raises(RuntimeError,match="origin/main moved"):
        commit_evolution(worktree,["src/analysis-demo.ts"],"evo(reverse): stale",head,settings)
    _git(["worktree","remove","--force",str(worktree)],cwd=repo)
