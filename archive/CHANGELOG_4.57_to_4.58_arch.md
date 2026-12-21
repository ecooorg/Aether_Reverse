# Changelog entries 4.57 to 4.58 (moved from CHANGELOG.md, text unchanged)

## 4.58 — EV-11: predictor selection in the test lane (owner decision 2026-12-12)

- `outcome_predictor.select_pairs` keeps the top 2 admitted (metric, target) pairs when the calibration gate holds (≥ 20 scored attempts, `better_than_base`, ≥ 3 targets); otherwise all admitted pairs stay. `experiment._apply_predictor_selection` applies it only in the test lane before the model call and records `details.predictor_selection`. Setting `grounding.predictor_selection: test_lane`; removing it turns the selection off. A predictor failure falls back to all admitted pairs.
- It only narrows a set the EV-02 admission forecast already approved: no gate, threshold, allowlist, `max_changed_files` or `evolution_enabled=false` changed. At 4.57 the gate held (33 scored, 3 targets, Brier 0.084 vs 0.607).
- Tests: `tests/aether/test_predictor_selection.py` (11). Risk to watch: narrowing can concentrate on `analysis-source.ts`; the second pair is kept for exploration. Exact-SHA verification pending.

## 4.57 — AD-1 / H1: Self-Model snapshot

- `aether/core/self_model.py` builds `aether-self-model@1` from existing files (attempt archive, settings, drives): attempts by status and target, ceiling and remaining, autonomy flags, shadow predictor calibration, budgets. Deterministic, no LLM, network or clock (`as_of` is the last recorded attempt); writes only where asked, never inside `aether/state` or `aether/memory`. It changes no selection, gate or setting.
- First snapshot at 123 attempts: 33 scored, 3 targets, Brier 0.084 vs base 0.607, fitness MAE 0.062 vs 0.135 (`better_than_base` true). The H2 numeric gate is met; enabling selection still needs the owner.
- Tests: `tests/aether/test_self_model.py` (7). Not changed: gates, Critic, `evolution_enabled=false`. Exact-SHA verification pending.
