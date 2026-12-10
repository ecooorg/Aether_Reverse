# NEXT — R&A package execution queue

**Source of truth:** this file. **Delivery branch:** `main`. **Queue:** four ordered packages.  
**Execution rule:** work every task in the active package; parallelize independent product changes and verification iterations; do not close the package until its executable work and maximum feasible verification are complete and exact-SHA CI is green. Product changes go directly to `main`; branches are only for isolated experiments/tests.  
**Safety baseline:** `evolution_enabled=false`; G5 shadow; no candidate execution or autonomy promotion without the existing separate owner authorization. Manual owner acceptance is never inferred.

Statuses: `not started`, `in progress`, `pending verification`, `blocked external`, `done`. Append newly discovered work at the end of this file; do not remove unresolved tasks.

## Package 1 — Mainline reliability, GROUND closure and owner readiness
**Status:** in progress  
**Entry:** mainline repair is landed. On baseline SHA `9184199c76d51d52607bf0edbf375653b4cc5647`, Aether CI, Capabilities, Structure and Supply chain passed; accelerated G3/G4 acceptance run `48483579856` passed G3 7/7 with zero invariant violations but failed G4. G4 evidence: M-04 CV 0.167779 (21 samples), M-06 CV 0.137678 (21 samples), both above max_cv 0.10; same-code control therefore not passed. Seeded M-03 positive control correctly detected the injected regression. Do not relax noise thresholds; investigate sample distribution/runner stability and rerun. Package 1 also now includes regression checks for P1.1 counts/authority, P1.2 exact-run G5 finalization, P1.3 read-only G7 snapshots and P1.4 public dashboard accessibility/privacy.

### Product and delivery tasks
- [ ] P1.1 — Launch-readiness contract: validate typed/stable gate records, malformed/empty/partial inventories, exact task/iteration counts, unestimated work, and deterministic next-iteration output. Regression assertions for counts, IDs, next iterations and false authority fields are now added; await exact-SHA Aether CI.
- [ ] P1.2 — G5 evidence pipeline: one report per non-push run, exact run/SHA binding, missing/duplicate report negative cases, upstream-failure refusal, and exact-SHA dispatch acceptance. Finalizer now requires exactly one G5 report for the workflow run and rejects a report whose `repo_sha` differs from `GITHUB_SHA`; the producer stamps the exact SHA. Regression tests cover uniqueness, missing-report refusal, push exclusion and SHA binding. Full exact-SHA dispatch acceptance remains.
- [ ] P1.3 — G7 storage/recovery: verify aggregate-only telemetry, compaction/checkpoint/snapshot/persist ordering, real reopen, process restart, crash/WAL recovery, backup restore, corruption/tamper detection, storage-growth bound and same-SHA replay. Added database/graph byte-integrity regression proving snapshot collection does not mutate either input, plus real subprocess-exit WAL recovery and SQLite backup/restore integrity tests; process-restart, corruption/tamper, growth and signed same-SHA scenario evidence remain.
- [ ] P1.4 — G6 owner experience: readiness dashboard privacy/accessibility/browser acceptance harness, correct manual-acceptance disclosure and owner-recorded PWA acceptance. Added structural checks plus a deterministic browser-contract harness with mocked GitHub sources, malicious roadmap text, refresh behavior and private-state request denial; owner-recorded installed-PWA acceptance remains an external blocker.
- [ ] P1.5 — Documentation parity: reconcile ROADMAP, PRODUCT_AND_ITERATION_PLAN, GROUND/TRACE roadmaps, ARCHITECTURE, CAPABILITIES, README, CHANGELOG and operational docs against code and exact run evidence. AGENTS, NEXT, PRODUCT_AND_ITERATION_PLAN, ITERATION_READINESS, ROADMAP, CAPABILITIES, README and CHANGELOG now describe the package protocol; remaining stage/architecture/operations reconciliation and CI validation remain.
- [ ] P0.6 — Final mainline acceptance: Aether CI, Aether Sleep/dispatch acceptance, Structure, Capabilities, Supply chain and applicable G3/G4 measurement gates green on one exact final SHA. Investigate accelerated G3/G4 run 48483579856; do not count failed or skipped checks.

### GROUND verification iterations
- [ ] G3 — 7 unique signed/critic-approved scenarios: graph invariant replay; structural evidence coverage; confidence drift; contradiction detection; stale-node handling; independent rebuild; same-SHA reproducibility.
- [ ] G4 — Decompose every metric in `aether/config/metrics.yaml`; meet each registry `min_runs`, same-code controls and noise constraints; register scenarios before assigning an iteration total. Re-run accelerated G4 controls after diagnosing run 48483579856.
- [ ] G5 — 8 unique scenarios: selection determinism; authority isolation; owner priority; overhead bound; capacity/overlap; drive replay; pipeline-failure refusal; live runtime-safety guard. Keep shadow.
- [ ] G6 — 1 manual installed-PWA owner acceptance plus automated coverage/trust/browser scenarios. External owner action required for the manual record.
- [ ] G7 — 9 scenarios: logical-time expiry; real storage reopen; process restart; crash/WAL recovery; backup restore; corruption detection; evidence tamper detection; storage-growth bound; same-SHA replay.

**Package 1 exit:** all executable P1/P0 work and feasible GROUND iterations complete; exact-SHA required CI green; G6 manual acceptance either owner-recorded or explicitly retained as an external blocker (never silently counted).

## Package 2 — TRACE T0–T2 evidence, candidate safety and launch prerequisites
**Status:** not started  
**Dependencies:** Package 1 product reliability; GROUND evidence remains shadow and independently evaluated.

- [ ] T0-07 — One real end-to-end candidate verification-cycle cost sample, including generation/apply, baseline/candidate build and tests, sandbox, production metrics, Critic, exact-SHA remote checks and rollback evidence. Requires a separately authorized controlled trial; do not enable evolution to create the sample.
- [ ] T0-08 — Define budget scenarios and record the owner budget decision using the T0-07 measured sample; no guessed runner budget.
- [ ] T0-09 — Define verification-run policy scenarios and acceptance contract from measured cost and safety requirements.
- [ ] T1 — 7 unique complete verification cycles, each with distinct run ID, pinned SHA, evidence integrity, zero policy violations and GROUND agreement.
- [ ] T2-03 — 7 positive/negative candidate scenarios: valid candidate; missing preregistration; altered intent; changed base SHA; missing evidence; incorrect metric; independent Critic rejection. Exercise exact-candidate pipeline and fail-closed outcomes.
- [ ] T2-04 — 3 complete probation cycles on 3 distinct source SHAs, each with all registered safety checks.
- [ ] T2-04+ — Decompose residual safety-envelope tasks into registered scenarios, dependencies and tests before estimating iterations.
- [ ] T3 preparation — Register ELG-1…ELG-9 scenario manifests and negative controls; verify owner authorization, rollback, ring guard, rate limits, incident downgrade and emergency-off behavior without enabling evolution.
- [ ] Resolve TRACE owner decisions D-1…D-6 and open questions QT-1…QT-6 only at their documented dependency gates; record decisions as ADRs. D-6 live-evolution activation remains a separate explicit owner decision.

**Package 2 exit:** T0/T1/T2 evidence and T3 gate manifests complete; no candidate/live evolution unless all gates pass and a fresh separate owner authorization is present.

## Package 3 — TRACE T3–T8 research, calibration and phase acceptance
**Status:** not started  
**Dependencies:** Package 2 launch prerequisites; each phase remains isolated until its own contract and evidence pass.

- [ ] T3 — Complete Evolution Launch Gates ELG-1…ELG-9, full rollback/incident drills, rate-limit and autonomy-transition negative tests; no automatic promotion.
- [ ] T4 — Complete self-retrodiction: seeded-history benchmark (T-K1/T-K2), Bayesian bisect and `/why` calibration, toy-world enumeration/DI calibration (T-K3/T-K4), uncertainty and correct `undetermined` behavior. Record sample sizes, confidence intervals and hypotheses.
- [ ] T5 — Complete D(R) retention-knee experiment (T-K5), ablation-based trace-depth study, evidence-preserving compaction, and safe fallback if no knee is demonstrated.
- [ ] T6 — Complete anti-resonance seeded distortion audit (T-K6), perturbation stability and common-cause registry (T-K9), independent negative controls and scorecard.
- [ ] T7 — Optional world-analysis mode only after the documented D-4 decision; register supported oracle/toolchain coverage and T-K8 corpus tests. Default remains deferred.
- [ ] T8 — Complete final stabilization, incident/rollback review, hypothesis disposition H-T1…H-T7, residual-risk report and phase-wide evidence reconciliation.
- [ ] Close all applicable TRACE MUST requirements TR-01…TR-26; record SHOULD/MAY dispositions, T-K1…T-K7/T-K9 (and T-K8 only if D-4=yes), exact samples/run IDs and confidence intervals.
- [ ] Verify documentation parity across TRACE spec/roadmap, GROUND links, ROADMAP, ARCHITECTURE, CAPABILITIES, AETHER_EVOLUTION, README, AGENTS and CHANGELOG.
- [ ] Keep live autonomy disabled unless the owner separately authorizes it after all applicable gates; T8 acceptance does not itself grant authority.

**Package 3 exit:** phase-specific MUST criteria and evidence complete; optional work explicitly deferred or accepted; no autonomy escalation by inference.

## Package 4 — Reverse Patch Q residuals, compatibility oracles and legacy debt
**Status:** not started  
**Dependencies:** begin only after Packages 1–3 close; do not pull future-package tasks forward. Preserve the four-package execution order.

- [ ] Q-1 Compatibility Knowledge Base — sourced Windows/Linux/macOS/Android coverage, provenance, contradiction resolution, positive/negative oracle fixtures and calibrated corpus coverage.
- [ ] Q-2 Environment Registry — persistent lifecycle, privacy-safe provenance, image-content provenance, stable schema, unavailable/unsupported disclosure and cross-platform fixtures.
- [ ] Q-3 Evidence integrity lifecycle — Merkle/Ed25519 export and verify commands, key rotation/revocation, trust-anchor lifecycle and hash-chain backward compatibility.
- [ ] Q-4 Unified preservation — L0–L3 aggregation across all compatibility families and oracle versions; weakest-family cap; no AI-only promotion.
- [ ] Q-5 Live-agent harness — deterministic fixture corpus, real-agent evaluation, rights/consent boundaries, no target upload or proprietary binary redistribution.
- [ ] Q-6 Modern platform oracles — register OS/runtime/version scenarios; complete or explicitly limit provider-backed CFG, disassembly, profiling and compatibility claims.
- [ ] R-10 — Finish or explicitly disposition provider residuals: goblin, syft, osv-scanner, cargo-auditable, Go build info and related opt-in tools.
- [ ] R-11 — Complete Mach-O and unified multi-family hardening-flag evidence; keep unavailable flags explicit.
- [ ] R-12 — Add ingestion for perf, pprof, .cpuprofile, Speedscope, Firefox Profiler, bpftrace, ETW and per-process network I/O, or document tested limitations.
- [ ] R-14 — Complete Merkle root, Ed25519 detached signatures and `reverse export`/`reverse verify` lifecycle.
- [ ] R-15 — Complete remaining M/O/P/Q golden-result and manual cross-platform trials; record exact `os: all` run IDs.
- [ ] R-20 — Complete hard isolation for controlled target execution on Windows/macOS; keep READ_ONLY default and report platform limits.
- [ ] F-06 — Complete stateless 2026 MCP protocol support or document the approved explicit limitation.
- [ ] R-08/R-18/H-09 — Complete full live-agent evaluation harness and any approved single-file binary packaging.
- [ ] R-02 — Complete adversarial untrusted-content wrapping and fixtures for every remaining M/O/P/Q input source (strings, resources, manifests, package metadata and statically read installer scripts).
- [ ] R-04 — Complete fast-check/property/fuzz coverage for O/P/Q parser families and all newly added Q binary/metadata parsers; preserve bounded hostile-input fixtures.
- [ ] F-63 — Close the remaining legacy Windows detector matrix and cross-family format-signature residuals, or list each unsupported detector as an explicit limitation.
- [ ] F-64 — Reuse the declared authorization basis and provenance contract for every O–Q analysis, execution, capture/replay and generated compatibility report.
- [ ] G-01…G-10 — Close or explicitly disposition the remaining compatibility diagnosis, legacy format, execution-environment, capture/replay, equivalence, migration, legal-policy, platform-order, support-matrix and preservation requirements. G-05 function-level equivalence remains open; G-01/02/03/04/06/07/09/10 partial scope must have family-specific evidence.
- [ ] H-03/H-04/H-06/H-08 — Complete configured similarity corpora, emitted analogy provenance tags, representative calibrated reference corpus and production-sized calibration evidence; operator-supplied corpora remain clearly labelled where unavailable.
- [ ] H-05/H-07/H-10 — Preserve and extend authorization enforcement, L0 oracle requirements and authorization/evidence provenance in reports for every new O–Q family; existing M/N closure does not imply later-family acceptance.
- [ ] F-83 — Reassess the historical Linux Node 22 capability timeout only if new evidence reproduces it; otherwise retain the non-reproduction evidence and explicitly disposition the unresolved root cause without weakening timeouts.
- [ ] F-86 — Record a dependency-security disposition for the moderate development-only npm advisories; do not update dependencies without approval and preserve the clean production dependency audit.
- [ ] F-88 — Record the exact `os: all` capability-matrix run ID for the remaining release families, or retain it as an explicit owner-supplied evidence blocker.
- [ ] Audit 8 residuals — For CVE/registry queries, dependency-size recommendations, test-framework discovery, continuous Frida profiles, ETW hotspots, per-process network I/O and full CFG/decompilation/xrefs/BSim without a corpus, either implement the approved provider-backed slice with tests or explicitly retain the exact limitation; never claim unavailable tooling.
- [ ] Close or explicitly disposition every open row in the carry-over debt register and every open approved audit finding; reconcile CAPABILITIES limitations and ROADMAP backlog so no task is lost.

**Package 4 exit:** all approved Q/debt items are implemented and verified or individually converted to explicit, evidence-backed limitations with the required owner sign-off; Reverse/Aether CI and full applicable platform matrix green.

---

## Append-only discoveries and verification iterations
New tasks discovered during execution are appended below with a stable ID, package, dependency, test/evidence contract and safety gate. Do not delete this section or silently discard unresolved items.
