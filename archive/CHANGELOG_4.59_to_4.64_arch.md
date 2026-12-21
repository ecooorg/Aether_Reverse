# Changelog entries 4.59 to 4.64 (moved from CHANGELOG.md, text unchanged)

## 4.64 — Analysis on request; audit 5 items in the launch plan

- Owner rule of 2026-12-12, quoted: "Trials must run autonomously, and you must analyse the results only after my request. Spending limits on very frequent analysis is unproductive." `AGENTS.md` 14.5 rewritten: runs work unattended; the assistant records run ids, does not poll, analyses on request, and looks once at required checks after its own push; 14.2 and 14.3 step 9 adjusted.
- `docs/EVOLUTION_LAUNCH_PLAN.md`: audit 5 accepted items (owner "Yes. Apply 1-5"): A3/A4 status (lab 4.75), the D2 ruleset blocker for `aether-test-evolution/*`, block E (VGG done; research.py failure analysis, EKP v0, ACE self-generated families after A4). Documentation only; `evolution_enabled=false`.

## 4.63 — Launch plan: ACE B1-B4 and lab A1 progress

- Documentation only. `docs/EVOLUTION_LAUNCH_PLAN.md` and `NEXT.md` (H4, H5) record ACE 0.13-0.17 (B1 ladder runs, B2 drill and its finalizer finding, B3 reuse note, B4 Brier 0.0961 against 0.1332 on 42 attempts, shadow only) and lab 4.69-4.72 (proposal drafting reaches the verifier; no PR yet). The ROADMAP version index rows 4.7-4.21 are merged into one row (docs size budget). No code or setting changed; `evolution_enabled=false`.

## 4.62 — Owner answers for the launch plan

- Documentation only. Owner answers of 2026-12-12 recorded in `docs/AETHER_TRACE_DECISIONS.md` and `docs/EVOLUTION_LAUNCH_PLAN.md`: A5 yes, assistant merges lab proposal PRs after a green verifier, lab cadence 6 entries and budget 192 (lab 4.68), C3 closed without reordering. C2 recorded from the attempt archive: exact-count E4 first at attempt 90 (`48855923817`), 36 attempts with it by attempt 136; wall-time E4 rejected in all 42 scored attempts. No code or setting changed; `evolution_enabled=false`.

## 4.61 — Evolution launch plan

- Documentation only. New `docs/EVOLUTION_LAUNCH_PLAN.md` (done items with evidence, remaining tasks A1-D5, the explicit D-6 step), Wave H statuses refreshed, the stale ceiling 250 corrected to 300 in `NEXT.md` and `docs/AETHER_EVOLUTION.md`. No code or setting changed.

## 4.60 — Owner report format rule

- Documentation only. `AGENTS.md` section 13 records the owner rule of 2026-12-12: replies are extremely short; if all stage tasks were done without remarks, only that is said. No code or setting changed.

## 4.59 — Owner decision of 2026-12-12: attempt ceiling 300

- Owner command, quoted: "raise the ceiling to 300". The test-evolution attempt ceiling is 300 (was 250): workflow guard (`attempts < 300`, remaining budget text), `MAX_ATTEMPTS`, `scripts/aether-chain-attempts.sh`, and the tests that pin those values (`test_workflow_safety.py`, `test_self_model.py`: expected ceiling and remaining count). `aether/state/test_evolution_trial.json` still says 250 until the next attempt writes it; it was not edited by hand.
- Unchanged: `evolution_enabled=false`, allowlist, protected paths, Critic threshold, sandbox limits, rollback, D-5 100 runs per week, self-triggered attempts. Used at this point: 132 of 300.
