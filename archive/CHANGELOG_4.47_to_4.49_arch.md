# Changelog entries 4.47 to 4.49 (moved from CHANGELOG.md, text unchanged)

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
