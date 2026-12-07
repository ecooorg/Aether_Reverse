import os
from aether.storage.db import connect,reflect,checkpoint,recent_episodes,recent_reflections
from aether.skills.repo_inspector import inspect_repository
from aether.core.hypergraph import spreading_activation
from aether.llm.gemini_client import generate,reset_pulse_budget


def sleep_cycle(dry_run=False,experiment=False):
    reset_pulse_budget()
    with connect() as db:
        episodes=db.execute("SELECT COUNT(*) n FROM episodes").fetchone()["n"]
        reflections=db.execute("SELECT COUNT(*) n FROM reflections").fetchone()["n"]
        if not dry_run: db.execute("PRAGMA optimize")
    inspection=inspect_repository() if not dry_run else {"indexed":0,"total":0,"coverage":0.0}
    reflection_text=None
    reflection_status="skipped"
    if not dry_run:
        reflect(f"Sleep consolidation indexed {inspection['total']} Reverse source files.","consolidated")
        if os.getenv("GEMINI_API_KEY"):
            context={"episodes":recent_episodes(15),"reflections":recent_reflections(10)}
            prompt=("Consolidate these Aether memories. Identify durable patterns, unresolved questions and "
                    "one next research focus. Do not invent measurements or claim source changes.\n"+
                    str(context))
            try:
                reflection_text=generate(prompt,deep=True)
                if reflection_text:
                    reflect(reflection_text,"sleep_reflection")
                    reflection_status="completed"
            except Exception as exc:
                reflection_status="unavailable: "+str(exc)[:200]
        checkpoint()
    return {"status":"dry_run" if dry_run else "completed","episodes":episodes,"reflections":reflections,
            "inspection":inspection,"activation":spreading_activation([]) if not dry_run else [],
            "sleep_reflection":reflection_text,"reflection_status":reflection_status,
            "experiment_status":"disabled_by_default" if experiment else "not_requested",
            "note":"Autonomous source editing is disabled until isolated worktree validation and rollback are implemented."}
