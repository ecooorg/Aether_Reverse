# Changelog entries 4.81 to 4.83 (moved from CHANGELOG.md, text unchanged)

## 4.83 — Aether_Lab adapter: cost and self-forecast

- Aether_Lab 0.7.0 compares architectures on what they spend and scores their forecasts of their own success (self-model probe). Each submission from `scripts/lab_submit.py` now carries the Gemini requests and tokens it used (read from the per-pulse counters of `aether.llm.gemini_client`), the seconds spent, and Reverse's forecast that the lab accepts it (Laplace rate of its own judged candidates on that task).
- Unchanged: evolution pipeline, acceptance rules, `evolution_enabled=false`, D-6.

## 4.82 — Aether_Lab adapter: solve tasks

- Aether_Lab 0.6.0 added correctness tasks (`kind: solve`: max subarray, increasing run, LIS, bracket matching, run-length encoding, coin change). `scripts/lab_submit.py` now asks for a correct implementation from the task's rules and examples instead of a faster version of a baseline; speed tasks are unchanged.
- Unchanged: evolution pipeline, acceptance rules, `evolution_enabled=false`, D-6.

## 4.81 — Aether_Lab adapter (shared proving ground, lab phase L3)

- Owner decision 2026-12-14: Aether_Reverse and Aether_Genesis are compared in one neutral lab, `ecooorg/Aether_Lab`.
- `scripts/lab_submit.py`: Reverse proposes candidates for the lab tasks published in `tasks.json` with its own Gemini layer (`aether.llm.gemini_client`, model cascade, per-pulse budget). Its mechanism is outcome feedback: the prompt carries the lab judge's verdicts on Reverse's earlier candidates for the task. Known accepted solutions are not resubmitted; a task where its last 12 candidates found nothing new is skipped.
- `.github/workflows/aether_lab_submit.yml`: hourly self-dispatching run that commits `lab-submission@1` files to the `lab-submissions` branch; the lab pulls them read-only. No candidate code runs here and nothing on `main` changes.
- Unchanged: evolution pipeline, acceptance rules, `evolution_enabled=false`, D-6.
