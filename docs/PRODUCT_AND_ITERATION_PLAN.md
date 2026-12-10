# Product and Verification Iteration Plan

**Repository:** `ecooorg/reverse`  
**Execution branch:** `main`  
**Product scope:** Reverse maintenance and Patch Q residuals; Aether GROUND and TRACE.  
**Safety baseline:** `evolution_enabled=false`; G5 remains shadow; candidate execution remains isolated and separately authorized.

This plan is dependency-aware. Independent product, test, documentation and observability work may proceed in parallel, while a failing surface remains blocked from activation until its own checks pass. Scheduled workflow frequency is not a readiness unit.

## Current delivery health

The post-migration mainline run exposed integration defects. The following repairs have been committed directly to main and are awaiting exact-SHA CI confirmation:

- Launch readiness aggregated pending gate IDs as if they were gate objects.
- G5 sleep reporting indexed a comparison-span field that the runtime evaluator did not provide; the report now represents the unavailable span as `null`, not a fabricated measurement.
- Storage telemetry tests expected a retired report name rather than the current iteration report.
- Workflow safety tests expected a retired seven-day failure field rather than same-SHA pipeline tracking.
- Push-triggered sleep workflow runs skipped the non-persistent sleep step but still attempted to finalize a G5 report that could not exist; the finalizer is now excluded from push events.

A green result must be observed on the final commit SHA. Earlier failed runs remain part of the audit trail and are not erased by a later pass.

## Priority 0 — Restore a reliable mainline

| Work item | Target | Dependencies | Verification / completion evidence | Runtime gate |
|---|---|---|---|---|
| P0.1 Fix launch-gate aggregation | `aether/core/launch_gates.py` | None | Launch-gate unit test; full Aether CI | Diagnostic only |
| P0.2 Make G5 report schema honest | `aether/core/sleep_engine.py` | None | Sleep-cycle regression; report schema assertions | G5 stays shadow |
| P0.3 Align storage telemetry contract | `tests/aether/test_telemetry.py` | Current storage report API | Telemetry test verifies compact → checkpoint → snapshot → persist order | No authority |
| P0.4 Align workflow safety regression | `tests/aether/test_workflow_safety.py` | Current same-SHA failure field | Offline workflow safety tests | No authority |
| P0.5 Prevent push-only finalizer failure | `.github/workflows/aether_sleep.yml` | Push events skip persistent sleep | Push workflow run succeeds without sleep/finalization; scheduled/dispatch run still executes acceptance | No authority |
| P0.6 Verify final mainline | GitHub Actions | P0.1–P0.5 | Aether CI, sleep push, Structure, Capabilities, Supply chain all green on same SHA | No activation |

## Priority 1 — Product reliability and observability

These streams can proceed independently after P0 code is stable.

| Work item | Product outcome | Tests / evidence | Gate |
|---|---|---|---|
| P1.1 Launch readiness contract | Stable, typed diagnostic report with counts, IDs, unestimated tasks and next iterations | Unit tests for empty, malformed, partially estimated and fully enumerated gate inventories | Read-only |
| P1.2 G5 pipeline evidence | Every non-push nightly run produces exactly one report keyed to its run ID; failed upstream steps remain visible | Exact-SHA dispatch, missing-report negative test, duplicate-run test, pipeline-failure refusal test | Shadow only |
| P1.3 G7 storage telemetry | Snapshot only aggregate sizes/counts; preserve compaction/checkpoint ordering; real recovery evidence separate from logical time | Storage reopen, restart, WAL/crash, backup restore and corruption fixtures | Read-only |
| P1.4 G6 owner experience | Readiness dashboard is privacy-safe and accurately links manual acceptance requirements | Browser acceptance plus owner-recorded PWA acceptance | No implied owner approval |
| P1.5 Documentation parity | Roadmap, capabilities, changelog, architecture and operational docs agree with code and run IDs | Structure/link checks and capability documentation checks | None |

## Priority 2 — GROUND verification iterations

An iteration counts only when the manifest binds a unique scenario, iteration ID, run ID, exact source SHA, evidence IDs/digest, independent Critic approval and verified signature/integrity. Repeated workflow executions do not automatically count as separate accepted scenarios.

| Gate | Required iterations | Remaining work / acceptance |
|---|---:|---|
| G3 graph correctness | 7 | graph invariant replay; structural evidence coverage; confidence drift; contradiction detection; stale-node handling; independent rebuild; same-SHA reproducibility |
| G4 measurement calibration | Inventory to be decomposed | Establish valid source fingerprint, runner class, sample count and noise constraints; collect calibrated baselines and correctness evidence. Do not invent an iteration count until scenarios are registered. |
| G5 codelet shadow safety | 8 | selection determinism; authority isolation; owner-priority; overhead bound; capacity/overlap; drive replay; pipeline-failure refusal; live runtime guard |
| G6 PWA | 1 manual acceptance | Owner verifies actual installed PWA flow and records the acceptance reference; static page load is insufficient |
| G7 retention and recovery | 9 | logical-time expiry; real storage reopen; process restart; crash/WAL recovery; backup restore; corruption detection; evidence tamper detection; storage-growth bound; same-SHA replay |

**GROUND activation rule:** G3/G4/G5/G6/G7 evidence must be evaluated independently. G5 remains shadow and autonomous evolution remains disabled. Manual acceptance cannot be inferred from CI.

## Priority 3 — TRACE verification and safe candidate pipeline

| Work item | Iterations / tasks | Dependencies | Evidence and completion |
|---|---:|---|---|
| T0-07 full candidate-cycle cost | 1 real end-to-end cycle | Separately authorized controlled trial; do not enable evolution to manufacture evidence | Exact candidate SHA, complete phase timings, resource cost and artifact. Current seeded-history probe is not a candidate-cycle sample. |
| T0-08 budget decision | Not estimated | T0-07 measured sample | Define budget scenarios and owner budget decision; report task until inventory exists |
| T0-09 verification-run policy | Not estimated | T0-07/T0-08 | Define policy scenarios and acceptance contract |
| T1 cycle readiness | 7 unique complete cycles | Immutable preregistration and cycle telemetry | Unique cycles, zero policy violations, GROUND agreement, evidence integrity |
| T2-03 candidate validation | 7 | Candidate sandbox and immutable intent binding | valid candidate; missing preregistration; altered intent; changed base SHA; missing evidence; incorrect metric; Critic rejection |
| T2-04 probation | 3 | T2-03 acceptance | Three complete probation cycles on three distinct source SHAs |
| T2-04+ | Not estimated | T2-04 | Decompose residual safety envelope into registered scenarios before assigning an iteration count |
| T3–T8 | Not estimated | Prior phase contracts and owner launch gates | Develop isolated interfaces, threat models and test fixtures in parallel; register scenario inventories before claiming numeric readiness |

**TRACE activation rule:** Candidate execution remains disabled unless all applicable launch gates pass and a fresh, separate owner authorization is verified. A measured cost or passing sandbox test alone does not authorize live evolution.

## Priority 4 — Reverse Patch Q residuals

Patch Q is partial; do not create a new product patch family. Continue these scoped residuals as independent streams:

1. **Compatibility Knowledge Base:** sourced contradiction resolution across Windows, Linux, macOS and Android; add oracle-backed positive and negative fixtures.
2. **Environment Registry:** read-only runtime inventory with provenance, coverage, unsupported-field disclosure and stable schema.
3. **Evidence integrity lifecycle:** Merkle/Ed25519 export and verification, key rotation/revocation and trust-anchor lifecycle; preserve existing hash-chain compatibility.
4. **Unified preservation:** conservative L0–L3 aggregation across compatibility families; never promote preservation based only on AI inference.
5. **Live-agent harness:** deterministic fixtures, no target upload, no external binary redistribution, and explicit rights/consent boundaries.
6. **Modern platform oracles:** register each supported OS/runtime/version as a scenario; report unavailable oracle coverage honestly.

For each residual: add a failing-before/failing-after regression, update the relevant capability limitation, record exact CI evidence, and keep incomplete adapters diagnostic-only.

## Parallel execution map

- **Reliability:** P0 fixes, CI triage and regression tests.
- **GROUND:** G3/G4/G5/G7 manifest fixtures and evaluator edge cases; G6 dashboard/browser harness.
- **TRACE:** T2-03 negative/positive candidate fixtures, T1 cycle ledger, T0-07 measurement instrumentation.
- **Reverse Q:** compatibility oracle corpus, registry schema and evidence lifecycle.
- **Delivery:** workflow event isolation, same-SHA evidence correlation, dashboard privacy and documentation parity.

Do not run multiple concurrent state-writing sleep workflows against the same state store. Parallelize read-only tests, fixtures and isolated experimental branches; serialize stateful acceptance runs through the existing cognitive concurrency lock.

## Definition of done for each increment

1. Code and a regression that would fail without the fix.
2. Offline tests pass; exact-SHA GitHub Actions result is recorded.
3. Product docs and changelog updated in the same increment; version metadata updated for delivered increments.
4. No protected path, allowlist, Critic threshold, owner authorization rule or autonomy level is relaxed.
5. Readiness report states remaining tasks and registered iterations; undefined inventories remain explicitly unestimated.
6. Failed and skipped checks remain visible; no gate is declared passed from a skipped workflow or a documentation assertion.
