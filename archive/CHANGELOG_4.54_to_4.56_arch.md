# Changelog entries 4.54 to 4.56 (moved from CHANGELOG.md, text unchanged)

## 4.56 — Wave H plan with the Cognitive_Lab

Docs only. NEXT.md Wave H (H0-H6) records the owner-accepted plan: the lab is the critical path, ACE runs in parallel in shadow, production autonomy is unchanged (`evolution_enabled=false`, no widened paths). No product code or test changed.

## 4.55 — Owner decisions of 2026-12-12: ceiling 250, D-5 budget

- Owner command 2026-12-12, quoted: "I accept and approve all your recommendations, apply them right now". Production changes from it: the attempt ceiling is 250 (workflow guard, `MAX_ATTEMPTS`, chain script, tests; was 147); D-5 `verification_runs_per_week` is 100 (`verification_cost.py`; the two test assertions that expected `None` now expect 100). `evolution_enabled=false`, allowlist, `max_changed_files`, protected paths, Critic threshold, sandbox, remote checks and rollback are unchanged. Production publication still fails closed.
- Decisions recorded in `docs/AETHER_TRACE_DECISIONS.md` (D-1, D-5) and `docs/EXECUTION_STATE.md`; D-6 stays off until 5 accepted lab candidates with E4 evidence and no regression in 48 hours.
- Not changed: gates, thresholds, allowlist, protected paths, sandbox limits, remote checks, rollback, `evolution_enabled=false`.

## 4.54 — C3/WF-03 confirmed on GitHub

- Documentation only. After 4.52 the digest ran three times from `workflow_run` (03:00-03:02 UTC on 2026-12-12): `48922575352` collected the status and updated tracking issue 63, and the next two (`48922753841`, `48922778166`) skipped as fresh, so the guard works. The scheduled trigger itself is still unreliable on GitHub.
- Not changed: gates, thresholds, allowlist, protected paths, sandbox limits, remote checks, rollback, `evolution_enabled=false`, the 147 ceiling.
