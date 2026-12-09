# Execution state

> Durable checkpoint. `docs/ROADMAP.md` is the single source of product and phase status.

**Status: IN_PROGRESS**

## Authorized scope and safety

The owner authorized continuous execution of GROUND and TRACE, safe autonomous intermediate decisions, and the pull-forward of T2-07 into G1-12. Delivery is direct-to-main with exact-SHA CI gates.

This is **not** authorization to enable live evolution. `grounding.enabled: true` is restricted to `mode: shadow`; `evolution_enabled: false`. No model-generated source candidate may be created or applied before G4, T2 and the applicable launch gates. D-6 requires a fresh explicit owner instruction at the final gate.

## Owner decisions confirmed 2026-12-08

- **D-1:** Ring-Change default is `warn`.
- **D-4:** defer optional T7 world mode.
- **D-5:** provisional ceiling of **2 candidate-verification runs/week**. Set the Actions-minutes budget only after T0 measures actual cost; live evolution remains disabled until then.
- **D-6:** no standing or advance activation authorization; require a fresh explicit instruction after ELG-1…ELG-9 and required drills.

## Current state

### GROUND G2/G3/G4 execution checkpoint — 2026-12-08

- G2-04: structural indexer v2 attaches E1 evidence to structural nodes and hyperedges, keys it to content hashes, and has a tested no-op second pass. `repo_inspector` now delegates to the indexer with legacy external-root compatibility.
- G3: nightly cycle indexes the real graph, computes confidence in shadow mode without writing proposed values, checks I-1…I-7, and reports confidence deltas. Calendar soak remains day 1/7. Accelerated G3 run 48108610623 passed 7/7 independent real-graph shadow evaluations: 162/162 structural nodes E1-backed, 390/390 evidence-backed edges, coherence 1.0, zero invariant findings and zero confidence discrepancies; this is not a substitute for seven calendar days.
- G4: M-01 build timing is recorded in Docker; M-02 full test-suite timing on the CI runner; M-03 benchmark and M-07 golden validation in the controlled runner; M-04/M-05/M-06/M-08 from read-only profiles. Run 48108610623 passed accelerated G4 acceptance: 14 controlled-suite repetitions, 14 M-02 test measurements, 21 repetitions each for M-04/M-05/M-06, 20 M-08 samples, five unrecorded warmups per read-only profile, all eight baselines calibrated, and all eight same-code 7+7 controls stable. CVs: M-01 2.96%, M-02 1.69%, M-03 3.55%, M-04 0.60%, M-05 0.77%, M-06 0.59%, M-07 0%, M-08 0%. Seeded M-03 20+20 positive control detected +30.2% regression (not noisy). M-08 uses a normalized semantic digest; M-04 duration measures only the bounded analyzer process. Daily runner 48108610641 recorded M-04/M-05/M-06 and persisted its ledger. Accelerated acceptance state is `PROVISIONALLY_ACCEPTED`; full acceptance awaits calendar soak and long-term baselines; separate evolution/launch gates remain open; thresholds unchanged.
- Seeded regression: real runner 48088689459 executed 20+20 interleaved samples; M-03 median rose from 23.93 ms to 31.65 ms (+32.3%), CV 3.74%/5.06%; detector reported `regression`, not noisy. Artifact 16180466575. Positive-control gate passed; false-positive-rate calibration remains open.
- Exact-SHA acceptance on code SHA `286cd198519191640b1a6a2d3096a449ba968823`: Aether CI 48108610626 (153 Python tests and 193 Node tests passed), Capabilities 48108610755, Structure 48108610573, Supply chain 48108610532, Aether measurement 48108610641, Aether sleep 48108610656 and accelerated G3/G4 48108610623 — all success. Later commits in this documentation checkpoint update records only.
- Safety: `grounding.engine=shadow`; `evolution_enabled=false`; no generated source changes or safety-gate relaxation.

- Product version: **2.0.110** (GROUND G1 milestone **2.1.0** complete).
- GROUND: G0/G1 done; G2 in progress (G2-04 accepted); G3 accelerated real-graph check 7/7 passed; 48h/3 consecutive scheduled-night gate is 0/3 because prior runs were push-triggered; G4 accelerated acceptance `PROVISIONALLY_ACCEPTED`, daily M-01…M-08 sampling active; 48h/3 scheduled-night G3 gate and long-term baselines remain open; seven-day monitoring continues non-blocking. Exact SHA `174b0dd577bd4bccae1fbfe818a7f1432529a1c0`: Aether CI 48087436775, sleep 48087436701, measurement 48087436811 — all success. Graph report: 162/162 structural nodes E1, 390 evidence-backed edges, 0 invariant findings, 0 confidence discrepancies >0.2, 5/5 nightly observations. First quality-gate result is `insufficient_data` across M-01…M-08; it sets `evolution_blocking=true`. Seeded positive control passed, but multi-run baselines and false-positive validation remain pending. State ledger commit after first measurement: `36d67ea4844f78c02c92d1185ea7c887e117eff1`; after seeded run: `0029df474614c7417f91fff7b1cf7c25de58cb5f`. G5/G7 not started; G6-01/02 implemented and verified in shadow (Aether CI 48131918845, 159 tests); G6 remains in progress.
- TRACE: T0 is in progress. T0-01 is verified on exact SHA `06b473aaae187c2b9a6bd5be231ef7956bff2fb0`: Structure 48129577918, Capabilities 48129577973 and Supply chain 48129577905 all succeeded. T0-06 was delivered early with T2-07 in G1-12; path-policy parity checks passed on SHA `cb11d1a9381036a9622d71f29a86ff6e016aa28` (Aether CI 48015846020, Capabilities 48015846023, Structure 48015845905, Supply chain 48015846084) and remote rollback drill 48019109786. T0-02…T0-05 and T0-07…T0-09 remain open; T1–T8 remain not started except T2-07.
- G7 requires at least 14 consecutive nights; T3 shadow requires 14 days; T8 soak requires 28 days. Code completion cannot waive these calendar gates.

## Verified evidence

- **G1-11 nightly acceptance:** Aether sleep dispatch **48019937221** succeeded for SHA `09e255fae8a04c086ae043522eba4dc962d81ab4`. Aether CI **48019704508**, Capabilities **48019704437**, Structure **48019704400** and Supply chain **48019704471** passed on that exact SHA.
- **Post-persistence ledger:** three completed observations for that SHA:
  - health: `obs_742dd051eaa942e29fb2807073a4d75a`
  - corpus: `obs_dbcc9e5d4f6d4546aa37eebd40cefd97`
  - nested mini-project: `obs_bbbe26d8a08d45b79dd4332356edee62`
  - runner: `gh-linux-x64-ubuntu26-20261129.15.1`
- **T2-07 path parity:** exact-SHA commit `cb11d1a9381036a9622d71f29a86ff6e016aa28e`; Aether CI **48015846020**, Capabilities **48015846023**, Structure **48015845905**, Supply chain **48015846084** passed.
- **T2-07 real rollback:** isolated repository `ecooorg/reverse-evolution-test`; deliberately failing candidate `64cc1ade59a49625dc5cd57e2e07580e48e5cbc9`; rollback workflow **48019109786** succeeded; revert commit `4ddffbfdcd02a15bb35c47ab84893c7c51d5c8c8` is on remote main and the candidate file is absent.
- **G1-12 documentation closure:** exact-SHA commit `2934db92c9e56fbe1a47d8473758d47e5ac018b2`; Aether CI **48020818082**, Capabilities **48020818099**, Structure **48020818113**, Supply chain **48020818108** passed.
- Graph remains 93 nodes and 0 hyperedges; persistence commit `db65f5bc47b38f5c42dd14b786c08ccf85fab3a0` changed only `aether/memory/memory.db`. Pulse-path regression test confirms measurement and ledger handlers are not called from `--mode pulse`.

## G2-02 acceptance

- Exact SHA: `61a2de5fc85f21da8daa1ecc4a2ec4043a3fb086`.
- Aether CI **48036479335**, Capabilities **48036479324**, Structure **48036479082**, Supply chain **48036479305** — all success.
- Verified v1 read without mutation, first-write migration to v2, deterministic legacy edge IDs, idempotent serialization, atomic replacement failure safety and 2 MiB rejection before replacement.
- Legacy nodes without a type default to `concept`; the historical `focuses_on` and `prefers` relation names remain accepted.

## G2-01 acceptance

- Exact SHA: `b05af8d8a954c626eb9905cee63b78e87697edb2`.
- Aether CI **48034577954**, Capabilities **48034577921**, Structure **48034577946**, Supply chain **48034577890** — all success.
- New node and hyperedge contracts accept legacy v1 data with conservative `origin=hypothesis` defaults; negative enum/hash/range tests pass.
- Graph migration and runtime indexing are not part of G2-01.

## Latest fix-forward\n\n- 2.0.103 Aether CI: 142 passed / 1 failed (controlled-runner test returned host class via attribute instead of mapping key); fixed in 2.0.104. Capabilities also found Roadmap still advertising 2.0.102; synchronized to 2.0.104. No safety gate was relaxed. Exact-SHA acceptance on `5f6b301ab4c032b8c449f9d8bd97f80fd138de72`: Aether CI 48078138704 (143 tests passed; Docker benchmark/validate and isolated candidate sandbox passed), Capabilities 48078138666, Structure 48078138507, Supply chain 48078138613 — all success.\n\n\n- 2.0.101 Aether CI: 135 passed / 4 failed. Failures were legacy tests assuming hypothesis edges participate in activation or can create high-confidence facts, plus two new test modules missing the pytest import. The tests are aligned to the G3 trust contract and the import defects are fixed in 2.0.102. Exact-SHA acceptance on `158ce7661c66e88d2755cfe731121fe97a1e5551`: Aether CI 48075548740 (139 Aether/Reverse tests passed; Docker benchmark/validate and isolated sandbox passed), Capabilities 48075548676, Structure 48075548903, Supply chain 48075548712 — all success.\n\n## Next work

1. Close G2-04: attach deterministic E1 evidence to structural nodes/edges and implement incremental no-op indexing; test repeated indexing produces no graph diff.
2. Wire G3 evidence admission into the indexer, CI invariant checks and daily shadow reports; accumulate the required seven-day shadow evidence without activating the engine.
3. Complete G4 controlled Docker runner, scheduled workflow, zero-run calibration, seeded regression, retention and real-run E3 generation; calibrate per-metric noise.
4. Continue G2–G7 in dependency order. Start TRACE T0 after G6 and in parallel with G7 as specified; T4-01…03 may be done earlier where dependencies permit. Keep T1/T2/T3 behind their gates.
4. Keep T7 deferred. Do not generate or apply a live evolution candidate before all gates and a fresh D-6 instruction.

## Known limitation

The Aether sleep workflow is active with cron `0 3 * * *`, but Actions history contains no `schedule` event for the expected 03:00 UTC run; only explicit `workflow_dispatch` runs are present. The root cause is unknown. The exact-SHA dispatch-and-wait acceptance path is verified and remains in place.


## Acceleration decision — 2026-12-08

Owner accepted the minimum-evidence route: G3 and G5 limited shadow transitions use 3 consecutive scheduled-night reports spanning ≥48 hours, with their deterministic/seeded checks unchanged; seven-day monitoring continues in the background and is non-blocking. Push/manual reports do not count. G4 no-change control is upgraded from 7+7 to 20 real observations split 10+10; seeded positive control remains 20+20. No CV/noise threshold is relaxed. G7 14 nights, TRACE T3 14 days and ELG-6 14 days remain unchanged.


## G4 calibration correction — 2026-12-08

Accelerated run `48134790322` executed 20 controlled-suite repetitions and 20 same-code no-change samples split 10+10; seeded positive control remained 20+20 and detected regression. M-01/M-02/M-03/M-05/M-07/M-08 calibrated; M-04 and M-06 remained `noisy` with `n=7`, so the same-code gate correctly did not pass. `metrics@2` raises only M-04/M-06 `min_runs` to 21, matching the 27 real profile observations already collected; `max_cv=0.10` and all thresholds are unchanged. Re-run pending. Aether CI on 2.0.109 passed 164 tests (48138960868); Capabilities 48138960711, Structure 48138960740 and Supply chain 48138960628 passed. G3 readiness currently reports 0/3 scheduled nights; push runs are excluded.


## G4 control-floor separation — 2026-12-08

Run `48137050522` calibrated all eight baselines with M-04/M-06 `n=21`, and the seeded 20+20 positive control detected the injected M-03 regression. The same-code 10+10 negative control returned `insufficient_data` because `analyze_metric` reused the 21-per-arm live candidate requirement. `metrics@3` adds `control_min_runs=10` for M-04/M-06 and applies it only in the same-code negative-control path; baseline calibration and real candidate comparisons retain 21 observations. `max_cv=0.10` and all regression/noise thresholds are unchanged. G4 accelerated run 48138960773 passed; long-term baseline monitoring continues.


## G4 accelerated acceptance — 2026-12-08

Run `48138960773` passed: 20 controlled-suite repetitions; all eight baselines calibrated; M-04/M-06 baseline window 21; same-code negative control 10+10 passed; seeded positive control 20+20 detected the regression; `acceptance_errors=[]`. G4 is **PROVISIONALLY_ACCEPTED**; long-term baselines continue and full acceptance remains pending. G3 remains 0/3 scheduled nights; push/manual runs do not count.


## G5-01 planner implementation — 2026-12-08

Implemented a deterministic, budgeted read-only measurement planner in `aether/core/planner.py` and wired `python -m aether.main --mode measure --plan`. The planner ranks active structural source modules by the specified weighted score, skips queued/running nodes, applies run/time budgets, persists `measurement_runs.planned_json` and queue entries, and executes only `source_inventory` read-only profiles. `--dry-run` is preview-only. Exact-SHA verification pending; no source candidate is generated or applied.


## Product 3.1.0 / 3.1.1 execution checkpoint — 2026-12-08

- Owner instruction moves product semver to 3.1.x starting with commit 75d62ab939a79b7a69fb9ba7c41fcf38d0177d8d (3.1.0); this is an explicit override of the former 2.0.x invariant while Patch Q remains partial. The fix-forward synchronization and capability-contract update is 3.1.1. Historical patch closure versions and phase milestones are unchanged.
- G5-10 code on 3.1.0: typed Pydantic signal contract; measured/derived provenance only; E1–E4 evidence references; fail-closed freshness/noise validation; provisional motivation@1 scoring; deterministic shadow ranking; allowlist_mastery kept separate from reverse_mastery. No live pulse integration or action authority.
- Exact-SHA run state for 75d62ab939a79b7a69fb9ba7c41fcf38d0177d8d: Structure 48153318098 success; Supply chain 48153318258 success; Aether sleep 48153318126 success; Capabilities 48153318172 failed because tests still hard-coded the former 2.0.x product version (and status dashboard was not yet synchronized); Aether CI 48153318149 in progress; measurement 48153318304 in progress; accelerated G3/G4 48153318160 in progress. The capability failure is a contract mismatch, not a failure of motivation-signal unit tests; 3.1.1 updates the test and documentation contract. Do not mark G5-10 accepted until exact-SHA checks pass.
- G3 scheduled-night requirement remains 0/3 until three consecutive scheduled runs spanning at least 48 hours; push-triggered sleep does not count. G4 remains provisionally accepted, with long-term monitoring open. G2–G4 are not closed by this code commit. grounding.codelets remains shadow; evolution_enabled=false; no source evolution authorization.


## Product 3.1.2 dependency-lock fix-forward — 2026-12-08

- The 3.1.1 Supply chain run **48154028850** failed at npm audit/signature setup with `ETARGET: No matching version found for jsesc@3.1.1`. Root cause: the package-lock semver replacement changed a transitive dependency entry whose actual version was 3.1.0.
- 3.1.2 changes only the root `package-lock.json` version fields plus the product version surfaces; all dependency package versions are preserved. No application dependency or lockfile integrity data is intentionally changed.
- The 3.1.1 Capabilities and Aether CI results remain under verification; no claim of G5-10 acceptance until the exact-SHA 3.1.2 workflows pass.


## Product 3.1.3 dependency-lock correction — 2026-12-08

- The 3.1.2 Supply chain run **48154463276** still failed with `ETARGET: No matching version found for jsesc@3.1.1`. The first lockfile fix updated only root fields but preserved the already-corrupted dependency entry.
- Inspected all lockfile package entries against their resolved tarballs. Two entries were corrupted by the 3.1.1 global replacement: `node_modules/jsesc` and `node_modules/@inquirer/external-editor` had `version=3.1.1` while their resolved tarballs were 3.1.0. 3.1.3 restores both dependency versions to 3.1.0 and changes only root product version fields to 3.1.3.
- No package was added or upgraded. Exact-SHA Supply chain, Aether CI, Capabilities and Structure checks are pending.


## Product 3.1.4 — G2/G3/G4 implementation checkpoint — 2026-12-08

- G2-06 implementation: `--mode index [--full]`, deterministic bounded `/graph` output with confidence/origin/status/evidence references, and owner-authorized `/ledger resolve`. Tests added; exact-SHA verification pending.
- G3 test coverage added for E0–E4 score formula, freshness/age decay, `(method,input_hash)` deduplication, E0 cap, stale node/edge propagation, graph invariants and owner-only contradiction closure.
- G4 E3 persistence now requires the metric registry `min_runs` count (M-03=7) on one host, repository SHA and code fingerprint; the CV threshold is unchanged. GR-16 storage schema v2 adds idempotent daily compaction, preserves evidence-linked observation rows/digests, deletes only unreferenced old rows and their metric samples, and reports the 8 MiB database guard.
- Exact-SHA Aether CI, Capabilities, Structure and Supply chain for 3.1.4 are pending. Prior 3.1.3 exact-SHA results: Aether CI 48154885560 success; Capabilities 48154885605 success; Structure 48154885665 success; Supply chain 48154885850 success.
- G3 scheduled-night soak remains 0/3; accelerated 7/7 G3/G4 acceptance passed on 3.1.0 run 48153318160, but this does not replace scheduled-night requirements. G4 M-04/M-06 noise and full 21-run baselines remain open. `grounding.engine=shadow`; `grounding.codelets=shadow`; `evolution_enabled=false`.


## Product 3.1.5 command-routing fix-forward — 2026-12-08

- 3.1.4 Aether CI run 48156640948: 187 tests passed; two new `/ledger resolve` tests failed because `args.mode` defaults to `status` and the first mode branch shadowed explicit slash commands. The feature was not reached; this is dispatch precedence, not an authorization bypass.
- 3.1.5 changes routing so explicit `/status`, `/sleep`, `/experiment`, `/ledger` and `/graph` commands take precedence; plain text still falls back to the selected/default mode. The owner authorization check remains mandatory before `resolve_contradiction(..., owner_authorized=True)`.
- 3.1.4 Structure 48156640873 and Supply chain 48156640959 passed; Aether measurement 48156640890 passed. Capabilities and accelerated G3/G4 results are still being checked. 3.1.5 exact-SHA workflows pending.


## Product 3.1.6 — G5-11 prediction/novelty implementation — 2026-12-08

- Add schema v3 `prediction_records` linked to the pre-existing measurement plan. `persist_plan` inserts the forecast before `run_profile`; successful measurement resolves observed duration, normalized error and evidence IDs. Failed or unavailable measurements mark the record unavailable.
- Prediction sigma uses robust MAD only for at least seven samples sharing host class, repository SHA and code fingerprint; otherwise it uses the M-05 registry noise floor. Error is absolute deviation divided by max(sigma, floor), capped to [0,1].
- Planner novelty is geometric (`0.5^repeat_count`, floor 0.05) over a seven-day target history and contributes 0.10 to the deterministic priority formula. This is a provisional shadow weight, not an active attention selector.
- New tests cover schema v3, pre-registration before measurement, resolution, sparse/adequate noise samples, normalized error and novelty decay. Exact-SHA Aether CI, Capabilities, Structure and Supply chain pending.


## Product 3.1.7 — G5-12 hierarchical goal registry — 2026-12-08

- Schema v4 adds persistent `goal_records` with typed Owner/System/Development/Research classes, parent/evidence links, expected value, uncertainty, bounded budget, safe method, stop condition, status and `execution_authorized`.
- Owner/System goal creation requires explicit owner authorization. Development goals require an Owner/System parent. Research goals require a higher-level parent and are created as `proposed`; owner approval changes status to `accepted` but leaves `execution_authorized=false`.
- Goal ranking is deterministic: Owner > System > Development > Research; within a level, expected value adjusted by uncertainty and budget breaks ties. No goal record itself authorizes action.
- Tests added for hierarchy, parent validation, owner approval, proposal-only semantics and constraints. Exact-SHA Aether CI, Capabilities, Structure and Supply chain pending.


## Product 3.1.8 — G6-09 and exact-SHA acceptance hardening — 2026-12-08

- 3.1.7 Aether unit suite completed: 198 passed. Its remote exact-SHA acceptance wrapper timed out because the main branch could advance between the dispatch and run-list lookup; this is a CI orchestration race, not a unit-test failure. The wrapper did not claim exact-SHA acceptance.
- 3.1.8 creates a temporary `aether-acceptance-<sha>` ref at the exact candidate commit, dispatches the four required workflows against that immutable ref, queries by branch and exact `headSha`, then removes the ref. The parent workflow locates the remote acceptance run by its unique run-name containing the input SHA.
- Structured Reflexion `reflexion@1` records forecast, observed result, cause hypothesis/uncertainty, lesson, applicability, evidence refs, outcome and expiry. E1+ evidence is required. Critic retrieves only active, unexpired, matching component/metric lessons with uncertainty ≤0.5; open graph contradictions are hard rejections.
- Tests added for Reflexion persistence/retrieval, evidence class, expiry/scope/uncertainty filters, Critic integration and immutable-ref dispatch. Exact-SHA CI pending.


## Product 3.1.9 — G4 M-01 noise fix-forward — 2026-12-09

- Accelerated run 48161753794: G3 passed 7/7 independent real-graph evaluations (162/162 structural nodes E1-backed, 390/390 evidence-backed edges, zero invariant findings). G4 rejected the run as it should: M-01 calibration selected 7 samples with CV 0.12028 (>0.10); the 10+10 no-change control's candidate arm CV was 0.11021. Other seven baselines calibrated; seeded positive control detected regression. No thresholds were changed.
- Product 3.1.9 expands M-01 calibration to 21 observations and no-change controls to 14+14 observations. The accelerated runner derives controlled repetitions from registry control floors. Tests cover window size and registry settings. Exact-SHA Aether CI, Capabilities, Structure, Supply chain and accelerated G3/G4 rerun pending.
- G3 calendar soak remains 0/3; no push/manual run counts. `grounding.engine=shadow`; `evolution_enabled=false`.


## Product 3.1.10 — M-01 calibration test-fixture fix — 2026-12-09

- Aether CI 48192922072 on 3.1.9 reported 205 passed / 1 failed. The sole failure was `test_baseline_calibration_uses_latest_predeclared_window`: its fixture still contained 14 rows and expected the former 7-sample M-01 window after the registry changed to 21. This was a test-fixture mismatch, not a production-code failure.
- 3.1.10 changes the fixture to 28 chronologically ordered observations (7 intentionally noisy + 21 stable) and expects the 21-sample baseline. No runtime logic, CV threshold or acceptance criteria changed.
- 3.1.9 Structure 48192922076 and Supply chain 48192922051 passed; Capabilities 48192922030 and accelerated G3/G4 48192922038 were still running at checkpoint. Aether sleep 48192922027 succeeded. New exact-SHA checks pending.
