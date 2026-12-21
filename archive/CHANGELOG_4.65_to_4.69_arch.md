# Changelog entries 4.65 to 4.69 (moved from CHANGELOG.md, text unchanged)

## 4.69 — Workflow logs kept without a time limit (branch workflow-logs)

- Owner request 2026-12-13, quoted: "we need to keep the logs in the repository without a time limit. A folder must be created in each repo, with nested folders for each workflow". New `archive_workflow_logs.yml` (hourly, manual; `contents: write`, `actions: read`; protected `.github/workflows/` edited for this documented task) runs `.github/scripts/archive_workflow_logs.py` from `main`: each completed run attempt's full log goes to branch `workflow-logs` as `workflow-logs/<workflow>/<YYYY-MM-DD>/<run_id>-a<attempt>-<conclusion>.log.gz`, with a daily index and a cursor. A separate branch keeps `main` small and triggers nothing. First pass backfills 90 days; at most 200 downloads per pass. Same mechanism in Evolution_Lab and Cognitive_Lab. Tests `tests/aether/test_archive_workflow_logs.py`; `docs/GITHUB.md` section added. No safeguard changed.

## 4.68 — Launch plan: E6 compares the efe planner too

- Owner request 2026-12-13: Cognitive_Lab 0.24 kept the useful parts of the ACAW prototype (expected-free-energy planner `efe`, recorded alternatives per action) and removed `acaw_core/`. Launch-plan item E6 now compares `utility`, `efe` and `largest_first`. Docs only.

## 4.67 — Block F: develop existing cognitive components; change form

- Owner approval 2026-12-12 (specification "Evolutionary Autonomous Improvement" and audit 6): new `docs/AETHER_COGNITIVE_DEVELOPMENT.md` (block F, after A4, shadow first, existing G5-G7 and TRACE gates; no parallel subsystem, no pymdp/JAX/PyTorch/RND, Jacobian Lens deferred). `AGENTS.md` 11.1: the seven-point change form. Launch plan: link to F, note that E3 is EKP. Docs only; no code, gate or limit changed. License handling is an open owner topic.
- Laboratories: lab 4.81 and ACE 0.23 make every proposal and the conducted experiment state a hypothesis; VGG counts runs a person started.

## 4.66 — Launch plan: owner's list of eight concerns

- Documentation only. `docs/EVOLUTION_LAUNCH_PLAN.md` block E gains E5-E9 (ACE held-out generalization, forecast usefulness, conductor resilience, one status check, production E4 repeatability) and an owner question on the lab acceptance rule for input sets without headroom. Fixed now elsewhere: ACE 0.21-0.22, lab 4.80. `evolution_enabled=false`.

## 4.65 — Launch plan: 48-hour data run

- Documentation only. `docs/EVOLUTION_LAUNCH_PLAN.md` block E: 48-hour unattended data run started 2026-12-12 (lab 4.77-4.79: budget 300/day, ledger 1500, cron every 30 minutes; ACE 0.19: generated curriculum, conductor chain, 48 runs/day). No production change; `evolution_enabled=false`.
