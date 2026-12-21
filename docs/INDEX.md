# Documentation map

Read this first: one authoritative document per topic, so nothing is read twice or trusted when stale. Written for AI assistants.

## Rules (enforced by `tests/aether/test_docs_budget.py`)

1. Every `docs/*.md` file is listed below. A new document needs a row here and a size limit in the test. Prefer editing an existing one.
2. One topic, one document. Task status has one ledger: `NEXT.md` (table row or `- Done:` line). Other documents cite ids (EV-, CG-, WF-) without a status of their own; add a new id to NEXT.md first; "delivered" elsewhere needs `done` there. Tested in `test_docs_budget.py`.
3. Per-release changes go in `CHANGELOG.md`: one entry per version, at most 2500 characters, 4.x only. Older text is in git history. Run ids and evidence belong in `NEXT.md` or in the bot state, not copied into several files.
4. A document that is finished or superseded is deleted, not kept with a "historical" banner. Long documents are kept condensed; their frozen originals are in `archive/` (see `archive/README_arch.md`) and are read only when a task needs old wording. Before condensing another document, copy its original into `archive/`.
5. Do not paste logs, run output or long evidence into documents; give the run id and the SHA.
6. `archive/` is frozen (owner rule, 2026-12-11): every file there is named `NAME_arch.EXT` (for example `AUDIT_arch.md`, `docs/ROADMAP_arch.md`) so it never shares a name with a live file, and archived files are never edited or deleted. Condensing another document adds a new `_arch` copy; nothing is changed in place. The text inside archived files (including old links and the pre-rename file names in `archive/README_arch.md`) stays as it was.

## Status words

**working** (seen in CI/run) · **implemented, not accepted** · **planned** · **experimental** (test lane) · **blocked** (fails closed). Words: ROADMAP, NEXT.md only.

## Map

| Need | Read | Kind |
|---|---|---|
| Rules for assistants | `AGENTS.md` | rules |
| What to do next, task ids, evidence | `NEXT.md` | queue (append-only) |
| Status, patches A–Q, debts | `docs/ROADMAP.md` | status + history |
| What changed in each version | `CHANGELOG.md` | ledger |
| Project overview | `README.md` | overview |
| Reverse design, implemented vs planned | `docs/ARCHITECTURE.md`, `docs/CAPABILITIES.md`, `docs/MCP.md` (generated) | reference |
| Reverse security, benchmarks | `docs/SECURITY.md`, `docs/BENCHMARKS.md`, `docs/TRACE.md` | reference |
| Audit findings (newest first) | `docs/AUDIT.md` | ledger |
| Evolution launch plan | `docs/EVOLUTION_LAUNCH_PLAN.md` | plan |
| Strategic injection protocol | `docs/STRATEGIC_EVOLUTION_INJECTIONS.md` | protocol |
| GitHub delivery, CI, verification | `docs/GITHUB.md` | reference |
| Aether architecture, operations, chat | `docs/AETHER_ARCHITECTURE.md`, `docs/AETHER_OPERATIONS.md`, `docs/AETHER_CHAT_GUIDE.md`, `docs/AETHER_UI.md`, `aether/AETHER.md`, `aether-api/README.md` | reference |
| Aether evolution pipeline and gates | `docs/AETHER_EVOLUTION.md` | reference |
| Aether motivation, goals, cognitive development (block F) | `docs/AETHER_MOTIVATION.md`, `docs/AETHER_COGNITIVE_DEVELOPMENT.md` | specification, plan |
| GROUND stage | `docs/AETHER_GROUNDING_SPEC.md`, `docs/AETHER_GROUNDING_ROADMAP.md`, `docs/AETHER_GROUNDING_DECISIONS.md` | specification, plan, decisions |
| TRACE stage | `docs/AETHER_TRACE_SPEC.md`, `docs/AETHER_TRACE_ROADMAP.md`, `docs/AETHER_TRACE_DECISIONS.md`, `docs/AETHER_TRACE_SCORECARD.md` | specification, plan, decisions, baseline |
| Autonomous execution, iteration rule | `docs/AI_EXECUTION_POLICY.md`, `docs/ITERATION_READINESS.md`, `docs/PRODUCT_AND_ITERATION_PLAN.md` | policy |
| Self-improvement architecture | `docs/SELF_IMPROVEMENT_SYSTEM_SPECIFICATION.md` | normative target specification |
| Model routing and levels | `docs/AI_MODEL_ORCHESTRATION.md` | target routing contract |
| Agent roles and authority | `docs/AI_AGENT_ROLES_AND_RESPONSIBILITIES.md` | responsibility contract |
| Self-improvement stages | `docs/SELF_IMPROVEMENT_LIFECYCLE.md` | lifecycle contract |
| Agent capability measurement | `docs/CAPABILITY_EVALUATION.md` | evaluation design |
| Evolution memory and knowledge | `docs/EVOLUTION_MEMORY_AND_KNOWLEDGE.md` | knowledge contract |
| Documentation compliance | `docs/DOCUMENTATION_COMPLIANCE.md`, `docs/SELF_IMPROVEMENT_REQUIREMENTS.json` | target gate and registry |
| Session checkpoint | `docs/EXECUTION_STATE.md` | checkpoint (may be stale) |
| Investigation skill text | `archive/research/skill-investigation_arch.md` | archive |
| Frozen originals of condensed documents | `archive/` | archive (do not read by default) |
| Documentation map | `docs/INDEX.md` | this file |

Last reviewed against product version **4.121.0**.
