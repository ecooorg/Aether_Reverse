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
