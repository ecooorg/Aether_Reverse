# Execution state

Checkpoint for the current multi-step execution (docs/AI_EXECUTION_POLICY.md 14.8). Status lives in [ROADMAP.md](ROADMAP.md) and [NEXT.md](../NEXT.md); this file is a handoff aid, not proof.

**Status:** IN_PROGRESS
**Objective:** autonomous Aether evolution: candidates that pass every gate in the isolated test lane and carry E4 evidence; `evolution_enabled=false` stays until the owner decides.
**Version:** 4.62.0 (lab 4.68.0) (production `ecooorg/Aether_Reverse` and lab `ecooorg/Evolution_Lab`).

## Delivered in 4.23–4.56 (details and run ids: NEXT.md, "Evolution lane 4.23–4.27" and later lines)

- EV-02 admission prefilter, EV-03 E4-measurable pairs, EV-04 measurement context, EV-05 in-process timing, EV-06 baseline CPU profile, CG-13 type-check repair, B1 E4 measurement, B3 candidate pre-screen, G4-FLAKE fix, EV-07 exact operation-count E4, B4 fitness and B5 outcome predictor (shadow). Course change agreed 2026-12-11: NEXT.md Wave G ; EV-08 attribution steering, EV-09 mutation operators and the predictor scorer `walk_forward` delivered in 4.36 (its task stays open in NEXT.md until 20 scored attempts).
- First `test_validated` cycle at attempt 71; fourteen by attempt 92 (E4 reproduced in 90-92). Attempt 90 (`48855923817`) produced the first exact-count E4 evidence in the test lane (operator `read_file_direct` on `analysis-source.ts`: 47.5% fewer operations, 7/7, floor 0; shadow, nothing merged); wall-time effects stay within the noise floor (0.04–0.08).

## Known limits

- Attempts start almost only on product pushes: GitHub `schedule` triggers fire rarely in this repository (the 15-minute test-evolution cron has one recorded scheduled run, 2026-12-11 04:22 UTC; the 30-minute pulse cron about one a day), and a manual `workflow_dispatch` from the assistant is blocked.
- A push while an attempt runs makes that attempt refuse its candidate (`origin/main moved`), as in attempt 74.
- The Reverse hot paths measured by M-03…M-06 leave little headroom (M-04: 45% of CPU in evidence hashing, which must stay).

## Next actions

1. Plan: `docs/EVOLUTION_LAUNCH_PLAN.md`. C2 recorded (exact-count E4 since attempt 90); A5 and C3 decided by the owner 2026-12-12; next: A1 (first lab proposal PR), A2-A4, ACE B1-B4, then D.
2. B2 (baseline cache) is low value: every attempt follows a product push, so the cache would almost never hit.
3. Owner decisions: ceiling raised to 250 on 2026-12-12 and to 300 on 2026-12-12 (4.59) (attempts chain in the job); D-5 set to 100 runs per week; D-6 live evolution stays off until 5 accepted lab candidates with E4 evidence and no regression in 48 hours.
