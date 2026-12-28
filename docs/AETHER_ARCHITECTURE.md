# Reverse cognitive subsystem architecture

## Scope

This document describes the optional Python cognitive subsystem under `aether/` within the independent Reverse research platform. It is distinct from the standalone TypeScript analysis core in `ARCHITECTURE.md` and from the MCP wire contract in `MCP.md`. This is a design contract, not a release-status report or task queue; implementation state comes from source, configuration, tests and exact-SHA CI.

## Cognitive cycle

1. CoreMemory retains persona, Owner context and a bounded active-focus set.
2. Owner, homeostasis, anomaly and curiosity codelets propose signals.
3. Signal arbitration ranks candidates using urgency, novelty and drive alignment; only the configured capacity enters the Global Workspace.
4. SQLite stores episodes, reflections, issue conversations, evolution history and API-budget accounting.
5. The knowledge hypergraph stores nodes and multi-node edges with strength, confidence and short-term importance.
6. Spreading activation traverses a bounded neighborhood; high-confidence contradictions are surfaced rather than silently overwritten.
7. The Critic evaluates path, historical, evidence and policy risks before a proposal can proceed.

## Motivation and Research Goals

Motivation combines evidence-grounded signals such as knowledge gaps, information gain, noise-aware prediction error, novelty, goal relevance, actionability, cost and risk. Research Goals are proposals in an Owner/System/Development/Research hierarchy; they may resolve to `no_action` when no useful safe task exists. Scores and goals do not grant execution or source-mutation authority.

## The loop with the Lab: forecast, surprise, question

**Not running since 2026-12-25** (Owner decision): the pulse and the Lab submission that drove this loop are retired. The code belongs to the frozen original; the text below keeps the tense of the time when it ran. The present agent has its own [architecture](https://github.com/ecooorg/Aether/blob/main/docs/UNITED_AGENT_ARCHITECTURE.md).

This is where motivation meets real outcomes. `scripts/lab_submit.py` runs hourly with six attempts; `aether/core/initiative.py` publishes the same signals for the pulse. The mechanism belongs to Reverse alone; Genesis works on a different principle.

1. **Choose.** Open tasks are ranked by expected novelty plus exploration. A task already chosen again and again loses appeal (satiation), each answer still waiting for its verdict halves it (`WAITING_FADE`), and each accepted answer leaves a fifth (`SOLVED_VALUE`). Before satiation Reverse repeated one goal 193 times in a row; before it counted waiting answers, its choice was slightly worse than chance in a simulated Lab (2026-12-24).
2. **Forecast.** Before sending, Reverse states its chance of acceptance: rates per task, family and overall, where a verdict counts half after 40 newer ones.
3. **Be surprised.** A verdict that misses the forecast by 0.6 or more becomes a question (`aether/core/questions.py`): does this hold for the whole family or only for this task? One attempt probes it on a sibling task and one goes to a comparable random task as a control.
4. **Recall.** Half of the time, by a coin, the prompt shows Reverse's own accepted answers to similar tasks; the other half is the control.
5. **Implement and check.** Gemini writes the program; that part is the external model's work, not Reverse's. Reverse checks the Lab's published rules and its memory of sent answers before an attempt is spent. A critic's revision is kept only if it breaks no rule.

Questions and answers are in `aether/state/questions.json`. A question is so far one template ("will it happen again?"), and one probe is weak evidence. Neither experiment shows anything until each arm has about 50 judged attempts; if questions surprise no more often than their control, they are decoration and the documents must say so. `choose_task` and `forecast` were measured by the Lab's former exam; questions, recall and generation are not.

## Memory, sleep and reflection

Memory actions are validated against explicit field, size and replacement rules before persistence. Sleep-time consolidation may summarize SQLite history, index Reverse source, checkpoint the WAL and create a reflection. A reflection is an archival hypothesis or lesson, not a verified fact or authorization to change source.

## Hypotheses and Critic

A ConsciousHypothesis identifies one target component, one intervention, an expected effect and explicit risks. The Critic checks protected paths, configured allowlists and historical risk. Approval of a proposal is not permission to edit source; execution requires the separate source-evolution protocol and explicit authorization.

## Resource budget

The configured per-pulse budget is **98-request and 84,000-token**. Its canonical values are `runtime.max_api_calls_per_pulse` and `runtime.max_tokens_per_pulse` in `aether/config/settings.yaml`; consumers must read configuration rather than duplicate numeric defaults.

## Safety boundary

Evolution is a separate, fail-closed protocol. The runtime configuration is authoritative for whether it is enabled. Motivation, memory, reflection, model output, a green diagnostic or a research goal cannot change protected paths, allowlists, Critic thresholds, autonomy levels, rollback policy or resource budgets.
