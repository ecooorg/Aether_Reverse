# Aether cognitive development (block F)

Status: plan, adopted by the owner on 2026-12-12 from the specification "Evolutionary Autonomous Improvement" and audit 6.
Nothing here is active. It does not change phase order, gates, protected paths, the evolution allowlist or
`evolution_enabled=false`, and it does not lift the Reverse feature freeze in `NEXT.md`.

## Principle

Aether already has the mechanisms the external projects describe (Global Workspace in `attention.py` and `loop.py`,
drives in `homeostasis.py` and `motivation.py`, Expected Information Gain in `planner.py`, `prediction.py`,
`outcome_predictor.py`, hypothesis checks in `critic.py`, `experiment.py`, `trace_critic.py`, `independent_critic.py`,
Self-Model, memory and the Knowledge Hypergraph). Block F improves these components; it never adds a parallel one.
Every change uses the change form in `AGENTS.md` section 11.1, starts in shadow and is promoted only through the
existing G5-G7 and TRACE gates.

## Block F (parked; activation remains gated)

Any future sequencing and readiness must be checked against the current `NEXT.md`, ROADMAP.md and GROUND/TRACE gates. The archived launch plan is historical only.

| ID | Extend | What | Baseline and acceptance | Gate |
|---|---|---|---|---|
| F1 | `attention.py`, `loop.py` | Meta-arbitration of Codelet signals with uncertainty and diversity; record why the winner won. Owner priority and capacity 3 unchanged | Current formula 0.45 urgency + 0.30 novelty + 0.25 drive alignment; better choice of significant signals on recorded cycles | G5-06/G5-07, shadow |
| F2 | `planner.py`, `prediction.py` | Epistemic value: expected benefit, uncertainty reduction, evidence reliability, cost, risk | Beats `largest_first` and the current EIG shadow (lab item E6 measures the same question in ACE) | G5-G7, shadow |
| F3 | `motivation.py`, `homeostasis.py` | Novelty decay, learning progress; separate new knowledge from repetition, noise and useless surprise | More useful research tasks at the same budget; motivation is never a reward for activity | G5-G7 (`AETHER_MOTIVATION.md`) |
| F4 | `hypergraph.py`, memory | Mark stale, contradicted or superseded knowledge for review; reuse findings only after checking their assumptions | Part of E3 (EKP) | TRACE |
| F5 | `critic.py`, `experiment.py`, `trace_critic.py` | Causal hypotheses: initial state, cause, intervention, expected effect, control, metric, refutation | Results go into existing Evidence/TRACE records, no separate causal store | TRACE acceptance gates |
| F6 | `self_model.py`, `memory.py`, `hypergraph.py`, `prediction.py` | Join the existing state sources into one consistent model of consequences | More accurate prediction of state and consequences; priority P3 | after GROUND/TRACE gates |

Related laboratory changes (see their CHANGELOGs, not production): lab 4.81 and ACE 0.23 make proposals and the
conducted experiment state a hypothesis (claim, control, metric, refutation, stop); VGG `--runs-json` counts runs a
person started, a measure of owner workload.

## Not adopted

New subsystems (a `cognitive/` folder, a second Workspace, Planner, motivation or causal engine, a second memory or graph);
pymdp, JAX, PyTorch or neural RND in the runtime; Jacobian Lens (Aether calls the Gemini API, internal representations
are not available; deferred). Audit 6's proposal to "replace E3": E3 in the launch plan is EKP, a different task.
License handling for external projects is an open owner topic, to be discussed separately.
