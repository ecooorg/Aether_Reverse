# Changelog entries 4.44 to 4.46 (moved from CHANGELOG.md, text unchanged)

## 4.46 — Trim CHANGELOG to its size budget

- Documentation only. The lab CHANGELOG reached 24667 bytes (limit 24000) with 4.45 and the lab docs-budget test failed on `06479cd`; the entries 4.25-4.27 were removed from both repos (see `git log -- CHANGELOG.md`). The test was not changed. Lesson: the push of 4.45 in the lab was not gated on the preflight result; every push is now gated on it.
- Not changed: gates, thresholds, allowlist, protected paths, sandbox limits, remote checks, rollback, `evolution_enabled=false`, the 147 ceiling.

## 4.45 — Record attempt 93: no baseline cache hit yet

- Documentation only. Attempt 93 (`48863778694`, base `5e39670`, 4.44.0) was `test_validated` and reproduced the exact-count E4 on `analysis-source.ts` (0.475, 7/7). The baseline cache missed: the key covers every committed file outside `aether/state` and `aether/memory` (the sandbox tests read docs and sources), so any docs or code commit changes it. A hit needs two attempts on one tree, for example one started by the sleep `workflow_run`. The cache is therefore a steady-state saving, not a saving for attempts that follow a push. Walk-forward scored 10 attempts of the 20 needed.
- Not changed: gates, thresholds, allowlist, protected paths, sandbox limits, remote checks, rollback, `evolution_enabled=false`, the 147 ceiling.

## 4.44 — Record attempts 91 and 92: E4 reproduced

- Documentation only. Attempts 91 (`48858001160`, 4.42.0) and 92 (`48860220216`, 4.43.0) both steered to `analysis-source.ts` and chose `read_file_direct`: ops effect 0.475, 7/7 wins, floor 0, correctness unchanged, three E4 items each, identical to attempt 90, so the exact-count result is deterministic and reproduced (EV-08). Attempt 92 was the first with canonical candidates (all three pre-screen candidates `e4_produced`, style ok) and the first to store a baseline cache entry (a miss, 53 s); the first cache hit is still unverified.
- Finding: the `*/15` cron of the attempt workflow fired once today (04:22 UTC), so attempts start only from pushes and from the sleep `workflow_run`; a cycle takes 5.2 to 5.5 minutes.
- Not changed: gates, thresholds, allowlist, protected paths, sandbox limits, remote checks, rollback, `evolution_enabled=false`, the 147 ceiling.
