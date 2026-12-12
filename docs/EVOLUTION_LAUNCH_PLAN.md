# Plan to the evolution launch

Single detailed plan (owner request 2026-12-12). Goal: self-directed automatic evolution of Aether as early as evidence allows. Production stays `evolution_enabled=false` until D-6. Hard rules never relaxed: no widening of `allowed_evolution_paths`/`max_changed_files`, Critic threshold, protected paths, sandbox limits, remote checks, rollback; no hand edits of `aether/state/`, `aether/memory/`; no secrets in files; Reverse frozen. Task ids match NEXT.md (Wave H). Reports to the owner: extremely short (AGENTS.md section 13). Runs are unattended; assistants analyse only on the owner's request (AGENTS.md 14.5, owner 2026-12-12).

## 1. Done (recorded; details in each CHANGELOG)
| Item | Evidence |
|---|---|
| Prod EV-07..EV-11, AD-1, predictor selection, ceiling 300 | CHANGELOG 4.55-4.59 |
| Lab LAB-P3..P5, conductor, isolation, budgets 300/day and 1500 entries | lab CHANGELOG 4.61-4.80 |
| ACE baselines, families, conductor, curriculum | ACE CHANGELOG 0.3-0.22 |
| Ruleset `protect-ledger-history` in all three repos; test branches excluded | owner 2026-12-12 |
| D-1 warn, D-2 none, D-3 shared token, D-4 later, D-5 100 runs/week; D-6 off; A5 yes; assistant merges lab proposal PRs after a green verifier; C3 closed | `docs/AETHER_TRACE_DECISIONS.md` |
| C2: exact-count E4 first at attempt 90 (`48855923817`); wall-time E4 rejected in all scored attempts | attempt archive |

## 2. Remaining, in order (A and B run in parallel; C continuous; D after A-C)
### A. Lab evidence (H3) - assistant
| ID | Task | Exit condition |
|---|---|---|
| A1 | First lab proposal PR `lab-proposal/*`; nothing merged by code | in progress: drafting reaches the verifier, no PR yet (lab 4.69-4.74) |
| A2 | Assistant merges a proposal PR after a green verifier and CI (owner delegation 2026-12-12); verifies the new target runs in the next session | one new target accepted in the ledger |
| A3 | Registry grows to at least 6 targets, each with accepted entries and recorded speedup | in progress: 8 targets (lab 4.75: five membership targets written by the assistant, owner 2026-12-12); accepted entries pending for the new five |
| A4 | 48 h of unattended conductor operation: no failure streak, no regression of accepted entries, budgets respected | possible since lab 4.75 (sessions hand back to the conductor; the cron rarely fires); `status.json` history |
| A5 | H3 exit "5 accepted lab candidates with E4 evidence" | done: owner confirmed the definition 2026-12-12; ledger has 22 accepted entries on 3 targets (`status.json`, 33 entries) |
### B. ACE (H4, then H5) - done
B1-B4 done in ACE 0.13-0.17 (ladder runs seq 7-9, recovery drill with finalizer fix, `docs/ACE_REUSE_BOUNDARY.md`, B4 Brier ACE 0.0961 vs predictor 0.1332 on 42 attempts, shadow only, no use proposed); details in the ACE CHANGELOG.
### C. Production monitoring (H0-H2) - assistant, continuous
| ID | Task | Exit condition |
|---|---|---|
| C1 | Attempts up to 300 (136 used at 4.62); every green exact-SHA check recorded | NEXT.md |
| C2 | First `e4_produced` recorded | done (section 1) |
| C3 | Target diversity in production | done: closed without reordering (owner 2026-12-12); EV-08 attribution leaves one editable hot spot, diversity comes from the lab registry (A3) |
### D. Launch dossier (after A-C) 
| ID | Task | Who | Exit condition |
|---|---|---|---|
| D1 | ELG-1..ELG-9 launch manifest with digest-bound evidence (offline validator exists) | assistant | validator passes |
| D2 | Mandatory drills per `docs/AETHER_EVOLUTION.md`: disposable GitHub rollback failure drill, real model-generated candidate trial with exact-SHA remote checks (R-21). Blocker found by audit 5: ruleset `protect-ledger-history` (include `~ALL`, rule `deletion`) stops cleanup of `aether-test-evolution/*`; owner adds that pattern to the ruleset's exclusions | assistant, owner (ruleset) | recorded run ids; test branches deleted |
| D3 | Owner signatures of G3-G7 scenarios (P6-01..P6-09): assistant produces `iteration-evidence`, sends gate/`source_run_id`/`artifact_name`; owner runs workflow "Aether owner iteration evidence signing" | owner | signed evidence verified |
| D4 | D-1..D-5 re-checked at their gates (no change expected) | owner | ADR records |
| D5 | Dossier summary and rollback plan | assistant | one document |

### E. After A4 (audit 5, owner 2026-12-12)
| ID | Task | Where |
|---|---|---|
| E1 | VGG v0 on request: `python -m aether_lab.vgg`, `python -m ace.vgg` | done (lab 4.75, ACE 0.18); 48-hour data run from 2026-12-12 (lab 4.77-4.79, ACE 0.19) |
| E2 | Failure-cause analysis in the lab's `research.py` (extend, no new engine) | lab |
| E3 | EKP v0 (E3 is EKP, not a cognitive architecture): one JSON schema for verified knowledge, read-only exporters from the three ledgers | all three |
| E4 | ACE generates its own task families | started early (ACE 0.19, owner 2026-12-12): generated curriculum, unattended chain; gap-driven choice still open |
| E5 | ACE generalization: held-out generated families never used in training, experienced ledger vs empty start (owner list item 3) | 48-hour review |
| E6 | Does the forecast help: utility planner with pooled predictions (ACE 0.22, Brier 0.25 -> 0.198 on replay) and planner `efe` (ACE 0.24, from the ACAW prototype) vs `largest_first` (item 4) | 48-hour review |
| E7 | Conductor resilience (item 7): ACE counts finalizer refusals in its failure streak; retries only for infrastructure errors. Done now: lab chain survives session stops (4.80), ACE dependency order (0.21) | ACE |
| E8 | One status check (item 8): a script compares `status.json`, ledger heads, plan and NEXT versions | all three |
| E9 | Production E4 repeatability (item 6): a candidate counts only after independent repeated attempts; after D2 | prod |
F: improve existing cognitive components after A4, shadow first: `docs/AETHER_COGNITIVE_DEVELOPMENT.md`.
Owner question (lab): `count_distinct` fails only on an input set without headroom (`dense_duplicates`, ratio 1.00); keep "every set above 1.10" (default) or require no regression there.
Not adopted: evolution levels named E1-E4 (clash with evidence classes; the TRACE autonomy ladder covers it); a separate "Aether Evolution 1.0" document (this plan is it).

## 3. Launch (D-6)
The assistant says explicitly "time for D-6" when A-D are met. D-6 is a fresh explicit owner instruction; it does not follow from this plan. First live step: smallest allowlist, one attempt at a time, 48 h watch, instant disable by setting `evolution_enabled=false`. D-6' (A3 to A4 promotion) stays a separate decision.

## 4. Keeping this plan true
Update statuses here and in NEXT.md Wave H with each release; closed items move to section 1 with their evidence ids.
