# Product and Verification Iteration Plan

**Repository:** `ecooorg/reverse`  
**Delivery branch:** `main`  
**Authoritative queue:** [root NEXT.md](../NEXT.md)  
**Product scope:** Reverse maintenance and Patch Q residuals; Aether GROUND and TRACE.  
**Safety baseline:** `evolution_enabled=false`; G5 remains shadow; candidate execution remains separately authorized.

## Package execution contract

Development is delivered in four ordered packages defined by `NEXT.md`. Within the active package, implement all planned product-code changes and run the maximum feasible number of independent verification iterations in parallel. Continue safe work while CI runs; do not exit or close the package while executable tasks, feasible iterations, documentation or exact-SHA CI remain open. Product changes go directly to `main`; branches are only for isolated tests and experiments. New tasks are appended to the end of `NEXT.md`.

A package closes only after all executable tasks and feasible iterations are complete, documentation/version/changelog are synchronized, and required CI is green on the exact final SHA. Manual owner actions and explicit owner decisions are external blockers; never infer or fabricate them.

## Current delivery health

On accepted code SHA `53d00bc2390b3817f4ae461289bbc090ce0c7f8d`:
- Aether CI `48483579827`: success.
- Capabilities `48483579763`: success.
- Structure `48483579793`: success.
- Supply chain `48483579877`: success.
- Accelerated G3/G4 acceptance `48483579856`: G3 passed 7/7 independent shadow evaluations with zero invariant violations. G4 did not pass: M-04 CV 0.167779 (21 samples), M-06 CV 0.137678 (21 samples), both exceed max_cv 0.10; same-code control therefore remains not_passed. The seeded M-03 positive control correctly detected the injected regression. Do not relax thresholds; diagnose runner/sample outliers and rerun.
- Aether Sleep push run `48483579831`: cancelled by concurrency; it is not acceptance evidence.

Earlier mainline repairs remain in the audit trail. A green workflow on a different SHA does not close a current exact-SHA gate.

## Five Priority 1 execution streams

| ID | Deliverable | Required verification | Safety boundary |
|---|---|---|---|
| P1.1 | Typed/stable launch-readiness contract; malformed, empty, partial and complete inventory behavior | Unit tests for gate shape, counts, unestimated work, next iterations and diagnostic-only fields | Read-only; no authority |
| P1.2 | G5 report lifecycle keyed to exact workflow run and SHA | G5/G6/G7 iteration outcomes now route to telemetry; exact run/SHA lookup tests added; missing/duplicate report, upstream failure, push skip and exact-SHA dispatch rerun required | Shadow only |
| P1.3 | G7 retention and real recovery evidence | Reopen, restart, WAL/crash, backup restore, corruption/tamper, growth and replay fixtures; subprocess WAL-recovery, SQLite backup/restore and telemetry persistence regressions are now added | Read-only |
| P1.4 | Privacy-safe accessible G6 dashboard and browser acceptance | Deterministic browser-contract harness is added to preflight/Aether CI; owner-recorded installed-PWA acceptance remains required | No inferred owner approval |
| P1.5 | Documentation parity across roadmap, capability, architecture, stage and operational docs | Structure/link/capability checks and exact run references | No authority change |

These five streams and P0.6 exact-SHA stabilization are Package 1 work in `NEXT.md`.

## Remaining task inventory

The complete task-level inventory is maintained in [NEXT.md](../NEXT.md):
1. Package 1 — mainline reliability, P1.1–P1.5, P0.6 and GROUND G3–G7 iterations.
2. Package 2 — TRACE T0–T2 evidence, T1/T2 iterations, probation and T3 launch prerequisites.
3. Package 3 — TRACE T3–T8 research, calibration, safety and phase acceptance.
4. Package 4 — Reverse Patch Q residuals, platform oracles and carry-over debt.

Iteration counts are only assigned to registered scenarios. G4, T0-08/09, T2-04+ and T3–T8 remain unestimated until their scenario inventories are registered. Scheduled workflow frequency is not a readiness unit.

## Definition of done for each package

1. Every executable product task is implemented with a regression that fails without the behavior.
2. All feasible independent verification iterations are executed; scenario evidence binds a unique ID, run ID, exact source SHA, evidence digest, independent Critic and integrity proof where required.
3. Required exact-SHA CI is green. Failed and skipped checks remain visible and cannot count as passed.
4. Product docs, `NEXT.md`, roadmap, capabilities, architecture, changelog and version metadata agree.
5. No protected path, allowlist, Critic threshold, owner authorization rule or autonomy level is relaxed.
6. Manual owner actions are recorded as external blockers until the owner supplies verifiable evidence; no package is marked complete on an inferred acceptance.
