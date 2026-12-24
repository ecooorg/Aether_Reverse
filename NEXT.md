# Aether Reverse — NEXT

## 1. Strategic alignment

**Owner decision, four-lane twin trial (2026-12-23).** Reverse and Genesis each work on both `twin_genesis/` and `twin_revers/`. The path from candidate to exam, promotion and rollback is wired and rehearsed (section 9). Live source code remains protected.

- Consolidated cross-project task/status register: [AETHER_EXECUTION_REGISTER.json](https://github.com/ecooorg/Aether/blob/main/AETHER_EXECUTION_REGISTER.json). This is the single ecosystem-wide status view; this file remains the detailed local execution record.

- Cross-project milestone sequence: [AETHER_DEVELOPMENT_ROADMAP.md](https://github.com/ecooorg/Aether/blob/main/AETHER_DEVELOPMENT_ROADMAP.md).
- Ownership and traceability contract: [EXECUTION_ARCHITECTURE.md](https://github.com/ecooorg/Aether/blob/main/docs/EXECUTION_ARCHITECTURE.md).
- Reverse's mission, independent architecture, authority and safety boundaries: this repository's `AGENTS.md`.
- Genesis and Reverse share the objective of developing mechanisms for AI-system self-improvement from different architectural foundations. Reverse's program/code-analysis capabilities are additional properties of its foundation, not a separate strategic mission.
- This file is Reverse's authoritative local execution queue. The central Roadmap defines common milestones; it does not replace package order, task IDs, local status or exact-SHA evidence.
- Work packages remain ordered. Do not begin a later package before the earlier package is accepted.

## 2. Current state

Checked against code and live runs on 2026-12-24. Product release: root VERSION.

- Lab submissions run hourly (`scripts/lab_submit.py`). Reverse remembers what it sent, checks the Lab's published rules first, prefers unsolved tasks, counts answers still waiting for a verdict and forecasts from recent verdicts. `choose_task` and `forecast` are entry points of Lab's evolution exam.
- Two experiments with control arms run inside the submissions: questions about surprising verdicts (`aether/core/questions.py`) and recall of own solutions to similar tasks. Neither has enough verdicts yet: compare the arms at about 50 judged attempts each and record the result either way. The mechanism is described in `docs/AETHER_ARCHITECTURE.md`.
- A promotion of a twin is `pending` until Lab's post-check; `twin-post-check.yml` keeps or undoes it.
- `aether/core/transfer_validation.py` validates transfers and stores decisions in an append-only hash chain in the private directory named by `AETHER_LAB_LEDGER_DIR`.
- `aether/llm/gemini_client.py::generate_routed` and `GeminiRoleAdapter` exist, but `config/model_profiles.json` is deliberately empty, so the router blocks every selection until measured profiles exist.
- `config/agent-contract-manifest.json` defines the role, handoff and lifecycle contract shared with Genesis; it is not an end-to-end integration proof.
- CI lints and type-checks the Python code (`ruff.toml`, `mypy.ini`).
- Exact-SHA workflow verification: evidence is the newest green run on the exact SHA; it is not copied here.

### Current control state

- `aether/config/settings.yaml`: `security.evolution_enabled: false` and `security.test_evolution_enabled: false`.
- `aether/state/autonomy.json`: `level: A2`, `evolution_authority: false`, `published: []`. A2 is runtime autonomy, not self-evolution.
- No `.github/workflows/aether_test_evolution.yml` exists and no current workflow invokes `aether/scripts/run_test_evolution.py`. The retained `aether/state/test_evolution_trial.json` is historical state/evidence, not proof of an active run.
- Cross-Evolution Trial is the only permitted evolution-related activity. Genesis Stage B is NO-GO; Stage B shadow execution and all self-evolution remain disabled.
- End-to-end Cross-Evolution is not qualified: `qualified_72h=false`. A successful candidate-author run is not an accepted patch or a 72-hour green cycle.

### Safety baseline

Keep both evolution flags false. Do not run the legacy test-evolution runner, enable Stage B, promote candidates to `main`, or prune private data. T2-04+ residual safety work is decomposed into nine read-only scenarios; all remain `not_started` with `execution_authorized=false`. The Owner authorized a 500 MiB Aether-data source-payload ceiling; all other fail-closed checks remain. A2 does not override these restrictions. Do not copy private Aether-data contents into public repositories.

## 3. Current development phase

- Package 1 is accepted.
- Package 2 is implemented in part; fresh accepted-round evidence and both-direction receiver post-check evidence remain outstanding.
- Packages 3–6 remain queued behind the ordered package dependencies.
- Both self-evolution flags remain false. The Cross-Evolution Trial is the only permitted evolution-related activity; no live-core or `main` mutation is authorized.
- The current cross-evolution continuity state is not qualified: `qualified_72h=false`.

## 4. Active work packages

### Package 1 — Restore private Lab task and feedback access

**Priority:** P0. **Status:** accepted on exact product SHA `447f1b67a9303333add5cb92c074a116add9d257`; authenticated private checkout and fail-closed regression suite verified.

- [x] A-01: completed in code — both readers use `AETHER_LAB_LEDGER_DIR` mounted from private Aether-data; absent store, path escape and read errors fail closed.
- [x] A-02: completed in workflow configuration — both submission and pulse workflows use the existing `ECOOORG_DATA_TOKEN` secret for sparse, read-only checkout; submission run `51091870112` verified the credential and private mount at source SHA `938fc020b9f5f7e2f81b0676e3f03cc25939decc`.
- [x] A-03: regression tests cover private path resolution, permission denial, missing records, path escape (including symlink escape in both readers) and fail-closed behavior; exact-SHA Aether CI passed in run `51113045764`.

**Acceptance:** no code path requests `Aether_Lab/data/lab-ledger/`; task and feedback reads use the documented private store; exact-SHA CI passes; private content never enters public artifacts.

### Package 2 — Unify the cross-evolution target and receipt contract

**Priority:** P0. **Status:** canonical twin-pair workflows and regression coverage are in place; fresh accepted candidate and both-direction post-check evidence remain pending. Both agents now target only `twin_genesis/` and `twin_revers/`; legacy `arena_target/` workflows are retired. Successful workflow dispatch or a non-empty submission batch is not by itself a receiver-accepted evolution round.

- [x] A-04: Genesis and Reverse twin-pair synchronization workflows maintain isolated `twin_genesis/` and `twin_revers/` copies with source/target manifests; `arena_target/` is retired and must not be recreated.
- [x] A-05: Lab result and post-check reports now carry exact evaluator revision/version; the shared target-tree digest excludes `APPLIED.json` to avoid self-reference.
- [x] A-06: implemented in both receivers — `APPLIED.json` records exact patch and Lab-result SHA-256, baseline/result tree SHA-256, round identity and evaluator provenance; missing provenance and unsafe patch names fail closed.
- [x] A-07: implemented — both receiver workflows attach the independent Lab post-check report and canonical report digest to `APPLIED.json`; Lab's read-only `ops/arena/receipt_continuity.py` verifies target manifests/current tree digests, APPLIED chains, private patch/result hashes, evaluator provenance and post-check digest. Lab Arena run `51117067400` on SHA `9a146e8479d1c9342b3f01c10d046a9862df9946` emitted a GREEN hash-only report (two legacy non-applied Genesis receipts; zero applied receipts). The existing `ops/continuity_monitor.py` continues to verify workflow freshness and 72-hour qualification. Lab CI passed on exact SHA `53b0fee80d43e1831df10569ed280249d1acfff7` (run `51151604493`); fresh accepted-round/both-direction post-check evidence remains pending.

**Acceptance:** both executor lanes resolve the same two canonical twin targets; manifests and any application receipts verify; no legacy `arena_target/` path is used; no live `main` tree is modified.

### Package 3 — Resolve Aether-data capacity and restore readiness

**Priority:** P0. **Status:** capacity configuration implemented; restore rehearsal and final write verification remain open.

- [x] A-08: implemented — Lab `ops/store.py` and Arena result writer, Reverse and Genesis source-tree guards, and Lab/agent size-limit configs now enforce 500 MiB. Do not prune evidence or move private data to public storage.
- [ ] A-09: run and record a full restore rehearsal for Lab/ACE ledgers, Reverse memory, manifests and evidence-chain checkpoints.

**Acceptance:** authorized writes succeed without weakening fail-closed checks; manifests and hash chains verify; a restore rehearsal is reproducible and recorded.

### Package 4 — Restore operational health and qualify 72 hours

**Priority:** P0. **Status:** blocked external; depends on Packages 1–3.

- [ ] A-10: keep the health check of all three repositories free of real problems. The causes found so far are fixed: the ACE loop, the store limit, stale copies of the checker, alerts on expected refusals.
- [ ] A-11: repair the Arena and continuity monitor failures, then run a continuous 72-hour observation window.

**Acceptance:** every check of the Health Check passes in all three repositories; both cross-evolution directions and receipts are verified; continuity report is GREEN with `qualified_72h=true`; no missing artifacts or failed runs during the full window.

### Package 5 — Refresh neutral evaluation and agent-level capability evidence

| Task | Scope | Status |
| --- | --- | --- |
| CG-09 | `aether/core/e4_producer.py` deterministic E4 evidence producer; shadow-only, no publication or execution authority | implemented_shadow_only |
| CG-13 | Host-side TypeScript `tsc --noEmit` gate before sandbox execution, with bounded diagnostics repair | implemented_verified_pending_package_order |
| EV-02 | Admission-prefilter forecast integration; implementation and test evidence not yet independently verified in this ledger | documented_pending_verification |
| EV-03 | E4-measurable target filtering; implementation and test evidence not yet independently verified in this ledger | documented_pending_verification |
| EV-06 | Candidate process/quality evidence attribution; implementation and test evidence not yet independently verified in this ledger | documented_pending_verification |
| EV-07 | Deterministic operation-count evidence; implementation and test evidence not yet independently verified in this ledger | documented_pending_verification |
| EV-08 | E4 baseline operation attribution and candidate filtering; implementation and test evidence not yet independently verified in this ledger | documented_pending_verification |

**Priority:** P1. **Status:** not started.

- [ ] A-12: regenerate the Lab evaluation report against the current Lab code and current evidence; do not present an older snapshot as current.
- [ ] A-13: add agent-level capability evaluation, model-routing coverage, no-silent-downgrade checks and a calibrated Evolution Capability Index. Keep implementation claims evidence-backed in the requirements matrix.

**Acceptance:** a current signed report is reproducible from current evidence; capability comparisons are calibrated and cover the agent, not only candidate code or benchmark outcomes.

### Package 6 — Complete cross-agent transfer and provenance proof

**Priority:** P2. **Status:** not started.

- [ ] Add cross-agent knowledge-transfer validation with provenance-bound inputs, destination-side verification and rollback evidence.
- [ ] Complete lifecycle integration and fair capability comparison; update the requirements matrix only when code and exact-SHA tests demonstrate implementation.

**Acceptance:** transfer tests prove provenance, compatibility, destination behavior and rollback; partial requirements remain explicitly marked partial until proven.

### Execution rules

- Work packages in order from 1 through 6; do not pull future-package tasks forward.
- Do not mark a package complete without code, tests, exact-SHA CI and the required evidence artifacts.
- Keep the Lab neutral: it evaluates and records evidence but does not promote either agent.
- Preserve all private evidence. No cleanup, retention change, cap change or autonomy change without explicit owner authorization.

Historical execution notes moved to private `ecooorg/Aether-data/archive/superseded-docs/Aether_Reverse/NEXT_legacy_2026-12-22.md`.

## 5. Execution backlog

The actionable backlog is the set of task IDs and checkboxes inside Packages 1–6. Preserve existing IDs A-01–A-13, CG-09, CG-13 and EV-02/03/06/07/08. Do not create a second task ledger or duplicate status in technical documents.

## 6. Cross-project dependencies

- **Genesis:** synchronized `twin_genesis/` and `twin_revers/` experimental copies, source/target manifests and receiver-side validation. Keep both evolution mechanisms independent.
- **Lab:** neutral candidate evaluation, evaluator provenance, receipt continuity and independent post-check. Lab has no promotion authority.
- **Aether-data:** private Lab/ACE ledgers, Reverse memory, Arena artifacts, logs and archives. Use documented authenticated mounts only; never copy private contents into public repositories.
- **Aether:** canonical cross-project milestone sequence and shared normative document publication.

## 7. Acceptance criteria

- Each package's explicit acceptance criteria must be met before advancing.
- Implementation, negative behavior, tests, exact-SHA CI and evidence must agree.
- Cross-evolution receipts bind exact source, target, patch, evaluator and post-check digests.
- Receiver application, when separately authorized and implemented, is restricted to isolated `twin_genesis/` and `twin_revers/` copies; no live `main` mutation.
- A 72-hour GREEN qualification requires uninterrupted, fresh, both-direction evidence; a successful component workflow or empty patch set is not qualification.
- Private data remains private and all size/retention guards remain unchanged.

## 8. Risks and blockers

- A full Aether-data restore rehearsal is not recorded.
- The latest previously available Lab evaluation report is stale relative to current Lab code; regenerate from current evidence.
- Fresh accepted candidates and both-direction post-check receipts are outstanding.
- The 72-hour continuity qualification is not met.
- Whole-agent capability evaluation, calibrated ECI and full cross-agent knowledge-transfer proof remain incomplete.
- Keep `evolution_enabled: false` and `test_evolution_enabled: false`; do not run legacy test-evolution, enable Stage B, promote candidates to `main` or prune private data.
- A2 describes runtime autonomy only and grants no self-evolution authority.

## 9. Evidence and verification

- Rehearsal of 2026-12-24: exam runs `51654648507` and `51655566645` (helpful, `IMPROVED`), `51655742287` and `51655885716` (harmful, `NOT_IMPROVED`), `51656383259` (second exam refused); promotion `51656548154`, rollback `51656750678`, promotion again `51656848565`, two refusals `51656588324` and `51656629097`.
- First post-checks, 2026-12-24: `twin_genesis` run `51665653464` passed, but its gain did not repeat clearly (`solving` +0.029, below significance); `twin_revers` run `51666288811` passed and its gain repeated (`choice` +0.053 and +0.061). Undoing a failed post-check is covered by tests, not yet by a live run.
- Run IDs and exact SHAs belong here only when they change an active task's acceptance evidence; do not paste full logs.
- CG-13 (host-side `tsc --noEmit`) passed on source SHA `f559b5cf69ed9951c4df6d8049c1cc76ad6e9dc6`. Keep the task in progress until Package 5 is reached under the required Package 1–4 execution order.
- Earlier run-by-run entries are in private `ecooorg/Aether-data/archive/superseded-docs/Aether_Reverse/NEXT_2026-12-24.md`. They are history, not instructions.

## 10. Next transition

Complete Package 2's remaining fresh accepted-round and both-direction post-check evidence. Do not start Package 3 until Package 2's explicit acceptance criteria are met. Continue only within the existing isolated-target and fail-closed safety boundaries.
