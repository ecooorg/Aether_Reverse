# Aether evolution protocol

## Current release safety posture

Autonomous source mutation is disabled (`evolution_enabled: false`). A safe implementation must apply a candidate patch in an isolated Git worktree, run Aether and Reverse validation, compare explicit metrics, and atomically commit only after all gates pass. On any failure it must discard the worktree and record the reason.

The current Critic enforces protected paths and the explicit allowlist. `git_sync.py` refuses autonomous commit/rollback calls rather than pretending those mechanisms exist. The sleep cycle performs memory consolidation and static source indexing only.

## Required gates before enabling evolution

- Candidate is limited to one allowlisted source file.
- ConsciousHypothesis includes target, intervention, expected effect and risks.
- Critic score is at least 0.70.
- Baseline and candidate tests run in isolated worktrees.
- `npm ci --ignore-scripts`, `npm run build`, `npm test` and relevant capability gates pass.
- No protected path or workflow is modified.
- Rollback is verified before enabling commits.


## Proposal-only experiment command

The owner may issue /experiment followed by a goal. When Gemini is configured, Aether asks the deep model for one low-dimensional ConsciousHypothesis (target, intervention, expected effect and risks), then runs the Critic's explicit path allowlist and historical-risk simulation. The result is proposal-only even when the Critic approves it. No file is edited or committed.

This provides the hypothesis and review stage; R-21 remains open until isolated worktree application, baseline/candidate test and metric comparison, atomic commit and verified rollback are implemented.


## Isolated evolution pipeline (implemented, disabled)

When evolution_enabled is deliberately enabled, Aether can request a one-file unified diff for the Critic-approved allowlisted target. It rejects file creation/deletion, rename, binary/mode changes, path traversal, multiple files and protected paths. The candidate is applied only in a detached Git worktree.

Baseline and candidate both run npm build, npm test and the Aether/reverse pytest suite. Candidate validation runtime is compared with baseline. A successful candidate is committed as a direct child of the inspected main SHA and pushed to main only if origin/main has not moved; no branch or PR is created. A workflow_run guard reverts an evo(reverse) commit if Aether CI, Capabilities, Structure or Supply chain fails.

The feature remains disabled in aether/config/settings.yaml. It has not been exercised with evolution_enabled=true, and therefore is not yet considered verified. Branch protection or missing write permissions will cause the push to fail closed.


## Git safety test coverage

Aether tests construct a temporary local bare remote and verify that commit_evolution creates a direct fast-forward child of main. A second test advances the remote independently and confirms that the candidate is rejected when origin/main no longer equals the inspected SHA. The rollback workflow YAML is included in CI parsing. These tests do not simulate a full Gemini-generated patch or a remote workflow_run revert; R-21 remains open.


## Readiness audit — 2026-12-07

The commit boundary now independently enforces a numeric Critic approval score of at least `security.critic_min_score` (default 0.70), even if a caller passes `approved: true`. Missing, malformed, out-of-range or below-threshold scores fail closed. The hypothesis must also contain a non-empty target, intervention and expected effect. Regression tests cover the below-threshold and missing-score cases. Candidate diffs are capped at 100 KB and symlink targets are rejected. If bookkeeping fails after a successful remote push, the result is now reported as `applied_unlogged` with the published commit SHA—not falsely labelled `rolled_back`; this status still requires manual inspection because it does not perform a remote rollback.

### Release blockers (do not enable autonomous source mutation)

1. **Execution isolation is not yet a security sandbox.** Candidate build and test commands currently run as the same OS user as the Aether process, inherit its environment, and the candidate worktree reuses the main checkout's `node_modules`. This is insufficient for executing model-generated code: environment secrets, Git configuration/credentials, filesystem access and outbound network access have not been proven inaccessible. A container/VM sandbox with no secrets, no write access to the host checkout, and restricted or disabled network is required.
2. **Remote CI/rollback trigger is not demonstrated.** The evolution commit is pushed from a GitHub Actions job. If that push is authenticated with the repository's `GITHUB_TOKEN`, GitHub suppresses the normal downstream `push` workflow trigger. The current `workflow_run` rollback therefore cannot be assumed to observe the evolution commit. A separately configured GitHub App/PAT identity that triggers required checks, or an equivalent explicit dispatch-and-wait protocol, must be implemented and tested. Do not assume that a green pre-commit local suite is equivalent to remote branch checks.
3. **Rollback is only partially exercised.** Existing tests verify local worktree reset and fast-forward/stale-main behavior using a temporary bare remote. They do not exercise a real failed Actions run followed by the remote revert workflow, nor prove recovery from a failed/partial push, concurrent updates, or a rollback push rejected by repository rules.
4. **No end-to-end candidate trial has passed.** There is no recorded trial using a real model-generated patch, complete baseline/candidate validation, production-equivalent isolation, remote checks and verified remote rollback.

### Required acceptance gates

- Run candidate code only in a disposable, credential-free sandbox; mount only the minimum read-only inputs and a writable candidate directory. No GitHub/Gemini secrets or checkout credentials may be present in the sandbox.
- Enforce CPU, memory, process, disk and wall-clock limits; disable network by default.
- Verify patch path, file identity, diff size, syntax and policy before execution; re-check the exact candidate commit and diff immediately before publication.
- Require independent baseline and candidate test results, capability checks and measured regression limits; preserve machine-readable logs and provenance.
- Publish only through an identity whose push is proven to trigger the required remote workflows; wait for every required check and fail closed on missing, skipped or timed-out checks.
- Demonstrate remote rollback against a disposable test repository, including a deliberately failing required check and concurrent main update; verify the resulting main tree and commit ancestry.
- Keep `evolution_enabled: false` until all gates above have passing evidence and an owner-approved trial record.

**Current decision: NOT READY for autonomous source mutation.** Proposal-only hypothesis generation and ordinary Aether operation remain available. The 2.0.44 CI results validate the existing repository baseline; they do not satisfy the evolution-specific acceptance gates above.
