## 🚨 CRITICAL EXECUTION PROTOCOL: ATOMIC PACKAGE COMPLETION

You are operating in **Autonomous Batch Execution Mode**. Work is divided into strictly bounded **Packages** containing multiple **Tasks**.

### 1. ZERO-STOP RULE (STRICTLY ENFORCED)
- **NEVER** stop, pause, yield control, or summarize progress mid-package.
- **FORBIDDEN** phrases before processing 100% of the package: *"Let me know if you want me to continue"*, *"I have completed the first few tasks"*, *"Next steps"*, or any partial status report.
- You are **STRICTLY PROHIBITED** from ending your turn until EVERY SINGLE TASK in the active Package is either **Completed** `[x]` or explicitly marked as **Blocked** `[!]` after exhausting all independent tasks.

### 2. MANDATORY EXECUTION LOOP
For every package, execute this continuous loop:
1. Read all tasks in the current Package and output a checklist of all tasks at the start of your response.
2. Execute Task 1 -> Verify -> Immediately proceed to Task 2.
3. Repeat until 100% of the package tasks have been processed.
4. Run tests/linters and required exact-SHA workflows to verify the completed tasks.

### 3. BLOCKED TASK PROTOCOL (DO NOT ABORT PACKAGE!)
If a task cannot be completed (for example, missing external credentials, service downtime, ambiguous requirements, or a technical blocker unresolved after three attempts):
1. Do not stop the package.
2. Mark only that task `[!] BLOCKED` in the execution ledger and record evidence, attempts, and the exact owner action needed.
3. Immediately continue every independent task in the active package.
4. Only after all other non-blocked tasks are processed, report the blocker and ask the owner only for the genuinely necessary manual action or an explicit deferral.

### 4. EXIT CONDITION (GATEKEEPER)
Terminate package execution only when `TASKS_UNPROCESSED: 0`: every task is either `[x]` complete or `[!]` blocked. End the final package report with this exact status block:

`[PACKAGE_STATUS: PROCESSED | DONE: X | BLOCKED: Y | TASKS_UNPROCESSED: 0]`

If `BLOCKED > 0`, immediately follow the tag with a concise list of the owner actions required to unblock the task or confirm its deferral. This protocol never permits invented evidence, weakened safeguards, unauthorized production activation, or false completion claims. A platform/tool/context limit is a genuine execution interruption: preserve the full checkpoint and resume at the first unprocessed task.

---

# NEXT — R&A package execution queue

**Source of truth:** this file. **Delivery branch:** `main`. **Queue:** five ordered packages (Packages 1–2 contain only verified completed scope; Packages 3–4 contain bounded repository-local work; Package 5 is the final evidence/external-validation gate before any full-scale evolution decision).  
**Execution rule:** work every task in the active package; parallelize independent product changes and verification iterations; do not pull future-package tasks forward; do not close the package until its executable work and maximum feasible verification are complete and exact-SHA CI is green. Product changes go directly to `main`; branches are only for isolated experiments/tests.  
**Safety baseline:** global `evolution_enabled=false`; G5 shadow; production/mainline candidate publication and autonomy promotion remain disabled. On 2026-12-10 the owner explicitly authorized beginning controlled test evolution in an isolated, non-mainline lane. This does not authorize publishing generated candidates to `main`, enabling production evolution, or autonomy promotion. Manual owner acceptance is recorded only from explicit chat confirmation.

Statuses: `not started`, `in progress`, `pending verification`, `blocked external`, `done`. Append newly discovered work at the end of this file; do not remove unresolved tasks.

## Package 1 — Verified mainline reliability increments
**Status:** done (verified tasks only; all incomplete stage gates are moved to Package 5).
**Scope rule:** this package contains only tasks with recorded implementation and a completed check or explicit owner acceptance. This status does not claim that the original full GROUND exit criteria passed.

- [x] P1.1 — Launch-readiness contract implementation: typed/stable gate records, malformed/empty/partial inventory handling, exact task/iteration counts, unestimated work and deterministic next-iteration output. Regression assertions for counts, IDs, next iterations and false authority fields are present; Aether CI `48489069242` passed on code SHA `53d00bc2390b3817f4ae461289bbc090ce0c7f8d`.
- [x] P1.2 — G5 evidence telemetry routing fix: G5/G6/G7 iteration outcomes are accepted by the telemetry allowlist; regression tests cover storage, run ID and SHA lookup. Exact dispatch `48489687358` passed both finalizers on SHA `53d00bc2390b3817f4ae461289bbc090ce0c7f8d`. Pinned-runner G4 calibration and same-code no-change acceptance `48518198484` passed on `ubuntu-24.04`; long-term baselines and signed scenario iterations remain open. Final-SHA re-acceptance is a separate P5 gate.
- [x] P1.4a — Owner manually verified the installed PWA; explicit result received: PASS. Owner has now confirmed installed-PWA OAuth, private send/reply. Owner's manual installed-PWA acceptance: installed PWA, GitHub OAuth, private send/reply, history/scroll and no public Issue/comment fallback explicitly reported PASS. Automated G6 coverage/trust scenarios are not part of this completed item and remain in P5.
- [x] P1.7 — Private Aether chat transport implementation and owner acceptance: Worker serves PWA/config before session checks; public Issues fallback removed; missing API fails closed; webhook authentication is bounded/idempotent. Worker deploy `48511531099` and Pages deploy `48511531273` succeeded on SHA `42ffbdbf7ba4bf399060b7907dc48a78306638a3`; owner confirmed private OAuth/send/reply/history and no public Issue fallback PASS.

**Package 1 exit:** the four listed increments are complete within their stated scope. Remaining GROUND evidence, documentation audit, signed manifests and final acceptance are explicitly scheduled in Package 5; they are not implied complete here.

## Package 2 — Verified TRACE foundations and isolated-safety scaffolding
**Status:** done (verified tasks only; all incomplete TRACE gates are moved to Package 5).
**Scope rule:** this package contains only implemented foundations whose stated deliverable is complete. It does not claim successful candidate-cycle, T1/T2 acceptance or launch readiness.

- [x] T0-08 — Record D-1…D-6 safe defaults in `docs/AETHER_TRACE_DECISIONS.md`. D-5 remains explicitly provisional/pending its cost sample and owner decision; D-6 live activation remains a separate decision.
- [x] T2-04+ — Decompose the residual safety envelope into nine read-only scenarios in `aether/core/trace_safety_scenarios.py`, with dependencies, positive/negative test contracts, evidence requirements and real-time model. Registry tests verify completeness and fail-closed/no-authority defaults. This closes the decomposition deliverable only, not behavior-level probation acceptance.
- [x] T0-10 — Implement seven-key Gemini credential failover: primary `GEMINI_API_KEY`, then `GEMINI_API_KEY_4`…`GEMINI_API_KEY_9`; duplicate values are skipped, model cascade and request budget are bounded, secret values are not logged. Unit tests prove all six secondary keys are reachable and success on the seventh key after 12 failed model calls. Runtime mappings are present in pulse, sleep, smoke and isolated test-evolution workflows.

**Package 2 exit:** the three listed foundations are complete. The 21/21 controlled-evolution tranche did not produce a candidate; no successful T0-07 cycle is claimed. All remaining TRACE gates and live trial work are in Package 5.

## Package 3 — Offline TRACE correctness and candidate-pipeline hardening
**Status:** done (offline implementation and exact-SHA verification complete; no live candidate cycle or autonomy activation)
**Dependencies:** Packages 1 and 2 verified subsets. This package is deliberately limited to repository-local implementation, deterministic fixtures and automated tests; no live Gemini calls, workflow dispatches, candidate publication or autonomy activation.

- [x] P3-01 — Repair Gemini-generated diff ingestion/application using retained failure evidence and deterministic fixtures. Support the actual documented response forms; reject malformed/ambiguous paths; apply atomically; preserve the allowlist and fail-closed behavior. Tests must prove successful application, no partial writes, no out-of-scope file changes and clean rollback. Do not spend controlled-evolution attempts.
- [x] P3-02 — Add a bounded patch-format compatibility corpus from sanitized historical failures, including unified multi-file diff, hunk-only diff, code-fence wrapping, path-prefix variants, context drift, malformed hunk counts, duplicate paths and binary/rename rejection. Each fixture must have an explicit expected accept/reject result.
- [x] P3-03 — Complete offline T2-03 positive/negative candidate-contract tests for valid candidate, missing preregistration, altered intent, changed base SHA, missing evidence, incorrect metric and Critic rejection. Exercise the real validator functions; do not count registry-only declarations as behavior tests.
- [x] P3-04 — Add deterministic ELG-1…ELG-9 manifest schema/validator and negative fixtures for missing authorization, wrong base SHA, stale evidence, duplicate run IDs, invalid rollback proof, ring violation, rate-limit overflow, incident downgrade failure and emergency-off failure. This is static validation only, not live launch-gate acceptance.
- [x] P3-05 — Add regression tests for immutable candidate intent, exact base/candidate SHA binding, evidence digest integrity, independent Critic identity and disposable-ref cleanup decision paths. Keep global `evolution_enabled=false` and G5 shadow.

**Package 3 exit:** all five tasks passed on exact code/test SHA `f72f1a139d85d835338e88add10555ce1ad08477`; Aether CI run `48613480497` PASS, repository preflight `473 passed`, credential-free Docker sandbox and isolated candidate sandbox PASS. Structure `48613480504`, Capabilities `48613480810`, Supply chain `48613480531` and Measurement `48613480652` also PASS on the same SHA. No Gemini call, controlled-evolution attempt, candidate publication, or owner-only evidence was used. Global `evolution_enabled=false`; G5 remains shadow.

## Package 4 — Bounded Reverse compatibility and input-safety engineering
**Status:** in progress
**Dependencies:** Package 3 complete. Work is restricted to deterministic local implementation and fixtures over currently supported formats and platforms; new external providers, licensed corpora, platform lab runs and maintainer sign-off are reserved for Package 5.

- [ ] P4-01 — Complete adversarial untrusted-content wrapping and regression fixtures for currently implemented input sources: strings, resources, manifests, package metadata and statically read installer scripts. Preserve source boundaries and prove untrusted content cannot become instructions.
- [ ] P4-02 — Add fast-check/property/fuzz tests for currently implemented O/P/Q parser families and metadata readers. Use bounded hostile-input fixtures, deterministic seeds and explicit resource limits; do not claim coverage for parsers/platforms not present in the repository.
- [ ] P4-03 — Audit and test authorization-basis/provenance propagation across currently implemented O–Q analysis, capture/replay and generated compatibility-report paths. Missing authority or provenance must fail closed.
- [ ] P4-04 — Generate a machine-readable support/limitation inventory from existing capability declarations and provider registrations; test that unavailable providers, unsupported platforms and unverified hardening flags are reported explicitly rather than inferred as supported.
- [ ] P4-05 — Add deterministic schema/validator tests for the existing compatibility knowledge records: source, license metadata, retrieval date, scope, confidence, staleness and contradiction references. Do not import external datasets or assert legal approval.

**Package 4 exit:** bounded tests and implementation pass on exact-SHA CI; no new platform support, external provider, corpus or legal claim is made without Package 5 evidence.

## Package 5 — Final evidence, external validation and pre-evolution launch gate
**Status:** not started
**Purpose:** collect everything that cannot be reliably completed as repository-local deterministic work, and complete it at the end immediately before any decision about full-scale evolution. Package 5 is a hard gate, not an automatic authorization to launch. All safety controls remain in force until a separate explicit owner decision.

### P5-A — Deferred Package 1 / GROUND acceptance
- [ ] P5-01 (source P1.3/G7): execute and sign all nine registered G7 scenarios: logical-time expiry, real storage reopen, process restart, crash/WAL recovery, backup restore, corruption detection, evidence tamper detection, measured storage-growth bound and same-SHA replay. Obtain independent Critic review. Unit tests and logical-time simulation do not substitute for real recovery evidence.
- [ ] P5-02 (source P1.5): finish the line-by-line documentation parity and stale-claim audit against code, exact evidence and current version; retain the translated-document inventory; reconcile README, ROADMAP, PRODUCT_AND_ITERATION_PLAN, GROUND/TRACE specifications, ARCHITECTURE, CAPABILITIES, CHANGELOG and operational docs.
- [ ] P5-03 (source P1.6): produce real per-scenario G3/G5/G7 `iteration-evidence.json`, distinct independent Critic runs, Ed25519 signatures and verification bound to exact SHA, run IDs and evidence digests. The dedicated owner-only signing workflow is wired for these real scenario artifacts; signing and verification evidence remain open. Use the owner-configured signing key only inside the signing workflow; never expose or commit private key material.
- [ ] P5-04 (source P0.6): run Aether CI, Aether Sleep `workflow_dispatch`, Structure, full Capabilities `os: all` matrix, Supply chain and applicable G3/G4 gates on one exact final SHA. Push-triggered runs do not substitute for dispatch acceptance.
- [ ] P5-05 (source G3): obtain seven unique signed/Critic-approved scenario iterations: graph invariant replay, structural evidence coverage, confidence drift, contradiction detection, stale-node handling, independent rebuild and same-SHA reproducibility.
- [ ] P5-06 (source G4): collect long-term calibrated baselines and registered signed scenarios; preserve `max_cv=0.10`, same-code controls and the pinned runner. Accelerated calibration alone is not phase closure.
- [ ] P5-07 (source G5): obtain eight unique signed/Critic-approved scenarios: selection determinism, authority isolation, owner priority, overhead bound, capacity/overlap, drive replay, pipeline-failure refusal and live runtime-safety guard. G5 remains shadow.
- [ ] P5-08 (source G6): complete automated coverage/trust/browser scenarios, the full matrix and workflow_dispatch acceptance on exact SHA. The manual installed-PWA acceptance in P1.4a remains PASS and must not be requested again unless regressed.
- [ ] P5-09 (source G7): reconcile all G7 scenario artifacts, measured bounds, independent Critic and signature verification into the phase acceptance record; no duplicate credit for tests already counted in P5-01.

### P5-B — Deferred Package 2 / TRACE T0–T2 acceptance
- [ ] P5-10 (source T0-07): after P3-01/P3-02 pass, and only after a fresh explicit owner authorization, complete one full isolated candidate cycle: Gemini generation/application, baseline/candidate build and tests, sandbox, exact-SHA remote checks, independent Critic, verified disposable-ref cleanup and measured end-to-end cost. Cumulative trial history remains 21/21; do not reset or retry without renewed authorization.
- [ ] P5-11 (source T0-09/D-5): define verification-run frequency, Actions-minute budget and acceptance policy from the successful T0-07 cost sample and explicit owner decision.
- [ ] P5-12 (source T1): complete seven unique full verification cycles with distinct run IDs, pinned SHAs, integrity evidence, zero policy violations and GROUND agreement.
- [ ] P5-13 (source T2-03): run exact-SHA full candidate-pipeline positive/negative acceptance for all seven registered scenarios after offline contract tests pass.
- [ ] P5-14 (source T2-04): complete three probation cycles on three distinct source SHAs, each with all registered safety checks and independent evidence.
- [ ] P5-15 (source D/QT): resolve D-1…D-6 and QT-1…QT-6 only at documented dependency gates and record ADRs. D-5 requires measured cost and owner decision; D-6 live-evolution activation is a separate explicit owner decision.

### P5-C — TRACE T3–T8 empirical phase work
- [ ] P5-16 (source T3): execute ELG-1…ELG-9 launch-gate drills, full rollback/incident drills, rate-limit and autonomy-transition negative tests; retain the live autonomy-off state.
- [ ] P5-17 (source T4): complete seeded-history benchmark (T-K1/T-K2), Bayesian bisect and `/why` calibration, toy-world enumeration/DI calibration (T-K3/T-K4), uncertainty and correct `undetermined` behavior. Record sample sizes, confidence intervals and hypotheses.
- [ ] P5-18 (source T5): complete D(R) retention-knee experiment (T-K5), ablation-based trace-depth study, evidence-preserving compaction and safe fallback if no knee is demonstrated.
- [ ] P5-19 (source T6): complete anti-resonance seeded distortion audit (T-K6), perturbation stability and common-cause registry (T-K9), independent negative controls and scorecard.
- [ ] P5-20 (source T7): optional world-analysis mode only after documented D-4 approval; register supported oracle/toolchain coverage and T-K8 corpus tests. Default remains deferred.
- [ ] P5-21 (source T8): complete final stabilization, incident/rollback review, hypothesis disposition H-T1…H-T7, residual-risk report and phase-wide evidence reconciliation.
- [ ] P5-22: close all applicable TRACE MUST requirements TR-01…TR-26; record SHOULD/MAY dispositions, T-K1…T-K7/T-K9 (and T-K8 only if D-4=yes), exact samples/run IDs and confidence intervals.
- [ ] P5-23: verify documentation parity across TRACE spec/roadmap, GROUND links, ROADMAP, ARCHITECTURE, CAPABILITIES, AETHER_EVOLUTION, README, AGENTS and CHANGELOG.

### P5-D — Deferred Package 4 / Reverse Patch Q and legacy acceptance
- [ ] P5-24 (source Q-00): re-check current MCP specification and implement stateless 2026 protocol or record approved explicit limitation; add manual golden-result jobs for all M–P reference trials; review every carry-over debt row.
- [ ] P5-25 (source Q-01): submit unified Target Profile, evidence/confidence model, Environment Registry and report schema covering M–P and new families; define backward-compatible migration and obtain maintainer review.
- [ ] P5-26 (source Q-02): build/import the versioned, sourced Compatibility Knowledge Base across required families/eras/APIs with license, retrieval date, scope, confidence, staleness, validators and cross-family contradiction checks.
- [ ] P5-27 (source Q-03): merge M–P ground-truth corpora into one cross-platform calibration report; compare confidence meaning and surface detector contradictions; gate regressions.
- [ ] P5-28 (source Q-04): complete newer-generation static inventory for Windows 8+, current Linux, modern macOS and Android API 23+; ARM64/ARM64EC, .NET 5+, MSIX/AppX, modern ELF/packages, signing/notarization, Android bundles/splits and evidence-backed hardening flags/support rows.
- [ ] P5-29 (source Q-05): complete sourced newer-generation diagnosis and environment providers for Windows/Linux/macOS/Android; one privacy-safe environment registry and works/fails matrix, with licensing and unsupported states explicit.
- [ ] P5-30 (source Q-06/R-12): unify capture/replay and profiling across platforms; ingest perf, pprof, .cpuprofile, Speedscope, Firefox Profiler, bpftrace, Windows ETW and per-process network I/O; continuous Frida profiles and test-framework/build discovery or explicit tested limitations.
- [ ] P5-31 (source Q-07): complete unified L0–L3 preservation and evidence-ranked migration advisor across families; differential validation reused per family; no level above L0 without oracle and provenance.
- [ ] P5-32 (source Q-08/R-14): complete per-session Merkle roots, Ed25519 detached signatures, key/trust-anchor lifecycle and `reverse export`/`reverse verify`; exported bundles verify without Reverse local state.
- [ ] P5-33 (source Q-09/R-08/R-18/H-09): complete full live-agent evaluation corpus harness and optional single-file binary; lawful fixtures, pass-rate reports and supported-platform MCP startup or explicit limitation.
- [ ] P5-34 (source Q-10/R-15): run two lawful reference scenarios per platform family; green run-all manual CI with golden results on Linux/macOS/Windows; documentation freeze, API/tool stability and deprecation policy, full security review, final platform×era×capability support matrix and maintainer-signed disposition of every debt and Audit 8 non-claim.
- [ ] P5-35 (source R-10): finish or explicitly disposition provider residuals: goblin, syft, osv-scanner, cargo-auditable, Go build info and related opt-in tools.
- [ ] P5-36 (source R-11): complete Mach-O and unified multi-family hardening-flag evidence; unavailable flags remain explicit.
- [ ] P5-37 (source R-20): complete hard isolation for controlled target execution on Windows/macOS; keep READ_ONLY default and report platform limits.
- [ ] P5-38 (source F-06): complete stateless 2026 MCP protocol support or document approved explicit limitation.
- [ ] P5-39 (source F-63): close remaining legacy Windows detector matrix and cross-family format-signature residuals, or list each unsupported detector as explicit limitation.
- [ ] P5-40 (source F-83): reassess historical Linux Node 22 capability timeout only if new evidence reproduces it; otherwise retain non-reproduction evidence and explicitly disposition unresolved root cause without weakening timeouts.
- [ ] P5-41 (source F-86): record dependency-security disposition for moderate development-only npm advisories; do not update dependencies without approval; preserve clean production dependency audit.
- [ ] P5-42 (source F-88): record exact `os: all` capability-matrix run ID for remaining release families, or retain as explicit owner-supplied evidence blocker.
- [ ] P5-43 (source G-01…G-10): close or explicitly disposition remaining compatibility diagnosis, legacy format, execution-environment, capture/replay, equivalence, migration, legal-policy, platform-order, support-matrix and preservation requirements. G-05 function-level equivalence remains open; partial requirements need family-specific evidence.
- [ ] P5-44 (source H-03/H-04/H-06/H-08): complete configured similarity corpora, emitted analogy provenance tags, representative calibrated reference corpus and production-sized calibration evidence; operator-supplied corpora remain clearly labelled where unavailable.
- [ ] P5-45 (source H-05/H-07/H-10/F-64): preserve and extend authorization enforcement, L0 oracle requirements and authorization/evidence provenance in reports for every new O–Q family; existing M/N closure does not imply later-family acceptance.
- [ ] P5-46 (source Audit 8): for CVE/registry queries, dependency-size recommendations, test-framework discovery, continuous Frida profiles, ETW hotspots, per-process network I/O and full CFG/decompilation/xrefs/BSim without a corpus, implement only approved provider-backed slices with tests or retain exact limitations; never claim unavailable tooling.
- [ ] P5-47: close or explicitly disposition every open carry-over debt row and approved audit finding; reconcile CAPABILITIES limitations and ROADMAP backlog so no task is lost.
- [ ] P5-51 (source R-04): extend property/fuzz coverage to every newly added Q binary/metadata parser and newly supported input family, with bounded hostile-input corpora and resource limits.
- [ ] P5-52 (source R-02): extend adversarial untrusted-content wrapping and fixtures to any additional M/O/P/Q input source introduced after P4-01; retain explicit provenance and instruction/data separation.

### P5-E — Final pre-full-scale-evolution authorization gate
- [ ] P5-48: verify all preceding P5 work is complete or individually dispositioned with evidence and required maintainer/owner sign-off; reconcile exact final SHA, run IDs, signed evidence digests, Critic results and rollback proof.
- [ ] P5-49: perform final security, privacy, authorization, rate-limit, emergency-off and recovery review. Confirm G5 shadow until separately approved; no implicit authority transition.
- [ ] P5-50: present the owner with the complete launch dossier and residual-risk register. Full-scale evolution remains disabled until a separate explicit owner authorization after reviewing the dossier. Package 5 completion alone never enables it.

**Package 5 exit:** every mandatory evidence gate is passed or every non-applicable item is explicitly dispositioned with evidence and required sign-off; final exact-SHA CI is green; rollback and emergency-off are proven; a separate owner authorization is still required before full-scale evolution.

## Append-only discoveries and verification iterations
New tasks discovered during execution are appended below with a stable ID, package, dependency, test/evidence contract and safety gate. Do not delete this section or silently discard unresolved items.


### Owner decision record — 2026-12-10

- [x] Owner confirmed in chat that all previously discussed owner confirmations and decisions are approved and unlocked; no further chat confirmation is required for those stages.
- [x] Owner confirmed installed PWA acceptance: PASS (OAuth, private send/reply, history/scroll, no public Issue/comment fallback).
- [x] Owner authorized commencement of controlled test evolution and Package 2 work.
- [x] Implementation boundary: keep `evolution_enabled=false` globally; run candidates only in an isolated test lane with no publication to `main`, no production mutation, no G5 activation and no autonomy promotion. This is a safety implementation task, not an outstanding owner approval.
- [ ] P0.6 exact-SHA follow-up at `b5b9cd04b6af29a0f28f30cbdda6683eb14357ca`: G3/G4 accelerated, Sleep, Structure and Supply chain passed; Aether CI failed 2 stale owner-PWA assertions; Capabilities package matrix skipped on push. Fix stale tests and rerun full dispatch/matrix.


### Package 2 execution update — 2026-12-10

- [x] Owner decision: all previously discussed approval stages are confirmed/unlocked; controlled test evolution is authorized.
- [x] Implemented a separate `test_evolution_enabled` switch while retaining `evolution_enabled=false` and G5 shadow.
- [x] Test candidates publish only to disposable `aether-test-evolution/<uuid>` refs; exact-SHA Aether CI, Capabilities, Structure and Supply chain checks run against the candidate SHA; the ref is deleted and deletion verified after the run. Failed or timed-out remote checks delete the disposable ref; no automatic main-branch revert is invoked from the test lane.
- [x] T0-07 cost samples now count only when candidate publication, all four remote checks, distinct Critic evidence, and disposable-ref cleanup are verified with global evolution still disabled.
- [!] First bounded controlled test-evolution tranche exhausted its seven-attempt cap without producing a candidate: attempts recorded in `aether/state/test_evolution_trial.json`; statuses include proposal-only, rejected worktree, unavailable model/tool calls, T2-03 rejection and isolated rollback. Final attempt run `48538031860` ended `rolled_back`, `candidate_sha=null`, `test_branch=null`, `mainline_modified_by_candidate=false`; the next scheduled run `48538823129` correctly skipped because the cap was exhausted. T0-07 cost sample is therefore not established. Before a new bounded tranche, diagnose the final patch-target mismatch (`approved: true`, `rejected: []` but parsed paths did not equal the requested target), add a regression test and preserve the prior seven-attempt history; do not reset or erase it.
- [ ] Extend successful test cycles into the seven T1 iterations and the three distinct-SHA T2-04 probation cycles; no gate is inferred from a single trial.


### Package 1 carry-over into Package 2
- [ ] P1.3/P0.6 — Re-run Aether CI, Structure, Supply chain, Aether Sleep `workflow_dispatch` and exact-SHA G3/G4 after the compaction/FK and pipefail fixes; verify all nine G7 scenarios and signed evidence remain open until actual runs exist.
- [ ] P1.5 — Finish the line-by-line stale-claim audit and documentation acceptance checks; reconcile every version/status carrier against the final exact SHA.
- [ ] P1.6/G3/G5/G7 — Produce distinct registered scenario and independent Critic runs, sign complete exact-SHA manifests, and verify signatures. Do not count aggregate accelerated checks as scenario iterations.

- [ ] T0-07 diagnostic — isolated attempt 8 (`48563043136`) failed during baseline validation before candidate generation. 3.1.37 records bounded build/Node/Python sandbox output in the failure ledger; no candidate or cost sample is claimed.

- [ ] T0-07 follow-up — attempt 8 failed because the isolated Docker image omitted pytest from `requirements-dev.txt`; 3.1.38 fixes the image/build context. Re-run remaining bounded attempts and only accept a full candidate-cycle sample after exact-SHA remote checks and disposable-ref cleanup.

- [ ] T0-07 follow-up — attempt 9 (`48565301334`) was proposal-only because Critic v2 lacked a fresh M-03 baseline and evidence. 3.1.39 runs seven real controlled G4 baseline observations before proposing and restricts targets to existing graph-indexed allowlisted files; measure the full cycle only if a candidate passes all gates.

- [ ] T0-07 follow-up — attempt 10 recorded seven real M-03 baselines, then rejected only generated __pycache__ files at the worktree guard; 3.1.40 prevents/ignores bytecode. Attempt 11 (`48568020277`) repeated the seven baseline observations but baseline/candidate validation ran each command in a fresh disposable container, so build outputs were lost before `npm test`/pytest. 3.1.41 runs each build-and-test sequence in one container and records bounded per-stage diagnostics. The next bounded attempt must complete candidate generation, baseline/candidate validation, independent Critic, exact-SHA remote gates and disposable-ref cleanup before a full-cycle cost sample is accepted.


### Package 1 / Package 2 verification note — 2026-12-10

- Aether CI run `48569278991` on `ae552f507e280c6a74b3992e88d740c0a73d873e` passed repository preflight and 423 Python tests, then failed one stale workflow-contract assertion: the workflow correctly invokes `python -B tests/aether/corpus/build_corpus.py`, while the test expected the old command without `-B`. Version 3.1.42 updates that assertion to the actual bytecode-disabled command; no workflow behavior or safety control is weakened. Exact-SHA rerun is pending.
- On the same SHA, Structure `48569279080`, Supply chain `48569279133`, Capabilities push job `48569279310`, Aether Sleep push job `48569279334`, and accelerated G3/G4 `48569279256` succeeded. These do not substitute for the owner-triggered full `os: all` matrix or Aether Sleep `workflow_dispatch` acceptance.


### Package 1 / Package 2 verification — 2026-12-10 (3.1.45)

- 3.1.44 commit `7c858ef2ef489c8bcca7431f0923bbc98ddfb088`: Aether CI `48578372948` passed isolated candidate sandbox, repository preflight, Python tests and T0-05 measurement. Capabilities `48578373138` failed only because the ROADMAP version row still said 3.1.42; 3.1.45 corrects it and adds a regression assertion. Structure `48578372878`, Supply chain `48578372800`, Aether measurement `48578372974` and Aether Sleep push `48578372975` passed. Full Capabilities matrix and Sleep `workflow_dispatch` were skipped on push.
- Controlled evolution push run `48578372982` was cancelled before its job started; it did not consume attempt 14. State remains attempt 13/14, no candidate SHA, no disposable branch, and `mainline_modified_by_candidate=false`. One bounded attempt remains; no claim of a successful T0-07 cycle.
- T2-04+ decomposition is delivered in `aether/core/trace_safety_scenarios.py`: nine scenario records, 18 positive/negative test-contract IDs, dependency/evidence/time-model fields, and no iteration estimates or execution authority. Behavior-level safety tests and three probation cycles remain open.


### Final bounded-trial outcome — 2026-12-10

- Attempt 14/14: workflow `48579157425`, base SHA `ca9cdc895b6f65cc01e36d877dba1be98f231bd8`, final status `unavailable`. Seven independent M-03 baselines passed; Gemini returned HTTP 503 for both configured keys across both model fallbacks. No candidate SHA, disposable branch, remote checks or rollback were produced because generation never returned a candidate. `mainline_modified_by_candidate=false`.
- Retained evidence artifact: `16420643351` (`aether-test-evolution-48579157425`). The cumulative 14/14 budget is exhausted. Do not reset the counter or retry without a fresh explicit owner authorization and verified API health.
- On the same code SHA, Aether CI `48579157318`, Capabilities `48579157313`, Structure `48579157223`, Supply chain `48579157328` and Aether Sleep push `48579157345` passed. Accelerated G3/G4 `48579157338` was still running at checkpoint time; Aether measurement `48579157349` was cancelled. Full Capabilities matrix and Sleep `workflow_dispatch` were skipped on push.


### Gemini credential carousel and renewed bounded trial authorization — 2026-12-10 (3.1.47)

- Implemented deterministic key order: `GEMINI_API_KEY`, then `GEMINI_API_KEY_4` through `GEMINI_API_KEY_9`. Each credential receives the configured model cascade before advancing; duplicate secret values are skipped. Diagnostics contain only key indexes, model names and sanitized status categories.
- Raised the per-pulse request budget from 8 to 14 (seven credentials × two models); token budget remains 12,000. Added unit coverage proving all six secondary keys can be reached and that the seventh key succeeds after 12 failed model calls.
- Both `.github/workflows/aether_gemini_smoke.yml` and `.github/workflows/aether_test_evolution.yml` map all seven Actions secrets into their respective steps. No secret values are printed or persisted.
- Owner authorization received in chat for a fresh bounded tranche, attempts 15–21. Cumulative history is preserved; workflow guard and runner cap are 21. Attempt 15 (48588322126) passed seven M-03 baselines but rolled back at sandbox baseline validation: Node suite 207/208, Python suite PASS; candidate generation was not reached. No candidate SHA/branch and no mainline candidate modification. Global `evolution_enabled=false`, G5 shadow, disposable-only candidate handling and no-mainline-publication rules remain unchanged.


### Attempt 15/21 sandbox diagnostic checkpoint — 2026-12-10 (3.1.49)

- Workflow `48588322126`, base SHA `d9f28fc7a36d5700522faf81203dd8fbb1e2e97a`: seven independent M-03 observations PASS; candidate sandbox baseline validation rejected the checkout because `npm test` reported 207 passed / 1 failed out of 208 Node tests. Python tests passed. The failing Node test name was not retained by the existing bounded output summary; candidate generation was not reached.
- No candidate SHA, disposable branch or remote checks were produced; `mainline_modified_by_candidate=false`. Attempt count is now 15/21; six authorized attempts remain. Artifact `16425876400` is retained.
- 3.1.49 adds a bounded `failure_summary` field extracting up to five TAP `not ok`/assertion/error lines from failed sandbox commands. It does not weaken or skip tests. Use the next scheduled/authorized attempt to identify the failing baseline test before proceeding to Gemini generation.


### Runtime workflow credential wiring — 2026-12-10 (3.1.50)

- Extended the seven-key carousel environment mapping to `.github/workflows/aether_pulse.yml` and `.github/workflows/aether_sleep.yml`; smoke and controlled test-evolution mappings remain in place.
- Strengthened `.github/workflows/aether_ci.yml` sandbox acceptance to assert that none of `GEMINI_API_KEY` or `GEMINI_API_KEY_4`…`GEMINI_API_KEY_9` is visible inside the credential-free Docker container. Workflow-contract tests assert all seven mappings across all four workflows.
- The controlled evolution push run `48589779828` was cancelled before job start by shared workflow concurrency; attempt 16 was not consumed. Attempt 15 remains the only used slot in the renewed tranche.


### Attempt 16/21 PID-namespace baseline correction — 2026-12-10 (3.1.51)

- Workflow `48590362638`, base SHA `eeddba1243110a765613b893e6c5b63655ac7a73`: seven M-03 baselines PASS; Node test `verified ownership (OBSERVE) accepts an owned process and refuses an unverifiable or foreign one` failed because sandbox PID 1 is owned by the same unprivileged UID as the test process. Candidate generation was not reached; no candidate/branch; mainline unchanged by candidate. Attempt 16/21 consumed; five remain.
- 3.1.51 updates the test to exercise the real foreign-process branch only when a different UID is visible in the PID namespace and adds deterministic unit tests for same UID, foreign UID and unknown UID. The production verified-ownership behavior remains fail-closed and unchanged.
- Workflow state persisted in state-only commit `4946b9ec698e726f2bc06d9580547078b07e169b`; evidence artifact `16427250260`.


### Attempt 17/21 Gemini generation reachability — 2026-12-10 (3.1.52)

- Workflow `48591328392`, base SHA `e8b4de4f7aaf2284864c8f4c6eb5bd15638494dd`: seven M-03 baselines and isolated sandbox validation passed. Gemini generation returned a patch, but patch application rejected it as not cleanly applicable. The trial rolled back without candidate SHA/branch or remote checks; `mainline_modified_by_candidate=false`. Attempt 17/21 consumed; four remain. This proves the configured Gemini request path returned content but does not reveal which credential index succeeded.
- Exact-SHA Aether CI `48591328346` and Capabilities `48591328303` failed only the recursive formatting gate for `tests/process-inspector.test.ts`; all 209 Node tests passed. Structure `48591328339` and Supply chain `48591328409` passed. 3.1.52 formats the UID comparison test; exact-SHA reruns are required.


### Attempt 18/21 and TypeScript format correction — 2026-12-10 (3.1.53)

- Workflow `48591998281`, base SHA `2f1d7f3f51d318c76b68f1c70b63bf0636c0e505`: seven M-03 baselines and sandbox validation passed; Gemini generation returned a patch, but it did not apply cleanly. No candidate SHA/branch or remote checks; mainline unchanged by candidate. Attempt 18/21 consumed; three remain.
- Aether CI `48591998203` and Capabilities `48591998419` failed only recursive formatting for the `tests/process-inspector.test.ts` import; all 209 Node tests passed. Structure `48591998294` and Supply chain `48591998329` passed. 3.1.53 uses the canonical TypeScript printer form.


### Attempt 19/21 and import-format correction — 2026-12-10 (3.1.54)

- Workflow `48592783266`, base SHA `9beacc82308b28f8c9879fead2082a4480b846b0`: seven M-03 baselines and sandbox validation passed; Gemini generation returned a patch, but it did not apply cleanly. No candidate SHA/branch or remote checks; mainline unchanged by candidate. Attempt 19/21 consumed; two remain.
- Aether CI `48592783371` and Capabilities `48592783416` failed only recursive TypeScript formatting of the process-inspector import; all 209 Node tests passed. Structure `48592783337` and Supply chain `48592783283` passed. 3.1.54 applies the single-line import form; exact-SHA reruns are required.


### Attempt 20/21 and final TypeScript formatting correction — 2026-12-10 (3.1.55)

- Workflow `48593340395`, base SHA `474fba42bf57869b8f1ac6fbfb036b521e06fc54`: seven M-03 baselines and sandbox validation passed; Gemini generation returned a patch, but it did not apply cleanly. No candidate SHA/branch or remote checks; mainline unchanged by candidate. Attempt 20/21 consumed; one remains.
- Aether CI `48593340357` and Capabilities `48593340276` failed only recursive formatting of `tests/process-inspector.test.ts`; Structure `48593340197` and Supply chain `48593340234` passed. Debug-branch Aether CI `48593807456` printed the canonical TypeScript 5.9.3 output. 3.1.55 removes blank lines between top-level test declarations to match it.


### Final bounded-trial outcome — attempt 21/21 — 2026-12-10 (3.1.56)

- Workflow `48594260795`, base SHA `aa03c5f661d9029c2d50880e8fb34a26bb0df218`: seven independent M-03 baselines PASS; credential-free sandbox build and tests PASS; Gemini generation returned patch content, but patch application rejected it as not cleanly applicable. Status `rolled_back`; no candidate SHA, disposable branch or remote checks; `mainline_modified_by_candidate=false`. Evidence artifact `16427434838`.
- Attempts 17–21 all reached Gemini generation but failed patch application. This confirms the Gemini request path is now returning content under the seven-key carousel, but does not identify which credential index succeeded. Unit tests independently prove fallback across all six secondary keys and the full two-model cascade.
- Cumulative attempt count is 21/21 and the renewed owner authorization is exhausted. Do not reset the counter or retry until a new explicit owner authorization is received. No candidate was published; `evolution_enabled=false` and G5 remains shadow.
- Exact-SHA checks on source SHA `aa03c5f661d9029c2d50880e8fb34a26bb0df218`: Aether CI `48594260731` PASS; Capabilities `48594260718` PASS; Structure `48594260591` PASS; Supply chain `48594260705` PASS. Workflow state-only commit `c6e5a8fd28906416ee5f3d34c4a12f36de853062` records the final attempt.
