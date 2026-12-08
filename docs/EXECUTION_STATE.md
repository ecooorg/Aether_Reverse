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

- G1-04 measurement bridge passed on `64024be30a77bc9c5ceb659a807ccdb7cf036f5c`: Aether CI 47985186944, Capabilities 47985187116, Structure 47985186935, Supply chain 47985187012, dispatch probe 47985358650.
- G1-05 legacy adapter compatibility passed on `83084b369ecf88e55057dc021cd1c76c7d52a7fd`: Aether CI 47986031919, Capabilities 47986031953, Structure 47986031894, Supply chain 47986031983, dispatch probe 47986201817.
- G1-05 docs/version sync passed on `15bbee623d69489b4f7ca3bd89ccf191127ce1e8`: Aether CI 47986454201, Capabilities 47986454141, Structure 47986454347, Supply chain 47986454542, dispatch probe 47986622935.
- G1-06 CLI passed on fix-forward SHA `26043fc90a28340b7d70f3c9d1ebca1979a52514`: Aether CI 47987275668, Capabilities 47987275617, Structure 47987275637, Supply chain 47987275591, dispatch probe 47987457973.
- G1-06 initial SHA `9967aa6fd1bea32f3f65b48176936415502229fa` had one Aether test failure (99 passed, 1 failed): missing json import in the read-only ledger decoder. The import and decoded-field assertions were added in 2.0.74; no test was removed or weakened.

## Current task

G1-06 is verified and recorded. Continue with G1-07: create deterministic corpus v0 with nested mini-project sources and generated ELF/PE/Mach-O headers; verify repeatable digests.

## Remaining work, in order

1. Complete G1-07…G1-12: deterministic corpus, untrusted-output boundary, /ledger, safe grounding settings, sleep integration and phase documentation.
2. Complete G2–G7 in dependency order; calibrate G4 metric noise/regression gates; satisfy G7 KPIs and the minimum 14-night soak before accepting GROUND.
3. Complete TRACE T0–T8 in order, respecting GROUND dependencies and the specified 14-day/28-day observation periods.
4. Use Gemini for candidate trials only when G4 permits them, within documented API/token budgets and without exposing credentials.
5. Enable autonomous evolution only after ELG-1…ELG-9, required real rollback/candidate drills, independent verification and the owner's already-granted authorization.

## Known limitations and safety posture

- Only read-only measurement profiles execute through G1-04. Controlled-execution profiles fail closed until the G4 Docker measurement runner exists.
- G1-04 collection is not yet wired into the sleep workflow; G1-11 remains open.
- GROUND and TRACE are not complete; model-generated evolution candidates remain prohibited before G4.
- `evolution_enabled: false`; protected paths, Critic thresholds, rollback parity and exact-SHA CI gates remain unchanged.
- No local tests are claimed; verification evidence is from GitHub Actions.

## Latest commit and next action

- G1-06 verified implementation SHA: `26043fc90a28340b7d70f3c9d1ebca1979a52514` (version 2.0.74).
- Documentation/version synchronization for G1-06 is being committed as version 2.0.75; verify its four required workflows on the exact SHA.
- Next action: implement G1-07 deterministic corpus v0.
