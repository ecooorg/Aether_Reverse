# Aether Reverse — work queue

Owner decisions of 2026-12-26 and 2026-12-28: the only active program is the agent development strategy,
[AGENT_DEVELOPMENT_STRATEGY.md](https://github.com/ecooorg/Aether/blob/main/docs/AGENT_DEVELOPMENT_STRATEGY.md). Development of the
champion is paused; new concepts compete in the
[tournament](https://github.com/ecooorg/Aether_Lab/blob/main/tournament/README.md) of Aether_Lab. Older packages are in
`ecooorg/Aether-data` under `archive/superseded-docs/`.

Central plan: [Roadmap](https://github.com/ecooorg/Aether/blob/main/AETHER_DEVELOPMENT_ROADMAP.md) (`RM-WORLD`) and
[execution register](https://github.com/ecooorg/Aether/blob/main/AETHER_EXECUTION_REGISTER.json).

## Agent development strategy

What is under way and next is in the [development plan](https://github.com/ecooorg/Aether/blob/main/docs/DEVELOPMENT_PLAN.md), what was
finished in the [results](https://github.com/ecooorg/Aether/blob/main/docs/RESULTS.md).

- [x] WORLD-00: foundation. Here: new folders `champion/` and `challenger/`, random choice of goals as a baseline.
- [x] WORLD-01: Solver and Explorer on real sequences. Here: Explorer with rehearsal and forecasts.
- [x] WORLD-02: Dreamer, Critic, the board and the first comparison. Here: Critic: refute matches, find simpler rivals; Explorer foretells its doubt.
- [ ] WORLD-03: a source of growth, sought by the tournament of prototypes (step 03.30); then a homeostat that decides what to do. Here: nothing to do; Explorer, Critic and homeostat of version 2 stay unchanged as the yardstick.
- [ ] WORLD-04: seven days alone and the switch-off test. Here: no manual repair for a week.
- [ ] WORLD-05: challengers proposed by the agent itself. Here: change its own skills, then its own mechanisms.
- [ ] WORLD-06: second world: small open-source functions with tests.
- [ ] WORLD-07: Owner decision on the frozen originals.

## Gates that stay

- The frozen originals are not changed.
- Code of a candidate or challenger runs only in Aether_Lab's isolation.
- `evolution_enabled: false` and `test_evolution_enabled: false` stay; Stage B stays NO-GO.
