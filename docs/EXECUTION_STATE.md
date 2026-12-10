# Execution State

**Status:** IN_PROGRESS  
**Objective:** Migrate AETHER readiness from elapsed-time gates to evidence-based verification iterations, update assistant reporting policy, and preserve all owner-controlled safety boundaries.

## Governing constraints

- `evolution_enabled=false` remains unchanged.
- No gate is passed without unique scenario evidence, independent Critic review and verified evidence integrity.
- Candidate validation stays in the credential-free, networkless Docker sandbox.
- Iteration manifests bind run IDs, source SHA, evidence IDs/digest, independent Critic and signature verification.
- Logical-time simulation never substitutes for real infrastructure tests where real persistence/recovery is the property under test.
- The public dashboard exposes only public repository data; private SQLite state and secrets remain private.

## Implemented in this migration branch

- Added a common iteration-manifest evaluator with scenario coverage, unique run/iteration IDs, SHA binding, evidence digest, independent Critic and signed integrity requirements.
- Defined explicit G3, G5 and G7 scenario catalogs; G7 separates logical-time expiry from real storage/recovery scenarios.
- Replaced G3/G5/G7 launch-gate elapsed-time conditions with fail-closed iteration manifests.
- Replaced G4 baseline age windows with source-fingerprint, runner-class, sample-count and noise validity.
- Removed the TRACE T1 day-based activation evaluator; T1 readiness is measured through unique completed verification cycles.
- Added remaining-task and remaining-iteration fields to the launch readiness report.
- Changed G5 activation to accept only a passed iteration manifest and retain the separate verifiable owner-authorization requirement.
- Changed planner repeat accounting to count the latest bounded prediction records rather than a date window.
- Updated assistant instructions and project documentation to report remaining tasks/iterations, never calendar countdowns.

## Acceptance still required

- Exact-SHA CI and regression tests for the migration.
- Populate and independently verify the required G3, G5 and G7 scenario manifests.
- Complete G4 metric calibration and quality-gate evidence.
- Complete manual PWA acceptance.
- Obtain a real T0-07 full candidate verification-cycle sample only through a separately authorized controlled trial; do not enable evolution to manufacture the sample.
- Complete T2-03 positive/negative exact-candidate acceptance.
- Complete Compatibility KB oracle trials and Ed25519 key lifecycle.
- Complete TRACE T2-04+ and T3–T8 acceptance iterations.
- Verify the public readiness dashboard in a browser.

## Current state

- Base main SHA: `293de2df503349c1208175796e6cb76ae4bf9513`.
- Work branch: `iteration-readiness-migration`.
- Migration commit: recorded in branch history.
- Required workflow run IDs: pending.
- `evolution_enabled=false` is not modified.

No gate is declared passed by this migration alone. The migration changes the acceptance model; each scenario still requires its own real evidence.
