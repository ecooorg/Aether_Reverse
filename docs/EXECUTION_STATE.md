# Execution State

**Status:** IN_PROGRESS  
**Objective:** Implement and verify the six owner-authorized AETHER workstreams: T2-03 candidate-pipeline integration; T0-07 full-cycle measurement; GROUND/TRACE launch-gate automation; four-family Compatibility Knowledge Base; Evidence Integrity and independent Critic; Evolution Readiness dashboard.

## Governing constraints

- `evolution_enabled=false` remains unchanged.
- No launch gate, calendar soak or manual acceptance is marked passed without its own evidence.
- Candidate validation stays in the credential-free, networkless Docker sandbox.
- T2-03 binds preregistered intent, exact candidate commit SHA, registered metrics and evidence before sandbox validation.
- Dashboard reads public GitHub Actions, roadmap and public configuration only; it does not fetch private SQLite data or secrets.

## Implemented in the current work branch

- T2-03 intent binding and candidate-pipeline integration. The experiment planner now preregisters the hypothesis, registered metric, correctness metrics, noise threshold, minimum effect, stop rule, base SHA and evidence IDs before invoking candidate generation. The pipeline then validates the exact prepared candidate commit SHA, Safety Ledger transitions and an independent deterministic Critic.
- T0-07 phase timing persistence and a report that consumes only complete observed candidate cycles.
- Read-only `aether --mode launch-gates` aggregation, including explicit pending/manual states.
- Four-family sourced Compatibility Knowledge Base and `reverse compatibility-knowledge` CLI.
- Merkle-root and Ed25519 sign/verify APIs alongside the existing HMAC integrity path.
- Public-data-only PWA Evolution Readiness dashboard and navigation link.
- Product version synchronized to 3.1.24.

## Acceptance still required

- Exact-SHA Aether CI, Capabilities, Structure and Supply chain for this increment; diagnose and fix any failures.
- Positive and negative T2-03 candidate-pipeline end-to-end tests, including exact prepared SHA and Safety Ledger transitions.
- A real full candidate verification-cycle sample for T0-07. This cannot be collected while evolution remains disabled; no synthetic measurement substitutes for it.
- GROUND G3/G4/G5 numeric/calendar evidence; G6 manual PWA acceptance; G7 14-night retention and size soak.
- TRACE T1 calendar acceptance, T2-03 candidate acceptance, T2-04+ and T3–T8 phase gates.
- Full Compatibility KB coverage, platform contradiction corpus and family-specific oracle trials.
- Ed25519 key lifecycle, trust-store, rotation/revocation and CLI export/verify.
- Dashboard browser acceptance and privacy review.

## Latest repository state

- Base main SHA before this work: `98dde63dbb8e4b8bbe284f50486ebdb1557feb30`.
- Work branch: `work/aether-safety-readiness-3-1-24`.
- Current work commit: pending.
- Required workflow run IDs: pending.
- No changes to the owner-controlled `evolution_enabled` setting are authorized.


## Explicitly not accepted by the current CI run

- Full OS × Node capability matrix was skipped on the PR event.
- One-time exact-SHA remote dispatch, safe GitHub rollback guard and scheduled nightly sleep acceptance were skipped.
- G6 manual PWA acceptance, G7 14-night retention, a real T0-07 candidate cycle, positive/negative T2-03 candidate matrix, full KB oracle trials and Ed25519 key lifecycle remain open.


This execution-state update is documentation-only; it does not change the tested code or the owner-controlled autonomy setting.
