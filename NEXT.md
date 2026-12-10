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

**Source of truth:** this file. **Delivery branch:** `main`. **Queue:** four ordered packages.  
**Execution rule:** work every task in the active package; parallelize independent product changes and verification iterations; do not close the package until its executable work and maximum feasible verification are complete and exact-SHA CI is green. Product changes go directly to `main`; branches are only for isolated experiments/tests.  
**Safety baseline:** global `evolution_enabled=false`; G5 shadow; production/mainline candidate publication and autonomy promotion remain disabled. On 2026-12-10 the owner explicitly authorized beginning controlled test evolution in an isolated, non-mainline lane. This does not authorize publishing generated candidates to `main`, enabling production evolution, or autonomy promotion. Manual owner acceptance is recorded only from explicit chat confirmation.

Statuses: `not started`, `in progress`, `pending verification`, `blocked external`, `done`. Append newly discovered work at the end of this file; do not remove unresolved tasks.

## Package 1 — Mainline reliability, GROUND closure and owner readiness
**Status:** blocked external  
**Entry:** mainline repair is landed. The G4 runner is now pinned to `ubuntu-24.04` to remove the moving `ubuntu-latest` image as a measurement confounder; no CV/noise threshold was relaxed. On SHA `6a0ba6bac0731b7eb499422dea9ffa7589bf6bff`, accelerated run `48518198484` passed G3 7/7, calibrated all eight G4 metrics and passed the same-code no-change control (`max_cv=0.10` unchanged). Exact-SHA Aether CI `48518198504` passed 391 tests; Structure `48518198416`, Capabilities default job `48518198328` and Supply chain `48518198509` passed. The Capabilities full matrix and Aether Sleep `workflow_dispatch` acceptance were skipped on the push event and are being triggered separately by the final acceptance commit. Earlier noisy run `48490179256` is superseded for current G4 calibration by the pinned-runner pass. Package 1 still requires signed scenario evidence, automated G6 coverage/trust iterations, exact final-SHA CI and the owner-triggered full matrix/Sleep acceptance; installed-PWA owner acceptance and key configuration are already reported PASS/configured.

### Product and delivery tasks
- [x] P1.1 — Launch-readiness contract: validate typed/stable gate records, malformed/empty/partial inventories, exact task/iteration counts, unestimated work, and deterministic next-iteration output. Regression assertions for counts, IDs, next iterations and false authority fields are added; Aether CI `48489069242` passed on accepted code SHA `53d00bc2390b3817f4ae461289bbc090ce0c7f8d`; final package SHA acceptance remains P0.6.
- [x] P1.2 — G5 evidence pipeline: one report per non-push run, exact run/SHA binding, missing/duplicate report negative cases, upstream-failure refusal, and exact-SHA dispatch acceptance. Root cause found in exact dispatch: `reflect()` routed `g5_codelet_shadow_iteration_report` to `reflections` because the outcome was missing from `TELEMETRY_OUTCOMES`, while the finalizer queried `telemetry_reports`. Added G5/G6/G7 iteration outcomes to the telemetry allowlist and regression tests for storage, run ID and SHA lookup. Finalizer requires exactly one report and exact `repo_sha`; exact dispatch `48489687358` passed both finalizers on SHA `53d00bc2390b3817f4ae461289bbc090ce0c7f8d`; re-run on the final package SHA.
- [ ] P1.3 — G7 storage/recovery: verify aggregate-only telemetry, compaction/checkpoint/snapshot/persist ordering, real reopen, process restart, crash/WAL recovery, backup restore, corruption/tamper detection, storage-growth bound and same-SHA replay. Regression coverage is present for byte-integrity, abrupt subprocess WAL recovery, SQLite backup/restore, telemetry persistence, corrupt-database fail-closed behavior, compaction bounds and same-SHA replay logic. Sleep dispatch `48556595912` exposed a missing FK guard: compaction deleted old measurement_runs still referenced by prediction_records.plan_id. 3.1.35 fixes this and adds a regression test. Remaining: exact-SHA CI/Sleep rerun, then execute and sign all nine registered G7 scenarios on real/logical time, capture measured storage-growth bounds and end-to-end evidence-tamper rejection, and obtain independent Critic review.
- [x] P1.4 — G6 owner experience: readiness dashboard privacy/accessibility/browser acceptance harness, correct manual-acceptance disclosure and owner-recorded PWA acceptance. Structural checks and deterministic browser-contract coverage are implemented. Owner manually verified the installed PWA, GitHub OAuth, private send/reply, history/scroll behavior and no public Issue/comment fallback; explicit result received: PASS. Exact-final-SHA CI and remaining G6 evidence scenarios are still separate gates.
- [ ] P1.5 — Documentation parity and English translation: translate every project documentation file (including all Russian GROUND/TRACE plans and journals) into accurate English without changing technical meaning, evidence, identifiers, or status; reconcile ROADMAP, PRODUCT_AND_ITERATION_PLAN, GROUND/TRACE roadmaps, ARCHITECTURE, CAPABILITIES, README, CHANGELOG and operational docs against code and exact run evidence. Package protocol and current delivery state are reconciled in NEXT, PRODUCT_AND_ITERATION_PLAN, ITERATION_READINESS, ROADMAP, CAPABILITIES, README and CHANGELOG; this increment also reconciles SECURITY, AETHER_OPERATIONS, AETHER_ARCHITECTURE, ARCHITECTURE and the GROUND phase journal. English translation completed in this increment: `aether/AETHER.md`, `docs/AETHER_MOTIVATION.md`, `docs/AETHER_TRACE_DECISIONS.md`, `docs/research/AETHER_STATE_ASSESSMENT_2026-12-09_v2.md`, `docs/research/consciousness.md`, `docs/research/consciousness_short.md`, `docs/research/consciousness_opinion.md`, and `docs/research/audit_aether.md`. The remaining stage documents `docs/AETHER_TRACE_SPEC.md`, `docs/AETHER_TRACE_ROADMAP.md`, `docs/AETHER_GROUNDING_SPEC.md`, `docs/AETHER_GROUNDING_ROADMAP.md`, and `docs/research/consciousness_opinion_2.md` have now been translated into English on `main` (translation batch ending at SHA `ef41beca6d8be4913d18491d2d9f1cb94a3a4d18`). The translation inventory is complete for the identified files; the line-by-line stale-claim audit and exact-final-SHA documentation checks remain open.
- [ ] P1.6 — Iteration-manifest integrity: Ed25519 signing/verifying binds gate, scenario, iteration/run IDs, base SHA, evidence IDs/digest, time model and independent Critic result. Added dedicated owner-only signing workflow `.github/workflows/aether_sign_iterations.yml` plus `aether/scripts/sign_iteration_artifact.py`; it accepts only owner-dispatched G3/G5/G7 artifacts from a completed successful main-branch run on the exact current SHA, validates source/run/SHA, scenario IDs, a distinct independent Critic workflow run, time model and unique evidence IDs, checks private/public keypair match, signs and self-verifies before publishing. The owner reports that the Actions secret `AETHER_ITERATION_SIGNING_PRIVATE_KEY` and matching variable `AETHER_ITERATION_TRUSTED_PUBLIC_KEY` have been configured (not independently readable by this integration). Added signer positive/negative tests. Remaining: source workflows must emit real `iteration-evidence.json` artifacts for each registered scenario and distinct Critic runs; run the signing workflow against those artifacts; verify signed manifests in exact-SHA acceptance. Owner authorization is explicitly confirmed in chat; still never set approval fields automatically, commit private key material, or expose it outside the signing step. The owner explicitly confirmed all previously discussed approval gates and unlocked the controlled test-evolution phase in chat on 2026-12-10.
- [ ] P0.6 — Final mainline acceptance: Aether CI, Aether Sleep workflow_dispatch acceptance, Structure, Capabilities full `os: all` matrix, Supply chain and applicable G3/G4 gates green on one exact final SHA. Pinned-runner G3/G4 passed on `6a0ba6b` (`48518198484`); Aether CI passed 391 tests on that earlier SHA (`48518198504`). Aether CI `48526083532` later failed two stale documentation assertions on SHA `b5b9cd04b6af29a0f28f30cbdda6683eb14357ca`; the affected tests were subsequently corrected to reflect the owner-confirmed PWA PASS and current signing workflow, but Aether CI `48553814542` ran on `bf132f20c07c59ef2486976263a288c099123e95` and failed at preflight because Ruff found unused import `verify_prediction_ancestor` in `aether/core/evolution.py`; this is being fixed without weakening lint. On the same SHA, Structure `48553814769` and Supply chain `48553814713` passed; Aether Sleep push run `48553814461` passed its push path but skips dispatch acceptance; accelerated G3/G4 `48553814596` and Capabilities `48553814512` were still running at checkpoint time. Capabilities full `os: all` matrix passed in owner dispatch `48556509806` on SHA `09fbdfcbaa7748b96ee99f89d4743ef50d6ccf66` (Linux/macOS/Windows, Node 22/24 and package jobs). Aether Sleep dispatch `48556595912` failed because compaction deleted a measurement run referenced by prediction_records.plan_id; `tee` also masked the underlying Python failure because the Sleep pipeline lacked `pipefail`. Both defects are fixed in 3.1.33; 3.1.35 additionally fixes the dual-query failure filter and regression fixtures; exact-SHA Aether CI/Sleep reruns remain required.

- [x] P1.7 — Private Aether chat transport: serve the Worker PWA and runtime config before session checks; remove all public GitHub Issues fallbacks from the composer; fail closed when API config is missing; make webhook authentication fail closed, bounded and idempotent. Implemented on `main`; Worker deploy `48511531099` and Pages deploy `48511531273` succeeded on SHA `42ffbdbf7ba4bf399060b7907dc48a78306638a3`. Owner has now confirmed installed-PWA OAuth, private send/reply, history/scroll and no-public-Issue acceptance: PASS. Exact-final-SHA CI remains under P0.6.

### GROUND verification iterations
- [ ] G3 — accelerated runs `48489069225` and `48490179256` passed 7/7 with zero invariant violations; still required: 7 unique signed/critic-approved scenario evidence: graph invariant replay; structural evidence coverage; confidence drift; contradiction detection; stale-node handling; independent rebuild; same-SHA reproducibility.
- [ ] G4 — pinned `ubuntu-24.04` accelerated run `48518198484` passed all eight metric calibrations and the same-code no-change gate; G3 passed 7/7. Thresholds remain `max_cv=0.10`. Keep in progress until long-term baselines and registered signed scenario evidence are complete; this accelerated pass is not phase closure.
- [ ] G5 — exact workflow_dispatch `48489687358` passed both report finalizers after telemetry-routing fix; sleep run `48490837769` also completed its finalizer path on SHA `585d24ae2a1a122ae373b102f65c2dd23bbbc093`; still required: 8 unique scenarios: selection determinism; authority isolation; owner priority; overhead bound; capacity/overlap; drive replay; pipeline-failure refusal; live runtime-safety guard. Keep shadow.
- [x] G6 manual installed-PWA acceptance — owner reported PASS for installed PWA, OAuth, private send/reply, history/scroll and no public Issue/comment fallback. Automated coverage/trust/browser scenarios and exact-SHA acceptance remain tracked independently.
- [ ] G7 — telemetry outcome routing fixed; snapshot non-mutation, WAL crash-recovery, backup/restore and corruption fail-closed tests are present; sleep run `48490837769` completed two same-SHA reproducibility windows. Still required: 9 scenarios: logical-time expiry; real storage reopen; process restart; crash/WAL recovery; backup restore; corruption detection; evidence tamper detection; storage-growth bound; same-SHA replay.

**Package 1 exit:** all executable P1/P0 work and feasible GROUND iterations complete; exact-SHA required CI green; G6 manual acceptance either owner-recorded or explicitly retained as an external blocker (never silently counted).

## Package 2 — TRACE T0–T2 evidence, candidate safety and launch prerequisites
**Status:** in progress  
**Dependencies:** Package 1 product reliability; GROUND evidence remains shadow and independently evaluated. Owner authorization for controlled test evolution was explicitly granted in chat on 2026-12-10; execution must remain isolated from `main` and production authority. The test-evolution workflow records evidence in `aether/state/test_evolution_trial.json` and the Aether ledger. The first bounded tranche exhausted seven attempts without a candidate; 3.1.33 extends the cumulative cap to 14 while preserving prior attempt history and keeping the isolated test lane/global-off guard. Attempt 12 (48575874399) and attempt 13 (48577269883) both completed seven M-03 baselines but rolled back during sandbox baseline validation; 3.1.43/3.1.44 address noexec/GitHub CLI, missing Git metadata and deterministic workflow-run test fixtures. Attempt 14/14 (run 48579157425) returned unavailable after Gemini HTTP 503 on both configured keys and both model fallbacks. The owner subsequently authorized a new bounded tranche of attempts 15–21; the seven-key carousel is implemented in 3.1.47, preserving the first tranche's history.

- [ ] T0-07 — One real end-to-end candidate verification-cycle cost sample, including generation/apply, baseline/candidate build and tests, sandbox, production metrics, Critic, exact-SHA remote checks and rollback evidence. Owner authorization received 2026-12-10. Implemented isolated test mode with disposable `aether-test-evolution/<uuid>` refs, exact-SHA remote checks and verified branch deletion; global `evolution_enabled` stays false. Bounded runner `.github/workflows/aether_test_evolution.yml` preserves attempts 1–14 and now permits only the owner-authorized second tranche through attempt 21. The primary `GEMINI_API_KEY` is followed by `GEMINI_API_KEY_4`…`GEMINI_API_KEY_9`; each key receives the configured model cascade. The 14-request/12,000-token per-pulse limits bound spend. Prior final attempt `48538031860` rolled back with no candidate and no mainline modification. The patch parser binds hunk-only diffs to the prevalidated target path. At the first-tranche checkpoint, the workflow guard capped cumulative attempts at 14; 3.1.47 extends the cap to 21 only after the owner's separate renewal authorization. Attempt 9 (`48565301334`) produced a proposal only: Critic v2 had no fresh M-03 baseline/evidence. 3.1.39 adds seven real controlled G4 baseline observations before proposal generation and restricts target selection to existing graph-indexed allowlisted files. Attempt 8 (`48563043136`) failed during baseline validation. Inspection found the sandbox image installed only runtime `requirements.lock` while the runner executes `pytest`; 3.1.38 adds `requirements-dev.txt` (including pytest) to the image. The next attempt at that historical checkpoint remained bounded by the cumulative 14-attempt cap; the separately authorized 15–21 tranche is recorded below. A successful real candidate cycle and measured end-to-end cost remain pending. Attempt 14 (48579157425) completed seven M-03 baselines but candidate generation returned unavailable: Gemini 503 on both keys and both model fallbacks. Artifact 16420643351 is retained; no candidate or branch was created. The first 14-attempt authorization is exhausted; the owner explicitly authorized attempts 15–21 after adding the six-key fallback carousel.
- [x] T0-08 — Record D-1…D-6 safe defaults in `docs/AETHER_TRACE_DECISIONS.md`. D-5 remains explicitly pending: provisional ceiling 2 controlled runs/week only; final Actions-minute budget and `verification_runs_per_week` require the T0-07 full-cycle sample and explicit owner decision.
- [~] T0-09 — T-K1…T-K9 target values/sample protocols are frozen and the deterministic zero scorecard (`python -m aether.main --mode trace-scorecard`) is implemented with CLI regression coverage; no metric is fabricated. Remaining: define verification-run policy/acceptance contract after the T0-07 full-cycle sample and D-5 owner decision.
- [ ] T1 — 7 unique complete verification cycles, each with distinct run ID, pinned SHA, evidence integrity, zero policy violations and GROUND agreement.
- [~] T2-03 — Seven positive/negative unit scenarios are now mapped to real tests in `aether/core/trace_candidate_scenarios.py` (valid candidate, missing preregistration, altered intent, changed base SHA, missing evidence, incorrect metric, Critic rejection). Exact-SHA full candidate-pipeline acceptance remains pending.
- [ ] T2-04 — 3 complete probation cycles on 3 distinct source SHAs, each with all registered safety checks.
- [x] T2-04+ — Decomposed the residual safety envelope into nine read-only scenarios in `aether/core/trace_safety_scenarios.py`, with explicit dependencies, positive/negative test contracts, evidence requirements and real-time model. Registry tests verify completeness and fail-closed/no-authority defaults. Behavior-level tests and acceptance remain separate T2-04/T3 work; iteration estimates remain unset pending T0-07/D-5.
- [ ] T3 preparation — Register ELG-1…ELG-9 scenario manifests and negative controls; verify owner authorization, rollback, ring guard, rate limits, incident downgrade and emergency-off behavior without enabling evolution.
- [ ] Resolve TRACE owner decisions D-1…D-6 and open questions QT-1…QT-6 only at their documented dependency gates; record decisions as ADRs. D-6 live-evolution activation remains a separate explicit owner decision; the 2026-12-10 authorization covers controlled test evolution only.

**Package 2 exit:** T0/T1/T2 evidence and T3 gate manifests complete; no candidate/live evolution unless all gates pass and a fresh separate owner authorization is present.

## Owner-directed carryover from Packages 1 and 2 — 2026-12-10

The owner directed that work which cannot be completed in this session be transferred into Package 3 rather than represented as complete. This is a scope-transfer instruction, **not evidence that the original Package 1/2 exit gates passed**. Preserve the original task IDs, evidence requirements and safety boundaries. Package 1 and Package 2 remain unclosed until the transferred work is actually completed; no checkbox or status is upgraded by this transfer.

### Transferred Package 1 work (GROUND / mainline acceptance)
- [ ] P3-C1 (source P1.3/G7): execute and sign all nine registered G7 scenarios, including real reopen/restart/WAL recovery/backup restore, corruption and tamper rejection, measured storage-growth bound and same-SHA replay; obtain independent Critic review.
- [ ] P3-C2 (source P1.5): complete line-by-line stale-claim/documentation parity audit against code, exact evidence and current version; retain the translated-document inventory.
- [ ] P3-C3 (source P1.6): produce real per-scenario G3/G5/G7 `iteration-evidence.json`, distinct independent Critic runs, Ed25519 signing and signature verification bound to exact SHA/run IDs/evidence digests.
- [ ] P3-C4 (source P0.6): obtain owner-triggered Aether Sleep `workflow_dispatch` acceptance and full Capabilities `os: all` matrix on one exact final SHA, together with Aether CI, Structure, Supply chain and applicable G3/G4 gates.
- [ ] P3-C5 (source G3): seven unique signed/Critic-approved scenario iterations: graph invariant replay, structural evidence coverage, confidence drift, contradiction detection, stale-node handling, independent rebuild and same-SHA reproducibility.
- [ ] P3-C6 (source G4): long-term calibrated baselines and registered signed scenario evidence; preserve `max_cv=0.10` and same-code controls.
- [ ] P3-C7 (source G5): eight unique signed/Critic-approved scenarios; remain shadow.
- [ ] P3-C8 (source G6): automated coverage/trust scenario evidence and exact-SHA acceptance; manual installed-PWA owner acceptance remains PASS.
- [ ] P3-C9 (source G7): retain the nine scenario requirements in P3-C1; do not count unit tests or logical-time simulation as real recovery evidence.

### Transferred Package 2 work (TRACE T0–T2)
- [ ] P3-C10 (source T0-07): repair and fixture-test Gemini diff application; then, only after a fresh explicit owner authorization, complete one full candidate cycle with exact-SHA remote checks, independent Critic, verified disposable-ref cleanup and measured end-to-end cost. The cumulative 21/21 trial budget remains exhausted; do not reset it.
- [ ] P3-C11 (source T0-09/D-5): define verification-run frequency, Actions-minute budget and acceptance policy from a successful T0-07 cost sample and explicit owner decision.
- [ ] P3-C12 (source T1): seven unique complete verification cycles with distinct run IDs, pinned SHAs, integrity evidence, zero policy violations and GROUND agreement.
- [ ] P3-C13 (source T2-03): exact-SHA full candidate-pipeline positive/negative acceptance for all seven registered scenarios.
- [ ] P3-C14 (source T2-04): three complete probation cycles on three distinct source SHAs, with all registered safety checks.
- [ ] P3-C15 (source T3 preparation): register ELG-1…ELG-9 manifests and negative controls; verify authorization, rollback, ring guard, rate limits, incident downgrade and emergency-off without enabling evolution.
- [ ] P3-C16 (source D/QT): resolve D-1…D-6 and QT-1…QT-6 only at documented dependency gates and record ADRs; D-6 live activation remains a separate explicit owner decision.

### Transfer verification and constraints
- Final source SHA at transfer: `fd22fbf92b000346162dc8a19a39b32bac6d2d9c`.
- Exact-SHA push workflows observed successful on that SHA: Aether CI `48594961915`, Capabilities `48594961902`, Structure `48594962115`, Supply chain `48594961966`. Controlled evolution workflow `48594962183` completed successfully as a workflow, but the trial itself remained `rolled_back` at attempt 21/21; it is not a successful candidate cycle.
- No workflow-dispatch acceptance is claimed from those push runs. No signed scenario manifests or full GROUND/TRACE phase acceptance are inferred.
- The GitHub connector available in this session can inspect and update repository files and inspect workflow runs, but cannot dispatch the required workflow_dispatch jobs or run the repository test suite locally. Those items remain explicit blockers, not silently passed.
- Keep `evolution_enabled=false`, G5 shadow, no candidate publication to `main`, and no autonomy promotion. No new Gemini trial is authorized by this transfer instruction.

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

- [ ] Q-00 / step 0 — Re-check the current MCP specification and implement stateless 2026 protocol or record the explicit decision; add manual golden-result jobs for all M–P reference trials; review every carry-over debt row before Q feature work.
- [ ] Q-01 / step 1 — Submit the unified Target Profile, evidence/confidence model, Environment Registry and report schema covering M–P and new families; define backward-compatible migration; obtain maintainer review before step 3.
- [ ] Q-02 / step 2 — Build the versioned, sourced Compatibility Knowledge Base with source/license/retrieval date/scope/confidence, staleness flags, family/era/API queries, validators and cross-family contradiction checks; import M–P tables without loss.
- [ ] Q-03 / step 3 — Merge M–P ground-truth corpora into one cross-platform calibration report; compare confidence meaning and surface detector contradictions; gate regressions.
- [ ] Q-04 / step 4 — Complete newer-generation static inventory for Windows 8+, current Linux, modern macOS and Android API 23+; ARM64/ARM64EC, .NET 5+, MSIX/AppX, modern ELF/packages, signing/notarization, Android bundles/splits; evidence-backed hardening flags and support rows for every family.
- [ ] Q-05 / step 5 — Complete sourced newer-generation diagnosis and environment providers for Windows/Linux/macOS/Android; one privacy-safe environment registry and works/fails matrix, with licensing and unsupported states explicit.
- [ ] Q-06 / step 6 — Unify capture/replay and profiling scenarios across platforms; ingest perf, pprof, .cpuprofile, Speedscope, Firefox Profiler, bpftrace, Windows ETW and per-process network I/O; continuous Frida profiles and test-framework/build discovery or explicit limitations.
- [ ] Q-07 / step 7 — Complete unified L0–L3 preservation and evidence-ranked migration advisor across families; differential validation reused per family; no level above L0 without oracle and provenance.
- [ ] Q-08 / step 8 — Complete per-session Merkle roots, Ed25519 detached signatures, key/trust-anchor lifecycle, and reverse export/reverse verify; exported bundles verify without Reverse's local state.
- [ ] Q-09 / step 9 — Complete full live-agent evaluation corpus harness and optional single-file binary; lawful fixtures, pass-rate reports, supported-platform MCP startup or explicit limitation.
- [ ] Q-10 / step 10 — Run two lawful reference scenarios per platform family; green run-all manual CI with golden results on Linux/macOS/Windows; documentation freeze, API/tool stability and deprecation policy, full security review, final platform×era×capability support matrix, and maintainer-signed disposition of every debt and Audit 8 non-claim.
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
