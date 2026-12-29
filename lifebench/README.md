# Life bench

> Finished trial of the preparatory stage (2026-12-25). Kept with its result; nothing runs it. What was learned from it is in the strategy of 26.12.2026, section 2, kept in private `Aether-data` (`archive/documentation-cleanup/2026-12-29/Aether/docs/`).

A trial outside the exam: an agent gets a few easy tasks, then a budget of actions with no task, then harder hidden
tasks. It changes no agent, no copy and no promotion rule. Run by hand: `python3 life.py FIRST_SEED WORLDS`
(standard library only).

The world is programs of list operations with recurring motifs the agent is not told about. In its free time it can
follow three urges: turn a repeated piece into a new block, change something it understands and try to find it again,
or take two things that agree on a familiar input and differ on a new one. `chosen` picks the urge that paid off most
lately, `random` picks any, `compress once` only builds blocks at once, `none` does nothing.

## First result, 2026-12-25 (300 fresh worlds, `python3 life.py 1 300`)

| Mode | Hidden tasks solved |
| --- | --- |
| none | 12.4% |
| compress once | 21.7% |
| random | 21.8% |
| chosen | 22.2% |

Turning repeated pieces of its own solutions into blocks helps clearly (+9.3 points, better in 251 worlds, worse in 8).
The free life adds almost nothing: chosen against random is +0.4 ± 0.5 points (no difference), against compressing
once +0.5 ± 0.4 points. So this version shows no useful motivation and nothing of it was moved into an agent copy.
The third urge was repaired on development worlds 1000 to 1009, which are not in the table, because it never fired.
