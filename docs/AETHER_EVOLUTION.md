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
