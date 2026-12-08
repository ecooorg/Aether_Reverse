# Execution state

> Durable handoff checkpoint for the current multi-step execution. `docs/ROADMAP.md` remains the single source of project and phase status.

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
- G1-04 bounded read-only measurement bridge passed on `64024be30a77bc9c5ceb659a807ccdb7cf036f5c`: Aether CI 47985186944, Capabilities 47985187116, Structure 47985186935, Supply chain 47985187012, dispatch probe 47985358650.
- G1-05 legacy adapter compatibility passed on `83084b369ecf88e55057dc021cd1c76c7d52a7fd`: Aether CI 47986031919, Capabilities 47986031953, Structure 47986031894, Supply chain 47986031983, dispatch probe 47986201817.
- G1-05 documentation/version sync passed on `15bbee623d69489b4f7ca3bd89ccf191127ce1e8`: Aether CI 47986454201, Capabilities 47986454141, Structure 47986454347, Supply chain 47986454542, dispatch probe 47986622935.
- G1-06 implementation adds `--mode measure --profile`, non-executing `--dry-run`, and `--mode ledger --limit N` backed by a read-only SQLite query.
- Initial G1-06 SHA `9967aa6fd1bea32f3f65b48176936415502229fa`: Capabilities 47986929348, Structure 47986929256 and Supply chain 47986929285 passed; Aether CI 47986929338 failed one ledger test because `db.py` used `json.loads` without importing `json` (99 passed, 1 failed). Fix-forward 2.0.74 adds the import and decoded-field assertions; verification is pending.

## Current task

Verify the G1-06 fix-forward commit on its exact SHA. The measurement dry-run must not invoke Reverse or write an Observation; the ledger report must not migrate or mutate the database and must omit raw output.

## Remaining work, in order

1. Verify G1-06 fix-forward exact-SHA Aether CI, Capabilities, Structure and Supply chain; fix forward any failures and record run IDs.
2. Complete G1-07…G1-12: deterministic corpus, untrusted-output boundary, /ledger, safe grounding settings, sleep integration and phase documentation.
3. Complete G2–G7 in dependency order; calibrate G4 metric noise/regression gates; satisfy G7 KPIs and the minimum 14-night soak before accepting GROUND.
4. Complete TRACE T0–T8 in order, respecting GROUND dependencies and the specified 14-day/28-day observation periods.
5. Use Gemini for candidate trials only when G4 permits them, within documented API/token budgets and without exposing credentials.
6. Enable autonomous evolution only after ELG-1…ELG-9, required real rollback/candidate drills, independent verification and the owner's already-granted authorization.

## Known limitations and safety posture

- Only read-only measurement profiles execute through G1-04. Controlled-execution profiles fail closed until the G4 Docker measurement runner exists.
- G1-04 collection is not yet wired into the sleep workflow; G1-11 remains open.
- GROUND and TRACE are not complete; model-generated evolution candidates remain prohibited before G4.
- `evolution_enabled: false`; protected paths, Critic thresholds, rollback parity and exact-SHA CI gates remain unchanged.
- No local tests are claimed; verification evidence is from GitHub Actions.

## Latest commit and next action

- Last fully verified SHA: `15bbee623d69489b4f7ca3bd89ccf191127ce1e8` (version 2.0.72).
- G1-06 initial implementation SHA: `9967aa6fd1bea32f3f65b48176936415502229fa`; one Aether test failed and was fixed forward.
- G1-06 fix-forward is committed as version 2.0.74; check its four required workflows on the exact resulting SHA.
- Next action after G1-06 acceptance: implement G1-07 deterministic corpus v0.
