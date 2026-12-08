# Execution state

> Durable handoff checkpoint for the current multi-step execution. `docs/ROADMAP.md` remains the single source of truth for project and phase status.

## Overall status

**Status: IN_PROGRESS**

## Authorized objective

Continue the owner's authorized GROUND and TRACE roadmaps through their full acceptance criteria. Gemini use is authorized only within the documented plans, budgets and gates. The owner has also authorized the eventual evolution launch, subject to all mandatory GROUND/TRACE gates and the recorded launch decision.

## Governing instructions

- `AGENTS.md`: direct-main delivery, safety, versioning, stage order and mandatory execution continuity.
- `docs/ROADMAP.md`: single source of project status.
- `docs/AETHER_GROUNDING_ROADMAP.md` and `docs/AETHER_GROUNDING_SPEC.md`: GROUND G0–G7.
- `docs/AETHER_TRACE_ROADMAP.md` and `docs/AETHER_TRACE_SPEC.md`: TRACE T0–T8 and ELG launch gates.
- `docs/AETHER_EVOLUTION.md`, `docs/AETHER_OPERATIONS.md`, `docs/SECURITY.md`: evolution, secrets, sandbox and rollback constraints.

## Starting point

- Starting commit for this authorization: `8f30e9ba3ed99b1eda0f9324a214dbaf9c582582`.
- Starting product version: 2.0.66.
- GROUND: G0 done; G1 in progress.
- TRACE: T0–T8 not started.
- `grounding.enabled` and `evolution_enabled` remain false.

## Completed work

- Read current `AGENTS.md`, project roadmap, GROUND/TRACE specifications, evolution/operations/security documentation and GitHub Actions state.
- Completed G1-04: bounded read-only measurement bridge, canonical repository/corpus path confinement, symlink and parent-traversal rejection, shell-free profile argv, process-tree timeout termination, combined 1 MiB output cap, profile JSON validation, SHA-256 digests and SQLite Observation persistence.
- G1-04 code/test SHA `64024be30a77bc9c5ceb659a807ccdb7cf036f5c` passed Aether CI **47985186944**, Capabilities **47985187116**, Structure **47985186935**, Supply chain **47985187012**, and workflow dispatch probe **47985358650**.
- Completed G1-05: preserved the legacy `run_reverse` allowlist and response contract; kept the eight measurement profiles separate; added tests for default argv/response shape, timeout clamping and rejection of `optimize`.
- G1-05 exact-SHA verification passed on `83084b369ecf88e55057dc021cd1c76c7d52a7fd`: Aether CI **47986031919**, Capabilities **47986031953**, Structure **47986031894**, Supply chain **47986031983**, and workflow dispatch probe **47986201817**.
- Earlier CI failures were fixed forward: stale Roadmap version assertions and a missing timeout-test import. No checks were weakened.

## Current task

G1-06: implement `--mode measure --profile` and `--mode ledger` in `aether/main.py`, including dry-run behavior and a read-only ledger report.

## Remaining work, in order

1. Complete G1-06…G1-12: measure/ledger CLI, deterministic corpus, untrusted-output boundary, /ledger, safe grounding settings, sleep integration and phase documentation.
2. Complete G2–G7 in dependency order; calibrate G4 metric noise/regression gates; satisfy G7 KPIs and the minimum 14-night soak before accepting GROUND.
3. Complete TRACE T0–T8 in order, respecting GROUND dependencies and the specified 14-day/28-day observation periods.
4. Use Gemini for candidate trials only when G4 permits them, within documented API/token budgets and without exposing credentials.
5. Enable autonomous evolution only after ELG-1…ELG-9, required real rollback/candidate drills, independent verification and the owner's already-granted authorization.

## Known limitations and safety posture

- Only read-only measurement profiles execute through G1-04. Controlled-execution profiles fail closed until the G4 Docker measurement runner exists.
- G1-04 collection is not yet wired into CLI, pulse or sleep; those are later G1 tasks.
- GROUND and TRACE are not complete; model-generated evolution candidates remain prohibited before G4.
- `evolution_enabled: false`; protected paths, Critic thresholds, rollback parity and exact-SHA CI gates remain unchanged.
- No local tests are claimed; verification evidence is from GitHub Actions.

## Latest commit and next action

- G1-05 verified implementation SHA: `83084b369ecf88e55057dc021cd1c76c7d52a7fd` (version 2.0.71).
- Aether CI **47986031919**, Capabilities **47986031953**, Structure **47986031894**, Supply chain **47986031983**, and workflow dispatch probe **47986201817** all succeeded on that exact SHA.
- G1-05 documentation/version synchronization is being committed as version 2.0.72; verify all four required workflows on its exact SHA.
- Next action: proceed to G1-06 `--mode measure` / `--mode ledger`.
