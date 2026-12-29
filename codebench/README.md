# Code bench

> Finished trial of the preparatory stage (2026-12-25). Kept with its result; nothing runs it. What was learned from it is in the strategy of 26.12.2026, section 2, kept in private `Aether-data` (`archive/documentation-cleanup/2026-12-29/Aether/docs/`).

A trial outside the exam: can ready-made rules improve given code, and where do they stop? It changes no agent,
no copy and no promotion rule. Run by hand: `python3 run.py` (needs numpy, ruff and bandit).

- `rewrite.py`: rewrite rules using the standard library only, written from five example functions and
  committed before any variant existed.
- `tasks.py`: the five examples (made checkable), other forms of the same problems, and two problems no rule covers.
- `run.py`: first checks that each task is fair (the reference solution passes the threshold, the original does
  not), then applies the rules one by one and keeps a change only if the code still behaves the same and the
  measure did not get worse.

## First result, 2026-12-25

| Kind | Tasks | Fully improved | Partly | Unchanged |
| --- | --- | --- | --- | --- |
| Lookup in a list | 4 | 3 | 1 | 0 |
| Cleanup | 4 | 2 | 2 | 0 |
| Security | 4 | 2 | 2 | 0 |
| File leak | 4 | 3 | 0 | 1 |
| NumPy | 4 | 2 | 0 | 2 |
| No rule written | 2 | 0 | 0 | 2 |
| All | 22 | 12 | 5 | 5 |

No change broke a test. That holds only as far as the tests go: for example, the set rule needs hashable items.
Rewritten code loses its comments. The rules are ready-made knowledge, so this shows what injected rules can do,
not that an agent improves itself. Four tasks were unfair in the first run through mistakes in the bench (not in the
rules) and were fixed before this table.

The idea of turning found optimisations into reusable rules that run without a model follows
[RuleFlow](https://arxiv.org/abs/2602.09051), which uses a model to write the rules.
