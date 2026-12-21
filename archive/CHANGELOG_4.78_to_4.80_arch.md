# Changelog entries 4.78 to 4.80 (moved from CHANGELOG.md, text unchanged)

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
