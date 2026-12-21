# Changelog entries 4.74 to 4.77 (moved from CHANGELOG.md, text unchanged)

## 4.77 — Audit corrections for the test lane

- Owner command 2026-12-13 (24-hour control of the 48-hour trial). Finding: 75 of 81 validated test-lane attempts used `src/analysis-source.ts`, and every one had E4 rejected (effect 0.0002-0.05). New `drop_futile_targets` / `_apply_futility_cooldown` in `aether/core/experiment.py`: a target whose last eight archived attempts were all E4-rejected is not offered while another admitted target remains (the original pairs are kept when nothing else is left; test lane only, no gate changed, `prefilter.futility_cooldown` is recorded). Tests: `tests/aether/test_futility_cooldown.py`.
- Log archiver: 500 downloads per pass (was 200), so logs of the experiments reach the `workflow-logs` branch faster.
- Unchanged: gates, isolation, `evolution_enabled=false`, D-6.

## 4.76 — Everything translated to English

- Owner request 2026-12-13 (fewer tokens, one language). Russian text left in the repository is now English: the Owner Console and readiness page (`aether-ui/`, page title `Aether — Chat`, `lang="en"`), the replies of `aether/main.py` to owner commands, the digest issue and the pulse replies in the workflows (the digest issue title is now `AETHER — six-hourly status digest`), the owner quotes in AGENTS.md, NEXT.md, CHANGELOG.md and `docs/AETHER_TRACE_DECISIONS.md` (translated, meaning unchanged), and the tests that checked those texts. Kept on purpose: the Russian trigger words of the web-search skill, written as `\u` escapes (the owner writes to Aether in Russian), and Russian test inputs for them. `archive/` is frozen by owner rule and was not touched. Unchanged: behaviour, `evolution_enabled=false`, D-6.

## 4.75 — Owner region and language rules recorded

- Owner request 2026-12-13. `AGENTS.md` sections 3 and 13 now state that the owner is in Zurich, Switzerland (times are given to the owner in Zurich time, stored timestamps stay UTC) and that applications, UI, documentation and all repository files are English while chat is Russian or English. The exception for Russian stage documents is withdrawn. Unchanged: product code, `evolution_enabled=false`, D-6.

## 4.74 — Health check no longer blocks itself

- The first hourly checks stayed red after the problem was fixed because the check counted its own earlier failed run as a red workflow. It now ignores its own workflow in that rule (its real findings are listed separately). Test added. Unchanged: everything else.
