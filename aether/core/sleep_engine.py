from aether.storage.db import connect,reflect,checkpoint
from aether.skills.repo_inspector import inspect_repository
from aether.core.hypergraph import spreading_activation


def sleep_cycle(dry_run=False,experiment=False):
    with connect() as db:
        episodes=db.execute("SELECT COUNT(*) n FROM episodes").fetchone()["n"]
        reflections=db.execute("SELECT COUNT(*) n FROM reflections").fetchone()["n"]
        if not dry_run: db.execute("PRAGMA optimize")
    inspection=inspect_repository() if not dry_run else {"indexed":0,"total":0,"coverage":0.0}
    if not dry_run:
        reflect(f"Sleep consolidation indexed {inspection['total']} Reverse source files.","consolidated")
        checkpoint()
    return {"status":"dry_run" if dry_run else "completed","episodes":episodes,"reflections":reflections,
            "inspection":inspection,"activation":spreading_activation([]) if not dry_run else [],
            "experiment_status":"disabled_by_default" if experiment else "not_requested",
            "note":"Autonomous source editing is disabled until isolated worktree validation and rollback are implemented."}
