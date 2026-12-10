# Execution State

**Status:** IN_PROGRESS
**Latest increment:** 3.1.29 — Owner Console private-chat routing and webhook hardening; deployment/round-trip acceptance pending.  
**Objective:** Complete Package 1 — mainline reliability, GROUND evidence closure and owner readiness — on `main`, then continue the ordered queue in `NEXT.md`.

## Governing constraints

- `evolution_enabled=false` remains unchanged; G5 remains shadow.
- No GROUND/TRACE gate is passed without unique scenario evidence, an independently executed Critic, cryptographic signature verification and evidence integrity.
- Candidate validation stays in the credential-free, networkless Docker sandbox.
- Logical-time simulation never substitutes for real storage reopen, process restart, crash/WAL recovery or backup/restore evidence.
- The public readiness dashboard exposes only public repository data; private SQLite state and secrets remain private.
- Product changes go directly to `main` using expected-SHA fast-forward updates; no feature branches or PRs.

## Completed and verified before this checkpoint

- Package 1 launch-readiness contract regression checks and exact-run G5 finalizer hardening are present.
- Accepted code SHA `53d00bc2390b3817f4ae461289bbc090ce0c7f8d`: Aether CI `48489069242`, Capabilities `48489069177`, full platform matrix `48489263340`, Structure `48489069220`, Supply chain `48489069144`, Aether measurement `48489069305`, accelerated G3/G4 `48489069225` and Aether Sleep dispatch `48489687358` passed.
- G3 accelerated checks passed 7/7 with zero invariant violations; these are not the seven registered signed scenario iterations.
- G5 exact-run finalizers passed on `48489687358`; this does not close the eight independent G5 scenarios or authorize activation.
- Aether Sleep run `48490837769` completed its read-only measurement and reproducibility capture on source SHA `585d24ae2a1a122ae373b102f65c2dd23bbbc093`.
- Main currently points to `8c9e38e81bb2f649039cf00f8d817cfcefbef112`; the latest commits after the accepted code SHA are Aether state-only commits.

## Latest failures and corrections required

- Accelerated G3/G4 run `48490179256` on SHA `585d24ae2a1a122ae373b102f65c2dd23bbbc093`: G3 passed 7/7; G4 failed because M-04, M-05 and M-06 were noisy and the same-code no-change gate failed. No threshold may be relaxed.
- The previous checkpoint incorrectly described `iteration-readiness-migration` as the current work branch and listed an obsolete base SHA. This checkpoint replaces that stale state; no migration branch is the delivery source of truth.
- The iteration evaluator previously trusted asserted `integrity.verified` and Critic metadata without verifying a signature. Ed25519 verification against a pinned public key and fail-closed negative tests have been added; exact-SHA CI and owner key provisioning remain pending.
- The repository currently has no committed G3/G5/G7 iteration acceptance manifests under `aether/state/`; all registered scenario iterations remain pending.

## Current work — Package 1

1. P1.3: finish G7 storage/recovery regressions and obtain the nine distinct real/logical scenario records.
2. P1.4: preserve the automated dashboard privacy/accessibility/browser harness; obtain the owner's manual installed-PWA acceptance.
3. P1.5: reconcile ROADMAP, GROUND/TRACE roadmaps, ARCHITECTURE, CAPABILITIES, SECURITY, operational docs and CHANGELOG.
4. P1.6: cryptographic signing/verification and fail-closed tests are implemented in code; owner must provision the signing private-key secret and pinned public-key variable, then obtain real signed scenario evidence.
5. G3: seven distinct signed/Critic-approved scenarios remain.
6. G4: repeat calibrated same-code controls without changing the 0.10 noise limit; long-term baselines and registered scenario evidence remain.
7. G5: eight distinct signed/Critic-approved scenarios remain; shadow only.
8. G6: one manual installed-PWA owner acceptance remains.
9. G7: nine distinct signed/Critic-approved scenarios remain, including real storage/recovery and same-SHA replay.
10. P0.6: run required CI on the exact final main SHA, including the full platform matrix and Aether Sleep dispatch.

## External owner actions

- Install/review the Owner Console PWA and record the manual G6 acceptance; assistant must not infer it.
- After the final package commit, manually dispatch Capabilities with `os: all` and Aether Sleep `workflow_dispatch`; the current GitHub connector is read-only for workflow dispatch.
- Generate an Ed25519 key pair; store the private PEM as Actions secret `AETHER_ITERATION_SIGNING_PRIVATE_KEY` and the matching public PEM as Actions variable `AETHER_ITERATION_TRUSTED_PUBLIC_KEY`. Never paste either key into repository files or commit them.

## Owner chat repair (3.1.29)

- Root cause: Worker static asset and `/config.js` handlers were behind the session gate; unauthenticated boot failed, causing the UI to fall back to public Issues.
- Code now serves assets/config before session auth, removes Issue fallback, requires same-origin mutation headers, and validates the webhook secret/payload/idempotency.
- Worker deployment is push-triggered for Worker/PWA changes. Cloudflare Worker deployment/smoke `48506711446` and Pages redirect `48505858379` passed. Exact-final-SHA Actions and owner OAuth/private send-reply acceptance remain.

## Latest accepted state

- Current `main` SHA at checkpoint creation: `8c9e38e81bb2f649039cf00f8d817cfcefbef112`.
- Latest relevant Actions: Aether Sleep `48490837769` success on SHA `585d24ae2a1a122ae373b102f65c2dd23bbbc093`; Aether workflow dispatch probe `48491029397` success on SHA `8c9e38e81bb2f649039cf00f8d817cfcefbef112`; accelerated G3/G4 `48490179256` failure on SHA `585d24ae2a1a122ae373b102f65c2dd23bbbc093`.
- Required exact-SHA checks on the current/final main SHA: pending.

**Next action:** inspect every Actions run triggered by this Package 1 increment, correct failures directly on `main`, then obtain the remaining owner-provided keys and manual acceptance evidence.


## Package 1 execution checkpoint — 2026-12-10

- Private Aether chat UI and Worker are deployed; Worker run `48511531099` and Pages run `48511531273` succeeded on `42ffbdbf7ba4bf399060b7907dc48a78306638a3`. The latest chat regression suite is being rerun on the current package SHA.
- The owner must still perform OAuth login and private send/reply acceptance, and verify that no public Issue comment is created.
- The Ed25519 verifier/signer helper and negative tests exist, but no dedicated workflow currently consumes real scenario artifacts and signs them. This integration is still executable Package 1 work; owner secret/public-key provisioning is a separate external prerequisite.
- G3/G5/G7 signed scenario iterations and G6 manual PWA acceptance remain open. G4 noise acceptance failed in the latest accelerated run; do not relax CV ≤ 0.10.
- Keep `evolution_enabled=false` and G5 in shadow. This report is diagnostic only.
