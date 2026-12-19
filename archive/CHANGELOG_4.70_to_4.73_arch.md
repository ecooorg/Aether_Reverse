# Changelog entries 4.70 to 4.73 (moved from CHANGELOG.md, text unchanged)

## 4.73 — Hourly health check with e-mail alert

- Owner request 2026-12-13. `health-check.yml` and `scripts/health_check.py` (the same engine as in Evolution_Lab, Aether_Reverse and Cognitive_Lab; rules in `.github/health-check.json`) confirm every hour that the tools work and write every value to the job summary: no red workflow on `main`, the experiment loop has recent successful runs, data branches are fresh (the log archive is started when stale), the other repositories' checks ran. A problem opens one issue labelled `health` that mentions the owner, so GitHub sends an e-mail; it repeats at most every 12 hours and closes itself on recovery. Tests: `tests/aether/test_health_check.py`. Unchanged: acceptance rules, limits, `evolution_enabled=false`, D-6.

## 4.72 — Documentation size limits are kept by a script

- Owner request 2026-12-13. Limits of CHANGELOG.md and docs/ROADMAP.md stay; `python scripts/archive_overflow.py` moves the oldest CHANGELOG entries unchanged to a new `archive/CHANGELOG_<old>_to_<new>_arch.md` and the oldest ROADMAP rows to `archive/ROADMAP_STATUS_HISTORY_arch.md` (newest 5 of each stay, about 1500 bytes of headroom). Nothing is deleted. The budget test names the script. Tests: `tests/aether/test_archive_overflow.py`. Unchanged: product code, `evolution_enabled=false`, D-6.

## 4.71 — Documentation map version checked; two version lines explained

- Audit finding (2026-12-13): `docs/INDEX.md` still said it was reviewed against 4.18.0. It now says 4.71.0 and `tests/aether/test_docs_budget.py::test_review_versions_match_package_version` fails when `AGENTS.md` or `docs/INDEX.md` names a different version than `package.json`. README now states that this repository and Evolution_Lab keep separate version lines. Unchanged: product code, `evolution_enabled=false`, D-6.

## 4.70 — Workflow hygiene found by the audit

- Owner request 2026-12-13: fix what the audit found. Dispatch-only workflows (`aether_dispatch_probe`, `aether_gemini_smoke`, `aether_remote_dispatch_test`, `aether_rollback`, `aether_rollback_guard_test`, `mutation`) get a `concurrency` group without cancelling, so two manual runs cannot overlap (the emergency rollback in particular); `aether_pages.yml` gets a 10-minute timeout. Push-triggered workflows are not given concurrency groups, because a pending run would be dropped and an exact-SHA verification lost.
- Unchanged: product code, `evolution_enabled=false`, D-6. Nothing deleted or shortened.
