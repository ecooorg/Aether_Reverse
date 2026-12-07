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


## Controlled-readiness implementation — 2026-12-07

### Gate 1 — disposable execution sandbox

Candidate validation no longer executes directly on the Aether runner. The trusted workflow builds `aether-evolution-sandbox:node22-python312` from a deliberately minimal Docker build context containing only the lockfile, package manifest, Python requirements and sandbox Dockerfile. The image uses Node 22 and Python 3.12.

Each baseline/candidate command runs in a fresh container with:
- `--pull=never`: execution cannot fetch an unreviewed image;
- `--network=none`, no inherited host environment or API credentials;
- read-only source bind mount at `/input`;
- a 1 GiB bounded writable `/workspace` tmpfs and 512 MiB `/tmp`;
- read-only container root, all Linux capabilities dropped, no-new-privileges;
- 2 GiB memory, 2 CPUs, 128 processes, bounded file descriptors and command timeout;
- no checkout `.git` metadata, Docker socket, host home or credential mounts.

The candidate is copied from the read-only input into the disposable tmpfs before commands execute. Docker absence or image absence fails closed. Aether CI builds the image and runs a sandbox smoke test for runtime versions, no-network behavior, no-secret environment, read-only input and bounded writable workspace. This tests the actual container invocation, not merely its command construction.

### Gate 2 — explicit remote CI dispatch and wait

After a candidate commit is pushed, Aether explicitly dispatches `aether_ci.yml`, `capabilities.yml`, `structure.yml` and `supply-chain.yml` against `main` using the workflow token. Capabilities and Structure are dispatched for Ubuntu only; the remaining workflows use their normal workflow-dispatch settings. Aether waits for runs whose head SHA exactly matches the published candidate. Missing runs, failed runs and timeouts are failures, not implicit passes.

The pulse/sleep workflow tokens now request `actions: write` in addition to contents write. The rollback workflow also accepts a narrowly scoped manual dispatch carrying the exact candidate SHA. If dispatch or any remote gate fails, Aether requests rollback and waits for a successful rollback run plus the corresponding revert commit in main history. A candidate is reported as `applied_verified` only after every remote gate succeeds; otherwise it is reported as `rolled_back` only when the remote revert is independently observed, and as `applied_unverified` when recovery cannot be proven.

### Gate 3 — remote rollback mechanics and tests

The reusable `scripts/aether-rollback-evolution.sh` script is used by the GitHub Actions rollback workflow. It verifies the full commit SHA, `evo(reverse):` subject, single parent, exactly one changed file and the source allowlist. It uses a normal revert commit (never a force push), retries if main advances, and refuses conflicts or branch-rule rejections.

Aether tests run this exact script against a disposable local bare Git remote: they publish a synthetic evolution commit, invoke rollback, verify that the remote tree returns to the baseline tree and check the revert marker in remote history. A negative test confirms that ordinary commits are refused. Additional tests exercise remote-check dispatch outcomes with a fake GitHub CLI, including the failed-check-to-rollback path. These are deterministic integration/unit tests; they do not claim that a real production main-branch rollback has been triggered.

### Remaining acceptance gap

The production setting remains `evolution_enabled: false`. Before enabling it, the new Aether CI run must pass the actual Docker build/sandbox smoke test and all regression tests. The workflow-token dispatch protocol must then be observed in a real GitHub run with the exact candidate SHA. A deliberately failing candidate must be exercised only in a disposable GitHub repository or an isolated test branch with an independently verified revert; it must not be injected into production `main`. No such real GitHub failure/rollback drill is claimed yet.
