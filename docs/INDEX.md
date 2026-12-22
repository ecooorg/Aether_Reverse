# Documentation map

Read AGENTS.md first. It is the sole agent instruction entry point and defines precedence, safety, repository boundaries and workflow. This file is a subordinate path index only; it does not define authority or status. The synchronized self-improvement specification set is the sole normative source for self-improvement architecture; historical launch plans and snapshots are archived in private Aether-data.

## Rules (enforced by tests/aether/test_docs_budget.py)

1. Every live docs/*.md file is listed below and has a size limit. Prefer editing an existing topic document.
2. One topic, one authoritative document. Task status lives only in NEXT.md; other files link task IDs without duplicating status.
3. Every release has one CHANGELOG.md entry (max 2500 characters; 4.x only). Run IDs/evidence belong in NEXT.md or workflow state, not duplicated across docs.
4. Superseded full documents are moved to private `ecooorg/Aether-data/archive/superseded-docs/Aether_Reverse/` before removal from this repository. Never keep local historical copies under `archive/`; do not use private historical copies as current instructions.
5. Do not paste logs or long evidence into docs; record run ID and SHA.
6. Keep links valid, documents within budget, and current status consistent with ROADMAP.md and NEXT.md.

## Status words

working · implemented, not accepted · planned · experimental · blocked. Current status terms belong in ROADMAP.md and NEXT.md only.

## Map

| Need | Read |
|---|---|
| Assistant rules | AGENTS.md |
| Task queue and evidence | NEXT.md |
| Product status, patches and debts | docs/ROADMAP.md |
| Release history | CHANGELOG.md |
| Reverse architecture and implemented/planned capabilities | docs/ARCHITECTURE.md, docs/CAPABILITIES.md, docs/MCP.md |
| Security, benchmarks and TRACE | docs/SECURITY.md, docs/BENCHMARKS.md, docs/TRACE.md |
| Audit history | docs/AUDIT.md |
| Strategic proposal evidence (non-normative) | docs/STRATEGIC_EVOLUTION_INJECTIONS.md |
| Delivery and verification | docs/GITHUB.md |
| Aether architecture, operations and chat/UI | docs/AETHER_ARCHITECTURE.md, docs/AETHER_OPERATIONS.md, docs/AETHER_CHAT_GUIDE.md, docs/AETHER_UI.md, aether/AETHER.md, aether-api/README.md |
| Aether evolution pipeline and gates | docs/AETHER_EVOLUTION.md |
| Motivation and cognitive development | docs/AETHER_MOTIVATION.md, docs/AETHER_COGNITIVE_DEVELOPMENT.md |
| GROUND specification, roadmap and decisions | docs/AETHER_GROUNDING_SPEC.md, docs/AETHER_GROUNDING_ROADMAP.md, docs/AETHER_GROUNDING_DECISIONS.md |
| TRACE specification, roadmap, decisions and scorecard | docs/AETHER_TRACE_SPEC.md, docs/AETHER_TRACE_ROADMAP.md, docs/AETHER_TRACE_DECISIONS.md, docs/AETHER_TRACE_SCORECARD.md |
| Autonomous execution policy and readiness | docs/AI_EXECUTION_POLICY.md, docs/ITERATION_READINESS.md, NEXT.md |
| Self-improvement specifications and registry | docs/SELF_IMPROVEMENT_SYSTEM_SPECIFICATION.md, docs/AI_MODEL_ORCHESTRATION.md, docs/AI_AGENT_ROLES_AND_RESPONSIBILITIES.md, docs/SELF_IMPROVEMENT_LIFECYCLE.md, docs/CAPABILITY_EVALUATION.md, docs/EVOLUTION_MEMORY_AND_KNOWLEDGE.md, docs/DOCUMENTATION_COMPLIANCE.md, docs/SELF_IMPROVEMENT_REQUIREMENTS.json |
| Self-improvement traceability and four-repository synchronization | docs/SELF_IMPROVEMENT_TRACEABILITY_MATRIX.md, docs/SELF_IMPROVEMENT_SYNC.md, docs/SELF_IMPROVEMENT_SYNC.json |
| Generated strategic-injection evidence payloads (not prose docs; excluded from prose byte budget) | docs/strategic-injections/SEI-BIDIRECTIONAL-2026-12-21-TEST02.md, docs/strategic-injections/SEI-REVERSE-2026-12-21-TEST01.md |
| Current session checkpoint (handoff only; status is in ROADMAP.md and NEXT.md) | docs/EXECUTION_STATE.md |
| Historical full documents and frozen originals | Private `ecooorg/Aether-data/archive/superseded-docs/Aether_Reverse/` |

Last reviewed against product version **4.136.0**.
