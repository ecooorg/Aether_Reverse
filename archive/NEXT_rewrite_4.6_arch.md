# NEXT.md rewrite and two-stage T2-03 gate (verbatim, moved from NEXT.md in 4.56)

### NEXT.md rewrite and two-stage T2-03 gate — 2026-12-11 (4.6.0)

- Owner instruction (quoted): "Гейт по таблице: допуск PSI 0,30, публикация PSI 0,15 с E4", "полностью переделай файл NEXT.md", "сделай всё что ты предлагаешь чтобы устранить блокировки и двигаться дальше к настоящей эволюции." …
- Implemented: `admission_decision` in `trace_uncertainty.py` (PSI ≤ 0.30, robustness ≥ 0.90, confidence > 0.5) used by both Critics; `publication_gate.py`, called by `evolution.py` before `commit_evolution`, fails closed (production publication has no E4 producer, B1/CG-09). The test lane publishes only a test ref. `STAKES_PSI_LIMITS`, Critic threshold, allowlist, protected paths, remote checks, rollback and `evolution_enabled=false` are unchanged.
- Reproduction behind the change (local, read-only copy of `memory.db`): admission-class evidence reaches PSI 0.15 (E3), 0.20 (E1), 0.40 (E2) and never below, so S3 PSI ≤ 0.10 was unreachable before execution; with E4 at quality …
- Test change disclosed: `test_trace_critic.py` expected reason set now names `admission_psi_or_robustness_gate` instead of `stake_or_leave_one_out_gate` for the same weak-evidence fixture, which is still rejected. New tests: …
- State-file change: `run_test_evolution.py` now records `phase_timings` and `last_completed_phase`, and `authorization_basis` names the 2026-12-11 standing authorization.
- Not done and why: B1–B6 and C1–C2 are queued in the Execution order above; they need live attempt data (A3) or are separate changes. Exact-SHA CI for 4.6.0 is pending.

