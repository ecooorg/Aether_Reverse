# Changelog entries 4.39 to 4.43 (moved from CHANGELOG.md, text unchanged)

## 4.43 — Canonical candidates before the pre-screen; baseline validation cache

- EV-09: `evolution._canonicalize_generations` runs the canonical printer on each candidate text before the E4 pre-screen, so the measurement and the 140-character style check see the form that will land (attempts 88 and 89 rolled back for an overlong line and format drift). The later formatting step is unchanged and idempotent.
- B2/CG-05 (approved task; owner request 2026-12-11 to speed up attempts): the test lane reuses a passing baseline sandbox validation when the key matches. The key is the git tree without `aether/state` and `aether/memory` plus the validation script text (a key on the exact SHA never hits, because every attempt commits state). A pass is reused at most twice and for 24 h; failures are never cached; production never uses it; candidate validation, Critic, T2-03 and remote checks are unchanged. Cached seconds feed the same 2x runtime check. Entry: `baseline_validation_cache` in `test_evolution_trial.json`, `phase_timings.baseline_cache_hit`.
- Tests: `test_baseline_cache.py` (new). Four source-order tests (`test_candidate_gates`, `test_candidate_prescreen`, `test_candidate_generation`, `test_workflow_safety`) matched the literal call `baseline_validation=_validate_sandbox_tree(baseline_root)`; the call is now `_baseline_validation_with_cache(...)`, so their needle changed with the same ordering assertions, and the wrapper test checks that it still delegates to `_validate_sandbox_tree`.
- Not changed: gates, thresholds, allowlist, protected paths, sandbox limits, remote checks, rollback, `evolution_enabled=false`, the 147 ceiling.

## 4.42 — Record attempt 90: first exact-count E4 evidence

- Documentation only. Attempt 90 (`48855923817`, base `3ae88e5`, 4.41.0) steered to M-05 `analysis-source.ts` after the nightly index admitted it (3 evidence items, robustness 0.964; T2-03 unchanged). The pre-screen chose the deterministic operator `read_file_direct`: 47.5% fewer file-system operations, 7/7 interleaved wins, p 0.0078, noise floor 0, correctness digest unchanged, three E4 items in `details.e4_shadow.ops`. Remote checks passed on test ref `46135bc` (`48857129645`, `48857132981`, `48857137127`, `48857140898`); the ref was deleted and verified.
- Honest limits: test lane and shadow only, nothing merged to `main`; the wall-time metric showed no effect (0.026 below floor 0.077), so the top-level `e4_shadow.status` is `rejected`; fewer operations do not prove a speedup; the production publication gate still fails closed.
- Not changed: gates, thresholds, allowlist, protected paths, sandbox limits, remote checks, rollback, `evolution_enabled=false`, the 147 ceiling.

## 4.41 — Sandbox validation names the files with formatting drift

- Attempt 89 (`48854719616`, 4.40.0, `benchmark-engine.ts`, M-03) was `rolled_back`: all three pre-screen candidates carried a line over 140 characters and the sandbox `format_check` failed, but the kept tail was cut base64 and the file was unknown. `failure_summary` now says `format drift: <files>` (payload dropped). Test added in `test_evolution.py`.
- Finding: wall-time pairs (M-03 targets) currently produce candidates that fail style gates; the 4.39 change moved attempts from validated-but-useless (`analysis-binary.ts`) to rolled back. Both give no E4; the real unlock remains admitting `analysis-source.ts` (nightly index) for the exact-count path.
- Not changed: gates, thresholds, allowlist, protected paths, sandbox limits, remote checks, rollback, `evolution_enabled=false`, the 147 ceiling.

## 4.40 — Pre-screen ranks candidates with an overlong line last

- Attempt 88 (`48853395746`, 4.39.0) showed the 4.39 path working on GitHub (`exact_ops_dropped`, wall-time pair `benchmark-suite.ts` M-03) and was `rolled_back`: the chosen candidate had a source line over 140 characters and failed the capability size gate after a 48 s sandbox run. `candidate_prescreen` now records `style_ok` per candidate and never prefers one with an overlong line. The size gate itself is unchanged. Test added in `test_candidate_prescreen.py`.
- Attempts 86 and 87 were `test_validated` (10th, 11th) without E4. Not changed: gates, thresholds, allowlist, protected paths, sandbox limits, remote checks, rollback, `evolution_enabled=false`, the 147 ceiling.

## 4.39 — Drop exact-count pairs that have no editable hot spot

- `experiment._steer_prefilter`: when the baseline attribution completed and no exact-count pair has its operations in the target file (attempts 85 and 86 spent a full cycle on M-04 `analysis-binary.ts`, 5 of 3820 operations), the exact-count pairs are dropped and only the admitted wall-time pairs stay; if none remain the lane returns `proposal_only` / `no_exact_ops_headroom` without a model call. An unavailable attribution still keeps the old pairs. Tests: `test_mutation_operators.py` (steer cases extended; the earlier fall-back assertion changed because the fall-back itself changed, not weakened) and `test_experiment.py`.
- This is a narrowing of the offered choices only; every gate is unchanged. A push under `aether/core` also starts the sleep index, which now sees `tests/analysis-source.test.ts`.
- Not changed: gates, thresholds, allowlist, protected paths, sandbox limits, remote checks, rollback, `evolution_enabled=false`, the 147 ceiling.

Releases before 4.39 were removed from this file (before 4.0 in 4.19, 4.0-4.38 in 4.23-4.69). Use `git log -- CHANGELOG.md` to read them. Do not re-add them.

Full text of every release up to 4.18, including those before 4.0, is in `archive/CHANGELOG_to_4.18_arch.md`.
