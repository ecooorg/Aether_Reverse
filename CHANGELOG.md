## 4.141 — Digest-bound cross-arena receipts

Reverse now binds each applied twin patch to exact Lab result and patch bytes, baseline/result tree digests, and Lab evaluator provenance. The receiver workflow attaches the independent post-check receipt to `APPLIED.json`; missing evaluator provenance fails closed. Live core and self-evolution remain untouched.

## 4.140 — Owner-approved 500 MiB Aether-data ceiling

Raised Reverse's fail-closed Aether-data source-tree guard and configured limit to 500 MiB, aligned with Lab's projected store-write ceiling. This changes only the authorized capacity boundary; it does not prune data, alter retention, or enable self-evolution.

## 4.139 — Authenticated private Lab task and feedback reads

Reverse now reads Lab tasks and judged feedback only from the explicitly mounted private Aether-data store. The submission and initiative paths fail closed when the private store is unavailable and reject path traversal; both workflows use the existing scoped read credential with sparse checkout. No private ledger content is copied into Reverse artifacts or public repositories. Self-evolution remains disabled.

## 4.138 — Repair stale documentation links

Updated architecture and capability documentation to link to the active `NEXT.md` queue instead of the removed ROADMAP file. This repairs the repository Structure gate without restoring a duplicate roadmap.

## 4.137 — Arena target synchronization and rollback paths

Rebuilt the Reverse receiver snapshot at the canonical `arena_target/` path and corrected the independent rollback drill to restore that same target. Added workflow contract tests. No production or test self-evolution was enabled.

## 4.136 — Documentation source-of-truth and archive cleanup
AI-only documentation and tooling cleanup: made `AGENTS.md` the sole instruction entry point and removed the duplicate root README; archived the superseded Aether specification, GROUND/TRACE and product roadmaps, audit log, execution checkpoint, operations guide and retired self-evolution policy in private Aether-data; removed obsolete documents and tests that asserted historical snapshots; made `NEXT.md` the active task queue and changed the readiness dashboard and six-hour digest to read it; aligned Owner authority wording with AI-chat-only decisions; corrected current runtime-state tests to inspect settings/autonomy files rather than prose; fixed links and removed retired workflow references. Shared Core and all safety gates remain unchanged; no self-evolution or promotion authority was enabled.

## 4.135 — Diagnostics freshness and workflow signal quality
The collector now flags stale private Lab status snapshots, ignores skipped self-heal runs and its own collector run when identifying current activity, and only raises workflow warnings for actionable failures.

## 4.134 — Snapshot after successful Worker deployment
The diagnostics collector now publishes an initial snapshot after a successful authenticated Worker deployment; subsequent refreshes remain owner-session-triggered and rate-limited.

## 4.133 — Initial diagnostics snapshot on deployment
The read-only diagnostics collector now also runs after an owner-authored change to its workflow file, providing a first snapshot immediately after initial deployment; ongoing refresh remains owner-session-triggered and rate-limited.

## 4.132 — Follow Control Center asset redirects
The Worker smoke test now follows the expected static-asset redirect before validating the Control Center document and its final response code.

## 4.131 — Worker deployment verification
Added explicit status diagnostics to the Worker smoke checks so the private diagnostics API and Control Center static asset are independently verified.

## 4.130 — Control Center hardening
Corrected collector workflow secret interpolation, made rollback counts explicit, and added Reverse's latest attempt to the event timeline. The v1 dashboard remains read-only.

## 4.129 — Aether Control Center v1
Owner-only read-only diagnostics for Reverse, Genesis and Lab; authenticated Worker API; on-demand snapshot collector; encrypted short-lived cache; overview, agent metrics, private Lab aggregates, consistency warnings and experiment timeline. No agent execution or state mutation.

## 4.128 — Archive guard test
Docs only: added regression checks that superseded launch plans stay out of active paths and instructions.

## 4.127 — Documentation cleanup
Docs only: kept NEXT.md within its UTF-8 budget; no runtime changes.

## 4.126 — Checkpoint cleanup
Docs only: restored checkpoint headings without duplicating task status.

## 4.125 — Test cleanup
Docs only: removed test dependency on an archived plan.

## 4.124 — Reference cleanup
Docs only: removed active links to archived plans.

## 4.123 — Archive superseded documents
Docs only: moved stale plans and dated snapshots to private Aether-data.

## 4.122 — Documentation map size correction

Docs only: condensed the navigation index to comply with its existing size budget. No runtime changes.

**Verification:** exact-SHA checks pending.

## 4.121 — Model-tier terminology clarification

Docs only: use MR0–MR3 for model requirements, distinct from Reverse's L0–L3 preservation scale. No runtime changes.

## 4.120 — Self-improvement documentation

Docs only: added system, routing, roles, lifecycle, capability, memory and compliance specifications plus the requirements registry. No runtime changes.

## 4.119 — Initiative trace (shadow)

Owner decision 2026-12-19: GO for every shadow task. `aether/core/initiative_trace.py` records, without changing any live choice, the `no_action` share, a reproducible trace of each pulse's choice, goal continuity (`previous`, `streak`) and the prediction made before the outcome (G6-10..G6-13, docs/AETHER_MOTIVATION.md). State: `aether/state/initiative_trace.json`, `aether/state/initiative_history.jsonl`.

Follow-up 2026-12-20 (4.119, no version change): `aether/memory/memory.db` (27 MB, committed up to 220 times a day, about 23 MB of new history per day) now lives in the private `ecooorg/Aether-data` (`reverse/memory.db`, daily xz slices in `reverse/memory-slices/`). Pulse, sleep, measurement and test-evolution workflows load it before their first Aether step and save it after their last (`scripts/memory_store.py`; row-level merge with `scripts/merge_memory_db.py`, so concurrent writers lose nothing; fail-soft: without the token or Aether-data the old commit-to-main path runs). Main keeps one snapshot per day for CI and backups. Protected-ring files changed (`.github/workflows/`, `tests/aether/test_workflow_safety.py`) on the owner's instruction in the conversation of 2026-12-20: "Да, делай этот пункт" (move memory.db to Aether-data as daily slices; recommended by the assistant, approved by the owner).

Follow-up 2026-12-20 (4.119, no version change): `.github/workflows/aether_selfheal.yml` re-runs a failed run of Supply chain, Aether CI, accelerated G3/G4 acceptance, Structure or Capabilities once (failed jobs only), on the failure itself and in an hourly sweep. It changes no code, tests, state or autonomy; a second failure stays red (owner: "Добавляй пункт 1").

Follow-up 2026-12-21 (4.119, no version change): `.github/workflows/twin-apply.yml` and `scripts/twin_apply.py` apply the accepted Arena patch (best round gain, one per round, from the private Aether-data verdicts) to `twin/` in main with an automatic commit; the live core is never touched, a patch that does not apply or compile is skipped (owner: "да").

Owner decision 2026-12-21 (4.119, no version change): real continuous evolution. `security.a2_require_measured_effect: false` and `security.a2_pace_per_week: 168` in settings.yaml: A2 publishes a candidate that is test_validated and passed the remote checks without a measured gain, up to hourly; tests, remote checks, one-file path policy and probation rollback stay (`aether/core/autonomy.py`).

## 4.118 — Shared Core v5

Owner decision 2026-12-19: the run data in Aether_Lab (including the copies of this repository's artifacts and logs) is bounded to 100 MB as daily slices (Core C2 exception). AGENTS.md carries Core v5; this repository keeps its own state in full.

## 4.117 — memory.db merge driver; nightly sleep no longer cancelled

The nightly sleep failed since 2026-12-18 (run 50468082931: "expected three persisted observation IDs, found 0"): on a rebase conflict it kept main's memory.db whole, and the continuous test-evolution chain rewrites memory.db every few minutes, so the night's observations were always dropped. `scripts/merge_memory_db.py` is now a Git merge driver for `aether/memory/memory.db` (`.gitattributes`, registered in the sleep, test-evolution and measurement workflows): rows only one side added are inserted, rows only one side changed are taken, nothing is deleted; a schema difference stays a conflict. The sleep keeps the shared `aether-cognitive-lock` (it must not run beside an evolution attempt), but there a newer pending run cancels the older one, and the test-evolution chain kept cancelling the waiting sleep (five nights in a row); an attempt is no longer queued while a sleep run waits (route job, any trigger; the chain's own dispatch too), and the finished sleep restarts the chain (workflow_run).

## 4.116 — Shared Core v4

Rulesets protect only `main`; the former branches `workflow-logs`, `lab-submissions` and `aether-evolution-lineage` were deleted on 2026-12-19 after their copies were verified (Aether_Lab `retire-branches.yml`). AGENTS.md section 2.2 names the only remaining refs: the disposable `aether-test-evolution/<id>` and `aether-drill/<id>` branches.

## 4.115 — main is the only permanent branch (Core C2)

Owner decision 2026-12-19: no data branches. The evolution lineage moved from the branch `aether-evolution-lineage` to patch files in `aether/state/lineage/` on main (replayed with `git am --3way`; a reset moves them to `lineage/dropped/<time>/` instead of discarding them; the two accepted candidates were carried over). Lab submissions leave as the artifact `lab-submissions` of `aether_lab_submit.yml` (no push; the job is read-only), and Aether_Lab pulls them. Workflow logs are archived by Aether_Lab in `data/logs/Aether_Reverse/` (compact per Core C2); `archive_workflow_logs.yml`, its script and test were removed here, the branch `workflow-logs` moved there unchanged. The lab feedback is read from `data/lab-ledger/` on Lab main. Shared Core v3 in AGENTS.md.

## 4.114 — AGENTS.md: Shared Core v2 and current evolution state

Shared Core v2 (precedence limit for security, data held in full in private data repositories, Releases are not main, no retention periods, one commit per logical change). Aether_Reverse project rules now describe autonomy level A2 (active since 2026-12-18) and the continuous test-evolution chain, no longer say experiments run only in the Lab, list every workflow, and say that overflow documents are archived, never deleted. The AGENTS.md size limit in test_docs_budget.py is 100000 bytes; keep the file small anyway.

## 4.113 — AGENTS.md: shared core plus project rules

AGENTS.md now starts with Rule 0, a start-here paragraph and the Shared Core v1 used identically in all ecooorg repositories (precedence, data in GitHub, Actions minutes, safety, honesty, working with the owner, delivery), followed by the Aether_Reverse project rules, which keep all previous content. The long autonomous-execution policy (old section 14) and the iteration-based reporting rules moved unchanged to docs/AI_EXECUTION_POLICY.md; AGENTS.md keeps a summary and links. A hash check of the Core runs in tests/check-structure.mjs.

## 4.112 — Owner rule 1: data retention

AGENTS.md now carries Owner rule 1 (2026-12-19): all project data that matters is kept permanently in a GitHub main (experiment and evolution data in Aether_Lab/data/, sensitive data in the private Aether-data); artifacts, branches, Cloudflare and browser storage are working copies mirrored hourly by Aether_Lab data-archive.yml. The version paragraph was tightened to stay inside the AGENTS.md size budget (its quoted owner rule is unchanged).

## 4.111 — Chat records kept permanently; OIDC-only export

Owner decision 2026-12-19: no project data may live only in a cloud. Chat records in Cloudflare KV no longer expire (the 30-day TTL is gone) and a new GET /api/export returns every record decrypted, authorised only by a GitHub Actions OIDC token for audience aether-chat-export issued to ecooorg/Aether_Lab data-archive.yml on main (signature checked against GitHub's JWKS; no shared secret). Aether_Lab's data archive copies the export hourly into the private repository ecooorg/Aether-data.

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
