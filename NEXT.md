# Aether Reverse — current execution queue

Updated: 2026-12-22. Product release: 4.171.0.

- The 4.154.0 author-workflow trigger failed before job execution because the workflow file was truncated; the complete workflow was restored and retriggered in 4.155.0. No candidate was applied by the failed run.

- Both native author reports now bind the workflow source SHA and Lab evaluator revision/version; missing provenance fails closed. Last completed candidate runs: Reverse `51121113336` (8 candidates, 0 patches; one fresh-set gain was rejected for a small anchor regression) and Genesis `51121231450` (8 candidates, 0 patches). New provenance-bound runs are pending.

- Genesis author run `51123234128` (source `6c0d18d1e62591163d388863bb594aa33c4f3449`, Lab evaluator `f09cf3f3148cb43ab50bc63ad9aae3c96f8c4101` / `0.14.18`) scored one candidate above the two-stream threshold (minimum gain `+0.106575` vs threshold `0.006802`) but emitted zero patches because its find context was not unique. Both author patch extractors now expand context until unique, retain the 16 KiB bound, and report extraction failures; exact-SHA CI and new author runs pending; the 4.157 CI lint finding in the failure-reason expression was corrected in 4.158.0.

- Reverse author run `51124915483` produced 8 candidates and 0 patches; candidate 0 improved fresh by `+0.016329` but regressed anchor by `-0.000526`, below the unchanged `+0.010104` per-stream threshold. The author prompt now binds each run seed and explicitly requires both streams to clear that threshold, without relaxing acceptance. Genesis author run `51124725703` completed 8 candidates with no accepted candidate.

The 4.160.0 Aether CI run `51143811252` passed 777 tests and failed one documentation version assertion because AGENTS.md still named 4.159.0; the assertion is corrected in 4.161.0.\n\nThe 4.161.0 Aether CI run `51144945803` passed 777 tests and failed the final docs-version assertion because `docs/INDEX.md` still named 4.159.0; the stale marker is aligned in 4.162.0. The new bounded eight-stage lifecycle requires exact-SHA CI before it is considered verified.\n\nThis is the active queue, rebuilt from current code, settings, workflows, tests and the latest available run evidence. The previous package plan, owner authorizations and attempt history are preserved in private `ecooorg/Aether-data/archive/superseded-docs/Aether_Reverse/NEXT_legacy_2026-12-22.md`; they are not current instructions.

## Receiver-validation progress

- `aether/core/transfer_validation.py` validates transfer source/receiver identity, revision, artifact digest/schema/path safety, target baseline, environment, dependencies, tests, independent evaluator, evidence and rollback snapshot.
- Supports ACCEPTED, ACCEPTED_WITH_LIMITATIONS, REJECTED, NEEDS_REVIEW and receipt-backed ROLLED_BACK states. Decisions are written only to the mounted private Aether-data directory named by `AETHER_LAB_LEDGER_DIR`, with SQLite append-only triggers and a SHA-256 hash chain. No public fallback or candidate execution is permitted. Exact-SHA CI for 4.163.0 remains pending.

The 4.163.0 exact-SHA run failed seven transfer-ledger tests because rollback receipt fields were omitted from the decision dataclass; the fields are added in 4.164.0.\n\n## Provider-routing integration progress

- `aether/llm/gemini_client.py` now exposes `generate_routed`, which sends requests only to the exact model selected by the evidence-backed router while permitting key rotation without model downgrade. `GeminiRoleAdapter` binds one of seven role contracts to JSON-only untrusted provider output, and `build_gemini_role_handlers` creates seven distinct adapters. The router still blocks when no measured profile is available; no production qualification profiles are fabricated.
- Exact-SHA Aether CI run `51149114247` passed on `51c6d0fc07e2a7c1df8dd0a0fab290013acf9469` before this provider adapter addition. New exact-SHA CI is required for 4.165.0.

## Persistent model-profile registry

Added `config/model_profiles.json` and `ModelRegistry.from_file` to load only committed, provenance-qualified model profiles. The committed registry is deliberately empty until independent measurement records exist, so the MR router blocks all live model selection rather than using unverified model cascades. The exact-model Gemini adapter is available for qualified profiles; no unmeasured profile is fabricated.

## Shared Genesis/Reverse contract manifest

Added `config/agent-contract-manifest.json` defining common role IDs and tier floors, canonical model-profile and handoff fields, lifecycle sequence, transfer decision states and trust invariants. Runtime-specific field mappings preserve the independent Genesis and Reverse implementations. Lab will compare the committed manifests at exact main SHAs; this is not yet an end-to-end integration proof.

## Current control state

- `aether/config/settings.yaml`: `security.evolution_enabled: false` and `security.test_evolution_enabled: false`.
- `aether/state/autonomy.json`: `level: A2`, `evolution_authority: false`, `published: []`. A2 is runtime autonomy, not self-evolution.
- No `.github/workflows/aether_test_evolution.yml` exists and no current workflow invokes `aether/scripts/run_test_evolution.py`. The retained `aether/state/test_evolution_trial.json` is historical state/evidence, not proof of an active run.
- Cross-Evolution Trial is the only permitted evolution-related activity. Genesis Stage B is NO-GO; Stage B shadow execution and all self-evolution remain disabled.
- End-to-end Cross-Evolution is not qualified: `qualified_72h=false`. A successful candidate-author run is not an accepted patch or a 72-hour green cycle.

## Verified operational evidence

- Reverse author run `51165429038` on 4.170 source SHA `d8ca719dbe518216bbdc80a69f18007e54b1be74` produced 8 candidate attempts: 7 rejected with zero gain on both Lab streams and 1 generation failure. Only `src/aether_genesis/parent_selection.py` is loaded by the Genesis-family Lab evaluator; the other 7 file targets were not evaluator-relevant. Release 4.171.0 therefore runs eight independent one-file attempts against that measured module, each with a distinct seed and its own critic gate.
- Genesis author run `51165949733` on source SHA `32f1b6260773af717a1930b25b1b6fde46929355` produced 8 deterministic mutations on unrelated Reverse files; all quality deltas were `0.0`. Genesis 0.12.18 targets the two files actually loaded by the Reverse-family Lab evaluator (`aether/core/outcome_predictor.py` and `aether/core/evolution_fitness.py`) in bounded two-candidate batches. Its exact-SHA CI and new author run are pending.
- Reverse Aether CI `51164236166`, Capabilities `51164235965`, Structure `51164236169`, Source payload size guard `51164235961`, Supply chain `51164235935`, Aether sleep `51164235999`, Aether measurement `51164236135` and Twin apply `51164236115` all passed on exact product SHA `be92f6041cbb71b98ead2fd34b1a4eebde9890da`. Twin apply wrote `none_accepted` receipts for Lab rounds `20261222T185048Z` and `20261222T194107Z`; it made no target-tree changes, so the independent post-check was correctly skipped.
- The current Genesis `arena_target/APPLIED.json` still has no receipts for those two rounds. The last Lab continuity monitor (`51130561224`) was RED with `missing_receipt` in both directions and `qualified_72h=false`; it predates the new Reverse receipts and must be rerun after Genesis processes the same rounds.
- Release 4.170.0 corrects Reverse author-report target metadata from the retired `genesis/twin` label to the exact `genesis/arena_target` path and makes the per-file intervention explicitly causal to the measured parent-selection objective. The push path triggers a fresh bounded Reverse author run; acceptance is not presumed.
- Reverse Twin apply run `51126016451` on source SHA `0f95f731a39774152b82d31a31c985679bfbd824` failed before any target mutation: direct execution of `scripts/twin_apply.py` could not import the repository-local `aether` package. Release 4.169.0 adds a script-root import bootstrap, a subprocess regression test with `PYTHONPATH` removed, and a push trigger for the receiver workflow when its implementation or workflow changes. Exact-SHA CI and receiver-workflow verification are pending.
- Lab CI run `51151604493` passed on exact Lab SHA `53b0fee80d43e1831df10569ed280249d1acfff7`. Lab Arena run `51151858935` completed on that SHA; its fresh Genesis and Reverse round results (`round-genesis-20261222T194107Z.json`, `round-reverse-20261222T194107Z.json`) both contain empty patch sets, so no accepted candidate or receiver post-check exists yet.
- Reverse Aether CI run `51152275426` on source SHA `ea1a98dfc024bd2b3219d69f6aa94e467841a30a` reported 792 passed, 1 failed and 1 skipped. The sole failure was an over-strict shared-manifest test that required the canonical field map to equal every runtime dataclass field; Reverse's `ModelProfile` also has a runtime `revision` field. Release 4.168.0 changes the assertion to verify canonical-field coverage and valid runtime mappings while retaining the explicit `revision` field; exact-SHA CI rerun is pending.
- Exact-SHA workflow verification remains required before describing private-store integration as operational; the accepted CI run must name the current product SHA.\n- Reverse task/feedback readers use the mounted private `Aether-data/lab/lab-ledger/` store; public raw-URL fallback is removed. Submission run `51091870112` completed successfully at source SHA `938fc020b9f5f7e2f81b0676e3f03cc25939decc`, including the authenticated private-store checkout step; full CI on the current product SHA remains pending.
- The prior Lab Arena run `50996662738` failed with `manifest_unreadable` for the retired `reverse/twin/MANIFEST.json` path. The receiver sync workflow now populates `arena_target/` and regenerates its manifest; exact-SHA Arena verification remains pending.
- Cross-arena continuity run `50967815421` returned HTTP 404 / `UNKNOWN`, with `green_checks=0`, `continuous_seconds=0` and `qualified_72h=false`.
- Lab Health Check run `50992826386` reported 13 problems in 32 checks. The evidence-ledger hash chain still verified 1,763 records.
- The private Aether-data root manifest currently totals 222,898,477 bytes (212.53 MiB; 38,423 files), within the Owner-approved 500 MiB Lab store-write and Aether-data source-tree ceilings. ACE Finalize run `50927147010` historically rejected a 207.28 MiB payload under the former 200 MiB limit; the configured current ceiling is 500 MiB. Store writes remain fail-closed above the Owner-approved 500 MiB projected source-payload ceiling; no pruning is authorized.
- Reverse source-payload guard run `51068868647` verified the private Aether-data tree at 213.884 MiB against the 500 MiB ceiling, with no guard reasons; this confirms `ECOOORG_DATA_TOKEN` can read the private repository API.
- Four-repository self-improvement documentation parity was rechecked: shared system specification blob `568a3df4a32de11999542456dc7673fb7a5ed93d` and traceability matrix blob `330ae48e8a93293235dd6068915f7a109bb559bb` match Genesis, Lab, Aether-data and Reverse; `SELF_IMPROVEMENT_SYNC.json` is identical across all four (`feee163f2b6f2d8d4aa4d2c2c17d207d440559e4`).
- Cross-Evolution target selection audit found that the measured `ParentSelector` lives in `src/aether_genesis/evolution.py` (68,257 bytes), but the previous generic 50,000-byte per-file filter excluded it. Native Arena now prioritizes that exact target and permits it up to 80,000 bytes; all other source targets retain the 50,000-byte cap and the 20 MiB whole-tree ceiling is unchanged.
- Genesis extracted the Lab-measured `ParentSelector` and `NoveltySearch` into `src/aether_genesis/parent_selection.py` (source commit `cdb567b19dbff41bdb13335b02c34a8fe2e7b9e7`); Reverse now prioritizes that small module while retaining the 50,000-byte per-file cap. Genesis version-cycle CI passed on source SHA `99f34a543cb599304c35a73f40884b2ad1364acc` and released version `0.12.10`; `arena_target/` was synchronized on commit `aa5884f61212f5994962b50657dbd325c446fa14`, with manifest bound to source commit `60217cde43d924767882bb9d8b052fcb78b2d3e0`; Genesis CI `51114059140` passed.
- Reverse Capabilities run `51097646707` passed on SHA `2142de4121a55fe362adec19dc7532ba51c11320`; the Aether CI run for that same code SHA was queued at last check. The current `main` also contains a later state-only self-heal commit.
- Native Cross-Evolution author run `51093853978` completed successfully on Reverse SHA `a9995c4aa1dc6894716576999a64bfcfa51ba5fe` after the Lab sparse-checkout fix. Lab post-checks used evaluator `fcd478b3581253d59282a42a3397584d78ec3fdf` / `0.14.11`; all 8 candidates were evaluated on anchor and fresh streams, all had zero gain and were rejected, and `patches_written=0`. This verifies evaluator execution, not an accepted evolution.
- Capabilities run `51093853720` on Reverse SHA `a9995c4aa1dc6894716576999a64bfcfa51ba5fe` failed three stale documentation/queue assertions: the suite still read retired `docs/ROADMAP.md` and expected the old `NEXT.md` release. The checks and active references are being aligned to `NEXT.md`; exact-SHA rerun remains pending.
- Lab CI run `51068538063` completed successfully, including pytest and ACE lint/tests. Genesis CI run `51069382318` and its signed security-evidence attestation completed successfully; Genesis source-size guard run `51069382238` also passed at the 500 MiB limit.
- Reverse Aether CI run `51068408154` passed npm tests, Docker sandbox build, benchmark acceptance and isolated-candidate sandbox, then failed preflight on an undefined `yaml` import in `tests/aether/test_docs_budget.py`. The missing import is fixed. Aether CI run `51113045764` passed on exact product SHA `447f1b67a9303333add5cb92c074a116add9d257`. The 500 MiB value is an application-level source-payload ceiling, not a change to GitHub's physical storage quota.
- A full Aether-data restore rehearsal has not been recorded.
- The latest available Lab evaluation report is version 0.14.3 (2026-12-21); the Lab code is now 0.14.17, so the report is stale.
- The current requirements matrix still marks MR0–MR3 model routing, no-silent-downgrade enforcement, agent-level capability evaluation and Evolution Capability Index as not implemented; provenance-bound knowledge, fair comparison and lifecycle integration remain partial.

## Safety baseline

Keep both evolution flags false. Do not run the legacy test-evolution runner, enable Stage B, promote candidates to `main`, or prune private data. T2-04+ residual safety work is decomposed into nine read-only scenarios; all remain `not_started` with `execution_authorized=false`. The Owner authorized a 500 MiB Aether-data source-payload ceiling; all other fail-closed checks remain. A2 does not override these restrictions. Do not copy private Aether-data contents into public repositories.

## Package 1 — Restore private Lab task and feedback access

**Priority:** P0. **Status:** accepted on exact product SHA `447f1b67a9303333add5cb92c074a116add9d257`; authenticated private checkout and fail-closed regression suite verified.

- A-01: completed in code — both readers use `AETHER_LAB_LEDGER_DIR` mounted from private Aether-data; absent store, path escape and read errors fail closed.
- A-02: completed in workflow configuration — both submission and pulse workflows use the existing `ECOOORG_DATA_TOKEN` secret for sparse, read-only checkout; submission run `51091870112` verified the credential and private mount at source SHA `938fc020b9f5f7e2f81b0676e3f03cc25939decc`.
- A-03: regression tests cover private path resolution, permission denial, missing records, path escape (including symlink escape in both readers) and fail-closed behavior; exact-SHA Aether CI passed in run `51113045764`.

**Acceptance:** no code path requests `Aether_Lab/data/lab-ledger/`; task and feedback reads use the documented private store; exact-SHA CI passes; private content never enters public artifacts.

## Package 2 — Unify the cross-evolution target and receipt contract

**Priority:** P0. **Status:** implementation and regression tests committed; Genesis `arena_target` synchronized; Lab read-only receipt continuity verifier and phase-0 check are live; Lab CI passed on exact SHA `53b0fee80d43e1831df10569ed280249d1acfff7` (run `51151604493`); Reverse Aether CI and Capabilities passed on exact SHA `be92f6041cbb71b98ead2fd34b1a4eebde9890da` (runs `51164236166` and `51164235965`); Twin apply run `51164236115` succeeded and recorded no-accepted receipts for rounds `20261222T185048Z` and `20261222T194107Z`; post-check was correctly skipped because no target files changed. A fresh accepted candidate and both-direction post-check evidence remain pending; 4.171.0 now runs independent one-file candidate batches against the Lab-measured ParentSelector module, with exact-SHA CI and the new author run pending.

- A-04: Genesis and Reverse receiver sync/rollback workflows use isolated `arena_target/` copies; Genesis manifest is bound to source SHA `60217cde43d924767882bb9d8b052fcb78b2d3e0` via sync commit `aa5884f61212f5994962b50657dbd325c446fa14`; Genesis CI `51114059140` passed; Lab twin paths are aligned.
- A-05: Lab result and post-check reports now carry exact evaluator revision/version; the shared target-tree digest excludes `APPLIED.json` to avoid self-reference.
- A-06: implemented in both receivers — `APPLIED.json` records exact patch and Lab-result SHA-256, baseline/result tree SHA-256, round identity and evaluator provenance; missing provenance and unsafe patch names fail closed.
- A-07: implemented — both receiver workflows attach the independent Lab post-check report and canonical report digest to `APPLIED.json`; Lab's read-only `ops/arena/receipt_continuity.py` verifies target manifests/current tree digests, APPLIED chains, private patch/result hashes, evaluator provenance and post-check digest. Lab Arena run `51117067400` on SHA `9a146e8479d1c9342b3f01c10d046a9862df9946` emitted a GREEN hash-only report (two legacy non-applied Genesis receipts; zero applied receipts). The existing `ops/continuity_monitor.py` continues to verify workflow freshness and 72-hour qualification. Lab CI passed on exact SHA `53b0fee80d43e1831df10569ed280249d1acfff7` (run `51151604493`); fresh accepted-round/both-direction post-check evidence remains pending.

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
| Task | Scope | Status |
| --- | --- | --- |
| CG-09 | `aether/core/e4_producer.py` deterministic E4 evidence producer; shadow-only, no publication or execution authority | implemented_shadow_only |
| CG-13 | Host-side TypeScript `tsc --noEmit` gate before sandbox execution, with bounded diagnostics repair | implemented_pending_ci |
| EV-02 | Admission-prefilter forecast integration; implementation and test evidence not yet independently verified in this ledger | documented_pending_verification |
| EV-03 | E4-measurable target filtering; implementation and test evidence not yet independently verified in this ledger | documented_pending_verification |
| EV-06 | Candidate process/quality evidence attribution; implementation and test evidence not yet independently verified in this ledger | documented_pending_verification |
| EV-07 | Deterministic operation-count evidence; implementation and test evidence not yet independently verified in this ledger | documented_pending_verification |
| EV-08 | E4 baseline operation attribution and candidate filtering; implementation and test evidence not yet independently verified in this ledger | documented_pending_verification |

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

## Owner plan execution checklist — prompt_aether.docx

**Source:** the complete 20-page Owner plan supplied in this conversation. This checklist is a task ledger, not evidence. `[x]` means the stated artifact or behavior was directly verified in this repository; `[ ]` means open, partial, externally blocked, or not yet verified. Documentation alone never proves runtime implementation. Update checkboxes only with exact code, test, CI and evidence references.

### 0. Repository preparation
- [x] Read this repository's complete `AGENTS.md` and preserve its safety and workflow rules.
- [ ] Complete source/configuration/test/workflow/CI audit for this repository and record exact baseline SHA.
- [ ] Complete cross-repository integration map covering Genesis, Reverse, Lab and private Aether-data.
- [ ] Verify current versions, dependency constraints, schemas and CI results on the exact baseline SHAs.

### 1. Shared contracts and model routing (MR0–MR3)
- [x] Shared target architecture and specialized model-orchestration contract are present in the synchronized self-improvement documentation set.
- [ ] MR0: executable model registry with provider, task capabilities, context, modalities, tools, measured latency/cost/reliability/quality, limits, availability, verification date, source and config version.
- [ ] MR0: reject or explicitly label unverified model characteristics; registry freshness and provenance tests.
- [ ] MR1: capability-based routing for architecture, research, code analysis/generation/refactoring, critique, testing, evidence evaluation, coordination and ambiguous tasks.
- [ ] MR1: route by measured suitability and enforce capability requirements.
- [ ] MR2: configurable quality/cost/latency/reliability/complexity/history/evidence optimization and auditable decision explanations.
- [ ] MR3: fallback with minimum capability floor, explicit refusal when no qualified model exists, complete switch/rejection audit.
- [ ] MR3: no-silent-downgrade enforcement and tests for missing provider, unavailable model, budget, capability, latency, quality, fallback failure, policy conflict and unverifiable model tier.
- [ ] Integrate the same versioned routing contract into both agents while preserving their independent implementations.
- [ ] Lab independently validates routing decisions and no-silent-downgrade behavior.

### 2. Seven runtime agent roles
- [ ] Implement Strategic Architect as an executable role with its own outputs and acceptance criteria.
- [ ] Implement Researcher as an executable role with source-backed findings, hypotheses, confidence and uncertainties.
- [ ] Implement Engineer as an executable role with code, tests, integration and exact commit evidence.
- [ ] Implement Critic as an independent blocker-capable reviewer; it must challenge unsupported claims and detect threats/regressions.
- [ ] Implement Evaluator as an independent task-level verifier with reports, metrics, baselines and limitations.
- [ ] Implement Coordinator with dependency/lifecycle/task-ledger/handoff/completion controls; it cannot self-certify completion.
- [ ] Implement least-privilege Routine Worker; it cannot make architecture/security/promotion decisions.
- [ ] For each role implement all 15 contract fields: ID, version, purpose, input schema, output schema, authority limits, MR0–MR3 model selection, context/memory, handoff, errors, timeouts, retry policy, audit events, unit tests and integration tests.
- [ ] Implement the seven roles in Genesis.
- [ ] Implement the seven roles in Reverse.
- [ ] Prove role-specific permissions, interfaces and results; do not substitute seven prompts calling one undifferentiated model.

### 3. Real agent lifecycle and handoffs
- [ ] Implement Coordinator → Researcher → Strategic Architect → Critic → Engineer → Evaluator → Critic → Coordinator.
- [ ] Connect Routine Worker only to bounded repeatable operations.
- [ ] Support return/rework transitions when Critic or Evaluator blocks a result.
- [ ] Bind every handoff to task ID, source/destination roles, input/output digests, model/version, timestamp, result, validation state and evidence references.
- [ ] Verify handoffs at the receiving boundary; sender assertions alone are not trusted.

### 4. Whole-agent evaluation in Lab
- [ ] Evaluate complete Genesis and Reverse agents, not only isolated candidates/functions.
- [ ] Cover all 20 capabilities: architecture, research, hypotheses, planning, code generation, debugging, refactoring, critique, self-error detection, independent verification, tools, routing, reliability, security, evidence quality, memory, collaboration, recovery, cost and stability.
- [ ] Implement reproducible benchmark definitions with ID/category/difficulty/version/input/correctness/scoring/controls/negative cases/baseline/expected outcomes.
- [ ] Measure process as well as final output.
- [ ] Implement calibrated Evolution Capability Index with justified configurable weights.
- [ ] Publish category scores, overall index, sample size, baseline, method version/date, applicable confidence intervals and limitations.
- [ ] Compare Genesis and Reverse on identical tasks, inputs, criteria, budgets and comparable tool access.
- [ ] Keep Lab neutral; it must not select, promote or authorize either agent.

### 5. Receiver-side revalidation
- [ ] Receiving agent independently validates every transferred patch, knowledge item, hypothesis, artifact and research result.
- [ ] Validate integrity, provenance, source, version, compatibility, schemas, dependencies, semantics, knowledge conflicts, security, reproducibility, applicability and post-integration outcome.
- [ ] Implement the complete Receiver Validation Contract: transfer/sender/receiver IDs, source repository/SHA/artifact digest, schema version, target baseline/environment, procedure/results, decision, rollback reference, timestamp and evidence.
- [ ] Persist ACCEPTED, ACCEPTED_WITH_LIMITATIONS, REJECTED, NEEDS_REVIEW and ROLLED_BACK decisions.
- [ ] Fail closed on any required validation failure.
- [ ] Test corrupt digest, stale baseline, source substitution, incompatible schema, malicious/invalid artifact, false claim, knowledge conflict, failed tests, successful integration and rollback after regression.
- [ ] Use an independent process/component; use separately selected evaluator for critical changes.

### 6. Evidence traceability
- [x] Shared requirements registry and requirement-to-code/test matrix documents exist in the synchronized documentation set.
- [ ] Implement the full chain Requirement → Design → Implementation → Test → CI Run → exact Commit SHA → Artifact → Independent Validation → Final Status.
- [ ] Every evidence record contains evidence/requirement/component IDs, repository, commit SHA, path, artifact digest, test/CI IDs, model, role, timestamp, result, provenance and validation status.
- [ ] Implement SHA-256 integrity, chain verification, tamper detection, artifact-reference checks, missing/stale-evidence detection and exact-SHA binding.
- [ ] Make DONE impossible without code, passing tests, exact-SHA CI and independent evidence.
- [ ] Lab detects incomplete, stale, mismatched and fabricated evidence.

### 7. Cross-repository integration
- [ ] Genesis and Reverse use compatible task, role, routing, evidence, transfer, provenance and evaluation-result contracts.
- [ ] Lab independently evaluates both agents, routing, roles, transfers and evidence and reports discrepancies.
- [ ] Keep one versioned shared contract; do not duplicate protocol implementations.
- [ ] Preserve separate Genesis and Reverse architectures, evolution engines and promotion authorities.
- [ ] Keep private Aether-data operational evidence private; never copy private contents into public repositories.

### 8. Required verification
- [ ] Unit tests for every component.
- [ ] Integration tests for real component boundaries.
- [ ] Contract tests for all shared schemas/protocols.
- [ ] End-to-end tests for complete workflows.
- [ ] Negative, failure-injection, regression and security tests.
- [ ] Verify normal and invalid input, absent provider, network error, timeout, partial failure, redelivery, duplication, version conflict, corruption, rollback, Lab outage and missing evidence.
- [ ] Do not use mocks as the sole proof; exercise real interfaces in integration tests.

### 9. Safety and autonomy
- [x] Existing project safety gates and isolated/shadow-only policy are documented; retain them unchanged.
- [ ] Verify production self-evolution remains disabled.
- [ ] Verify test-evolution remains disabled unless separately authorized.
- [ ] Verify no automatic candidate promotion to live `main`.
- [ ] Verify secrets, permissions, security gates, fail-closed behavior, retention limits and private-data boundaries are unchanged.
- [ ] Run new mechanisms only in authorized isolated/shadow mode; no additional authority is inferred from implementation.

### 10. Ordered execution phases
- [ ] Phase 1: complete audit of all four repositories.
- [ ] Phase 2: formalize common interfaces.
- [ ] Phase 3: implement MR0–MR3.
- [ ] Phase 4: implement seven runtime roles in Genesis.
- [ ] Phase 5: implement seven runtime roles in Reverse.
- [ ] Phase 6: integrate real handoffs.
- [ ] Phase 7: implement whole-agent evaluation in Lab.
- [ ] Phase 8: implement receiver-side validation.
- [ ] Phase 9: implement evidence traceability.
- [ ] Phase 10: integrate all components.
- [ ] Phase 11: unit and contract verification.
- [ ] Phase 12: integration and end-to-end verification.
- [ ] Phase 13: failure-injection verification.
- [ ] Phase 14: run full CI.
- [ ] Phase 15: fix all failures without weakening gates.
- [ ] Phase 16: rerun full CI after the final changes.
- [ ] Phase 17: independent verification of results.
- [ ] Phase 18: update technical documentation and traceability matrix.

### 11. Final acceptance gates
- [ ] MR0, MR1, MR2 and MR3 are implemented, integrated into both agents and independently checked by Lab.
- [ ] No-silent-downgrade is proven by negative tests.
- [ ] All seven roles run in both agents with independent contracts and real handoffs.
- [ ] Critic and Evaluator can block bad work; Coordinator governs the full lifecycle; Routine Worker is least-privileged.
- [ ] Lab reproduces whole-agent benchmark results for both agents and reports calibrated ECI, baseline and limitations.
- [ ] Receiver revalidation, persisted decisions, fail-closed integration and rollback are proven.
- [ ] Every requirement has implementation, passing tests, exact-SHA CI, digest-bound evidence and independent validation.
- [ ] Final report includes changed files, architecture, role/routing/transfer contracts, evaluation and receiver reports, traceability matrix, tests, CI run IDs, exact SHAs, limitations and remaining requirements.

**Completion rule:** no package or requirement is DONE because a checkbox was copied, a document exists, a test was added, or a workflow was merely queued. Require implementation plus passing exact-SHA checks and linked evidence.

## Reverse-specific active package ledger

Package order and detailed operational acceptance criteria below remain authoritative for Reverse execution. Do not start a later package before the earlier package is accepted.

### Package 1 — Restore private Lab task and feedback access
- [x] A-01: both readers use `AETHER_LAB_LEDGER_DIR` mounted from private Aether-data; missing store, path escape and read errors fail closed.
- [x] A-02: submission and pulse workflows use existing `ECOOORG_DATA_TOKEN` for sparse read-only private checkout; authenticated checkout was verified by submission run `51091870112` at source SHA `938fc020b9f5f7e2f81b0676e3f03cc25939decc`.
- [x] A-03: regression coverage includes private path, permission denial, missing records, path escape and symlink escape in both readers; exact-SHA Aether CI passed.
- [x] Package 1 acceptance: exact-SHA CI passes; no public raw-URL fallback; private content absent from public artifacts.

### Package 2 — Unify cross-evolution target and receipt contract
- [x] A-04: Genesis and Reverse receiver sync/rollback workflows use isolated `arena_target/`; Lab paths are aligned.
- [x] A-05: Lab reports bind evaluator revision/version; shared target digest excludes self-referential `APPLIED.json`.
- [x] A-06: receiver `APPLIED.json` records patch/result SHA-256, baseline/result tree digests, round identity and evaluator provenance; missing provenance/unsafe names fail closed.
- [x] A-07: receiver workflows attach independent Lab post-check evidence and canonical digest; continuity recomputes digests and verifies evaluator provenance.
- [ ] Package 2 acceptance: exact-SHA CI, fresh accepted round and both-direction post-check evidence; no live `main` tree modification.

### Package 3 — Aether-data capacity and restore readiness
- [x] A-08: Lab store, Arena writer and agent source-tree guards enforce the authorized 500 MiB data ceiling without pruning evidence.
- [ ] A-09: complete and record a reproducible restore rehearsal for Lab/ACE ledgers, Reverse memory, manifests and evidence checkpoints.
- [ ] Package 3 acceptance: authorized writes, manifest/hash-chain verification and successful restore rehearsal.

### Package 4 — Operational health and 72-hour qualification
- [ ] A-10: resolve Health Check failures and workflow/ledger continuity defects; 32/32 checks must pass.
- [ ] A-11: repair Arena and continuity failures; verify both directions and uninterrupted 72-hour GREEN qualification.
- [ ] Package 4 acceptance: exact receipts, no missing artifacts/failed runs, `qualified_72h=true`.

### Package 5 — Neutral evaluation and agent capability evidence
- [ ] A-12: regenerate Lab evaluation report against current Lab code and current evidence; stale 0.14.3 report is not current.
- [ ] A-13: implement whole-agent capability evaluation, routing coverage, no-silent-downgrade checks and calibrated ECI.
- [ ] Package 5 acceptance: reproducible current signed report, calibrated agent-level comparison and explicit limitations.

### Package 6 — Cross-agent transfer and provenance
- [ ] Implement cross-agent knowledge transfer with provenance-bound inputs, receiver validation and rollback evidence.
- [ ] Complete lifecycle integration and fair capability comparison; update traceability only after code and exact-SHA tests prove it.
- [ ] Package 6 acceptance: provenance, compatibility, receiver behavior and rollback proven by tests and evidence.

## Current execution position
- [x] Package 1 accepted on SHA `447f1b67a9303333add5cb92c074a116add9d257`: Aether CI `51113045764`, Capabilities `51113045885`, Structure `51113045788`, Supply chain `51113045818`, source-size guard `51113045812`, measurement `51113045803` and sleep `51113045864` all passed.
- [x] Package 1 acceptance evidence is complete; Package 2 is unblocked.
