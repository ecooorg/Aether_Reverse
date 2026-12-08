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
- G1-04 code/test SHA `64024be30a77bc9c5ceb659a807ccdb7cf036f5c` passed:
  - Aether CI **47985186944**.
  - Capabilities **47985187116**.
  - Structure **47985186935**.
  - Supply chain **47985187012**.
  - Aether workflow dispatch probe **47985358650**.
- G1-04 documentation/version synchronization SHA `242f99139289a23bad761b5e8df5cd3f58de6f0e` passed:
  - Aether CI **47985636871**.
  - Capabilities **47985636777**.
  - Structure **47985636799**.
  - Supply chain **47985636742**.
  - Aether workflow dispatch probe **47985802827**.
- Earlier failed checks were fixed forward: the 2.0.67/2.0.68 Roadmap version assertions and the missing subprocess import in the timeout test. No checks were weakened.

## Current task

G1-05: preserve the legacy `reverse_adapter.run_reverse` contract. The legacy allowlist remains exactly `doctor`, `analyzers`, and `--help`; measurement profiles remain a separate registry. Tests cover the old response shape, default argv, bounded timeout and rejection of `optimize`. The 2.0.71 implementation/documentation commit is awaiting exact-SHA CI.

## Remaining work, in order

1. Verify G1-05 exact-SHA Aether CI, Capabilities, Structure and Supply chain; fix forward any failures and record run IDs.
2. Complete G1-06…G1-12: measure/ledger CLI, deterministic corpus, untrusted-output boundary, /ledger, safe grounding settings, sleep integration and phase documentation.
3. Complete G2–G7 in dependency order; calibrate G4 metric noise/regression gates; satisfy G7 KPIs and the minimum 14-night soak before accepting GROUND.
4. Complete TRACE T0–T8 in order, respecting GROUND dependencies and the specified 14-day/28-day observation periods.
5. Use Gemini for candidate trials only when G4 permits them, within documented API/token budgets and without exposing credentials.
6. Enable autonomous evolution only after ELG-1…ELG-9, required real rollback/candidate drills, independent verification and the owner's already-granted authorization.

## Known limitations and safety posture

- Only read-only measurement profiles execute through G1-04. Controlled-execution profiles fail closed until the G4 Docker measurement runner exists.
- G1-04 collection is not yet wired into CLI, pulse or sleep; those are later G1 tasks.
- GROUND and TRACE are not complete; model-generated evolution candidates remain prohibited before G4.
- `evolution_enabled: false`; protected paths, Critic thresholds, rollback parity and exact-SHA CI gates remain unchanged.
- No local tests are claimed; verification evidence is from GitHub Actions.

## Latest commit and next action

- Last fully verified SHA before G1-05: `242f99139289a23bad761b5e8df5cd3f58de6f0e` (version 2.0.70).
- G1-05 work is being committed as version 2.0.71; check its four required workflows on the exact resulting SHA.
- Next action: after G1-05 acceptance, proceed to G1-06 `--mode measure` / `--mode ledger`.
