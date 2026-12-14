## 4.80 — C5.0 stable-flow cycle (observation only)

- Owner request 2026-12-14: run the same 24-hour experiment cycle in Aether_Genesis and Aether_Reverse and compare their mechanisms afterwards. `scripts/c5_flow.py` (byte-identical in both repositories) reads only GitHub Actions metadata and `aether/state/test_evolution_trial.json`, and computes the same metrics: runs, wasted share, hours with a successful run, longest gap, accepted outcomes and DISTINCT accepted candidate digests (replays earn nothing).
- `.github/workflows/c5-flow.yml`: hourly tick that dispatches `aether_test_evolution.yml`, samples, appends to the `c5-ledger` branch and starts the next tick (no dependence on schedule triggers). Nothing on `main` is written and no candidate code runs.
- Unchanged: acceptance rules, limits, `evolution_enabled=false`, D-6.

## 4.79 — Baseline restored: archive file carries the `_arch` suffix

- The 48-hour analysis uploaded through the GitHub web interface as `archive/research/48h_experiment_analysis.md` broke `test_every_archive_file_carries_the_arch_suffix_and_the_freeze_rule_is_documented`. From that commit on every controlled test-evolution attempt was rolled back at sandbox baseline validation (`main` was red). The file is renamed to `48h_experiment_analysis_arch.md`; its content is unchanged.
- Unchanged: acceptance rules, limits, `evolution_enabled=false`, D-6.

## 4.78 — Python bytecode no longer tracked

- Owner request 2026-12-14 (audit finding P2). Six compiled files (`aether/**/__pycache__/*.pyc`) were tracked and `.gitignore` did not exclude them. `.gitignore` now lists `__pycache__/` and `*.pyc`, and the files are removed from the index (not from history). No product code changed.
- Unchanged: behaviour, limits, `evolution_enabled=false`, D-6.

## 4.77 — Audit corrections for the test lane

- Owner command 2026-12-13 (24-hour control of the 48-hour trial). Finding: 75 of 81 validated test-lane attempts used `src/analysis-source.ts`, and every one had E4 rejected (effect 0.0002-0.05). New `drop_futile_targets` / `_apply_futility_cooldown` in `aether/core/experiment.py`: a target whose last eight archived attempts were all E4-rejected is not offered while another admitted target remains (the original pairs are kept when nothing else is left; test lane only, no gate changed, `prefilter.futility_cooldown` is recorded). Tests: `tests/aether/test_futility_cooldown.py`.
- Log archiver: 500 downloads per pass (was 200), so logs of the experiments reach the `workflow-logs` branch faster.
- Unchanged: gates, isolation, `evolution_enabled=false`, D-6.

## 4.76 — Everything translated to English

- Owner request 2026-12-13 (fewer tokens, one language). Russian text left in the repository is now English: the Owner Console and readiness page (`aether-ui/`, page title `Aether — Chat`, `lang="en"`), the replies of `aether/main.py` to owner commands, the digest issue and the pulse replies in the workflows (the digest issue title is now `AETHER — six-hourly status digest`), the owner quotes in AGENTS.md, NEXT.md, CHANGELOG.md and `docs/AETHER_TRACE_DECISIONS.md` (translated, meaning unchanged), and the tests that checked those texts. Kept on purpose: the Russian trigger words of the web-search skill, written as `\u` escapes (the owner writes to Aether in Russian), and Russian test inputs for them. `archive/` is frozen by owner rule and was not touched. Unchanged: behaviour, `evolution_enabled=false`, D-6.

## 4.75 — Owner region and language rules recorded

- Owner request 2026-12-13. `AGENTS.md` sections 3 and 13 now state that the owner is in Zurich, Switzerland (times are given to the owner in Zurich time, stored timestamps stay UTC) and that applications, UI, documentation and all repository files are English while chat is Russian or English. The exception for Russian stage documents is withdrawn. Unchanged: product code, `evolution_enabled=false`, D-6.

## 4.74 — Health check no longer blocks itself

- The first hourly checks stayed red after the problem was fixed because the check counted its own earlier failed run as a red workflow. It now ignores its own workflow in that rule (its real findings are listed separately). Test added. Unchanged: everything else.

## 4.73 — Hourly health check with e-mail alert

- Owner request 2026-12-13. `health-check.yml` and `scripts/health_check.py` (the same engine as in Evolution_Lab, Aether_Reverse and Cognitive_Lab; rules in `.github/health-check.json`) confirm every hour that the tools work and write every value to the job summary: no red workflow on `main`, the experiment loop has recent successful runs, data branches are fresh (the log archive is started when stale), the other repositories' checks ran. A problem opens one issue labelled `health` that mentions the owner, so GitHub sends an e-mail; it repeats at most every 12 hours and closes itself on recovery. Tests: `tests/aether/test_health_check.py`. Unchanged: acceptance rules, limits, `evolution_enabled=false`, D-6.

## 4.72 — Documentation size limits are kept by a script

- Owner request 2026-12-13. Limits of CHANGELOG.md and docs/ROADMAP.md stay; `python scripts/archive_overflow.py` moves the oldest CHANGELOG entries unchanged to a new `archive/CHANGELOG_<old>_to_<new>_arch.md` and the oldest ROADMAP rows to `archive/ROADMAP_STATUS_HISTORY_arch.md` (newest 5 of each stay, about 1500 bytes of headroom). Nothing is deleted. The budget test names the script. Tests: `tests/aether/test_archive_overflow.py`. Unchanged: product code, `evolution_enabled=false`, D-6.

## 4.71 — Documentation map version checked; two version lines explained

- Audit finding (2026-12-13): `docs/INDEX.md` still said it was reviewed against 4.18.0. It now says 4.71.0 and `tests/aether/test_docs_budget.py::test_review_versions_match_package_version` fails when `AGENTS.md` or `docs/INDEX.md` names a different version than `package.json`. README now states that this repository and Evolution_Lab keep separate version lines. Unchanged: product code, `evolution_enabled=false`, D-6.

## 4.70 — Workflow hygiene found by the audit

- Owner request 2026-12-13: fix what the audit found. Dispatch-only workflows (`aether_dispatch_probe`, `aether_gemini_smoke`, `aether_remote_dispatch_test`, `aether_rollback`, `aether_rollback_guard_test`, `mutation`) get a `concurrency` group without cancelling, so two manual runs cannot overlap (the emergency rollback in particular); `aether_pages.yml` gets a 10-minute timeout. Push-triggered workflows are not given concurrency groups, because a pending run would be dropped and an exact-SHA verification lost.
- Unchanged: product code, `evolution_enabled=false`, D-6. Nothing deleted or shortened.

## 4.69 — Workflow logs kept without a time limit (branch workflow-logs)

- Owner request 2026-12-13, quoted: "we need to keep the logs in the repository without a time limit. A folder must be created in each repo, with nested folders for each workflow". New `archive_workflow_logs.yml` (hourly, manual; `contents: write`, `actions: read`; protected `.github/workflows/` edited for this documented task) runs `.github/scripts/archive_workflow_logs.py` from `main`: each completed run attempt's full log goes to branch `workflow-logs` as `workflow-logs/<workflow>/<YYYY-MM-DD>/<run_id>-a<attempt>-<conclusion>.log.gz`, with a daily index and a cursor. A separate branch keeps `main` small and triggers nothing. First pass backfills 90 days; at most 200 downloads per pass. Same mechanism in Evolution_Lab and Cognitive_Lab. Tests `tests/aether/test_archive_workflow_logs.py`; `docs/GITHUB.md` section added. No safeguard changed.

## 4.68 — Launch plan: E6 compares the efe planner too

- Owner request 2026-12-13: Cognitive_Lab 0.24 kept the useful parts of the ACAW prototype (expected-free-energy planner `efe`, recorded alternatives per action) and removed `acaw_core/`. Launch-plan item E6 now compares `utility`, `efe` and `largest_first`. Docs only.

## 4.67 — Block F: develop existing cognitive components; change form

- Owner approval 2026-12-12 (specification "Evolutionary Autonomous Improvement" and audit 6): new `docs/AETHER_COGNITIVE_DEVELOPMENT.md` (block F, after A4, shadow first, existing G5-G7 and TRACE gates; no parallel subsystem, no pymdp/JAX/PyTorch/RND, Jacobian Lens deferred). `AGENTS.md` 11.1: the seven-point change form. Launch plan: link to F, note that E3 is EKP. Docs only; no code, gate or limit changed. License handling is an open owner topic.
- Laboratories: lab 4.81 and ACE 0.23 make every proposal and the conducted experiment state a hypothesis; VGG counts runs a person started.

## 4.66 — Launch plan: owner's list of eight concerns

- Documentation only. `docs/EVOLUTION_LAUNCH_PLAN.md` block E gains E5-E9 (ACE held-out generalization, forecast usefulness, conductor resilience, one status check, production E4 repeatability) and an owner question on the lab acceptance rule for input sets without headroom. Fixed now elsewhere: ACE 0.21-0.22, lab 4.80. `evolution_enabled=false`.

## 4.65 — Launch plan: 48-hour data run

- Documentation only. `docs/EVOLUTION_LAUNCH_PLAN.md` block E: 48-hour unattended data run started 2026-12-12 (lab 4.77-4.79: budget 300/day, ledger 1500, cron every 30 minutes; ACE 0.19: generated curriculum, conductor chain, 48 runs/day). No production change; `evolution_enabled=false`.

## 4.64 — Analysis on request; audit 5 items in the launch plan

- Owner rule of 2026-12-12, quoted: "Trials must run autonomously, and you must analyse the results only after my request. Spending limits on very frequent analysis is unproductive." `AGENTS.md` 14.5 rewritten: runs work unattended; the assistant records run ids, does not poll, analyses on request, and looks once at required checks after its own push; 14.2 and 14.3 step 9 adjusted.
- `docs/EVOLUTION_LAUNCH_PLAN.md`: audit 5 accepted items (owner "Yes. Apply 1-5"): A3/A4 status (lab 4.75), the D2 ruleset blocker for `aether-test-evolution/*`, block E (VGG done; research.py failure analysis, EKP v0, ACE self-generated families after A4). Documentation only; `evolution_enabled=false`.

## 4.63 — Launch plan: ACE B1-B4 and lab A1 progress

- Documentation only. `docs/EVOLUTION_LAUNCH_PLAN.md` and `NEXT.md` (H4, H5) record ACE 0.13-0.17 (B1 ladder runs, B2 drill and its finalizer finding, B3 reuse note, B4 Brier 0.0961 against 0.1332 on 42 attempts, shadow only) and lab 4.69-4.72 (proposal drafting reaches the verifier; no PR yet). The ROADMAP version index rows 4.7-4.21 are merged into one row (docs size budget). No code or setting changed; `evolution_enabled=false`.

## 4.62 — Owner answers for the launch plan

- Documentation only. Owner answers of 2026-12-12 recorded in `docs/AETHER_TRACE_DECISIONS.md` and `docs/EVOLUTION_LAUNCH_PLAN.md`: A5 yes, assistant merges lab proposal PRs after a green verifier, lab cadence 6 entries and budget 192 (lab 4.68), C3 closed without reordering. C2 recorded from the attempt archive: exact-count E4 first at attempt 90 (`48855923817`), 36 attempts with it by attempt 136; wall-time E4 rejected in all 42 scored attempts. No code or setting changed; `evolution_enabled=false`.

## 4.61 — Evolution launch plan

- Documentation only. New `docs/EVOLUTION_LAUNCH_PLAN.md` (done items with evidence, remaining tasks A1-D5, the explicit D-6 step), Wave H statuses refreshed, the stale ceiling 250 corrected to 300 in `NEXT.md` and `docs/AETHER_EVOLUTION.md`. No code or setting changed.

## 4.60 — Owner report format rule

- Documentation only. `AGENTS.md` section 13 records the owner rule of 2026-12-12: replies are extremely short; if all stage tasks were done without remarks, only that is said. No code or setting changed.

## 4.59 — Owner decision of 2026-12-12: attempt ceiling 300

- Owner command, quoted: "raise the ceiling to 300". The test-evolution attempt ceiling is 300 (was 250): workflow guard (`attempts < 300`, remaining budget text), `MAX_ATTEMPTS`, `scripts/aether-chain-attempts.sh`, and the tests that pin those values (`test_workflow_safety.py`, `test_self_model.py`: expected ceiling and remaining count). `aether/state/test_evolution_trial.json` still says 250 until the next attempt writes it; it was not edited by hand.
- Unchanged: `evolution_enabled=false`, allowlist, protected paths, Critic threshold, sandbox limits, rollback, D-5 100 runs per week, self-triggered attempts. Used at this point: 132 of 300.

## 4.58 — EV-11: predictor selection in the test lane (owner decision 2026-12-12)

- `outcome_predictor.select_pairs` keeps the top 2 admitted (metric, target) pairs when the calibration gate holds (≥ 20 scored attempts, `better_than_base`, ≥ 3 targets); otherwise all admitted pairs stay. `experiment._apply_predictor_selection` applies it only in the test lane before the model call and records `details.predictor_selection`. Setting `grounding.predictor_selection: test_lane`; removing it turns the selection off. A predictor failure falls back to all admitted pairs.
- It only narrows a set the EV-02 admission forecast already approved: no gate, threshold, allowlist, `max_changed_files` or `evolution_enabled=false` changed. At 4.57 the gate held (33 scored, 3 targets, Brier 0.084 vs 0.607).
- Tests: `tests/aether/test_predictor_selection.py` (11). Risk to watch: narrowing can concentrate on `analysis-source.ts`; the second pair is kept for exploration. Exact-SHA verification pending.

## 4.57 — AD-1 / H1: Self-Model snapshot

- `aether/core/self_model.py` builds `aether-self-model@1` from existing files (attempt archive, settings, drives): attempts by status and target, ceiling and remaining, autonomy flags, shadow predictor calibration, budgets. Deterministic, no LLM, network or clock (`as_of` is the last recorded attempt); writes only where asked, never inside `aether/state` or `aether/memory`. It changes no selection, gate or setting.
- First snapshot at 123 attempts: 33 scored, 3 targets, Brier 0.084 vs base 0.607, fitness MAE 0.062 vs 0.135 (`better_than_base` true). The H2 numeric gate is met; enabling selection still needs the owner.
- Tests: `tests/aether/test_self_model.py` (7). Not changed: gates, Critic, `evolution_enabled=false`. Exact-SHA verification pending.

## 4.56 — Wave H plan with the Cognitive_Lab

Docs only. NEXT.md Wave H (H0-H6) records the owner-accepted plan: the lab is the critical path, ACE runs in parallel in shadow, production autonomy is unchanged (`evolution_enabled=false`, no widened paths). No product code or test changed.

## 4.55 — Owner decisions of 2026-12-12: ceiling 250, D-5 budget

- Owner command 2026-12-12, quoted: "I accept and approve all your recommendations, apply them right now". Production changes from it: the attempt ceiling is 250 (workflow guard, `MAX_ATTEMPTS`, chain script, tests; was 147); D-5 `verification_runs_per_week` is 100 (`verification_cost.py`; the two test assertions that expected `None` now expect 100). `evolution_enabled=false`, allowlist, `max_changed_files`, protected paths, Critic threshold, sandbox, remote checks and rollback are unchanged. Production publication still fails closed.
- Decisions recorded in `docs/AETHER_TRACE_DECISIONS.md` (D-1, D-5) and `docs/EXECUTION_STATE.md`; D-6 stays off until 5 accepted lab candidates with E4 evidence and no regression in 48 hours.
- Not changed: gates, thresholds, allowlist, protected paths, sandbox limits, remote checks, rollback, `evolution_enabled=false`.

## 4.54 — C3/WF-03 confirmed on GitHub

- Documentation only. After 4.52 the digest ran three times from `workflow_run` (03:00-03:02 UTC on 2026-12-12): `48922575352` collected the status and updated tracking issue 63, and the next two (`48922753841`, `48922778166`) skipped as fresh, so the guard works. The scheduled trigger itself is still unreliable on GitHub.
- Not changed: gates, thresholds, allowlist, protected paths, sandbox limits, remote checks, rollback, `evolution_enabled=false`, the 147 ceiling.

## 4.53 — EV-11: 20 scored attempts

- Documentation only. At attempt 108 (`48918633534`) `outcome_forecast.calibration` reached `scored=20` with `better_than_base=true` (Brier 0.139 against 0.674, fitness MAE 0.099 against 0.162). Limits: shadow predictor; nearly all attempts target `analysis-source.ts`, so outcomes are uniform and a base rate is easy to beat; selection by the predictor stays off until the owner agrees (owner decision list).
- Not changed: gates, thresholds, allowlist, protected paths, sandbox limits, remote checks, rollback, `evolution_enabled=false`, the 147 ceiling.

## 4.52 — Digest refresh after attempts; audit 2 decisions; archive copy

- C3/WF-03: GitHub ran no scheduled digest from 2026-12-11 09:13 UTC (earlier ones failed before the 4.12 fix). `aether_six_hourly_digest.yml` now also runs after "Aether sleep" and "Aether controlled test evolution", skipping when the tracking issue was updated less than five hours ago. Test: `test_status_digest_also_refreshes_after_attempts_but_not_more_than_every_five_hours`. Not verified on GitHub yet.
- EV-09: attempts 100, 101 and 106 were not candidate failures: `origin/main moved; refusing stale test candidate` (my pushes during the run; so was 94). The guard stays. No operator for `benchmark-*.ts`: ops attribution lists no exact operations there (only `analysis-source.ts` 389, `analysis-binary.ts` 5, `analysis-dependencies.ts` 10), and M-03 is wall time.
- Owner audit 2 stored as `archive/AUDIT2_MOTIVATION_AND_SELF_IMPROVEMENT_arch.md`; decisions in `docs/AETHER_MOTIVATION.md` section 13 and NEXT.md AD-1 to AD-3 (planned, nothing built).
- Not changed: gates, thresholds, allowlist, protected paths, sandbox limits, remote checks, rollback, `evolution_enabled=false`, the 147 ceiling.

## 4.51 — One task ledger

- Owner question 2026-12-12: lists of done and planned tasks drift apart between documents. Protocol (`docs/INDEX.md` rule 2): `NEXT.md` is the only ledger (table row or `- Done:` line); other documents cite ids without a status. New test `test_task_ids_have_one_ledger_in_next_md` checks that ids cited in ROADMAP, EXECUTION_STATE and AETHER_EVOLUTION exist in NEXT.md and that ids listed as delivered in EXECUTION_STATE are done there.
- Found by the test: EXECUTION_STATE listed EV-11 as delivered while NEXT.md has it in progress; the line now names the scorer and says the task stays open. ROADMAP has no rows for several ids (EV-10, WF-03, WF-04) that NEXT.md holds; that is allowed, the reverse is not.
- Not changed: gates, thresholds, allowlist, protected paths, sandbox limits, remote checks, rollback, `evolution_enabled=false`, the 147 ceiling.

## 4.50 — Audit fixes: chat context size, stale versions in documents

- BUG-01 (owner audit, confirmed): `aether-api/worker.js` sent the last ten messages, and ten replies of 12000 characters exceed GitHub's 65535-character `workflow_dispatch` payload once sealed (UTF-8, AES-GCM, Base64), so the message would be marked failed. `fitContext` now drops the oldest messages (and cuts a single oversized one) until the estimated sealed size is at most 60000 characters. Tests: new `test_conversation_context_is_fitted_to_the_github_dispatch_limit` runs the function in Node; the expectation in `test_private_messages_are_encrypted_before_workflow_dispatch` changed from the literal `list.slice(-10)` call to `fitContext(text,list)` because the code changed.
- DOC-01/02 (confirmed): NEXT.md named 4.6 as current and `docs/ARCHITECTURE.md` named 3.1.71; both now point to `package.json`, ROADMAP and NEXT.md instead of repeating a number. DOC-03: `docs/INDEX.md` lists five status words; new test `test_documents_do_not_state_a_stale_product_version_as_current` checks NEXT.md, ARCHITECTURE.md, README.md and ROADMAP.md against `package.json`. Not done: a line-by-line status review of CAPABILITIES.md and AETHER_ARCHITECTURE.md.
- Not changed: gates, thresholds, allowlist, protected paths, sandbox limits, remote checks, rollback, `evolution_enabled=false`, the 147 ceiling.

## 4.49 — Record the chain on GitHub: attempts 97-100, first baseline cache hits

- Documentation only. After `8b183c4` one push run (`48916359812`) ran attempts 97, 98, 99 and 100 in one job (about 7 minutes apart, evidence committed after each, no push needed); the chain and its guards work. Attempts 97-99 were `test_validated` on `analysis-source.ts`; attempt 100 was `rolled_back` (every pre-screen candidate failed the wall-time sign test; the ops effect was only 0.238 for the three candidates that time).
- B2 confirmed on GitHub: `baseline_cache_hit=1` in attempts 98 (reuse 1) and 99 (reuse 2); attempt 100 re-validated (reuse limit 2) and wrote a new entry. Attempt 96 (scheduled run) also hit.
- EV-11: `calibration.scored` is 14 of 20, `better_than_base` still false (Brier 0.198 vs 0.711, fitness MAE 0.135 vs 0.168; the flag waits for 20). C3/WF-03 still unverified: no scheduled digest ran since 09:13 UTC on Dec 11.
- Not changed: gates, thresholds, allowlist, protected paths, sandbox limits, remote checks, rollback, `evolution_enabled=false`, the 147 ceiling.

## 4.48 — Attempts chain inside the job

- Owner request 2026-12-12: the next attempt starts right after the previous one. 4.47 (`c8cccbc`) listed the workflow in its own `workflow_run`; GitHub rejected the file (push run `48915050517`, no jobs, so no attempt ran) and that design was removed. New design: the job step "Chain further attempts" runs `scripts/aether-chain-attempts.sh`, up to 3 more attempts in the same job (same lock, 90-minute timeout, no push, no dispatch). Before each it re-checks the 147 ceiling, stops if an attempt recorded nothing and stops after three attempts in a row without `test_validated`; evidence is committed after each. Extra attempts upload no per-attempt artifact (state is committed). Same tree, so the baseline cache (B2) can hit.
- Tests: `test_workflow_safety.py` has a structural test for the step and script; the 4.47 route tests were removed with that design. Not verified yet: the chain on GitHub.
- Not changed: gates, thresholds, allowlist, protected paths, sandbox limits, remote checks, rollback, `evolution_enabled=false`, the 147 ceiling.

## 4.47 — Attempts chain without a push (failed design)

- `workflow_run` on the workflow itself plus route tests; GitHub reported a workflow file issue and no attempt ran from `c8cccbc`. Superseded by 4.48.

## 4.46 — Trim CHANGELOG to its size budget

- Documentation only. The lab CHANGELOG reached 24667 bytes (limit 24000) with 4.45 and the lab docs-budget test failed on `06479cd`; the entries 4.25-4.27 were removed from both repos (see `git log -- CHANGELOG.md`). The test was not changed. Lesson: the push of 4.45 in the lab was not gated on the preflight result; every push is now gated on it.
- Not changed: gates, thresholds, allowlist, protected paths, sandbox limits, remote checks, rollback, `evolution_enabled=false`, the 147 ceiling.

## 4.45 — Record attempt 93: no baseline cache hit yet

- Documentation only. Attempt 93 (`48863778694`, base `5e39670`, 4.44.0) was `test_validated` and reproduced the exact-count E4 on `analysis-source.ts` (0.475, 7/7). The baseline cache missed: the key covers every committed file outside `aether/state` and `aether/memory` (the sandbox tests read docs and sources), so any docs or code commit changes it. A hit needs two attempts on one tree, for example one started by the sleep `workflow_run`. The cache is therefore a steady-state saving, not a saving for attempts that follow a push. Walk-forward scored 10 attempts of the 20 needed.
- Not changed: gates, thresholds, allowlist, protected paths, sandbox limits, remote checks, rollback, `evolution_enabled=false`, the 147 ceiling.

## 4.44 — Record attempts 91 and 92: E4 reproduced

- Documentation only. Attempts 91 (`48858001160`, 4.42.0) and 92 (`48860220216`, 4.43.0) both steered to `analysis-source.ts` and chose `read_file_direct`: ops effect 0.475, 7/7 wins, floor 0, correctness unchanged, three E4 items each, identical to attempt 90, so the exact-count result is deterministic and reproduced (EV-08). Attempt 92 was the first with canonical candidates (all three pre-screen candidates `e4_produced`, style ok) and the first to store a baseline cache entry (a miss, 53 s); the first cache hit is still unverified.
- Finding: the `*/15` cron of the attempt workflow fired once today (04:22 UTC), so attempts start only from pushes and from the sleep `workflow_run`; a cycle takes 5.2 to 5.5 minutes.
- Not changed: gates, thresholds, allowlist, protected paths, sandbox limits, remote checks, rollback, `evolution_enabled=false`, the 147 ceiling.
