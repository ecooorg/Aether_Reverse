"""Guarded Git operations; autonomous commit and push are deliberately disabled."""
from aether.core.critic import path_decision


def validate_changed_paths(paths,settings):
    rejected=[]
    for path in paths:
        allowed,reason=path_decision(path,settings)
        if not allowed: rejected.append({"path":path,"reason":reason})
    return {"approved":not rejected,"rejected":rejected}


def commit_evolution(*_args,**_kwargs):
    raise RuntimeError("Evolution commits disabled: isolated worktree validation and rollback are not implemented.")


def rollback_evolution(*_args,**_kwargs):
    raise RuntimeError("No autonomous source mutation is enabled; nothing to roll back.")
