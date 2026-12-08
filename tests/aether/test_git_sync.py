import json
import subprocess

from aether.core import git_sync


def test_list_dispatch_runs_uses_requested_immutable_branch(monkeypatch):
    captured = {}

    def fake_gh(args, token):
        captured["args"] = args
        return subprocess.CompletedProcess(args, 0, stdout="[]", stderr="")

    monkeypatch.setattr(git_sync, "_gh", fake_gh)
    assert git_sync._list_dispatch_runs(
        "aether_ci.yml", "owner/repo", "token", branch="aether-acceptance-abc"
    ) == []
    assert captured["args"][captured["args"].index("--branch") + 1] == "aether-acceptance-abc"


def test_required_dispatch_checks_use_exact_commit_ref(monkeypatch):
    commit = "a" * 40
    ref = "aether-acceptance-" + commit
    monkeypatch.setenv("GITHUB_REPOSITORY", "owner/repo")
    monkeypatch.setenv("GH_TOKEN", "test-token")
    dispatches = []

    def fake_gh(args, token):
        dispatches.append(args)
        return subprocess.CompletedProcess(args, 0, stdout="", stderr="")

    def fake_list(workflow, repo, token, branch="main"):
        assert branch == ref
        return [{
            "headSha": commit,
            "status": "completed",
            "conclusion": "success",
            "databaseId": len(dispatches),
        }]

    monkeypatch.setattr(git_sync, "_gh", fake_gh)
    monkeypatch.setattr(git_sync, "_list_dispatch_runs", fake_list)
    result = git_sync.dispatch_required_checks(
        commit, {"security": {"remote_checks_timeout_seconds": 1}}, ref=ref
    )
    assert result["ok"] is True
    assert result["commit"] == commit
    assert result["ref"] == ref
    assert len(dispatches) == len(git_sync._REQUIRED_WORKFLOWS)
    assert all(f"ref={ref}" in args for args in dispatches)
