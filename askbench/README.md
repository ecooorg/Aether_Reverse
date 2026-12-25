# askbench: a world that answers

The agent chooses an input, the world returns what a hidden rule makes of it, and the agent keeps only the rules that fit every answer. A rule is a chain of one to three list operations from `../lifebench`. A rule counts as solved when the agent's guess (the shortest rule that still fits) gives the right output on 30 unseen inputs. Nothing here is part of the exam and nothing was copied into an agent.

Run: `python3 ask.py FIRST_SEED WORLDS`. The table is 300 worlds (seeds 1 to 300) with 12 hidden rules each.

## Which question to ask

Share of rules solved.

| Questions per rule | Random ordinary input | Random input of any kind | Kind that paid off before | Argue |
| --- | --- | --- | --- | --- |
| 1 | 76.0% | 61.2% | 72.5% | 87.2% |
| 2 | 90.2% | 82.5% | 86.6% | 99.2% |
| 3 | 94.6% | 90.8% | 90.0% | 99.9% |

"Argue": make 30 inputs, ask the one on which the rules still possible disagree most evenly. "Random input of any kind" was added after the first run, on the same worlds, to check that argue does not win merely by using more kinds of input.

## Where to ask

18 questions shared by 12 rules, all asked by "argue": dealt out in advance 93.4%; stop asking about a rule once the remaining rules agree and move on 99.7%; also pick the rule closest to an answer 99.8%.

## What this does and does not show

- Choosing the question beats chance here, and knowing when to stop asking pays. This is the first bench in which a good question can be told apart from a bad one.
- The method is a known one (query by committee). The urge to reduce disagreement was written by us; it did not arise in the agent.
- The agent holds the full list of possible rules and the hidden rule is always on it. Real tasks give neither.
- Learning which kind of input pays off made things worse than asking ordinary inputs.

## Without the list of rules (`guess.py`)

The agent holds 12 guesses of its own, makes new ones by changing steps of those that came closest, and may try 300 candidates after each answer. There are 2954 possible rules. Run: `python3 guess.py FIRST_SEED WORLDS`, or add `effort` for the second table.

Share of rules solved, 300 worlds:

| Questions per rule | Random ordinary input | Random input of any kind | Argue |
| --- | --- | --- | --- |
| 2 | 28.4% | 28.9% | 30.7% |
| 4 | 40.5% | 41.0% | 43.2% |
| 6 | 47.7% | 49.9% | 48.5% |

4 questions per rule with more inventing effort, 60 worlds (run after the first table):

| Tries per answer | Random ordinary input | Argue |
| --- | --- | --- |
| 300 | 42.4% | 42.2% |
| 3000 | 84.3% | 87.5% |
| 10000 | 94.0% | 97.5% |

Without the list, choosing the question adds only a few points. What limits the agent is inventing the right guess at all. More tries fix that here only because the space is small enough to be nearly searched through, which real tasks do not allow.
