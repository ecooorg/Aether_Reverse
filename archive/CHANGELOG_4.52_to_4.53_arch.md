# Changelog entries 4.52 to 4.53 (moved from CHANGELOG.md, text unchanged)

## 4.53 — EV-11: 20 scored attempts

- Documentation only. At attempt 108 (`48918633534`) `outcome_forecast.calibration` reached `scored=20` with `better_than_base=true` (Brier 0.139 against 0.674, fitness MAE 0.099 against 0.162). Limits: shadow predictor; nearly all attempts target `analysis-source.ts`, so outcomes are uniform and a base rate is easy to beat; selection by the predictor stays off until the owner agrees (owner decision list).
- Not changed: gates, thresholds, allowlist, protected paths, sandbox limits, remote checks, rollback, `evolution_enabled=false`, the 147 ceiling.

## 4.52 — Digest refresh after attempts; audit 2 decisions; archive copy

- C3/WF-03: GitHub ran no scheduled digest from 2026-12-11 09:13 UTC (earlier ones failed before the 4.12 fix). `aether_six_hourly_digest.yml` now also runs after "Aether sleep" and "Aether controlled test evolution", skipping when the tracking issue was updated less than five hours ago. Test: `test_status_digest_also_refreshes_after_attempts_but_not_more_than_every_five_hours`. Not verified on GitHub yet.
- EV-09: attempts 100, 101 and 106 were not candidate failures: `origin/main moved; refusing stale test candidate` (my pushes during the run; so was 94). The guard stays. No operator for `benchmark-*.ts`: ops attribution lists no exact operations there (only `analysis-source.ts` 389, `analysis-binary.ts` 5, `analysis-dependencies.ts` 10), and M-03 is wall time.
- Owner audit 2 stored as `archive/AUDIT2_MOTIVATION_AND_SELF_IMPROVEMENT_arch.md`; decisions in `docs/AETHER_MOTIVATION.md` section 13 and NEXT.md AD-1 to AD-3 (planned, nothing built).
- Not changed: gates, thresholds, allowlist, protected paths, sandbox limits, remote checks, rollback, `evolution_enabled=false`, the 147 ceiling.
