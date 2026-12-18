## 4.110 — A2 report retried; chat test race

A2 switched on automatically at 2026-12-18 20:46Z (ELG-6: 19 shadow iterations on distinct candidates, 3 passing every gate; rollback drill green), but its report to the owner failed with 403 because the test-evolution workflow had no issues permission. The workflow now has issues: write and autonomy.maybe_activate retries a failed report on the next attempt. The chat API test that counted writes of two concurrent results expected exactly 4; with the direct reads of 4.107 the second result can already see the reply and write nothing, so 2 or 4 writes are both correct (this race made some candidate CI runs fail).

## 4.109 — Event-driven A2 and a continuous test-evolution chain

Owner decisions 2026-12-18: transitions follow events, not dates. aether/core/autonomy.py switches A2 on automatically as soon as the shadow tally passes ELG-6 and the latest rollback drill is green, records it in aether/state/autonomy.json and reports it in one GitHub issue to the owner. At A2 a candidate that passed every shadow-lane gate (test_validated, remote checks on its disposable ref, publication_decision_from_e4), changes one allowlisted file and was measured against main's src/ is cherry-picked onto main as an evo(reverse) commit within a pace of 2 per 7 days; the required checks are dispatched on main and a failure dispatches the production rollback. evolution_enabled stays false (the live pipeline is not used; the pulse never publishes). The test-evolution chain is continuous: each run dispatches the next immediately; it pauses only on a quota or rate-limit error (the 15-minute schedule is a backstop) or at the 3000-attempt safety ceiling; the stop after three attempts without validation is gone.

## 4.108 — A1 shadow run and rollback drill toward live evolution

Owner decision 2026-12-18: first a shadow run, then A2. The live lane's publication gate was a stub that always rejected (evaluate_publication_gate(None,None), CG-09). Now both lanes measure the candidate with the E4 sandbox and call one fail-closed function, publication_decision_from_e4 (exact operation count first, then wall time; each must pass evaluate_publication_gate on its own E4 evidence). The test lane records the decision the live lane would take as details.shadow_publication and keeps a cumulative ELG-6 tally in the trial state (aether/core/shadow_a1.py: at least 14 iterations on distinct candidate SHAs, 10 candidates, no gate bypass, one candidate passing remote checks and the publication gate). New workflow aether_rollback_drill.yml (weekly and on dispatch) seeds a failing evo(reverse) commit on a disposable aether-drill branch, proves npm test catches it, reverts it with the production rollback script (now parameterised by AETHER_ROLLBACK_BRANCH, main by default) and verifies the tree. evolution_enabled stays false until ELG-6 and the drill are green.

## 4.107 — Chat history without key enumeration

External audit 2026-12-18, remark B: the chat Worker no longer lists every KV key of a user to find the newest messages. New message ids start with r and 13 digits of (9999999999999 - creation ms), so KV's lexicographic list returns the newest first and one list call with limit 100 is the whole history read. /api/result reads the answered message and its deterministic reply directly by key, with no listing at all. Records with earlier ids (t + ascending time, or UUIDs) are still read while fewer than 100 new-style records exist; their 30-day TTL ends that path. Tests: one bounded list call for 131 stored records, and legacy ids still read during the transition.

## 4.106 — Caller-attributed CPU profile in prompts; core-util admitted

The baseline CPU profile in the test-lane edit prompt now charges time spent in node internals and dependencies to the Reverse function that called it (inclusive) and names the five hottest compiled lines with their text (cpuprofile positionTicks). Before, 58-68% of M-05 time showed only as '(node and dependencies)'; now it reads, for example, 54.6% extractImports and 'analysis-source.js:92: return out.join('')'. New tests tests/core-util.test.ts (8 behaviour pins) and tests/core-util-property.test.ts (fast-check: hashes across 64 KiB chunk boundaries, JSON round trip) give src/core-util.ts direct test coverage; with them the structural graph holds three evidence items for core-util and the T2-03 admission forecast admits M-04 -> src/core-util.ts (robustness 0.96), so test-lane initiative can choose the file where M-04 spends 3808 of its operations instead of src/analysis-source.ts. The gate itself is unchanged.

## 4.105 — Retained evolution lineage, wider targets, live initiative

Test-lane self-improvement now accumulates: a candidate that passes test validation and improves the E4 ops count (or wall time beyond noise) is kept on the branch aether-evolution-lineage, and every next attempt starts from that lineage replayed on main (aether/core/evolution_lineage.py); a conflict or a failing baseline resets the lineage to main. Target choice moves away from src/analysis-source.ts: src/core-util.ts (where M-04 spends its ops) is allowlisted and in the M-04 metric scope, futility now means 8 attempts without a lineage acceptance, and the outcome predictor adds an exploration bonus for rarely tried targets. Test-attempt ceiling raised from 300 to 600 (owner decision 2026-12-18). Motivation and goals join the live loop (aether/core/initiative.py): motivation@1 with two owner goals picks the evolution pair, the lab task (scripts/lab_submit.py) and, in each idle pulse, an InitiativeCodelet focus that competes in the global workspace and is recorded in aether/state/initiative.json. Production evolution (D-6) stays the Owner's decision.

## 4.104 — Chat API audit fixes: bounded bodies, real storage errors, per-record writes, atomic send limit

- `aether-api/worker.js`: request bodies are read as a stream and cancelled past the limit (AR-01, 413 instead of reading everything); a KV list/read/write failure answers 503 `storage_unavailable` instead of an empty history, and an unreadable record is skipped and logged by id (AR-02).
- Only the records that change are written: a send writes its own message, a result writes the answered message and one reply with a deterministic key. The whole history used to be rewritten, so a stale copy could overwrite a status set by a concurrent request and one message cost up to 100 KV writes (AR-03); concurrent duplicate results now share one reply.
- Message ids start with a millisecond time (`t…`), so only the newest 100 records are fetched; older UUID ids are read until their TTL ends (AR-05).
- `/api/send` uses the Cloudflare rate-limiting binding `SEND_LIMITER` instead of a KV get/put counter (AR-04); `/health` reports the deployed commit (`GIT_SHA`); the deploy workflow pins `wrangler@4.68.0` (AR-06).
- Behaviour tests: `tests/aether-chat-api.test.mjs` (part of `npm test`).

## 4.103 — External scheduler starts recognised by who started them

- `aether_lab_submit.yml`: 4.100 marked scheduler starts with a custom run name, but the health checks match runs by name, so "Aether Lab submissions" could look stale. The run name is the workflow name again; an external start is a `workflow_dispatch` that `github-actions[bot]` did not trigger.

## 4.102 — Audit fixes: lab submissions run the commit they name, transient npm signature retry, explicit rollback refusals

- `aether_lab_submit.yml` checks out `github.sha` instead of `main`, so the code that proposes is the commit reported as `project_sha` (a push between dispatch and job start used to mix them).
- `supply-chain.yml` retries `npm audit signatures` up to three times only on the transient `EMISSINGSIGNATUREKEY` (3 of 40 recent runs failed on it); any real signature problem still fails at once.
- `scripts/aether-rollback-evolution.sh` names the reason when the commit does not exist or is not on `main` (run 48760368489 failed with no message).
- The health check is dispatched every 3 hours by the `ecooorg-scheduler` Cloudflare worker (the comment claimed a 50-minute restart that no longer existed); pulse and controlled test evolution are dispatched there too, because GitHub fired 5 of 48 pulses and 12 of 96 attempts.
- Test fix: a closure in `test_evolution.py` no longer reads the loop variable late (ruff B023).

## 4.101 — Grounding probe passes the controlled-execution path gate again

- `aether_grounding_probe.yml` failed since 2026-12-08 with "Expected file is outside REVERSE_CWD_ROOT": the stricter path gate also confines the expected-output file and the fixture directory, which live beside `mini-project`. The probe now sets `REVERSE_CWD_ROOT` to the fixtures directory (still read-only, network-less Docker).

## 4.100 — Chains no longer idle for their slot

- `aether_lab_submit.yml` accepts `trigger=external` (started hourly by the Cloudflare worker `ecooorg-scheduler`) and stops its own self-chain while an external run exists, so no job sleeps for a slot; pip is cached; health-check and workflow-log archive run every 3 hours (health thresholds adjusted).

## 4.99 — Owner rules: direct-to-main and Actions-minutes economy

- `AGENTS.md` begins with the owner's rule that assistants change `main` directly (no pull requests, branches or extra confirmations) and carries the binding Actions-minutes economy rules of 2026-12-18. `aether_ci.yml` cancels runs superseded by a newer push on the same ref. No test or gate changed.

## 4.98 — Nightly sleep no longer fails on a memory.db rebase conflict

- Nightly sleep run 50020861707 (2026-12-17 09:28 UTC) failed at "Persist Aether state": controlled test-evolution evidence commits changed binary `aether/memory/memory.db` on `main` while sleep ran, so `git rebase` stopped on a conflict and the nightly acceptance failed with it. The persist step now retries up to three times; on a `memory.db` conflict it keeps the copy on `main` (only that night's consolidation rewrite is dropped, the next night redoes it), logs a warning, and still pushes the state files. Any other conflict still fails the step.

## 4.97 — Lab adapter spreads over tasks; sleep summary survives a slow API

- C5.1: the 22:57 lab run wrote 0 of 6 candidates. All 12 model answers were already accepted solutions for `repeated_in_order` and `dedupe_stable`, which the task choice kept picking. A task whose answer was known or broken is now excluded for the rest of the run. Test added.
- Nightly sleep (22:51 UTC) failed acceptance: the paginated artifact-size listing in the G3 summary step took longer than 20 s, its timeout crashed the step and the invariant outputs were never written. The listing now has 120 s and a timeout is reported as "unavailable"; the invariant outputs and acceptance checks are unchanged.

## 4.96 — Lab adapter retries lost slots on another task

- C5.1 runs wrote only 1–3 of 6 candidates: the model kept returning already accepted solutions for the same task, and a skipped answer left no trace, so the task choice picked the same task again. A known, duplicate or unparsable answer now counts as a pending attempt on its task (the choice moves on), and the run tries up to twice the requested count to fill its slots. Duplicates within one run are skipped. Tests added.

## 4.95 — Lab adapter submits 6 candidates per hour

- With 3 candidates per hour Reverse could make at most 72 attempts in 24 hours, below the 100 judged attempts that Aether_Lab pre-registered for C5.1. `aether_lab_submit.yml` now passes `--count 6`, the script's existing ceiling and the lab's intake per session. Model calls per run rise accordingly (one generation and one critic pass per candidate); no limit or safeguard changed.

## 4.94 — Lab adapter states the lab's task properties

- Aether_Lab 0.11.0 publishes metamorphic `properties` per task in `tasks.json` (order-free, duplicate-free, reversal-symmetric) and rejects candidates that break them. `scripts/lab_submit.py` now states them in the generation prompt and to the critic, so Reverse's candidates for C5.1 are judged on rules it was told. Aether_Genesis uses the same published data as a pre-filter. Test added.

## 4.93 — C5 sampler kept identical to Aether_Genesis

- `scripts/c5_flow.py` and its test are wrapped to Aether_Genesis's 100-column limit so the shared sampler stays byte-identical in both repositories. No behaviour change.

## 4.92 — C5 sampler counts guard-skipped runs as skipped

- C5.0 finding: 30 of the 42 "successful" attempt-lane runs (`aether_test_evolution.yml`) did no work. The C5 sampler dispatched them with the workflow token, so the actor guard (`github.actor == 'ecooorg'`, unchanged) skipped the attempt job while the router job succeeded. Only 12 runs made attempts (11 started by owner pushes, 1 by the schedule), so the real flow covered 6 of 24 hours, not 24.
- `scripts/c5_flow.py` (identical in Aether_Genesis, schema `c5-flow-sample@2`) now reads each successful run's jobs and counts a run whose work jobs were all skipped as skipped. Test added. The guard is not changed.

## 4.91 — Health check watches the lab chain

- The hourly health check now alerts (issue mentioning the owner) when `Aether Lab submissions` has no successful run for 3 hours or `lab-submissions` gets no commit for 4 hours: on 2026-12-14 the chain failed silently twice. Its peer is now Aether_Lab instead of the two labs that freeze on 2026-12-15.

## 4.90 — Sandbox enforces memory and CPU limits

- Review 2026-12-14: `memoryMaxBytes` and `cpuQuotaPercent` of `src/execution-sandbox.ts` were declared but never applied. They are now enforced for the whole process tree with `prlimit` (data-segment ceiling; CPU budget = wall timeout x percent); when the host has no `prlimit`, `limitsEnforced` is false and a limitation says so. Invalid values are refused.
- New `requireIsolation`: refuse to run when only the process-group fallback exists; results carry `isolationEnforced`.
- The lab submission chain continues after a cron-started run too. Planned: move committed runtime state out of the public tree after the experiment period.

## 4.89 — Lab adapter actually runs

- `aether_lab_submit.yml` ran `python scripts/lab_submit.py` without the repository on the import path, so `import aether` failed and `|| echo` hid it: no candidate ever reached Aether_Lab. The step now sets `PYTHONPATH` to the workspace and no longer hides a failure.

## 4.88 — Lab submission chain guard fixed

- The one-chain guard in `aether_lab_submit.yml` (4.84) passed a jq filter with broken quoting, so the step failed and the next hourly run was never dispatched. The filter is now single-quoted with the run id spliced in.

## 4.87 — MIT license

- Owner decision 2026-12-14: every ecooorg project repository uses the MIT license. The root `LICENSE` file is added; `package.json` already declared MIT. No code change.

## 4.86 — Memory database budget 16 MiB

- Owner decision 2026-12-14: `aether/memory/memory.db` passed the 8 MiB early-warning budget through automated state commits, which turned `main` red. The budget in `tests/aether/test_state_size_budget.py` is raised to 16 MiB so no data has to be shortened during the experiment period; the 1.5 MiB graph budget is unchanged. Nightly compaction is unchanged.

## 4.85 — Aether_Lab adapter uses Reverse's own mechanisms

- Owner request 2026-12-14: the lab must compare the architectures, not thin adapters. `scripts/lab_submit.py` now chooses tasks with Reverse's outcome predictor (`aether.core.outcome_predictor.predict`, shrinkage from task to family to global, on Reverse's judged lab records) plus an exploration bonus, sends the predictor's `p_validated` as its self-model forecast, keeps the Reflexion-style judge lessons in the prompt and runs an independent critic pass on the strong cascade that may return one corrected candidate.
- The next-run dispatch no longer fires when a run was cancelled.
- Unchanged: evolution pipeline, acceptance rules, `evolution_enabled=false`, D-6.

## 4.84 — Lab submission chain never forks

- `aether_lab_submit.yml` dispatches its next run only when no other run of it is queued or waiting, so a manual start or the cron backstop cannot create a second hourly chain.

## 4.83 — Aether_Lab adapter: cost and self-forecast

- Aether_Lab 0.7.0 compares architectures on what they spend and scores their forecasts of their own success (self-model probe). Each submission from `scripts/lab_submit.py` now carries the Gemini requests and tokens it used (read from the per-pulse counters of `aether.llm.gemini_client`), the seconds spent, and Reverse's forecast that the lab accepts it (Laplace rate of its own judged candidates on that task).
- Unchanged: evolution pipeline, acceptance rules, `evolution_enabled=false`, D-6.

## 4.82 — Aether_Lab adapter: solve tasks

- Aether_Lab 0.6.0 added correctness tasks (`kind: solve`: max subarray, increasing run, LIS, bracket matching, run-length encoding, coin change). `scripts/lab_submit.py` now asks for a correct implementation from the task's rules and examples instead of a faster version of a baseline; speed tasks are unchanged.
- Unchanged: evolution pipeline, acceptance rules, `evolution_enabled=false`, D-6.

## 4.81 — Aether_Lab adapter (shared proving ground, lab phase L3)

- Owner decision 2026-12-14: Aether_Reverse and Aether_Genesis are compared in one neutral lab, `ecooorg/Aether_Lab`.
- `scripts/lab_submit.py`: Reverse proposes candidates for the lab tasks published in `tasks.json` with its own Gemini layer (`aether.llm.gemini_client`, model cascade, per-pulse budget). Its mechanism is outcome feedback: the prompt carries the lab judge's verdicts on Reverse's earlier candidates for the task. Known accepted solutions are not resubmitted; a task where its last 12 candidates found nothing new is skipped.
- `.github/workflows/aether_lab_submit.yml`: hourly self-dispatching run that commits `lab-submission@1` files to the `lab-submissions` branch; the lab pulls them read-only. No candidate code runs here and nothing on `main` changes.
- Unchanged: evolution pipeline, acceptance rules, `evolution_enabled=false`, D-6.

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
