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
- GROUND: G0 done; G1 in progress (G1-01…G1-04 delivered); G2–G7 not started.
- TRACE: T0–T8 not started.
- `grounding.enabled` and `evolution_enabled` remain false.

## Completed work in this execution

- Read current `AGENTS.md`, roadmap/specifications, evolution/operations/security docs and current Git/Actions state.
- Implemented G1-04 bounded read-only measurement bridge and regression tests.
- Corrected two Roadmap version-consistency failures and hardened the exact combined output cap and timeout test.
- G1-04 exact-SHA verification passed on `64024be30a77bc9c5ceb659a807ccdb7cf036f5c`:
  - Aether CI: **47985186944** — success (Docker sandbox, Aether tests and dispatch probe).
  - Capabilities: **47985187116** — success (Linux / Node 22).
  - Structure: **47985186935** — success.
  - Supply chain: **47985187012** — success.
  - Aether workflow dispatch probe: **47985358650** — success.
- Earlier failed runs were fixed forward: Capabilities 47984533544/47984946105 exposed stale Roadmap version fields; Aether CI 47984946103 exposed a missing test import. No checks were weakened.

## Current task

G1-04 is verified and recorded. Continue with G1-05: preserve the legacy `reverse_adapter.run_reverse` contract while keeping arbitrary commands rejected.

## Remaining work, in order

1. Complete G1-05…G1-12 (adapter compatibility, measure/ledger CLI, deterministic corpus, untrusted-output boundary, /ledger, safe grounding settings, sleep integration and phase documentation).
2. Complete G2–G7 in dependency order; calibrate the G4 metric noise and regression gates; satisfy G7 KPIs and the minimum 14-night soak before accepting GROUND.
3. Complete TRACE T0–T8 in order, respecting GROUND dependencies and the 14-day/28-day observation periods.
4. Use Gemini for model-generated candidate trials only when G4 permits them; keep the documented API/token budgets and do not expose credentials.
5. Enable autonomous evolution only after ELG-1…ELG-9, the required real rollback/candidate drills, independent verification and the owner's already-granted authorization. Any required owner decision not already granted remains subject to the TRACE specification.

## Known limitations and safety posture

- Only read-only measurement profiles are executable through G1-04. Controlled-execution profiles fail closed until the G4 Docker runner exists.
- G1-04 is not yet wired into CLI, pulse or sleep; those are later G1 tasks.
- GROUND has not completed; no model-generated evolution candidate is authorized before G4.
- `evolution_enabled: false`; protected paths, Critic thresholds, rollback parity and exact-SHA CI gates remain unchanged.
- No local tests are claimed; verification evidence above is from GitHub Actions.

## Latest commit and next action

- Latest verified implementation SHA: `64024be30a77bc9c5ceb659a807ccdb7cf036f5c`.
- Documentation/version synchronization commit for G1-04 acceptance is being prepared.
- Next action: implement G1-05 without changing the legacy `run_reverse` response contract or allowing `optimize`.
