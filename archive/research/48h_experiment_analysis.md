# 48-Hour Experiment Analysis

Data as of 14.12.2026, ≈16:00 Zurich time. The run started on 12.12 at 07:38 UTC; at the time of analysis, it has been running for 55 hours, and the lab pipeline is still active.

## Summary

1. The pipeline is running stably: failure streak is 0, the ACE chain is unbroken (817 records), `main` in production has not been modified by candidates, and `evolution_enabled=false`.
2. Lab results are inflated. Out of 625 "accepted" records, there are only 29 unique candidates (4.6%), while the remaining 596 repeat previously accepted ones. The inflow of new candidates dropped from 10 to 4 per 12 hours.
3. ACE does not scale: success rate dropped from 53.7% → 20.3%. Part of the drop comes from increased task depth, but the rate also falls at a fixed depth. Main suspect: the skill library has grown to 2,618 unpruned operations.
4. Production: 211 attempts, 105 `test_validated`, but all 104 `e4_produced` cases are the exact same technique on a single target with the same effect of 0.475. Time speedup was never confirmed (110 out of 110 rejected).
5. Formally, the H3 criteria (A1–A5) are met, but the quality of evidence is weak. My conclusion: now is not the time for D-6.

## Data Volume

| Repository | What Was Measured |
| --- | --- |
| Evolution\_Lab | 1,014 records, 12 targets, 1,610 API requests, ≈895k estimated tokens, 12 strategies |
| Cognitive\_Lab (ACE) | 817 experiments, 8,158 actions, 2,618 skills, 31 code versions |
| Aether\_Reverse | 211 test-evolution attempts from `test_evolution_trial.json` (cap: 300) |

## Evolution\_Lab

### Accepted and Unique

| Window (hours from start) | Records | Accepted | New Unique Accepted |
| --- | --- | --- | --- |
| 0–12 | 81 | 47 | 10 |
| 12–24 | 228 | 147 | 7 |
| 24–36 | 301 | 74 | 8 |
| 36–48 | 254 | 225 | 4 |
| 48–55 | 150 | 132 | 0 in the last 7 hours of records; 29 total for the run |

Strategy `s-01f3d33e75` ("curious", 0 inspirations) made 379 attempts, 355 accepted, and only 21 unique candidates. One candidate was accepted 83 times, and three more were accepted 72, 70, and 67 times. Re-running the same code yields "accepted" under the speed criterion but adds no new knowledge. Rule 4.97 tracks such repeats as a separate metric, but it does not prevent them from accumulating and does not affect strategy selection.

### Targets

| Target | Records | Accepted | Unique |
| --- | --- | --- | --- |
| unique\_sorted | 86 | 69 | 6 |
| count\_distinct | 100 | 18 | 6 |
| dedupe\_stable | 86 | 57 | 3 |
| repeated\_in\_order | 85 | 72 | 3 |
| distinct\_in\_order | 85 | 78 | 3 |
| duplicates\_sorted | 86 | 81 | 3 |
| count\_repeated | 86 | 85 | 2 |
| singles\_sorted | 86 | 82 | 2 |
| first\_repeat | 86 | 83 | 1 |
| uniques\_in\_order | 174 | 0 | 0 |
| elements\_in\_order | 51 | 0 | 0 |
| elements\_unique\_order | 3 | 0 | 0 |

Three targets yielded zero accepted candidates. They consumed 228 records (22.5%) and ≈141k tokens (15.7%). Attempts on `uniques_in_order` and `elements_in_order` stopped on 13.12 around 16:20 UTC, meaning they were no longer selected after patches 4.96–4.97. The new target `elements_unique_order` received 3 consecutive attempts (SyntaxError, policy rejection) within 6 minutes—this needs to be checked.

### Rejection Reasons

| Reason | Records |
| --- | --- |
| `dense_duplicates` gate (ratio ≈1.00 vs threshold 1.10) | 197 |
| Candidate rejected by policy | 139 |
| Incorrect result | 24 |
| SyntaxError / IndentationError | 15 |
| Failed regression tests | 6 |

`count_distinct`: 75 out of 100 records were rejected by the `dense_duplicates` gate. In the rejected sample, the ratio is 0.999–1.000: on dense input, the baseline solution has no headroom, and the unreachable threshold filters everything out. This is the exact question for the owner noted in the plan.

### Model Quota and Operations

- HTTP 429 was returned for 431 records (42%). On 14.12 — 166 out of 311; in the 36–48 h window — 251 out of 254. Records still went through after retries, but throughput is bottlenecked by quota.
- Failure classes: experimental 360, system 15, critical 6, temporary 1. Failure streak in `status.json` is 0; the last completed run is `success`.
- Speedups are 1.9–66.7×. This comes from replacing a naive loop with `set` or `sorted`, one trick per task. It confirms the pipeline works, but does not demonstrate the ability to discover new approaches.
- Four `lab-proposal/*` PRs were merged (A1–A2 met), and the registry grew to 12 targets, 9 of which have accepted candidates (A3).

## Cognitive\_Lab (ACE)

| Experiments | Action Success | Brier | Brier-Skill vs Constant |
| --- | --- | --- | --- |
| 1–200 | ≈47% | 0.222 | 0.108 |
| 201–400 | ≈35% | 0.208 | 0.082 |
| 401–600 | ≈27% | 0.178 | 0.093 |
| 601–800 | ≈24% | 0.166 | 0.097 |
| 801–817 | 20% | 0.145 | 0.104 |

Success rate at a fixed task depth, start (before 250) → end (after 570):

| Depth | Start | End |
| --- | --- | --- |
| 2 | 65.7% | 66.7% |
| 3 | 47.8% | 37.2% |
| 4 | 27.5% | 10.3% |

Average depth increased from 3.0 to 3.55, so part of the drop is a shift toward harder tasks (already documented in 0.33.5). However, the decline within the same depth points to a second cause. The synthesizer uses every skill as an additional unary operation, and the library has grown to 2,618 skills with none pruned, while the budget remains fixed at 20,000 / 60,000 candidates. Out of 5,540 budget failures, 2,416 (44%) stopped after three or fewer oracle queries: the budget is exhausted on search before the oracle provides information. A direct experiment (pruned library) has not yet been run, so this is a hypothesis with strong indirect evidence.

Forecast calibration: in absolute terms, Brier improved (0.235 → 0.191), but relative to a constant predictor, the gain remains ≈0.08–0.11 with no trend. The drop in absolute Brier mainly tracks the drop in success rate. Forecasts overestimate top bins (predicted 0.85, observed 0.78) and heavily overestimate the bottom bin (0.11 vs 0.02).

Reuse: 83% of successful programs invoke library skills. Tasks are generated from the same set of operations, so a skill often matches a task sub-expression, which is not independent proof of transfer. Experiment E5 (held-out set, experience vs cold start) is not measured in this ledger. Previously measured transfer is small: +1 task out of 6 and roughly −30% candidates (ACE\_ROADMAP).

## Aether\_Reverse (production, test-evolution)

- 211 attempts: `test_validated` 105, `rolled_back` 84, `test_candidate_unverified` 8, `test_rolled_back` 5, and the rest are service statuses. Trend: in the first 100 attempts there were 68 rollbacks; in the last 60 there were 11 (49 validated). Pipeline stability has improved.
- 119 distinct candidate SHAs, yet `e4_produced` occurred 104 times on a single target `src/analysis-source.ts` (M-05) with the exact same operation-count effect of 0.475. This is a single technique (`read_file_direct`) repeated many times.
- Time-based E4: `rejected` in all 110 evaluated attempts. There is no confirmed speedup, only a reduction in operation count.
- Known limit from EXECUTION\_STATE: hot paths in Reverse have little headroom, so diversity must come from the lab.

## Launch Plan Criteria Evaluation

| Item | Status |
| --- | --- |
| A1–A2: Lab PRs | met, 4 merged |
| A3: ≥6 targets with accepted | met, 9 |
| A4: 48 h without failure streak or regressions | met per `status.json`; did not re-run accepted candidates |
| A5: ≥5 accepted with E4 | formally met (29 unique); see quality notes above |
| B: ACE B1–B4 | met earlier, shadow-only usage |
| C1: attempts ≤300 | 211 of 300 |
| D1–D5: dossier, drills, owner sign-offs | not met (D2 blocked by ruleset rule, D3 requires owner sign-offs) |

Conclusion: conditions A–C are met, D is not, so I am not calling "time for D-6".

## Recommendations

### Actions I Will Take Myself (No Decisions Required)

1. **Lab: eliminate duplicates before benchmarking.** Discard any candidate whose SHA has already been accepted for that target before measuring, and do not count it as accepted or against budget. Impact: cheaper sessions, honest metrics.
2. **Lab: diversification and strategy share cap.** Cap the share of a single strategy (e.g., 30% of attempts) and pass the list of already-found solutions into the prompt with a requirement to differ. Compute target parking and priorities based on unique accepted candidates rather than total accepted.
3. **Lab: harder targets.** The nine solvable targets are exhausted by the `set`/`sorted` idiom. We need targets with multiple structurally distinct solutions and trade-offs (time vs. memory); otherwise, the registry produces no new knowledge.
4. **Lab: check `elements_unique_order`** — three consecutive failures in 6 minutes; verify that solvability is proven before issuing a target.
5. **ACE: cap the library.** Behavioral deduplication of skills, top-K selection by usage and success rate (on the order of 100–300), then benchmark on a fixed set against the current version. This is a direct test of the main hypothesis.
6. **ACE: early oracle querying** (44% of budget failures never queried the oracle) — separate plan under Form 11.1.
7. **ACE: E5/E6 measurements.** Run a fixed set of held-out tasks every N cycles and log the planner ID in every action. Otherwise, curriculum difficulty cannot be separated from learning.
8. **Production: next step toward D-6 is the D1–D5 dossier**, in parallel with lab fixes. Target diversity, as decided by the owner, comes from the lab registry; production attempts on a single target with identical effect add no new data.

### Owner Decisions (With Recommendations)

| Question | Recommendation | Why |
| --- | --- | --- |
| `count_distinct`, `dense_duplicates` gate: keep 1.10 threshold on every dataset or replace with "no regression" on dense dataset | "No regression" (ratio ≥0.97) on dense dataset, 1.10 threshold on others | In rejected records, ratio ≈1.000: baseline has no headroom, threshold is unreachable; 75% of target attempts are wasted |
| Pause lab pipeline until items 1–2 are done or leave as is | Reduce frequency to one session per hour until fixed | New unique inflow dropped to 4 per 12 hours, 42% of requests hit 429; quota is needed by ACE and production |
| D3 sign-offs and ruleset rule for D2 | Prepare evidence package and instructions within D1–D5, sign off once ready | This is the only part only the owner can do, and it is on the critical path to D-6 |

## Analysis Limitations

- I did not re-run accepted lab candidates: the conclusion regarding regressions is based on `status.json` and ledger entries.
- I did not parse the ~4,200 workflow log files; analysis relied on the ledger, `status.json`, ACE ledger, and `test_evolution_trial.json`.
- ACE task depth was reconstructed from task names; Brier-skill was computed by me from recorded forecasts.
- The library size hypothesis has not been tested via a direct experiment.
