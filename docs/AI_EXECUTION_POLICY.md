# AI execution policy

Moved from `AGENTS.md` (section 14 and the iteration-based development rules) on 2026-12-19 without changes of meaning, so that `AGENTS.md` can start with the Shared Core. `AGENTS.md` keeps a summary; this document is the full text and is binding in the same way. Section numbers 14.x are kept.

## 14. Autonomous execution and no-unnecessary-stops

This policy is mandatory for every AI assistant and every subsequent session working in this repository. It governs execution continuity; it does not expand permissions or override the delivery, security, roadmap, phase-order or owner-approval rules above.

### 14.1. Core requirement

When the owner authorizes a multi-step task, execute the entire authorized scope continuously and autonomously until every requested task and acceptance criterion is objectively verified. The task remains active until then.

Completing an individual step, creating a commit, pushing to `main`, starting CI, receiving an intermediate result or sending a progress update is not completion of the overall task. Do not voluntarily pause, abandon, defer or replace execution with a status-only response while a safe, authorized next action is available.

### 14.2. No unnecessary stops

Do not stop merely because an implementation step is complete, a commit was created, a test or workflow failed, a lint/type/build/format check found an error, documentation needs updating, an approach failed once, a progress report could be sent, the response is lengthy or an intermediate milestone was reached. These are normal engineering work. Diagnose, correct, verify and continue the plan.

### 14.3. Mandatory execution loop

For each active task:

1. Read applicable repository instructions, specifications, roadmap and actual Git state.
2. Identify the next incomplete authorized task and its acceptance criteria.
3. Implement that task.
4. Run the narrowest relevant checks, then all required broader checks.
5. Inspect actual results and complete relevant logs.
6. Diagnose failures, apply the smallest safe correction and rerun failed and affected regression checks.
7. Update implementation documentation, the applicable roadmap/checklist and changelog as required by this file.
8. Commit and push using section 2: small atomic fast-forward commits to `main`, guarded by the expected SHA.
9. Check the required workflows of the exact resulting commit SHA once (section 14.5); do not wait for unattended trials.
10. Continue with the next incomplete task until the entire authorized scope is complete.

A successful check for one step does not authorize stopping while other authorized steps remain.

### 14.4. Failure recovery and persistence

A failed test, build, CI workflow or deployment is an engineering problem, not an automatic reason to request owner intervention.

- Retrieve the complete relevant logs and identify the failing command, test, job or dependency.
- Determine whether the cause is implementation, test assumptions, environment, infrastructure or an external service.
- Apply the smallest safe correction; rerun the failed check and affected regression checks.
- Verify results against the exact commit SHA, then resume the original plan.
- Do not repeat an identical failing action without investigating it. For transient infrastructure failures, use reasonable backoff and retry; for deterministic failures, fix the cause.
- If one approach fails, investigate and try another reasonable, safe approach. Do not make unrelated changes merely to turn CI green or weaken security, architecture, compatibility or acceptance criteria.

### 14.5. CI and asynchronous operations (owner rule, 2026-12-12)

Owner rule, quoted: "Trials must run autonomously, and you must analyse the results only after my request. Spending limits on very frequent analysis is unproductive." Trials, lab sessions, test-evolution attempts, conductors and other long asynchronous runs work unattended. After starting or triggering one, the assistant records the run id and exact SHA in the changelog or checkpoint and ends its pass: it does not poll, wait for or analyse those runs until the owner asks. Exception: after its own push the assistant may look once at the required checks of that exact SHA and fixes forward a red `main` it caused. A run it has not seen finish is reported as pending, never as green.

### 14.6. Genuine blockers and owner intervention

A blocker means progress is impossible or unsafe with currently available permissions, information and tools. Examples include inaccessible required repositories/tools, credentials unavailable through an authorized mechanism, an unavailable mandatory external service with no safe alternative, a destructive action requiring approval, an irresolvable material specification conflict, or a security/legal/safety prohibition.

Failing tests, red CI, lint/type/build/format errors, merge conflicts that can safely be resolved, unfamiliar code, missing details discoverable in the repository and documentation work are not blockers by themselves. Before declaring a blocker, investigate and exhaust reasonable safe alternatives.

Request owner intervention only for a genuine remaining blocker. State: (1) the exact blocked task; (2) the precise technical or authorization constraint; (3) evidence; (4) alternatives attempted; (5) why they failed; (6) the minimum specific owner action; and (7) independent tasks that can continue. Do not ask broad questions or ask for information already present. Continue every independent unblocked workstream.

### 14.7. Progress reporting

Progress updates are informational and never terminate execution. Send concise updates at meaningful milestones, such as a significant implementation step, a resolved CI failure, a completed roadmap phase or a genuine blocker. After an update, resume work whenever a safe authorized action remains. Do not declare completion while any required criterion is incomplete, skipped or unverified.

### 14.8. Durable checkpoint and session continuity

Maintain `docs/EXECUTION_STATE.md` as the durable checkpoint for the current multi-step execution. It complements, and never replaces, `docs/ROADMAP.md`, which remains the single source of truth for project and phase status.

The checkpoint records the overall authorized objective, governing roadmap/specification, completed work with verification evidence, current task and status, exact latest commit SHA, relevant Actions run IDs/conclusions, known failures and diagnosis, remaining tasks in execution order, genuine blockers and the precise next action. Update it after each significant milestone and before any unavoidable interruption.

On every new or resumed session:

1. Read this policy and all task-relevant project instructions.
2. Read `docs/EXECUTION_STATE.md`.
3. Inspect the actual Git state and latest commit.
4. Verify evidence for reported tests and workflows; do not trust a checkpoint without checking it.
5. Resume from the first incomplete task without unnecessarily repeating completed work.

If a platform, context, execution or tool limit forces an interruption, preserve the checkpoint and make the next action explicit. A checkpoint is a handoff aid, not proof that its claims are true.

### 14.9. Execution status and completion

Use exactly these execution statuses in `docs/EXECUTION_STATE.md`:

- `IN_PROGRESS` — authorized work remains or required verification is pending.
- `BLOCKED` — a genuine blocker remains after reasonable alternatives have been exhausted.
- `COMPLETE` — every authorized task and acceptance criterion is satisfied and verified, including required checks for the final commit SHA.

Do not use `DONE` as the overall execution status for an individual commit or intermediate task. These execution statuses are separate from the lowercase project/roadmap vocabulary in `docs/ROADMAP.md`; do not replace or conflate the two.

A task is `COMPLETE` only when every in-scope roadmap item is implemented, all acceptance criteria and required tests pass, required CI workflows pass for the final SHA, security/regression checks are satisfied, documentation matches actual behavior, no required step was silently skipped, and remaining limitations/external dependencies are documented. Otherwise keep it `IN_PROGRESS`, or `BLOCKED` only when the blocker definition above is met.

### 14.10. Authorization boundary

This policy does not grant permissions or authorize actions outside the owner's request. Preserve branch protections, expected-SHA fast-forward delivery, secret handling, protected paths, destructive-operation safeguards, phase dependencies and explicit owner decisions. Within those boundaries, prefer autonomous execution over unnecessary confirmation. When the owner authorizes a complete plan, that authorization remains valid for all subsequent steps within that scope until completion or a genuine blocker requiring owner action.

## 15. Iteration-based development and assistant reporting

- The project uses Evidence-Based Verification Iterations, not time countdowns, as its development-readiness model.
- Never report an elapsed-time countdown for development, gate closure, scenario-iteration acceptance or readiness. Report the exact remaining tasks and verification iterations instead.
- Every status update and owner-facing readiness report must state: remaining tasks, remaining verification iterations, completed/required iterations for each active gate, missing scenario IDs, and any owner decision still required.
- A Verification Iteration is a uniquely identified, reproducible scenario run bound to a source SHA and evidence digest, reviewed by an independent Critic and integrity-verified. Re-running the same scenario does not increase distinct scenario coverage unless the gate explicitly requires independent repetitions.
- Use logical time for accelerated simulation of timers, expiry and schedules. Mark the time model in evidence. Do not use logical-time simulation to claim real persistence, backup, crash recovery or external-infrastructure durability; those scenarios require real infrastructure evidence, but readiness is still counted by completed scenarios rather than elapsed time.
- Gates close on required scenario coverage, quality thresholds, negative tests, independent review and evidence integrity. A workflow's cron schedule is an execution trigger, never a readiness unit.
- When exact iteration counts are not yet defined for an open workstream, create the scenario/task breakdown before reporting a numeric estimate. Do not invent an iteration count or convert elapsed time into an iteration.
- Preserve `evolution_enabled=false` until every launch gate passes and the owner separately authorizes activation.


## 14.9 Self-improvement documentation contract

For model selection, role assignment, capability measurement, learning or evolution-memory work, read docs/SELF_IMPROVEMENT_SYSTEM_SPECIFICATION.md and the relevant specialized specification. These define target responsibilities and lifecycle contracts; they do not expand execution authority, create a new product track or override NEXT.md, the maintenance-only boundary, security gates or owner decisions. A planned model router or capability benchmark must not be described as implemented. See docs/DOCUMENTATION_COMPLIANCE.md for the target documentation gate.
