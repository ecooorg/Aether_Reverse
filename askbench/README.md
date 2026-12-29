# askbench: a world that answers

> Finished trial of the preparatory stage (2026-12-25). Kept with its result; nothing runs it. What was learned from it is in the strategy of 26.12.2026, section 2, kept in private `Aether-data` (`archive/documentation-cleanup/2026-12-29/Aether/docs/`).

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

## Remembering pieces of its own answers (`memory.py`)

30 mysteries one after another, 4 questions each, 300 tries per answer. After each mystery the agent takes the pairs of neighbouring steps from the rule it came to believe, and builds half of its new guesses around pairs seen more than once. It is never told whether the belief was right. In the "shared" worlds 80% of the hidden rules are built around one of four pairs. Run: `python3 memory.py FIRST_SEED WORLDS`.

Share of rules solved, 200 worlds:

| Worlds | Mysteries | No memory | Random pairs | Own pairs | Given the true pairs |
| --- | --- | --- | --- | --- | --- |
| Shared pieces | all | 58.4% | 57.3% | 67.7% | 88.2% |
| Shared pieces | first ten | 59.4% | 57.0% | 61.3% | 88.0% |
| Shared pieces | last ten | 57.7% | 58.4% | 75.5% | 88.5% |
| No shared pieces | all | 75.7% | 74.5% | 75.1% | 73.3% |

- Where the world has repeating pieces, the agent learns them from its own answers and improves as it goes: 18 points over no memory on the last ten mysteries. Random pairs give nothing, so the content matters.
- Where there are none, its own pairs cost almost nothing (0.7 points).
- It reaches only part of what knowing the true pairs would give.
- Limits: the shared pieces were put into the worlds by us, pairs are the only kind of piece, and remembering parts of solutions is a known technique.
