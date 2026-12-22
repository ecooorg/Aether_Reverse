# Aether Reverse — current execution queue

Updated: 2026-12-22. Product release: 4.147.0.

This is the active queue, rebuilt from current code, settings, workflows, tests and the latest available run evidence. The previous package plan, owner authorizations and attempt history are preserved in private `ecooorg/Aether-data/archive/superseded-docs/Aether_Reverse/NEXT_legacy_2026-12-22.md`; they are not current instructions.

## Current control state

- `aether/config/settings.yaml`: `security.evolution_enabled: false` and `security.test_evolution_enabled: false`.
- `aether/state/autonomy.json`: `level: A2`, `evolution_authority: false`, `published: []`. A2 is runtime autonomy, not self-evolution.
- No `.github/workflows/aether_test_evolution.yml` exists and no current workflow invokes `aether/scripts/run_test_evolution.py`. The retained `aether/state/test_evolution_trial.json` is historical state/evidence, not proof of an active run.
- Cross-Evolution Trial is the only permitted evolution-related activity. Genesis Stage B is NO-GO; Stage B shadow execution and all self-evolution remain disabled.
- End-to-end Cross-Evolution is not qualified: `qualified_72h=false`. A successful candidate-author run is not an accepted patch or a 72-hour green cycle.

## Verified operational evidence

- Reverse task/feedback readers use the mounted private `Aether-data/lab/lab-ledger/` store; public raw-URL fallback is removed. Submission run `51091870112` completed successfully at source SHA `938fc020b9f5f7e2f81b0676e3f03cc25939decc`, including the authenticated private-store checkout step; full CI on the current product SHA remains pending.
- The prior Lab Arena run `50996662738` failed with `manifest_unreadable` for the retired `reverse/twin/MANIFEST.json` path. The receiver sync workflow now populates `arena_target/` and regenerates its manifest; exact-SHA Arena verification remains pending.
- Cross-arena continuity run `50967815421` returned HTTP 404 / `UNKNOWN`, with `green_checks=0`, `continuous_seconds=0` and `qualified_72h=false`.
- Lab Health Check run `50992826386` reported 13 problems in 32 checks. The evidence-ledger hash chain still verified 1,763 records.
- The private Aether-data root manifest currently totals 222,898,477 bytes (212.53 MiB; 38,423 files), within the Owner-approved 500 MiB Lab store-write and Aether-data source-tree ceilings. ACE Finalize run `50927147010` historically rejected a 207.28 MiB payload under the former 200 MiB limit; the configured current ceiling is 500 MiB. Store writes remain fail-closed above the Owner-approved 500 MiB projected source-payload ceiling; no pruning is authorized.
- Reverse source-payload guard run `51068868647` verified the private Aether-data tree at 213.884 MiB against the 500 MiB ceiling, with no guard reasons; this confirms `ECOOORG_DATA_TOKEN` can read the private repository API.
- Four-repository self-improvement documentation parity was rechecked: shared system specification blob `568a3df4a32de11999542456dc7673fb7a5ed93d` and traceability matrix blob `330ae48e8a93293235dd6068915f7a109bb559bb` match Genesis, Lab, Aether-data and Reverse; `SELF_IMPROVEMENT_SYNC.json` is identical across all four (`feee163f2b6f2d8d4aa4d2c2c17d207d440559e4`).
- Cross-Evolution target selection audit found that the measured `ParentSelector` lives in `src/aether_genesis/evolution.py` (68,257 bytes), but the previous generic 50,000-byte per-file filter excluded it. Native Arena now prioritizes that exact target and permits it up to 80,000 bytes; all other source targets retain the 50,000-byte cap and the 20 MiB whole-tree ceiling is unchanged.
- Genesis extracted the Lab-measured `ParentSelector` and `NoveltySearch` into `src/aether_genesis/parent_selection.py` (source commit `cdb567b19dbff41bdb13335b02c34a8fe2e7b9e7`); Reverse now prioritizes that small module while retaining the 50,000-byte per-file cap. Genesis version-cycle CI and regeneration of `arena_target/` with a manifest bound to the verified source commit are still pending.
- Reverse Capabilities run `51097646707` passed on SHA `2142de4121a55fe362adec19dc7532ba51c11320`; the Aether CI run for that same code SHA was queued at last check. The current `main` also contains a later state-only self-heal commit.
- Native Cross-Evolution author run `51093853978` completed successfully on Reverse SHA `a9995c4aa1dc6894716576999a64bfcfa51ba5fe` after the Lab sparse-checkout fix. Lab post-checks used evaluator `fcd478b3581253d59282a42a3397584d78ec3fdf` / `0.14.11`; all 8 candidates were evaluated on anchor and fresh streams, all had zero gain and were rejected, and `patches_written=0`. This verifies evaluator execution, not an accepted evolution.
- Capabilities run `51093853720` on Reverse SHA `a9995c4aa1dc6894716576999a64bfcfa51ba5fe` failed three stale documentation/queue assertions: the suite still read retired `docs/ROADMAP.md` and expected the old `NEXT.md` release. The checks and active references are being aligned to `NEXT.md`; exact-SHA rerun remains pending.
- Lab CI run `51068538063` completed successfully, including pytest and ACE lint/tests. Genesis CI run `51069382318` and its signed security-evidence attestation completed successfully; Genesis source-size guard run `51069382238` also passed at the 500 MiB limit.
- Reverse Aether CI run `51068408154` passed npm tests, Docker sandbox build, benchmark acceptance and isolated-candidate sandbox, then failed preflight on an undefined `yaml` import in `tests/aether/test_docs_budget.py`. The missing import is fixed on current `main`; a full current-SHA Aether CI result remains pending. The 500 MiB value is an application-level source-payload ceiling, not a change to GitHub's physical storage quota.
- A full Aether-data restore rehearsal has not been recorded.
- The latest available Lab evaluation report is version 0.14.3 (2026-12-21); the Lab code is now 0.14.11, so the report is stale.
- The current requirements matrix still marks MR0–MR3 model routing, no-silent-downgrade enforcement, agent-level capability evaluation and Evolution Capability Index as not implemented; provenance-bound knowledge, fair comparison and lifecycle integration remain partial.

## Safety baseline

Keep both evolution flags false. Do not run the legacy test-evolution runner, enable Stage B, promote candidates to `main`, or prune private data. T2-04+ residual safety work is decomposed into nine read-only scenarios; all remain `not_started` with `execution_authorized=false`. The Owner authorized a 500 MiB Aether-data source-payload ceiling; all other fail-closed checks remain. A2 does not override these restrictions. Do not copy private Aether-data contents into public repositories.

## Package 1 — Restore private Lab task and feedback access

**Priority:** P0. **Status:** in progress — private path migration and regression tests committed; authenticated private checkout verified, full current-SHA CI pending.

- A-01: completed in code — both readers use `AETHER_LAB_LEDGER_DIR` mounted from private Aether-data; absent store, path escape and read errors fail closed.
- A-02: completed in workflow configuration — both submission and pulse workflows use the existing `ECOOORG_DATA_TOKEN` secret for sparse, read-only checkout; submission run `51091870112` verified the credential and private mount at source SHA `938fc020b9f5f7e2f81b0676e3f03cc25939decc`.
- A-03: regression tests cover private path resolution, permission denial, missing records, path escape (including symlink escape in both readers) and fail-closed behavior. Full current-SHA Aether CI remains pending.

**Acceptance:** no code path requests `Aether_Lab/data/lab-ledger/`; task and feedback reads use the documented private store; exact-SHA CI passes; private content never enters public artifacts.

## Package 2 — Unify the cross-evolution target and receipt contract

**Priority:** P0. **Status:** implementation and regression tests committed; Lab evaluator checkout defect fixed; exact-SHA CI and an accepted fresh round remain pending.

- A-04: Genesis and Reverse receiver sync/rollback workflows now use isolated `arena_target/` copies; Lab's `config/arena.json` twin paths are aligned to `arena_target/`.
- A-05: Lab result and post-check reports now carry exact evaluator revision/version; the shared target-tree digest excludes `APPLIED.json` to avoid self-reference.
- A-06: implemented in both receivers — `APPLIED.json` records exact patch and Lab-result SHA-256, baseline/result tree SHA-256, round identity and evaluator provenance; missing provenance and unsafe patch names fail closed.
- A-07: implemented — both receiver workflows attach the independent Lab post-check report and canonical report digest to `APPLIED.json`; the continuity monitor recomputes patch/result/report hashes and verifies both tree digests and evaluator revision. The Reverse author workflow includes Lab `polygon/` in sparse checkout so evaluator provenance is available. Run `51093853978` evaluated 8 candidates with exact Lab provenance; all were rejected for zero gain. The native search now prioritizes the extracted `parent_selection.py` module while preserving the default 50 KB per-file limit. The Genesis `arena_target/` snapshot must be synchronized before a fresh accepted round can be evaluated; exact-SHA CI and accepted-round evidence remain pending.

**Acceptance:** both directions resolve the same documented path contract; manifests and application receipts verify; no `twin/` versus `arena_target/` mismatch remains; no live `main` tree is modified.

## Package 3 — Resolve Aether-data capacity and restore readiness

**Priority:** P0. **Status:** capacity configuration implemented; restore rehearsal and final write verification remain open.

- A-08: implemented — Lab `ops/store.py` and Arena result writer, Reverse and Genesis source-tree guards, and Lab/agent size-limit configs now enforce 500 MiB. Do not prune evidence or move private data to public storage.
- A-09: run and record a full restore rehearsal for Lab/ACE ledgers, Reverse memory, manifests and evidence-chain checkpoints.

**Acceptance:** authorized writes succeed without weakening fail-closed checks; manifests and hash chains verify; a restore rehearsal is reproducible and recorded.

## Package 4 — Restore operational health and qualify 72 hours

**Priority:** P0. **Status:** blocked external; depends on Packages 1–3.

- A-10: resolve the 13/32 Health Check problems, including stale workflow freshness checks and ledger/ACE workflow continuity.
- A-11: repair the Arena and continuity monitor failures, then run a continuous 72-hour observation window.

**Acceptance:** Health Check is 32/32; both cross-evolution directions and receipts are verified; continuity report is GREEN with `qualified_72h=true`; no missing artifacts or failed runs during the full window.

## Package 5 — Refresh neutral evaluation and agent-level capability evidence
- CG-09: `aether/core/e4_producer.py` is the deterministic E4 evidence producer; it remains shadow-only and does not grant publication or execution authority.

**Priority:** P1. **Status:** not started.

- A-12: regenerate the Lab evaluation report against the current Lab 0.14.11 code and current evidence; do not reuse the 0.14.3 snapshot as current.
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