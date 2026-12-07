"""Guarded direct-main Git operations for isolated Aether experiments."""
import subprocess
from aether.core.critic import path_decision


def _run(args,cwd=None,timeout=30):
    return subprocess.run(["git",*args],cwd=cwd,capture_output=True,text=True,timeout=timeout,check=False)


def validate_changed_paths(paths,settings):
    rejected=[]
    for path in paths:
        allowed,reason=path_decision(path,settings)
        if not allowed: rejected.append({"path":path,"reason":reason})
    return {"approved":not rejected,"rejected":rejected}


def commit_evolution(worktree,changed_paths,message,expected_sha,settings):
    if not settings["security"].get("evolution_enabled",False):
        raise RuntimeError("Evolution commits are disabled by configuration")
    decision=validate_changed_paths(changed_paths,settings)
    if not decision["approved"]: raise RuntimeError(str(decision["rejected"]))
    if not changed_paths or len(changed_paths)>int(settings["security"].get("max_changed_files",1)):
        raise RuntimeError("Candidate exceeds max_changed_files")
    remote=_run(["ls-remote","origin","refs/heads/main"],cwd=worktree)
    if remote.returncode!=0: raise RuntimeError("Unable to read origin/main: "+remote.stderr[-500:])
    remote_sha=remote.stdout.split()[0] if remote.stdout.split() else ""
    if remote_sha!=expected_sha: raise RuntimeError("origin/main moved; refusing non-fast-forward evolution push")
    _run(["config","user.name","github-actions[bot]"],cwd=worktree)
    _run(["config","user.email","41898282+github-actions[bot]@users.noreply.github.com"],cwd=worktree)
    add=_run(["add","--",*changed_paths],cwd=worktree)
    if add.returncode!=0: raise RuntimeError(add.stderr[-1000:])
    commit=_run(["commit","-m",message[:180]],cwd=worktree,timeout=60)
    if commit.returncode!=0: raise RuntimeError(commit.stderr[-1500:])
    sha=_run(["rev-parse","HEAD"],cwd=worktree)
    if sha.returncode!=0: raise RuntimeError(sha.stderr[-500:])
    commit_sha=sha.stdout.strip()
    parent=_run(["rev-parse","HEAD^"],cwd=worktree)
    if parent.returncode!=0 or parent.stdout.strip()!=expected_sha:
        raise RuntimeError("Candidate commit is not a direct child of the inspected main SHA")
    push=_run(["push","origin",f"{commit_sha}:refs/heads/main"],cwd=worktree,timeout=90)
    if push.returncode!=0: raise RuntimeError("Direct main push rejected: "+push.stderr[-1500:])
    return commit_sha


def rollback_evolution(worktree,expected_sha):
    reset=_run(["reset","--hard",expected_sha],cwd=worktree)
    clean=_run(["clean","-fd"],cwd=worktree)
    return {"success":reset.returncode==0 and clean.returncode==0,
            "reset":reset.stderr[-500:],"clean":clean.stderr[-500:]}
