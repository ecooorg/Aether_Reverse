# Aether Reverse — current execution queue

Updated: 2026-12-22. Product release: 4.138.0.

This is the active queue, rebuilt from current code, settings, workflows, tests and the latest available run evidence. The previous package plan, owner authorizations and attempt history are preserved in private `ecooorg/Aether-data/archive/superseded-docs/Aether_Reverse/NEXT_legacy_2026-12-22.md`; they are not current instructions.

## Current control state

- `aether/config/settings.yaml`: `security.evolution_enabled: false` and `security.test_evolution_enabled: false`.
- `aether/state/autonomy.json`: `level: A2`, `evolution_authority: false`, `published: []`. A2 is runtime autonomy, not self-evolution.
- No `.github/workflows/aether_test_evolution.yml` exists and no current workflow invokes `aether/scripts/run_test_evolution.py`. The retained `aether/state/test_evolution_trial.json` is historical state/evidence, not proof of an active run.
- Cross-Evolution Trial is the only permitted evolution-related activity. Genesis Stage B is NO-GO; Stage B shadow execution and all self-evolution remain disabled.
- End-to-end Cross-Evolution is not qualified: `qualified_72h=false`. A successful candidate-author run is not an accepted patch or a 72-hour green cycle.

## Verified operational evidence

- Reverse-to-Lab task/feedback reads remain broken: `scripts/lab_submit.py` and `aether/core/initiative.py` still request the retired public `Aether_Lab/data/lab-ledger/` URL; the canonical store is private at `Aether-data/lab/lab-ledger/`.
- The prior Lab Arena run `50996662738` failed with `manifest_unreadable` for the retired `reverse/twin/MANIFEST.json` path. The receiver sync workflow now populates `arena_target/` and regenerates its manifest; exact-SHA Arena verification remains pending.
- Cross-arena continuity run `50967815421` returned HTTP 404 / `UNKNOWN`, with `green_checks=0`, `continuous_seconds=0` and `qualified_72h=false`.
- Lab Health Check run `50992826386` reported 13 problems in 32 checks. The evidence-ledger hash chain still verified 1,763 records.
- The private Aether-data root manifest currently totals 222,898,477 bytes (212.53 MiB; 38,423 files), 13,183,277 bytes above the 200 MiB Lab store-write ceiling and 91,674,323 bytes below the separate 300 MiB archive guard. ACE Finalize run `50927147010` also rejected a 207.28 MiB source payload against the 200 MiB limit. Store writes remain fail-closed until an owner-approved capacity decision; no pruning or limit increase is authorized here.
- A full Aether-data restore rehearsal has not been recorded.
- The latest available Lab evaluation report is version 0.14.3 (2026-12-21); the Lab code is now 0.14.8, so the report is stale.
- The current requirements matrix still marks MR0–MR3 model routing, no-silent-downgrade enforcement, agent-level capability evaluation and Evolution Capability Index as not implemented; provenance-bound knowledge, fair comparison and lifecycle integration remain partial.

## Safety baseline

Keep both evolution flags false. Do not run the legacy test-evolution runner, enable Stage B, promote candidates to `main`, prune private data, or raise the 200 MiB store-write ceiling. A2 does not override these restrictions. Do not copy private Aether-data contents into public repositories.

## Package 1 — Restore private Lab task and feedback access

**Priority:** P0. **Status:** blocked external.

- A-01: replace the retired public raw-URL reads in `scripts/lab_submit.py` and `aether/core/initiative.py` with authenticated, read-only access to the private Aether-data task contract and feedback store.
- A-02: provide only the required scoped credential to the relevant Reverse workflows; keep secrets out of files, logs and public artifacts.
- A-03: add regression tests for private path resolution, permission denial, missing records and fail-closed behavior.

**Acceptance:** no code path requests `Aether_Lab/data/lab-ledger/`; task and feedback reads use the documented private store; exact-SHA CI passes; private content never enters public artifacts.

## Package 2 — Unify the cross-evolution target and receipt contract

**Priority:** P0. **Status:** partial — target paths aligned; receipt verification and 72-hour qualification remain open.

- A-04: Genesis and Reverse receiver sync/rollback workflows now use isolated `arena_target/` copies.
- A-05: Lab Arena and continuity monitor use the canonical `arena_target/MANIFEST.json` and `arena_target/APPLIED.json` paths.
- A-06: strengthen `APPLIED.json` into a digest-bound receiver receipt that records the exact patch, baseline and resulting target tree; this remains open.
- A-07: require Lab's independent post-check receipt to bind the receiver tree digest and evaluator revision; exact-SHA continuity tests and 72-hour qualification remain open.

**Acceptance:** both directions resolve the same documented path contract; manifests and application receipts verify; no `twin/` versus `arena_target/` mismatch remains; no live `main` tree is modified.

## Package 3 — Resolve Aether-data capacity and restore readiness

**Priority:** P0. **Status:** blocked external — owner decision required.

- A-08: obtain an explicit owner decision on the 200 MiB `ops/store.py` write ceiling versus the current private source payload. Do not prune evidence, move private data to public storage, or raise the ceiling without that decision.
- A-09: after the capacity decision, run and record a full restore rehearsal for Lab/ACE ledgers, Reverse memory, manifests and evidence-chain checkpoints.

**Acceptance:** authorized writes succeed without weakening fail-closed checks; manifests and hash chains verify; a restore rehearsal is reproducible and recorded.

## Package 4 — Restore operational health and qualify 72 hours

**Priority:** P0. **Status:** blocked external; depends on Packages 1–3.

- A-10: resolve the 13/32 Health Check problems, including stale workflow freshness checks and ledger/ACE workflow continuity.
- A-11: repair the Arena and continuity monitor failures, then run a continuous 72-hour observation window.

**Acceptance:** Health Check is 32/32; both cross-evolution directions and receipts are verified; continuity report is GREEN with `qualified_72h=true`; no missing artifacts or failed runs during the full window.

## Package 5 — Refresh neutral evaluation and agent-level capability evidence

**Priority:** P1. **Status:** not started.

- A-12: regenerate the Lab evaluation report against the current Lab 0.14.7 code and current evidence; do not reuse the 0.14.3 snapshot as current.
- A-13: add agent-level capability evaluation, model-routing coverage, no-silent-downgrade checks and a calibrated Evolution Capability Index. Keep implementation claims evidence-backed in the requirements matrix.

**Acceptance:** a current signed report is reproducible from current evidence; capability comparisons are calibrated and cover the agent, not only candidate code or benchmark outcomes.

## Package 6 — Complete cross-agent transfer and provenance proof

**Priority:** P2. **Status:** not started.

- Add cross-agent knowledge-transfer validation with provenance-bound inputs, destination-side verification and rollback evidence.
- Complete lifecycle integration and fair capability comparison; update the requirements matrix only when code and exact-SHA tests demonstrate implementation.

**Acceptance:** transfer tests prove provenance, compatibility, destination behavior and rollback; partial requirements remain explicitly marked partial until proven.

## Execution rules

- Work packages in order from 1 through 6; do not pull future-package tasks forward.
- Do not mark a package complete without code, tests, exact-SHA CI and the required evidence artifacts.
- Keep the Lab neutral: it evaluates and records evidence but does not promote either agent.
- Preserve all private evidence. No cleanup, retention change, cap change or autonomy change without explicit owner authorization.

Historical execution notes moved to private `ecooorg/Aether-data/archive/superseded-docs/Aether_Reverse/NEXT_legacy_2026-12-22.md`.