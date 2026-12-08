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
- G1-06 measure/ledger CLI passed on `26043fc90a28340b7d70f3c9d1ebca1979a52514`: Aether CI 47987275668, Capabilities 47987275617, Structure 47987275637, Supply chain 47987275591, dispatch probe 47987457973.
- G1-06 docs/version sync passed on `e89f39def5f3d5093a2302250c8aa13fa696bcb2`: Aether CI 47987697700, Capabilities 47987697670, Structure 47987697727, Supply chain 47987697618, dispatch probe 47987894680.
- G1-07 corpus v0 was added on `bc326492345222fab988198b3ff4fd4fc6ee6c24`; its 173 Aether tests passed, but Aether CI 47988329218 and Capabilities 47988329300 failed the recursive TypeScript format gate on four fixture files. Structure 47988329317 and Supply chain 47988329297 passed.
- First fix-forward `4abdcb2ec670c07c07b62519c1aa711f894534be` used two-space indentation; Aether CI 47988736617 and Capabilities 47988736596 failed. Structure 47988736826 and Supply chain 47988736589 passed.
- Second fix-forward `c7c85dfe21a9d7807001c98e80c98f5c07544387` used four-space indentation but three files still differed on quote style; Aether CI 47989029207 and Capabilities 47989029213 failed. Structure 47989029196 and Supply chain 47989029336 passed.
- Third fix-forward `53220b6877c0c70c3787f35cb51793297a3d6cb9` used four spaces and single quotes but retained blank lines that the TypeScript printer removes; Aether CI 47989343052 and Capabilities 47989343029 failed. Structure 47989343058 and Supply chain 47989343062 passed.
- Version 2.0.80 matches four-space block indentation, single quotes and no blank lines between top-level statements; mini-project digest is refreshed. Exact-SHA verification is pending. No tests or gates were weakened.

## Current task

Verify G1-07 fix-forward on its exact SHA. The binary generator must reproduce the committed manifest, the mini-project digest must be stable, the TypeScript printer gate must pass, and generated binaries must remain ignored/untracked.

## Remaining work, in order

1. G1-07 accepted on exact SHA `cd95358066747af58e4686d2a3f2f9caafcd9d8f`; G1-08 prompt-injection boundary passed exact-SHA workflows (Aether CI 47998065260, Capabilities 47998065261, Structure 47998065236, Supply chain 47998065191). G1-09 `/ledger` passed exact-SHA workflows (Aether CI 47998553579, Capabilities 47998553627, Structure 47998553535, Supply chain 47998553633). G1-10 shadow-only settings passed exact-SHA workflows (Aether CI 47999016322, Capabilities 47999016442, Structure 47999016431, Supply chain 47999016479). G1-11 2.0.84 implementation passed exact-SHA Aether CI 47999667072, Capabilities 47999667055, Structure 47999667115 and Supply chain 47999667051. Version 2.0.85 tightens the sleep acceptance gate to require three completed observation IDs; verify its exact-SHA workflows, then dispatch `aether_sleep`.
2. Complete G1-08…G1-12: untrusted-output boundary, /ledger, safe grounding settings, sleep integration and phase documentation.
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

- Last fully verified SHA: `be2167d7579b56fc06537f12abf5678e2f7faef0` (version 2.0.84).
- G1-07 versions 2.0.76–2.0.79 failed only the recursive TypeScript format gate; version 2.0.80 matches the printer's four-space indentation, single quotes and statement spacing.
- G1-07 checks passed: Aether CI 47989635214, Capabilities 47989635082, Structure 47989635053, Supply chain 47989635299. G1-08 checks passed: Aether CI 47998065260, Capabilities 47998065261, Structure 47998065236, Supply chain 47998065191.
- G1-08 checks passed: Aether CI 47998065260, Capabilities 47998065261, Structure 47998065236, Supply chain 47998065191. G1-09 checks passed: Aether CI 47998553579, Capabilities 47998553627, Structure 47998553535, Supply chain 47998553633.
- G1-09 checks passed: Aether CI 47998553579, Capabilities 47998553627, Structure 47998553535, Supply chain 47998553633. G1-10 checks passed: Aether CI 47999016322, Capabilities 47999016442, Structure 47999016431, Supply chain 47999016479.
- G1-10 checks passed: Aether CI 47999016322, Capabilities 47999016442, Structure 47999016431, Supply chain 47999016479. G1-11 implementation checks passed: Aether CI 47999667072, Capabilities 47999667055, Structure 47999667115, Supply chain 47999667051.
- G1-11 exact-SHA checks passed: Aether CI 48000221891, Capabilities 48000221785, Structure 48000221910, Supply chain 48000221957. The sleep workflow is configured to require three completed observations, but its dedicated workflow_dispatch has not been run.
- Next action: execute `aether_sleep` via a workflow-dispatch-capable GitHub action, verify three persisted observations and the job summary, then close G1-11 and complete G1-12 (2.1.0 documentation/version sync).
